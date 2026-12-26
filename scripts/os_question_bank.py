"""Verified OS Question Bank + Parameterized Mathematical MCQ Generator for BPSC TRE 4.0."""
from __future__ import annotations
import math
import random
from os_notes_engine import (
    simulate_cpu_scheduling,
    simulate_page_replacement,
    simulate_disk_scheduling,
)

# Tuple schema:
# (topic_id, q_type, diff, prio, src, stem, options_list_4, correct_idx_0_to_3, explanation)
# topic_id in "01".."20"

CONCEPTUAL_BANK: list[tuple] = [
    # 01: Introduction to OS
    ("01", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which software acts as an intermediary between computer hardware and user application programs?",
     ["Compiler", "Operating System", "Assembler", "Device Driver"], 1,
     "An Operating System manages hardware resources and provides services and interfaces to user applications."),
    ("01", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "Which core component of an Operating System remains resident in main memory at all times?",
     ["Shell", "Kernel", "Bootstrap Loader", "Utility Program"], 1,
     "The Kernel is memory-resident from boot until shutdown, handling CPU scheduling, memory, and device control."),
    ("01", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "In Dual-Mode Operation, what is the value of the hardware Mode Bit when executing a user program vs OS kernel code?",
     ["0 for User Mode, 1 for Kernel Mode", "1 for User Mode, 0 for Kernel Mode", "Always 1 in both modes", "Always 0 in both modes"], 1,
     "Hardware convention sets Mode Bit = 1 in User Mode and 0 in Kernel (Supervisor) Mode."),
    ("01", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "How does a user program request a privileged service such as reading a file from disk?",
     ["Direct I/O port instruction", "Interrupting the BIOS manually", "System Call (Trap / Software Interrupt)", "Calling another user process"], 2,
     "A System Call executes a software trap instruction, safely switching the CPU from User Mode (1) to Kernel Mode (0)."),
    ("01", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Where is the initial Bootstrap Loader typically stored in a computer system?",
     ["RAM", "ROM / Firmware (BIOS/UEFI)", "Cache Memory", "Swap Partition"], 1,
     "Firmware (ROM/EPROM/Flash UEFI) is non-volatile and executes POST before loading the OS kernel."),
    ("01", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "What is the key difference between a hardware Interrupt and a Trap?",
     ["Interrupts are asynchronous hardware signals; Traps are synchronous software/error events",
      "Traps come from keyboards; Interrupts only come from divide-by-zero",
      "Interrupts run in User Mode; Traps never use Kernel Mode",
      "There is no difference between them"], 0,
     "Hardware devices raise asynchronous interrupts, whereas system calls or exceptions like division by zero raise synchronous traps."),
    ("01", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "What is Cold Booting?",
     ["Restarting an already powered-on machine using OS Restart",
      "Powering on a completely off computer from scratch (runs full POST)",
      "Putting the system into Sleep/Hibernate mode",
      "Running only the Shell without a Kernel"], 1,
     "Cold boot starts from power-off state including hardware POST; warm boot restarts without full power cycle."),
    ("01", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Which instruction is ALWAYS privileged and cannot be executed directly in User Mode?",
     ["ADD R1, R2", "CMP R1, #0", "HALT / Clear Memory / Disable Interrupts", "LOAD R1, [UserStack]"], 2,
     "Instructions affecting global hardware stability (HALT, I/O control, timer modification, mode-bit clear) are privileged."),
    ("01", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "Which of the following is NOT one of the standard POSIX/OS system call categories?",
     ["Process Control", "File Management", "Device Management", "Graphic Animation Rendering"], 3,
     "Standard system call categories are Process Control, File Management, Device Management, Information Maintenance, Communications, and Protection."),
    ("01", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "What prevents an infinite loop in a user program from monopolizing the CPU forever?",
     ["DMA Controller", "Programmable Hardware Timer Interrupt", "Shell Script", "MMU Cache"], 1,
     "Before transferring control to a user process, the OS sets a hardware timer that interrupts back to Kernel Mode when time expires."),
    ("01", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "Which statement accurately contrasts Shell and Kernel?",
     ["Shell manages page tables; Kernel parses user CLI strings",
      "Shell is the command-line/GUI interpreter; Kernel directly manages hardware",
      "Both run exclusively in User Mode",
      "Shell sits directly on hardware pins"], 1,
     "The Shell is a user-space command interpreter that translates commands into kernel system calls."),
    ("01", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Operating Systems acting as a 'Control Program' primarily focus on:",
     ["Compiling C++ programs faster",
      "Controlling user program execution to prevent errors and improper use of hardware",
      "Designing web pages",
      "Compressing database tables"], 1,
     "As a control program, the OS prevents invalid memory/I/O operations and protects system integrity."),

    # 02: Types of OS
    ("02", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which Operating System executes similar jobs grouped together by an operator without user interaction during run time?",
     ["Time-Sharing OS", "Batch Operating System", "Real-Time OS", "Distributed OS"], 1,
     "Batch OS collects similar jobs into batches and runs them sequentially using punched cards/job queues."),
    ("02", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "What is the primary goal of a Multiprogramming Operating System?",
     ["Give every user 10 ms response time",
      "Keep multiple jobs in main memory so the CPU is never idle while one waits for I/O",
      "Require multiple CPUs on the motherboard",
      "Guarantee hard real-time deadlines"], 1,
     "Multiprogramming maximizes CPU utilization by switching to another resident ready job whenever the running job blocks for I/O."),
    ("02", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Time-Sharing (Multitasking) systems differ from basic Multiprogramming systems primarily by optimizing:",
     ["Batch throughput only", "Interactive Response Time via fast CPU time-slices", "Disk block size", "Static linking speed"], 1,
     "Time-sharing uses short time quanta (Round Robin) so every interactive user experiences near-instant response."),
    ("02", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "Which Real-Time OS (RTOS) fails catastrophically if even a single strict deadline is missed (e.g., airbag controller)?",
     ["Soft Real-Time OS", "Hard Real-Time OS", "Batch OS", "Network OS"], 1,
     "Hard RTOS guarantees strict deadline bounds; missing a deadline represents total system failure."),
    ("02", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Video streaming and VR headsets, where occasional dropped frames degrade quality without system failure, use:",
     ["Batch OS", "Hard Real-Time OS", "Soft Real-Time OS", "Spooling OS"], 2,
     "Soft RTOS prioritizes critical tasks without absolute hardware catastrophic guarantees."),
    ("02", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "In Symmetric Multiprocessing (SMP):",
     ["One master CPU schedules all slave CPUs",
      "Each processor runs an identical copy of the OS and shares tasks equally",
      "Only one CPU can access RAM",
      "Every node has independent isolated memory over LAN"], 1,
     "In SMP, all processors are peers sharing global memory and running kernel routines equally."),
    ("02", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "How does a Distributed OS differ from a Network OS?",
     ["Distributed OS presents multiple autonomous nodes to users as a single unified virtual system",
      "Network OS requires shared physical L1 cache across cities",
      "Distributed OS cannot share files",
      "Network OS is strictly single-user"], 0,
     "Distributed OS hides machine boundaries (location transparency), whereas Network OS requires explicit remote logins/file shares."),
    ("02", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "Which type of OS typically runs inside washing machines, routers, and microwave ovens with fixed memory?",
     ["Mainframe Batch OS", "Embedded Operating System", "Timesharing Server OS", "Clustering OS"], 1,
     "Embedded OS is compact, ROM-resident, power-efficient, and built for dedicated hardware devices."),
    ("02", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "Asymmetric Multiprocessing (ASMP) uses what relationship among processors?",
     ["All-to-all peer scheduling", "Master-Slave relationship where one master assigns work to slaves",
      "Virtual LAN messaging", "Hyperthreading only"], 1,
     "In ASMP, one master processor controls the system while slave processors execute assigned user tasks."),

    # 03: OS Structure
    ("03", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which kernel architecture runs file systems, device drivers, and network stacks inside User Mode rather than Kernel Mode?",
     ["Monolithic Kernel", "Microkernel", "Simple MS-DOS Structure", "Unikernel"], 1,
     "Microkernels keep only minimal IPC, basic scheduling, and low-level memory in kernel mode; services run as user servers."),
    ("03", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "What is the chief disadvantage of a pure Microkernel architecture compared to a Monolithic Kernel?",
     ["Poor modularity", "Higher performance overhead due to frequent user-space IPC context switches",
      "Cannot support preemption", "Harder to port across CPUs"], 1,
     "Communication between user-mode services in a microkernel requires message passing across user/kernel boundaries."),
    ("03", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Linux and traditional UNIX use which primary kernel design (with loadable kernel modules)?",
     ["Pure Microkernel", "Monolithic / Modular Monolithic Kernel", "MS-DOS Unprotected Layer", "Zero-Kernel BIOS"], 1,
     "Linux puts core subsystems (VFS, scheduler, network, drivers) in kernel address space, using LKMs for extensibility."),
    ("03", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "macOS (XNU) and Windows NT use which kernel design combining microkernel modularity with monolithic speed?",
     ["Batch Kernel", "Hybrid Kernel", "Simple Unlayered", "DOS Real Mode"], 1,
     "Hybrid kernels keep performance-critical servers inside kernel space while maintaining modular architectural separation."),
    ("03", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "In a Layered OS structure, layer N can directly invoke services from:",
     ["Only Layer N+1 above it", "Only Layer N-1 (lower layers)", "Any random application above", "No other layer"], 1,
     "Each layer builds upon services provided solely by lower layers (0..N-1), simplifying debugging."),
    ("03", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Why did MS-DOS suffer from frequent total system crashes?",
     ["Strict dual-mode isolation", "Monolithic unprotected design allowing applications to write directly to BIOS/hardware",
      "Excessive IPC overhead", "Mandatory microkernel paging"], 1,
     "MS-DOS lacked hardware memory protection and strict mode separation."),
    ("03", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "What is the role of an API such as Win32 or POSIX relative to system calls?",
     ["Bypass hardware completely", "Provide portable user-space library wrappers that invoke underlying OS system calls",
      "Replace the CPU instruction set", "Encrypt all disk sectors"], 1,
     "Programmers code against clean APIs (e.g., POSIX read/write), which internally trigger native OS system calls."),

    # 04: Process Management
    ("04", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which statement accurately differentiates a Program from a Process?",
     ["A Program is dynamic; a Process is static on disk",
      "A Program is a passive executable file on disk; a Process is an active program in execution",
      "Both require an active PCB on disk",
      "A Process cannot have heap memory"], 1,
     "A program is passive stored instructions; once loaded into memory with PC, stack, and PCB, it becomes an active process."),
    ("04", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "When a Running process requests a blocking disk read, which state transition occurs immediately?",
     ["Running -> Ready", "Running -> Waiting (Blocked)", "Ready -> Terminated", "New -> Running"], 1,
     "A process waiting for I/O or an event moves from Running to Waiting/Blocked; only time-quantum expiry moves Running -> Ready."),
    ("04", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which transition is triggered when a Running process uses up its assigned Time Quantum in Round Robin?",
     ["Running -> Waiting", "Running -> Ready", "Ready -> Waiting", "Waiting -> Running"], 1,
     "Timer preemption returns a runnable process straight to the Ready queue (Running -> Ready)."),
    ("04", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which OS kernel data structure stores Process State, Program Counter, CPU Registers, and Scheduling Information?",
     ["FAT Table", "Process Control Block (PCB)", "Inode Bitmap", "TLB"], 1,
     "Every process is represented in the kernel by its PCB (Task Control Block)."),
    ("04", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which segment of a process's memory layout grows dynamically upward (toward higher addresses) during `malloc()` / `new`?",
     ["Text Segment", "Initialized Data Segment", "Heap Segment", "Stack Segment"], 2,
     "Heap grows upward for dynamic allocations (`malloc`), while the Stack grows downward for function frames."),
    ("04", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which scheduler controls the 'Degree of Multiprogramming' by deciding which jobs enter main memory from the job pool?",
     ["Short-Term Scheduler (CPU Scheduler)", "Long-Term Scheduler (Job Scheduler)", "Medium-Term Scheduler", "Dispatcher"], 1,
     "The Long-Term Scheduler admits jobs from disk into Ready memory, directly controlling the degree of multiprogramming."),
    ("04", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which scheduler executes most frequently (often every few milliseconds) to pick the next Ready process for the CPU?",
     ["Long-Term Scheduler", "Short-Term Scheduler", "Medium-Term Scheduler", "Spooler"], 1,
     "The Short-Term (CPU) Scheduler runs very frequently and must therefore be extremely fast."),
    ("04", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Swapping a process temporarily out of RAM to disk (Suspended state) to relieve memory pressure is performed by:",
     ["Short-Term Scheduler", "Medium-Term Scheduler", "Bootstrap Loader", "Linkage Editor"], 1,
     "The Medium-Term Scheduler handles swap-out and swap-in to manage memory thrashing and multiprogramming degree."),
    ("04", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "What does a Dispatcher do?",
     ["Compiles C source code",
      "Gives CPU control to the process selected by the Short-Term Scheduler (context switch + mode switch + jump to PC)",
      "Allocates disk blocks to files",
      "Computes Banker's Need matrix"], 1,
     "Dispatcher performs context switching, switches to User Mode, and jumps to the selected process's PC; time taken is Dispatch Latency."),
    ("04", "Code/CLI", "Advanced", "IMP", "COMPETITIVE PYQ",
     "In UNIX/C, if a program calls `fork(); fork(); fork();` sequentially without failures, how many TOTAL processes (including parent) exist?",
     ["3", "6", "7", "8"], 3,
     "Calling `fork()` $n$ times in sequence creates $2^n$ total processes ($2^3 = 8$, i.e., 7 newly created children + 1 original parent)."),
    ("04", "Code/CLI", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "In UNIX, what value does `fork()` return to the newly created Child Process?",
     ["Child's PID", "0", "-1", "Parent's PID"], 1,
     "`fork()` returns `0` to the child, the child's positive PID to the parent, and `-1` on failure."),
    ("04", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "What is a Zombie Process in UNIX/Linux?",
     ["A child whose parent terminated before it and is adopted by init",
      "A terminated child whose exit status has not yet been read by parent via `wait()` (PCB entry remains)",
      "A process locked forever in hardware DMA",
      "An infinite-loop background daemon"], 1,
     "A Zombie has finished execution but keeps its PID/exit code in the process table until parent calls `wait()`. An Orphan has a dead parent."),
    ("04", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "An Orphan Process in Linux is immediately adopted by which process?",
     ["Shell (`bash`)", "System `init` / `systemd` (PID 1)", "Swapping daemon", "Kernel idle thread"], 1,
     "When a parent terminates without waiting, `init`/`systemd` (PID 1) adopts the orphan and later reaps its status."),

    # 05: CPU Scheduling
    ("05", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which CPU scheduling metric is defined as `Completion Time - Arrival Time`?",
     ["Waiting Time", "Turnaround Time", "Response Time", "Burst Time"], 1,
     "Turnaround Time (TAT) = CT - AT; Waiting Time (WT) = TAT - BT."),
    ("05", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which CPU scheduling algorithm is non-preemptive and suffers severely from the 'Convoy Effect'?",
     ["Round Robin", "SRTF", "FCFS (First Come First Serve)", "Preemptive Priority"], 2,
     "In FCFS, short CPU jobs queue up behind one long CPU-bound job, causing poor average waiting time (Convoy Effect)."),
    ("05", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which CPU scheduling algorithm provably achieves the minimum possible Average Waiting Time for a given set of processes?",
     ["FCFS", "SJF / SRTF", "Round Robin", "Multilevel Queue"], 1,
     "Shortest Job First (non-preemptive) and SRTF (preemptive) yield the provably lowest average waiting time."),
    ("05", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What is the major practical limitation of implementing pure Shortest Job First (SJF) scheduling?",
     ["High context-switch latency", "Next CPU burst length cannot be known in advance (must be estimated exponentially)",
      "Guaranteed deadlock", "Only works for I/O-bound threads"], 1,
     "Actual future CPU burst durations are unknown; OS can only predict them via exponential averaging."),
    ("05", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which technique prevents Starvation (Indefinite Blocking) in Priority Scheduling?",
     ["Swapping", "Aging (gradually increasing priority of long-waiting processes)", "Spinlocks", "Belady's Reset"], 1,
     "Aging steadily raises the priority of processes waiting long in the ready queue so they eventually run."),
    ("05", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "In Round Robin scheduling, what happens as the Time Quantum $q$ becomes extremely large (larger than all burst times)?",
     ["Behaves like SJF", "Degenerates into FCFS scheduling", "Behaves like LIFO", "Causes immediate starvation"], 1,
     "When $q$ exceeds every process's burst time, each process finishes in one turn -> pure FCFS."),
    ("05", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "In Round Robin scheduling, if Time Quantum $q$ becomes too small, what is the primary downside?",
     ["Convoy effect worsens", "Context-switching overhead dominates and hurts effective CPU throughput",
      "Short jobs starve", "Processes lose memory pages"], 1,
     "Tiny time slices cause excessive context switches relative to actual useful computation."),
    ("05", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Which scheduling algorithm explicitly optimizes Fairness / Starvation-freedom by incorporating Waiting Time into priority (`(W + B)/B`)?",
     ["FCFS", "SJF", "HRRN (Highest Response Ratio Next)", "SRTF"], 2,
     "HRRN computes Response Ratio = (Waiting Time + Burst Time) / Burst Time, favoring short jobs while boosting long-waiting jobs."),
    ("05", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "In a Multilevel Feedback Queue (MLFQ), processes are allowed to:",
     ["Never change queues once assigned", "Move between priority queues based on CPU burst behavior and aging",
      "Bypass the Ready Queue", "Run without PCBs"], 1,
     "Unlike static Multilevel Queues, MLFQ adapts dynamically—demoting CPU hogs and aging I/O/starving jobs upward."),
    ("05", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Earliest Deadline First (EDF) scheduling in Real-Time OS assigns highest priority to the task with:",
     ["Shortest execution time", "Closest upcoming deadline", "Highest static period", "Lowest arrival time"], 1,
     "EDF dynamically prioritizes jobs with the earliest absolute deadline and can achieve up to 100% CPU utilization on uniprocessor."),
    ("05", "Conceptual", "Basic", "IMP", "PRACTICE",
     "Which formula computes CPU Waiting Time once Turnaround Time and Burst Time are known?",
     ["WT = CT + AT", "WT = TAT - BT", "WT = BT - AT", "WT = CT / BT"], 1,
     "Waiting Time = Turnaround Time - Burst Time (total time spent waiting inside Ready Queue)."),
    ("05", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Response Time in interactive systems measures the duration from:",
     ["Process creation to termination", "Submission of request until the FIRST response/CPU allocation begins",
      "Completion to exit", "First I/O to last I/O"], 1,
     "Response Time = First CPU Start Time - Arrival Time."),

    # 06: Threads
    ("06", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Threads belonging to the same process share all of the following EXCEPT:",
     ["Code (Text) section", "Global Data & Heap", "Open Files & Signals", "Registers and Private Stack"], 3,
     "Each thread maintains its own Program Counter, CPU Registers, and Thread Stack so functions run independently."),
    ("06", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "In the Many-to-One (User-Level Threads) model, what happens when one thread executes a blocking system call?",
     ["Only that thread blocks", "The entire process (all user threads) blocks because the kernel sees only one thread",
      "All CPU cores accelerate", "The kernel kills the thread"], 1,
     "Since the kernel maps all user threads onto a single kernel thread, blocking one blocks the whole process."),
    ("06", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which threading model supports true parallel execution on multicore CPUs while avoiding whole-process blocking (used by Linux/Windows)?",
     ["Many-to-One", "One-to-One", "Zero-to-Many", "Batch-Thread"], 1,
     "One-to-One maps each user thread to its own kernel thread, allowing concurrent multicore execution."),
    ("06", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Why is thread context switching much faster than process context switching?",
     ["Threads skip CPU registers", "Threads within the same process share the same Page Table / Address Space (no TLB flush!)",
      "Threads run without stacks", "Threads never enter Kernel Mode"], 1,
     "Switching threads of the same process avoids changing CR3/page directory and invalidating the TLB."),
    ("06", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "What is the primary benefit of using a Thread Pool in high-traffic servers?",
     ["Unlimited memory creation", "Bounds maximum active threads and reuses pre-created threads without creation/destruction latency",
      "Eliminates the need for synchronization", "Forces single-core execution"], 1,
     "Thread pools cap resource exhaustion and avoid per-request thread allocation cost."),
    ("06", "Conceptual", "Basic", "HIGH", "COMPETITIVE PYQ",
     "Which statement distinguishes Concurrency from Parallelism?",
     ["Concurrency requires multiple cores; Parallelism runs on 1 core",
      "Concurrency means dealing with multiple tasks over overlapping time (possible on 1 core); Parallelism means simultaneous hardware execution on multiple cores",
      "They are identical terms", "Concurrency only applies to Batch OS"], 1,
     "Concurrency is interleaved progress (1+ cores); Parallelism is simultaneous execution across >= 2 hardware cores."),

    # 07: IPC
    ("07", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which Interprocess Communication (IPC) mechanism is FASTEST once set up because subsequent transfers require no kernel system calls?",
     ["Message Passing (Pipes)", "Shared Memory", "Sockets over TCP", "Mailboxes"], 1,
     "After `shmget`/`mmap` maps a shared region into both processes' address spaces, reads/writes occur at RAM speed without kernel intervention."),
    ("07", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Why is Message Passing simpler to implement safely than Shared Memory for distributed nodes or small messages?",
     ["It uses zero memory", "The kernel automatically handles synchronization and prevents concurrent memory corruption",
      "It runs only in BIOS", "It bypasses network cards"], 1,
     "Shared memory requires programmer-managed locks/semaphores; message passing relies on kernel `send`/`receive` boundaries."),
    ("07", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "How does an Ordinary Pipe differ from a Named Pipe (FIFO) in UNIX?",
     ["Named pipes exist only during parent-child execution; ordinary pipes persist in filesystem",
      "Ordinary pipes allow unidirectional IPC only between related parent-child processes; Named pipes exist as filesystem nodes usable by unrelated processes",
      "Named pipes cannot use `read()`/`write()`", "Ordinary pipes work across different continents"], 1,
     "Ordinary pipes (`pipe()`) require common ancestry; Named pipes (`mkfifo`) live in the filesystem namespace for unrelated processes."),
    ("07", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "Which IPC mechanism allows processes running on completely different networked computers to communicate?",
     ["Ordinary Pipe", "POSIX Shared Memory Segment", "Sockets", "Unnamed Pipe"], 2,
     "Sockets provide endpoints (`IP:Port`) for interprocess communication locally or over networks."),
    ("07", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "In synchronous (blocking) message passing, what happens during `send()` with zero buffer capacity (Rendezvous)?",
     ["Sender continues immediately without waiting", "Sender blocks until the Receiver calls matching `receive()`",
      "Message is discarded automatically", "Kernel panics"], 1,
     "Zero-capacity queues enforce a Rendezvous where sender and receiver synchronize at message exchange."),

    # 08: Process Synchronization
    ("08", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "A situation where multiple threads access and manipulate shared data concurrently and the final output depends on execution timing order is called:",
     ["Deadlock", "Race Condition", "Thrashing", "Spooling"], 1,
     "Unsynchronized concurrent modification of shared state creates a Race Condition."),
    ("08", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which three conditions MUST every valid solution to the Critical Section Problem satisfy?",
     ["Starvation, Paging, Spooling", "Mutual Exclusion, Progress, Bounded Waiting",
      "Hold and Wait, Circular Wait, Preemption", "FCFS, SJF, RR"], 1,
     "Mutual Exclusion (at most 1 inside CS), Progress (no outsider blocks entry indefinitely), Bounded Waiting (limit on waiting turns)."),
    ("08", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Peterson's two-process software solution (`flag[]` and `turn`) satisfies which of the Critical Section criteria?",
     ["Only Mutual Exclusion", "Only Progress", "All three: Mutual Exclusion, Progress, and Bounded Waiting", "None on any CPU"], 2,
     "Peterson's algorithm guarantees Mutual Exclusion, Progress, and Bounded Waiting (at most 1 turn delay) for two processes."),
    ("08", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "On a counting semaphore `S`, what does `wait(S)` (or `P(S)`) execute atomically?",
     ["`S++`; wake up blocked process", "`S--`; if `S < 0` block the calling process",
      "Set `S = 0` always", "Divide `S` by 2"], 1,
     "`P(S)` (`Proberen`/test) decrements `S` and blocks if `S < 0`; `V(S)` (`Verhogen`/increment) increments `S` and wakes a blocked process."),
    ("08", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What is the initial value commonly given to a Binary Semaphore / Mutex used strictly for Mutual Exclusion of a Critical Section?",
     ["0", "1", "-1", "N"], 1,
     "Initialized to `1`: the first process calling `wait(mutex)` decrements it to `0` and enters; a second decrements to `-1` and blocks."),
    ("08", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "If a counting semaphore initialized to `10` undergoes `6 P (wait)` operations and `4 V (signal)` operations, what is its final value?",
     ["0", "8", "12", "4"], 1,
     "Final value = Initial + V - P = 10 + 4 - 6 = 8."),
    ("08", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "How does a Semaphore differ from a Mutex in strict OS theory?",
     ["Mutex has an ownership concept (locked and unlocked by the same thread); Semaphore is a signaling mechanism any thread can signal",
      "Semaphore uses busy waiting; Mutex never blocks",
      "Mutex allows 5 threads simultaneously", "There is zero conceptual difference"], 0,
     "Mutex is an ownership-based locking mechanism (`lock`/`unlock` by owner), whereas Counting Semaphores signal resource counts across threads."),
    ("08", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "A Spinlock is most appropriate when:",
     ["Waiting times are expected to be several seconds on a 1-core CPU",
      "Wait durations on a multiprocessor are shorter than the overhead of two context switches",
      "Disk sectors are full", "Hard real-time priority inversion occurs"], 1,
     "Busy-waiting wastes 1 CPU core briefly, avoiding expensive kernel block/unblock context switches on multi-core locks."),
    ("08", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "In the Classical Bounded-Buffer Producer-Consumer problem using semaphores (`mutex`, `empty`, `full`), the Producer must execute `wait` in what order to avoid deadlock?",
     ["`wait(mutex)` FIRST, then `wait(empty)`", "`wait(empty)` FIRST, then `wait(mutex)`",
      "`signal(full)` before `wait(mutex)`", "Order makes no difference"], 1,
     "Acquiring `mutex` before `empty` deadlocks if the buffer is full (Producer holds `mutex` waiting for Consumer, who needs `mutex` to drain!)."),
    ("08", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "What is Priority Inversion (famous from Mars Pathfinder bug)?",
     ["Low-priority task holds a mutex needed by a high-priority task while medium-priority tasks preempt the low-priority holder",
      "Highest priority job always finishes first", "Two timers interrupt together", "Stack grows into Heap"], 0,
     "High-priority job indirectly stalls behind medium-priority jobs; fixed using Priority Inheritance Protocol."),
    ("08", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "A Monitor is a high-level synchronization construct whose key property is:",
     ["Only one process can be active inside the monitor at any instant automatically",
      "All threads share unlocked pointers", "Uses hardware spinloops manually", "Replaces all CPU schedulers"], 0,
     "Compilers/runtime enforce automatic mutual exclusion inside Monitor procedures, paired with Condition Variables (`wait`/`signal`)."),

    # 09: Deadlock
    ("09", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which of the following is NOT one of Coffman's 4 Necessary Conditions for Deadlock?",
     ["Mutual Exclusion", "Hold and Wait", "No Preemption", "Bounded Waiting"], 3,
     "The 4 Coffman conditions are Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait. (Bounded Waiting is a Critical Section criterion!)"),
    ("09", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "In a Resource Allocation Graph (RAG), a cycle among processes and resources indicates:",
     ["Always deadlock, regardless of resource instances",
      "Necessary AND sufficient condition for deadlock IF every resource type has only a SINGLE instance; only necessary if multi-instance",
      "Safe sequence guaranteed", "Never deadlock"], 1,
     "Cycle => Deadlock for single-instance resources; for multi-instance resources a cycle may resolve if another instance releases."),
    ("09", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Banker's Algorithm is classified under which Deadlock handling strategy?",
     ["Deadlock Prevention", "Deadlock Avoidance", "Deadlock Ignorance (Ostrich)", "Deadlock Recovery"], 1,
     "Banker's Algorithm dynamically checks advance Max claims before granting requests to avoid unsafe states (Deadlock Avoidance)."),
    ("09", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "In Banker's Algorithm, how is the `Need[i][j]` matrix computed?",
     ["`Allocation[i][j] - Max[i][j]`", "`Max[i][j] - Allocation[i][j]`", "`Available[j] + Allocation[i][j]`", "`Max[i][j] + Available[j]`"], 1,
     "Remaining needed resources = Maximum demand minus currently Allocated resources."),
    ("09", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What does an 'Unsafe State' mean in Deadlock Avoidance?",
     ["The system is definitely deadlocked right now",
      "The OS can no longer guarantee avoidance of deadlock if processes request up to their remaining Max",
      "No process can execute a single instruction", "RAM has crashed"], 1,
     "Every Deadlocked state is Unsafe, but an Unsafe state is NOT necessarily deadlocked unless worst-case future requests occur."),
    ("09", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Which deadlock prevention technique eliminates the 'Circular Wait' condition?",
     ["Allowing multiple processes inside printer queue",
      "Imposing a strict total linear ordering on all resource types and requiring requests in strictly increasing order",
      "Requiring all resources before execution starts", "Preempting memory silently"], 1,
     "Numbering resources $F(R_1) < F(R_2) < \\dots$ and requesting in ascending numeric order makes cycles mathematically impossible."),
    ("09", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "If 4 processes each need at most 3 units of a single identical resource type, what is the MINIMUM number of units guaranteed to be deadlock-free?",
     ["8", "9", "10", "12"], 1,
     "Worst-case stall needs $P \\times (M - 1) = 4 \\times 2 = 8$ units held. Adding 1 extra gives $8 + 1 = 9$ units, guaranteeing deadlock freedom."),
    ("09", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "What is the Ostrich Algorithm used by Windows and Linux for general process deadlocks?",
     ["Running Banker's Algorithm on every malloc", "Ignoring rare deadlocks on the assumption that prevention cost exceeds occasional reboot cost",
      "Killing all user processes every minute", "Doubling CPU clock"], 1,
     "Like an ostrich hiding its head in sand, general-purpose OS leave deadlock prevention to application design."),
    ("09", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "How does Deadlock differ from Livelock?",
     ["In Deadlock processes block passively; in Livelock processes continuously change state/retry without making forward progress",
      "Livelock uses zero CPU; Deadlock uses 100% CPU",
      "Livelock only occurs in hard disks", "They are synonyms"], 0,
     "Deadlocked processes stay Blocked/Waiting; Livelocked processes stay Running while endlessly yielding/retrying in lockstep."),

    # 10: Memory Management
    ("10", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Who generates a Logical (Virtual) Address vs who translates it into a Physical Address at runtime?",
     ["Disk generates Logical; Shell translates", "CPU generates Logical Address; MMU (Memory Management Unit) translates to Physical Address",
      "MMU generates Logical; CPU translates", "DMA generates Virtual Addresses"], 1,
     "The CPU issues logical addresses; the hardware MMU maps them dynamically to physical RAM addresses."),
    ("10", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "If a process can be moved from one memory location to another DURING execution (e.g., via Swapping), address binding MUST happen at:",
     ["Compile Time", "Load Time", "Execution Time (Run Time)", "Preprocess Time"], 2,
     "Execution-time binding (relocation register / MMU paging) allows processes to move dynamically after start."),
    ("10", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Fixed-size partitioning of main memory suffers predominantly from which fragmentation problem?",
     ["External Fragmentation", "Internal Fragmentation (unused space left inside an allocated fixed partition)",
      "Belady's Anomaly", "Compaction Overhead"], 1,
     "Because partitions are fixed size, a smaller process wastes the leftover hole inside its assigned partition (Internal Fragmentation)."),
    ("10", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Variable-size contiguous partitioning suffers from External Fragmentation, which can be resolved by:",
     ["Increasing time quantum", "Compaction (shifting allocated memory blocks together to coalesce free holes) or Non-Contiguous Paging",
      "Disabling MMU", "Formatting boot sector"], 1,
     "Compaction consolidates scattered free holes into one large contiguous block (requires execution-time binding); Paging removes external fragmentation completely."),
    ("10", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which dynamic contiguous allocation policy searches ALL free holes and picks the SMALLEST hole large enough for the request?",
     ["First Fit", "Best Fit", "Worst Fit", "Next Fit"], 1,
     "Best Fit minimizes immediate leftover hole size, though it can create many tiny unusable sliver holes."),
    ("10", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Why is First Fit often preferred over Best Fit in real allocators?",
     ["Never causes internal fragmentation", "Much faster (stops at first match) and generally produces larger leftover blocks",
      "Uses zero pointer metadata", "Works only with paging"], 1,
     "First Fit avoids scanning the entire free list and leaves fewer tiny slivers than Best Fit."),
    ("10", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "In Dynamic Linking (`.dll` / `.so` shared libraries):",
     ["Library code is copied redundantly into every `.exe` at compile time",
      "Linking is postponed until execution time, saving RAM and disk by sharing one library copy across processes",
      "Programs cannot call OS system calls", "Only static variables work"], 1,
     "Dynamic linking keeps a single shared stub/library in memory mapped across multiple programs."),

    # 11: Paging
    ("11", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "In Paging, fixed-size blocks of Logical Memory are called _____ and equal-size blocks of Physical RAM are called _____.",
     ["Frames; Pages", "Pages; Frames", "Segments; Sectors", "Tracks; Clusters"], 1,
     "Logical memory is divided into Pages; Physical memory is divided into Frames of identical size."),
    ("11", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which types of fragmentation exist in standard Paging?",
     ["Severe External Fragmentation, zero Internal",
      "Zero External Fragmentation; slight Internal Fragmentation possible only in the LAST page of a process",
      "Zero Internal and Zero External", "Both Internal and External in every page"], 1,
     "Any free frame fits any page (zero external fragmentation), while average 0.5 page of internal fragmentation occurs in the last page."),
    ("11", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What is the Translation Lookaside Buffer (TLB)?",
     ["Secondary disk swap partition", "High-speed associative hardware cache holding recent Page-to-Frame mappings",
      "Software linked list in BIOS", "Process Ready Queue"], 1,
     "TLB caches hot Page Table Entries in parallel associative SRAM so address translation completes in ~1 cycle instead of 2 RAM reads."),
    ("11", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "In address translation with Paging, the Page Offset bits ($d$):",
     ["Are replaced completely by Frame Number bits", "Remain UNCHANGED between Logical Address and Physical Address",
      "Are multiplied by 2", "Indicate total RAM size only"], 1,
     "Only Page Number $p$ translates to Frame Number $f$; Offset $d$ passes straight through because Page Size == Frame Size."),
    ("11", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Why is a Hierarchical (Multilevel) Page Table used on 64-bit / large-address-space systems?",
     ["Eliminates Page Offset", "Avoids storing a huge contiguous page table in RAM when large parts of virtual address space are unused",
      "Speeds up disk spinning", "Doubles TLB miss time purposefully"], 1,
     "Outer page directories point only to actually allocated inner page tables, saving gigabytes of page table RAM."),
    ("11", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "What makes an Inverted Page Table unique regarding memory usage?",
     ["One entry per virtual page per process", "Exactly ONE global table with one entry per PHYSICAL RAM FRAME regardless of process count",
      "Stored exclusively in CPU registers", "Supports zero shared pages"], 1,
     "Inverted page table size scales with physical RAM frames rather than virtual processes, though lookup needs hashing/search."),
    ("11", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "What does the 'Dirty Bit' (Modified Bit) in a Page Table Entry signify?",
     ["Page contains malware", "Page was written to since being loaded into RAM and MUST be written back to disk on eviction",
      "Page was never read", "Page is invalid"], 1,
     "Clean pages (Dirty = 0) can be overwritten immediately on eviction, halving disk I/O cost compared to Dirty = 1 pages."),

    # 12: Segmentation
    ("12", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Unlike Paging (fixed invisible hardware chunks), Segmentation divides a program according to:",
     ["Disk sector sizes", "Logical user-meaningful variable-size units (Code, Stack, Data, Libraries)",
      "CPU cache line width", "Monitor wait queues"], 1,
     "Segmentation matches the programmer's logical view (functions, arrays, stacks) with independent protection per segment."),
    ("12", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "In Segmentation address translation `(s, d)`, when does a hardware Protection Trap (Segment Fault) occur?",
     ["When `d >= Limit[s]`", "When `d < Limit[s]`", "When `Base[s] == 0`", "Whenever `s == 0`"], 0,
     "The offset `d` must satisfy `0 <= d < Limit[s]`; exceeding `Limit[s]` triggers an illegal addressing trap."),
    ("12", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Because segments have variable sizes, pure Segmentation suffers from:",
     ["Internal Fragmentation", "External Fragmentation", "Zero addressing errors", "Belady's Anomaly"], 1,
     "Variable-sized segments leave variable free holes in RAM over time -> External Fragmentation."),

    # 13: Virtual Memory
    ("13", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Virtual Memory allows execution of programs that are larger than physical RAM primarily via:",
     ["Compiler Compression", "Demand Paging (loading only actively needed pages into RAM on demand)",
      "DMA Cache Flushes", "Increasing Disk RPM"], 1,
     "Demand Paging brings a page into physical memory only when referenced and invalid (`Page Fault`)."),
    ("13", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "When a Page Fault occurs, what sets the Valid-Invalid bit check off inside hardware?",
     ["TLB Hit", "Page table entry has Valid-Invalid bit = Invalid (page currently on backing swap disk)",
      "Dirty bit = 1", "CPU Clock = 0"], 1,
     "Accessing a valid virtual address whose page is not resident in RAM triggers an OS Page Fault trap."),
    ("13", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which page replacement algorithm suffers from Belady's Anomaly (more frames causing MORE page faults)?",
     ["LRU", "Optimal", "FIFO", "Stack Algorithms"], 2,
     "FIFO lacks the Stack Property, so allocating extra frames can paradoxically increase faults for certain strings (e.g., 1,2,3,4,1,2,5,1,2,3,4,5)."),
    ("13", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Why is Optimal (OPT / Belady's) page replacement impossible to implement in a general-purpose OS?",
     ["Causes thrashing", "Requires exact knowledge of ALL future page references",
      "Needs double page tables", "Suffers Belady's anomaly"], 1,
     "OPT replaces the page unused for the longest time in the future, serving solely as a theoretical lower-bound benchmark."),
    ("13", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which practical page replacement algorithm serves as the best approximation of Optimal without suffering Belady's Anomaly?",
     ["FIFO", "Random", "LRU (Least Recently Used)", "MRU"], 2,
     "LRU satisfies the Stack Property (never shows Belady's Anomaly) and exploits temporal locality effectively."),
    ("13", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "What is Thrashing in Virtual Memory systems?",
     ["CPU spending almost all time swapping pages in and out of disk instead of executing instructions",
      "Fast DMA transfer rate", "Zero page faults", "Overheating of L1 Cache"], 0,
     "When active working sets exceed available RAM frames, constant page faults collapse CPU utilization (Thrashing)."),
    ("13", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Which model proposed by Peter Denning keeps track of a process's active locality (`W(t, Δ)`) to prevent Thrashing?",
     ["Banker's Model", "Working-Set Model", "Ostrich Model", "Elevator Model"], 1,
     "Allocating enough frames to cover each process's active Working Set (plus suspending processes if sum exceeds free frames) stops thrashing."),
    ("13", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "In Copy-on-Write (COW) following `fork()`:",
     ["Parent and child duplicate every RAM page immediately before `exec()`",
      "Parent and child initially share read-only physical pages, copying a page ONLY when either process writes to it",
      "Child deletes parent's heap", "Pages cannot be shared"], 1,
     "COW avoids wasteful page copies right after `fork()`, dramatically speeding up process creation."),

    # 14: File System
    ("14", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which File Allocation Method provides fastest sequential AND direct (random) access, yet suffers from External Fragmentation and difficult file growth?",
     ["Contiguous Allocation", "Linked Allocation", "Indexed Allocation", "Hash Allocation"], 0,
     "Contiguous allocation needs just `(start_block, length)` for O(1) random access, but files cannot easily grow without relocation."),
    ("14", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What is the major drawback of simple Linked File Allocation (without FAT)?",
     ["External fragmentation", "Random (direct) access requires O(n) pointer traversal from the first block, and pointer failure loses the chain",
      "Cannot grow files dynamically", "Requires contiguous free blocks"], 1,
     "Linked blocks scatter anywhere cleanly (no external frag), yet pointers prevent O(1) direct jump unless cached in a FAT table."),
    ("14", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "UNIX Inodes (Index Nodes) store all file metadata and block pointers EXCEPT:",
     ["File owner & permissions (`rwx`)", "File size & timestamps", "The File Name string (stored in the Directory entry instead!)", "Direct & indirect block pointers"], 2,
     "File names reside in Directory entries `(filename -> inode_number)`, enabling multiple Hard Links to share one Inode."),
    ("14", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "In a Single-Level vs Tree-Structured Directory, what major flaw affects Single-Level Directories?",
     ["Zero naming collisions", "Naming collision across users because every file in the entire disk must have a globally unique name",
      "Unlimited subdirectory depth", "Automatic link sharing"], 1,
     "Single-level directories put all files in one flat namespace."),
    ("14", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "If a user deletes one Hard Link to a file that has `link count = 2`, what happens to the file data on disk?",
     ["Immediately deleted forever", "Link count drops to 1 and file data remains intact via the remaining link",
      "Converted to a Symbolic Link", "Disk is formatted"], 1,
     "Data blocks and the Inode are freed ONLY when `link_count == 0` and no process keeps the file open."),
    ("14", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Why do modern file systems like `ext4` and `NTFS` implement Journaling?",
     ["Make disks spin faster", "Log intended metadata changes in a journal before applying them so crash recovery restores consistency rapidly without slow full-disk `fsck`",
      "Eliminate all permissions", "Replace RAM completely"], 1,
     "Write-ahead metadata journaling prevents corrupted directory/bitmap states on sudden power loss."),

    # 15: Disk Management & RAID
    ("15", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which component dominates the total access time of a traditional Mechanical Hard Disk (HDD)?",
     ["CPU Register Load", "Seek Time (moving mechanical arm to target cylinder)", "Data Transfer Rate", "Bus Clock"], 1,
     "Total Disk Access = Seek Time + Rotational Latency + Transfer Time; physical arm movement (Seek) is slowest (~4–10 ms)."),
    ("15", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Average Rotational Latency on a magnetic disk rotating at RPM `R` equals:",
     ["Time for 1 full revolution", "Time for HALF (`0.5`) a revolution = `60 / (2 * R)` seconds", "Time for 2 revolutions", "Zero"], 1,
     "On average, the desired sector sits half a rotation away from the R/W head."),
    ("15", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which disk scheduling algorithm acts like an elevator, serving requests in one direction until hitting track `0` or `max`, then reversing?",
     ["FCFS", "SSTF", "SCAN", "C-LOOK"], 2,
     "SCAN sweeps across all the way to the disk edge (`0` or `N-1`) and reverses; LOOK reverses at the last request."),
    ("15", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which disk scheduling algorithm risks Starvation of outer/distant tracks when continuous nearby requests arrive?",
     ["FCFS", "SSTF (Shortest Seek Time First)", "SCAN", "C-SCAN"], 1,
     "SSTF greedily picks the nearest track, leaving distant requests waiting indefinitely."),
    ("15", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which RAID level provides Disk Mirroring (`50%` capacity efficiency) with high read reliability?",
     ["RAID 0", "RAID 1", "RAID 5", "RAID 6"], 1,
     "RAID 1 writes identical copies onto mirrored pairs."),
    ("15", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What is the MINIMUM number of disks required for RAID 5 (Block-level striping with distributed single parity)?",
     ["2", "3", "4", "6"], 1,
     "RAID 5 requires at least `3` drives; usable capacity of $N$ identical drives of size $S$ is $(N - 1) \\times S$."),
    ("15", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Which RAID level tolerates TWO simultaneous disk failures using dual distributed parity ($P+Q$)?",
     ["RAID 0", "RAID 1", "RAID 5", "RAID 6"], 3,
     "RAID 6 needs min `4` drives, stores dual parity, and survives any `2` failed drives with $(N-2) \\times S$ usable capacity."),

    # 16: I/O Management
    ("16", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which I/O transfer mechanism frees the CPU completely during bulk block transfers by transferring directly between I/O controller and RAM?",
     ["Programmed I/O (Polling)", "Interrupt-Driven per-byte I/O", "Direct Memory Access (DMA)", "Busy Waiting Loop"], 2,
     "The DMA controller owns the system bus via cycle stealing and raises only ONE interrupt after the whole block finishes."),
    ("16", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "What is Spooling (Simultaneous Peripheral Operations On-Line)?",
     ["Spinning CPU on a flag", "Queuing jobs/print outputs onto high-speed disk buffers before feeding slow sequential devices like printers",
      "Caching L1 instructions", "Deleting swap files"], 1,
     "Spooling lets multiple processes submit print jobs quickly to disk without locking up waiting on a slow physical printer."),
    ("16", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Why is Double Buffering better than Single Buffering for high-speed streaming I/O?",
     ["Uses half the RAM", "Allows consumer to process Buffer A concurrently while producer/device fills Buffer B",
      "Disables DMA", "Eliminates interrupts"], 1,
     "Two alternating buffers overlap I/O filling and CPU consumption smoothly."),

    # 17: Protection & Security
    ("17", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "An Access Control List (ACL) stores access rights associated with each _____, whereas a Capability List associates rights with each _____.",
     ["Domain/User; Object", "Object (Column of Access Matrix); Domain/Process (Row of Access Matrix)",
      "Interrupt; Timer", "Frame; Page"], 1,
     "ACLs slice the Access Matrix column-wise per object (e.g., file); Capability Lists slice row-wise per subject/domain."),
    ("17", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "What distinguishes a Worm from a Virus?",
     ["A Worm requires a user to open an infected `.exe` host file; a Virus self-replicates independently across networks",
      "A Virus attaches to/requires a host file/program; a Worm is standalone malware that self-replicates across networks",
      "Worms never consume bandwidth", "Viruses are hardware chips"], 1,
     "Viruses infect host files/macros; Worms propagate autonomously across network vulnerabilities."),
    ("17", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "A Trojan Horse appears to be useful legitimate software while hiding malicious payloads, and typically:",
     ["Self-replicates rapidly like a Worm", "Does NOT self-replicate independently; tricks users into installing/running it",
      "Only targets BIOS ROM", "Encrypts packets using TLS"], 1,
     "Trojans rely on social engineering rather than autonomous replication."),
    ("17", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "The Principle of Least Privilege states that every program and user should operate with:",
     ["Root/Administrator privileges always", "Only the minimum set of privileges necessary to complete its legitimate task",
      "Random permissions each second", "Read/Write/Execute on `/etc/shadow`"], 1,
     "Least privilege limits blast radius if any component is compromised."),

    # 18: Distributed OS
    ("18", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Lamport's Logical Clocks enforce which fundamental causal ordering property ($A \\to B$)?",
     ["$C(A) > C(B)$", "If event $A$ happens-before $B$, then $C(A) < C(B)$",
      "$C(A) == C(B)$", "Clock synchronization via GPS atomic clocks"], 1,
     "Lamport timestamps satisfy $A \\to B \\implies C(A) < C(B)$ (note the converse does not strictly imply causality!)."),
    ("18", "Conceptual", "Basic", "MEDIUM", "PRACTICE",
     "Remote Procedure Call (RPC) achieves Transparency primarily by using:",
     ["Client Stub and Server Stub (marshaling parameters & hiding socket messages)", "Shared physical RAM bus",
      "Manual TCP header editing by app developer", "Hardware DMA cable"], 0,
     "Stubs pack/unpack arguments (marshaling) so calling a remote service feels like a local function call."),

    # 19: Virtualization & Modern OS
    ("19", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "A Type-1 (Bare-Metal) Hypervisor differs from a Type-2 Hypervisor because:",
     ["Type-1 runs as an application inside Windows/macOS; Type-2 boots straight on hardware",
      "Type-1 runs directly on physical hardware without a host OS (e.g., ESXi/KVM); Type-2 runs atop a host OS (e.g., VirtualBox)",
      "Type-1 cannot run Linux guests", "Type-2 uses zero RAM"], 1,
     "Type-1 bare-metal hypervisors maximize efficiency and isolation in data centers."),
    ("19", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Why do Docker Containers start in milliseconds and use far less RAM than full Virtual Machines?",
     ["Containers omit CPU scheduling",
      "Containers share the single Host OS Kernel using Linux Namespaces and `cgroups`, avoiding booting a guest OS kernel",
      "Containers disable memory protection", "Containers compile Python to hardware assembly"], 1,
     "VMs virtualize full hardware + separate guest kernels; Containers virtualize user-space via kernel namespaces + resource cgroups."),

    # 20: Linux & UNIX Commands
    ("20", "Code/CLI", "Basic", "IMP", "BPSC TRE PYQ",
     "In Linux permissions, what does the command `chmod 754 report.txt` set?",
     ["Owner: `rwx`, Group: `r-x`, Others: `r--`", "Owner: `r-x`, Group: `rwx`, Others: `rw-`",
      "Owner: `rw-`, Group: `r--`, Others: `--x`", "Owner: `rwx`, Group: `rw-`, Others: `r-x`"], 0,
     "`7 = 4+2+1 (rwx)`, `5 = 4+1 (r-x)`, `4 = 4 (r--)`. Classic BPSC TRE numeric permission question!"),
    ("20", "Code/CLI", "Basic", "IMP", "BPSC TRE PYQ",
     "Which Linux command searches inside files for lines matching a given pattern / regular expression?",
     ["`find`", "`grep`", "`ls`", "`pwd`"], 1,
     "`grep` matches patterns inside file contents; `find` walks directory trees searching by filename/metadata."),
    ("20", "Code/CLI", "Basic", "IMP", "BPSC TRE PYQ",
     "Which signal number used with `kill -N <PID>` unconditionally forces immediate kernel termination and CANNOT be caught or ignored?",
     ["`SIGTERM (15)`", "`SIGHUP (1)`", "`SIGKILL (9)`", "`SIGINT (2)`"], 2,
     "`kill -9` (`SIGKILL`) cannot be trapped or ignored by any process; `kill -15` (`SIGTERM`) requests clean shutdown."),
    ("20", "Code/CLI", "Basic", "HIGH", "COMPETITIVE PYQ",
     "In the Linux root hierarchy, which directory holds user-specific system configuration files such as `passwd` and `fstab`?",
     ["`/bin`", "`/etc`", "`/var`", "`/dev`"], 1,
     "`/etc` stores system config files; `/dev` holds device nodes; `/var` holds logs/spool; `/proc` exposes virtual kernel info."),
    ("20", "Code/CLI", "Basic", "HIGH", "PRACTICE",
     "What does `wc -l data.txt` display?",
     ["Total bytes", "Total number of lines in `data.txt`", "Total words only", "Disk block count"], 1,
     "`wc -l` counts lines (`-w` words, `-c` bytes)."),
    ("20", "Code/CLI", "Basic", "HIGH", "PRACTICE",
     "Which command redirects standard output of `cmd1` directly as standard input of `cmd2`?",
     ["`cmd1 > cmd2`", "`cmd1 | cmd2`", "`cmd1 & cmd2`", "`cmd1 < cmd2`"], 1,
     "The pipe operator `|` connects `stdout` of left command to `stdin` of right command; `>` redirects to a file."),
]


def _pick_unique_options(correct_val, candidates: list, seed_rng: random.Random) -> tuple[list[str], int]:
    """Ensure 4 distinct string options containing correct_val at a shuffled index."""
    c_str = str(correct_val)
    seen = {c_str}
    pool = [c_str]
    for cand in candidates:
        s = str(cand)
        if s not in seen:
            seen.add(s)
            pool.append(s)
        if len(pool) == 4:
            break
    # Fallback integer padding if needed
    step = 1
    while len(pool) < 4:
        try:
            v = float(correct_val)
            cand = int(v + step) if v == int(v) else round(v + step * 0.5, 2)
        except Exception:
            cand = f"Option-{step}"
        if str(cand) not in seen:
            seen.add(str(cand))
            pool.append(str(cand))
        step = -step if step > 0 else (-step + 1)
    seed_rng.shuffle(pool)
    return pool, pool.index(c_str)


def generate_parameterized_questions(seed: int = 2026) -> list[tuple]:
    """Generate ~950+ verified unique mathematical/conceptual/CLI OS MCQs."""
    rng = random.Random(seed)
    qs: list[tuple] = []
    seen_stems = set(q[5] for q in CONCEPTUAL_BANK)

    def _add(t):
        if t[5] not in seen_stems:
            seen_stems.add(t[5])
            qs.append(t)

    # A. CPU Scheduling Parameterized Verified Numericals (180+ Qs)
    algos = ["FCFS", "SJF", "SRTF", "RR"]
    for i in range(60):
        n = 4
        ats = sorted([0, rng.randint(1, 3), rng.randint(2, 5), rng.randint(4, 7)])
        bts = [rng.randint(2, 9) for _ in range(n)]
        procs = [(f"P{j+1}", ats[j], bts[j], rng.randint(1, 4)) for j in range(n)]
        q_val = rng.choice([2, 3])
        algo = algos[i % len(algos)]
        res = simulate_cpu_scheduling(algo, procs, quantum=q_val)
        metric = "Average Waiting Time" if i % 2 == 0 else "Average Turnaround Time"
        ans = round(res["avg_wt"] if i % 2 == 0 else res["avg_tat"], 2)
        alt_metric = round(res["avg_tat"] if i % 2 == 0 else res["avg_wt"], 2)
        tbl = ", ".join(f"{p[0]}(AT={p[1]},BT={p[2]})" for p in procs)
        q_str = f" with Time Quantum q={q_val}" if algo == "RR" else ""
        stem = f"[Case #{i+1:02d}] Using {algo}{q_str} for processes {tbl}, what is the {metric}?"
        opts, idx = _pick_unique_options(
            f"{ans:.2f}",
            [f"{alt_metric:.2f}", f"{max(0.25, ans-1.25):.2f}", f"{ans+1.50:.2f}", f"{ans+0.75:.2f}", f"{ans+2.00:.2f}"],
            rng,
        )
        expl = f"Verified {algo}{q_str} schedule: Avg WT = {res['avg_wt']:.2f}, Avg TAT = {res['avg_tat']:.2f}."
        _add(("05", "Numerical", "BPSC TRE Level" if i % 3 == 0 else "Intermediate", "IMP", "PRACTICE",
              stem, opts, idx, expl))

    # B. Priority Scheduling & Individual Completion/WT Numericals (60 Qs)
    for i in range(60):
        ats = [0, rng.randint(1, 2), rng.randint(2, 4), rng.randint(3, 5)]
        bts = [rng.randint(2, 7) for _ in range(4)]
        pris = rng.sample([1, 2, 3, 4], 4)
        procs = [(f"P{j+1}", ats[j], bts[j], pris[j]) for j in range(4)]
        algo = "PRIORITY_NP" if i % 2 == 0 else "PRIORITY_P"
        aname = "Non-Preemptive Priority" if i % 2 == 0 else "Preemptive Priority"
        res = simulate_cpu_scheduling(algo, procs)
        target = procs[i % 4][0]
        row = [r for r in res["rows"] if r["pid"] == target][0]
        ans = row["tat"] if i % 3 != 0 else row["wt"]  # TAT or WT
        mname = "Turnaround Time" if i % 3 != 0 else "Waiting Time"
        tbl = ", ".join(f"{p[0]}(AT={p[1]},BT={p[2]},Prio={p[3]})" for p in procs)
        stem = f"[Case #{i+1:02d}] Using {aname} (lower number = higher priority) for {tbl}, find the {mname} of {target}."
        opts, idx = _pick_unique_options(ans, [ans + 2, max(0, ans - 1), ans + 4, ans + 1, ans + 3], rng)
        expl = f"For {target}: CT={row['ct']}, TAT={row['tat']}, WT={row['wt']}."
        _add(("05", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    # C. Page Replacement Parameterized Verified Numericals (160 Qs)
    pr_algos = ["FIFO", "LRU", "Optimal"]
    for i in range(160):
        algo = pr_algos[i % 3]
        frames = rng.choice([3, 4])
        ref = [rng.randint(0, 6) for _ in range(rng.randint(9, 12))]
        res = simulate_page_replacement(algo, ref, frames)
        ask_hits = (i % 4 == 3)
        ans = res["hits"] if ask_hits else res["faults"]
        what = "Page Hits" if ask_hits else "Page Faults"
        other = res["faults"] if ask_hits else res["hits"]
        r_str = " ".join(map(str, ref))
        stem = f"[Trace #{i+1:03d}] Given reference string [{r_str}] with {frames} empty frames, how many {what} occur under {algo} replacement?"
        opts, idx = _pick_unique_options(ans, [other, ans + 1, max(1, ans - 1), ans + 2, max(1, ans - 2)], rng)
        expl = f"With {frames} frames under {algo}, total Faults = {res['faults']} and Hits = {res['hits']} out of {len(ref)} references."
        _add(("13", "Numerical", "BPSC TRE Level" if frames == 3 else "Advanced", "IMP", "PRACTICE",
              stem, opts, idx, expl))

    # D. Paging Address Translation & TLB EAT Numericals (140 Qs)
    for i in range(70):
        va_bits = rng.choice([16, 20, 24, 32])
        pg_kb = rng.choice([1, 2, 4, 8, 16])
        off_bits = int(math.log2(pg_kb * 1024))
        pg_bits = va_bits - off_bits
        pa_bits = rng.choice([b for b in [16, 18, 20, 22, 24, 28] if b > off_bits])
        fr_bits = pa_bits - off_bits
        mode = i % 3
        if mode == 0:
            stem = f"[Paging #{i+1:02d}] A system has a {va_bits}-bit logical address and {pg_kb} KB page size. How many bits represent the Page Number?"
            ans = f"{pg_bits} bits"
            cands = [f"{off_bits} bits", f"{pg_bits+2} bits", f"{max(2, pg_bits-2)} bits", f"{va_bits} bits"]
            expl = f"{pg_kb} KB = 2^{off_bits} bytes -> offset = {off_bits} bits; Page Number = {va_bits} - {off_bits} = {pg_bits} bits."
        elif mode == 1:
            stem = f"[Paging #{i+1:02d}] Physical memory uses {pa_bits}-bit addresses with {pg_kb} KB frames. How many bits represent the Frame Number?"
            ans = f"{fr_bits} bits"
            cands = [f"{off_bits} bits", f"{fr_bits+1} bits", f"{max(1, fr_bits-1)} bits", f"{pa_bits} bits"]
            expl = f"Frame size = {pg_kb} KB -> offset = {off_bits} bits; Frame bits = {pa_bits} - {off_bits} = {fr_bits} bits."
        else:
            pg_bytes = pg_kb * 1024
            vaddr = rng.randint(1, 7) * pg_bytes + rng.randint(10, pg_bytes - 10)
            p_num, p_off = divmod(vaddr, pg_bytes)
            fr_num = rng.randint(2, 15)
            paddr = fr_num * pg_bytes + p_off
            stem = f"[Paging #{i+1:02d}] Page size = {pg_bytes} bytes. If Page {p_num} maps to Frame {fr_num}, what is the Physical Address for Logical Address {vaddr}?"
            ans = paddr
            cands = [paddr + pg_bytes, paddr - p_off, fr_num * 1000 + p_off, vaddr + fr_num]
            expl = f"Page = {vaddr} // {pg_bytes} = {p_num}, Offset = {p_off}. Physical = {fr_num} * {pg_bytes} + {p_off} = {paddr}."
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("11", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(70):
        hit_pct = rng.choice([70, 75, 80, 85, 90, 95])
        tlb_t = rng.choice([10, 15, 20])
        mem_t = rng.choice([80, 100, 120, 150])
        h = hit_pct / 100.0
        eat = round(h * (tlb_t + mem_t) + (1 - h) * (tlb_t + 2 * mem_t), 2)
        wrong1 = round(h * (tlb_t + mem_t) + (1 - h) * (tlb_t + mem_t), 2)
        wrong2 = round(eat + mem_t * 0.1, 2)
        wrong3 = round(max(10.0, eat - tlb_t), 2)
        stem = f"[TLB #{i+1:02d}] TLB search takes {tlb_t} ns, RAM access takes {mem_t} ns, and TLB hit ratio is {hit_pct}%. What is the Effective Access Time (ns)?"
        opts, idx = _pick_unique_options(f"{eat:g} ns", [f"{wrong1:g} ns", f"{wrong2:g} ns", f"{wrong3:g} ns", f"{eat+5:g} ns"], rng)
        expl = f"EAT = {h}*({tlb_t}+{mem_t}) + {1-h:.2f}*({tlb_t}+2*{mem_t}) = {eat:g} ns."
        _add(("11", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    # E. Disk Scheduling Parameterized Numericals (140 Qs)
    d_algos = ["FCFS", "SSTF", "SCAN", "C-SCAN", "LOOK", "C-LOOK"]
    for i in range(140):
        algo = d_algos[i % len(d_algos)]
        head = rng.randint(35, 145)
        reqs = rng.sample(range(10, 195, 3), 6)
        direc = rng.choice(["left", "right"])
        res = simulate_disk_scheduling(algo, reqs, head, disk_max=199, direction=direc)
        ans = res["total"]
        r_str = ", ".join(map(str, reqs))
        dir_txt = f", moving {direc} initially" if algo in ("SCAN", "C-SCAN", "LOOK", "C-LOOK") else ""
        stem = f"[Disk #{i+1:03d}] Tracks 0..199, head at {head}{dir_txt}, request queue [{r_str}]. Total head movement under {algo} is:"
        opts, idx = _pick_unique_options(
            f"{ans} tracks",
            [f"{ans+24} tracks", f"{max(20, ans-20)} tracks", f"{ans+40} tracks", f"{ans+12} tracks"],
            rng,
        )
        expl = f"Verified {algo} traversal {' -> '.join(map(str, res['seq']))} gives total movement = {ans} tracks."
        _add(("15", "Numerical", "BPSC TRE Level" if algo in ("FCFS", "SSTF", "SCAN") else "Advanced", "IMP", "PRACTICE",
              stem, opts, idx, expl))

    # F. Banker's, Deadlock Resource Formula & Semaphore Traces (120 Qs)
    for i in range(40):
        p_cnt = rng.randint(3, 7)
        k_need = rng.randint(2, 5)
        min_safe = p_cnt * (k_need - 1) + 1
        stem = f"[Deadlock #{i+1:02d}] A system has {p_cnt} processes, each needing up to {k_need} instances of resource R. What is the MINIMUM number of instances of R to guarantee deadlock-freedom?"
        opts, idx = _pick_unique_options(min_safe, [min_safe - 1, p_cnt * k_need, min_safe + 1, min_safe + 2], rng)
        expl = f"Worst-case deadlock holds P*(K-1) = {p_cnt}*{k_need-1} = {min_safe-1}; adding 1 gives {min_safe} instances."
        _add(("09", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(40):
        init_s = rng.randint(5, 20)
        p_ops = rng.randint(3, 12)
        v_ops = rng.randint(1, 10)
        final_s = init_s - p_ops + v_ops
        stem = f"[Sync #{i+1:02d}] A counting semaphore S is initialized to {init_s}. After {p_ops} wait(P) and {v_ops} signal(V) operations, S equals:"
        opts, idx = _pick_unique_options(final_s, [init_s + p_ops - v_ops, final_s + 2, final_s - 2, abs(final_s) + 1], rng)
        expl = f"Final S = Initial ({init_s}) - P ({p_ops}) + V ({v_ops}) = {final_s}."
        _add(("08", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(40):
        n_forks = rng.choice([2, 3, 4, 5])
        ask_children = (i % 2 == 0)
        ans = (2 ** n_forks - 1) if ask_children else (2 ** n_forks)
        what = "NEW Child processes created" if ask_children else "TOTAL processes (including initial parent)"
        stem = f"[Fork #{i+1:02d}] A C program executes `fork();` sequentially {n_forks} times in main(). How many {what}?"
        opts, idx = _pick_unique_options(ans, [(2 ** n_forks) if ask_children else (2 ** n_forks - 1), n_forks * 2, n_forks + 1, (2 ** (n_forks - 1))], rng)
        expl = f"Sequential {n_forks} forks yield 2^{n_forks} = {2**n_forks} total processes ({2**n_forks - 1} new children)."
        _add(("04", "Code/CLI", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    # G. Memory Fit, Fragmentation, RAID Capacity, Inode & Linux Permissions (180 Qs)
    for i in range(60):
        parts = [rng.choice([100, 150, 200, 300, 400, 500, 600]) for _ in range(4)]
        # Make partitions unique
        while len(set(parts)) < 4:
            parts = [rng.choice([100, 150, 200, 250, 300, 350, 450, 500, 600]) for _ in range(4)]
        req = min(parts) + 10
        policy = ["First Fit", "Best Fit", "Worst Fit"][i % 3]
        valid = [p for p in parts if p >= req]
        if not valid:
            req = min(parts) - 20
            valid = list(parts)
        if policy == "First Fit":
            chosen = next(p for p in parts if p >= req)
        elif policy == "Best Fit":
            chosen = min(valid)
        else:
            chosen = max(valid)
        p_str = ", ".join(f"{p} KB" for p in parts)
        stem = f"[MemFit #{i+1:02d}] Free memory holes in order are [{p_str}]. Which hole will {policy} allocate to a {req} KB process?"
        opts, idx = _pick_unique_options(f"{chosen} KB", [f"{p} KB" for p in parts], rng)
        expl = f"Eligible holes >= {req} KB: {[p for p in parts if p >= req]}. {policy} picks {chosen} KB."
        _add(("10", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        raid_lvl = rng.choice(["RAID 0", "RAID 1", "RAID 5", "RAID 6"])
        n_d = rng.randint(4, 8)
        if raid_lvl == "RAID 1" and n_d % 2 == 1:
            n_d += 1
        cap_tb = rng.choice([1, 2, 4])
        if raid_lvl == "RAID 0":
            usable = n_d * cap_tb
            f_str = f"N * S = {n_d} * {cap_tb} TB"
        elif raid_lvl == "RAID 1":
            usable = (n_d // 2) * cap_tb
            f_str = f"(N/2) * S = ({n_d}/2) * {cap_tb} TB"
        elif raid_lvl == "RAID 5":
            usable = (n_d - 1) * cap_tb
            f_str = f"(N - 1) * S = ({n_d}-1) * {cap_tb} TB"
        else:
            usable = (n_d - 2) * cap_tb
            f_str = f"(N - 2) * S = ({n_d}-2) * {cap_tb} TB"
        stem = f"[RAID #{i+1:02d}] Using {n_d} disks of {cap_tb} TB each in {raid_lvl}, what is the total usable storage capacity?"
        opts, idx = _pick_unique_options(
            f"{usable} TB",
            [f"{n_d * cap_tb} TB", f"{max(1, (n_d - 1) * cap_tb)} TB", f"{max(1, (n_d - 2) * cap_tb)} TB", f"{usable + cap_tb} TB", f"{max(1, usable - cap_tb)} TB"],
            rng,
        )
        expl = f"{raid_lvl} usable capacity = {f_str} = {usable} TB."
        _add(("15", "Numerical", "Intermediate", "HIGH", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        # Linux chmod 3-digit symbolic <-> octal variations
        triples = [(7, "rwx"), (6, "rw-"), (5, "r-x"), (4, "r--"), (3, "-wx"), (1, "--x"), (0, "---")]
        o1, s1 = rng.choice(triples[:4])
        o2, s2 = rng.choice(triples)
        o3, s3 = rng.choice(triples[2:])
        oct_s = f"{o1}{o2}{o3}"
        sym_s = f"{s1}{s2}{s3}"
        if i % 2 == 0:
            stem = f"[Linux #{i+1:02d}] What symbolic permission string corresponds to `chmod {oct_s} file`?"
            ans = sym_s
            cands = [f"{s1}{s3}{s2}", f"rwx{s2}r--", f"rw-{s1}{s3}", f"{s2}{s1}{s3}"]
        else:
            stem = f"[Linux #{i+1:02d}] Which numeric `chmod` octal code sets permissions `{sym_s}`?"
            ans = oct_s
            cands = [f"{o1}{o3}{o2}", f"{max(0, o1-1)}{o2}{o3}", f"{o2}{o1}{o3}", f"7{o2}{o3}"]
        opts, idx = _pick_unique_options(ans, cands, rng)
        expl = f"Octal weights are r=4, w=2, x=1: {o1}({s1}), {o2}({s2}), {o3}({s3})."
        _add(("20", "Code/CLI", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    # H. Additional Conceptual Coverage across ALL remaining Topics (01,02,03,06,07,12,14,16,17,18,19,20)
    extra_concepts = [
        ("01", "Conceptual", "Basic", "HIGH", "PRACTICE", "Which hardware register holds the base memory address to protect OS kernel memory in contiguous systems?",
         ["Program Counter", "Base & Limit Relocation Registers", "Accumulator", "Instruction Register"], 1,
         "MMU checks Base <= addr < Base + Limit on every memory reference to isolate processes."),
        ("01", "Conceptual", "Basic", "MEDIUM", "PRACTICE", "Which OS subsystem handles keeping track of allocated vs free CPU cycles and memory frames?",
         ["Web Browser", "Resource Allocator", "Linker", "Debugger"], 1,
         "As Resource Allocator, OS fairly decides which process gets CPU, RAM, and I/O devices."),
        ("02", "Conceptual", "Basic", "HIGH", "PRACTICE", "What was introduced in early Batch systems to speed up reading slow magnetic tapes/cards?",
         ["Direct Card-to-Disk SPOOLING", "GPU Shaders", "NVMe Cache", "Hypervisors"], 0,
         "Spooling overlapped card reading onto disk while the CPU processed previously spooled jobs."),
        ("02", "Conceptual", "Intermediate", "MEDIUM", "PRACTICE", "Which OS type allows multiple users on remote terminals to share one central mainframe concurrently?",
         ["Single-user batch", "Multi-user Time-Sharing OS", "Embedded RTOS", "MS-DOS"], 1,
         "Time-sharing allocates fast round-robin slices to multiple concurrent user sessions."),
        ("03", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "Loadable Kernel Modules (LKMs) in Linux combine advantages of:",
         ["Batch + Spooling", "Monolithic speed (runs in kernel space) with Layered/Microkernel dynamic extensibility",
          "User-only execution + zero hardware access", "DOS + BIOS only"], 1,
         "Drivers can be dynamically `insmod`/`modprobe` loaded/unloaded without recompiling the entire kernel."),
        ("03", "Conceptual", "Basic", "MEDIUM", "PRACTICE", "What is a System Program (System Utility) compared to the Kernel?",
         ["An essential privileged hardware trap", "User-space programs like compilers, file managers, and shells bundled with the OS",
          "BIOS firmware ROM", "RAM chip circuit"], 1,
         "Utilities provide convenient environments for program development and execution above the kernel."),
        ("06", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "In the Many-to-Many threading model, developers gain:",
         ["Zero blocking when one thread calls I/O AND flexible creation of many user threads",
          "Mandatory single-core bottleneck", "No kernel threads at all", "Process crash on every sleep"], 0,
         "Many user threads multiplex onto an equal or smaller pool of kernel threads."),
        ("06", "Conceptual", "Intermediate", "MEDIUM", "PRACTICE", "POSIX `pthread_join()` in C performs an action analogous to which process system call?",
         ["`fork()`", "`wait()`", "`exec()`", "`exit()`"], 1,
         "`pthread_join()` blocks the caller until the target thread finishes execution."),
        ("07", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "POSIX `shm_open()` and `mmap()` are primarily used to implement which IPC style?",
         ["Remote Procedure Call", "Shared Memory IPC", "Asynchronous Signal", "Named Pipe"], 1,
         "They map a shared memory object into the address spaces of cooperating processes."),
        ("07", "Conceptual", "Basic", "MEDIUM", "PRACTICE", "Which UNIX signal defaults to pausing/interrupting the foreground terminal process when pressing `Ctrl+C`?",
         ["`SIGKILL`", "`SIGINT (2)`", "`SIGSTOP`", "`SIGSEGV`"], 1,
         "`Ctrl+C` sends `SIGINT` (interrupt); invalid memory dereference triggers `SIGSEGV`."),
        ("12", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "In a combined Segmented-Paging architecture (like Intel IA-32), translation translates:",
         ["Linear -> Segment -> Virtual", "Logical (s,d) -> Linear Address -> Paged Physical Address",
          "Physical -> Logical -> Segment", "TLB -> Disk -> Segment"], 1,
         "Segmentation checks segment limits first to produce a Linear Address, which Paging then breaks into Page + Offset."),
        ("12", "Conceptual", "Basic", "HIGH", "PRACTICE", "How can two processes cleanly share a read-only Code Library in pure Segmentation?",
         ["Duplicate its bytes in every PCB", "Point entries in both processes' Segment Tables to the same Physical Base Address",
          "Disable limit registers", "Use FIFO replacement"], 1,
         "Sharing a code segment requires only matching `(Base, Limit)` descriptors with Read/Exec protection bits."),
        ("14", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "In Free Space Management, how much memory does a Bitmap require for a 1 TB disk with 4 KB blocks?",
         ["1 MB", "32 MB", "256 MB", "1 GB"], 1,
         "Total blocks = $2^{40} / 2^{12} = 2^{28}$ bits = $2^{25}$ bytes = 32 MB."),
        ("14", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "If an OS creates a Symbolic (Soft) Link `B -> A` and original file `A` is deleted, what happens when accessing `B`?",
         ["`B` automatically promotes to hard copy", "Dangling link error (No such file or directory)",
          "Original `A` is restored", "System reboots"], 1,
         "A Symbolic Link stores only the path string; deleting the target breaks the symlink."),
        ("16", "Conceptual", "Basic", "HIGH", "PRACTICE", "Which I/O technique keeps the CPU continuously checking a device controller's Busy Bit in a tight loop?",
         ["DMA", "Interrupt-Driven I/O", "Polling (Programmed I/O / Busy Waiting)", "Spooling"], 2,
         "Polling wastes CPU cycles spinning until `status_ready == 1`."),
        ("16", "Conceptual", "Basic", "HIGH", "PRACTICE", "In Memory-Mapped I/O, device controller registers are accessed by the CPU using:",
         ["Special privileged `IN`/`OUT` instructions only", "Standard memory `LOAD`/`STORE` instructions at reserved physical addresses",
          "Network sockets", "Shell scripts"], 1,
         "Memory-mapped I/O shares the physical address space so standard RAM instructions address I/O buffers."),
        ("17", "Conceptual", "Basic", "HIGH", "PRACTICE", "What type of malware encrypts a victim's entire file system and demands payment for the decryption key?",
         ["Rootkit", "Ransomware", "Adware", "Logic Bomb"], 1,
         "Ransomware holds user files hostage using strong encryption until ransom is paid."),
        ("17", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "A malicious program designed specifically to hide its own processes, files, and backdoors inside OS kernel space is a:",
         ["Rootkit", "Spammer", "Macro", "Cookie"], 0,
         "Rootkits hook kernel syscalls (`ls`, `ps`) to conceal malware persistence."),
        ("17", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "Mandatory Access Control (MAC) differs from Discretionary Access Control (DAC) because in MAC:",
         ["File owners freely `chmod` access to friends", "Central security administrator/kernel enforces fixed classification labels (e.g., Top Secret) that users cannot override",
          "Everyone has full write access", "No passwords exist"], 1,
         "DAC lets owners grant rights; MAC (e.g., SELinux) imposes strict system-wide policies."),
        ("18", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "In Distributed Systems, 'Location Transparency' ensures users:",
         ["Must know exact IP addresses of every file server", "Access local and remote resources using identical naming without knowing physical location",
          "Cannot use RPC", "Must manually mount TCP ports"], 1,
         "Location transparency hides where a file or service resides physically on the network."),
        ("18", "Conceptual", "Intermediate", "HIGH", "PRACTICE", "In Distributed Mutual Exclusion (Ricart-Agrawala / Token Ring), why can't a simple shared-memory mutex be used across machines?",
         ["CPUs run too fast", "Separate hosts do NOT share common physical RAM; synchronization requires explicit network messages",
          "Locks expire every nanosecond", "Tokens require RAID 5"], 1,
         "Lack of global shared clock and shared memory mandates message-based distributed synchronization."),
        ("19", "Conceptual", "Basic", "HIGH", "PRACTICE", "What CPU hardware extensions (like Intel VT-x and AMD-V) enable?",
         ["Hardware-Assisted Virtualization eliminating inefficient binary translation traps",
          "Spinning magnetic platters", "Bypassing kernel permissions in C", "Replacing Docker"], 0,
         "VT-x/AMD-V introduce root/non-root modes so guest OS privileged instructions trap cleanly to the hypervisor."),
        ("19", "Conceptual", "Basic", "HIGH", "PRACTICE", "Mobile OS Android is built atop which modified kernel foundation?",
         ["Windows NT Kernel", "Modified Linux Kernel", "MS-DOS Kernel", "FreeBSD Unikernel"], 1,
         "Android runs a customized Linux kernel with Binder IPC, Ashmem, and ART VM atop it."),
        ("20", "Code/CLI", "Basic", "HIGH", "PRACTICE", "Which Linux command displays currently running processes along with real-time dynamic CPU and memory usage?",
         ["`mkdir`", "`top` (or `htop`)", "`rmdir`", "`cat`"], 1,
         "`ps` takes a static snapshot of processes; `top` gives a live auto-refreshing view."),
        ("20", "Code/CLI", "Basic", "HIGH", "PRACTICE", "In UNIX shell, appending a single `&` at the end of a command (`./job &`) runs the command:",
         ["As root user", "As a Background Process returning the shell prompt immediately",
          "With highest CPU priority", "In a separate virtual machine"], 1,
         "Trailing `&` launches a background job so the terminal shell remains interactive."),
    ]
    for c in extra_concepts:
        _add(c)

    # I. Generate additional distinct Inode, Address-Space & Memory Calc MCQs to ensure huge depth (~140 Qs)
    for i in range(50):
        # Disk Block Addressing & Bitmap size
        disk_gb = rng.choice([16, 32, 64, 128, 256])
        blk_kb = rng.choice([2, 4, 8])
        # Total blocks = disk_gb * 2^30 / (blk_kb * 2^10)
        tot_blocks = (disk_gb * (1024 * 1024)) // blk_kb
        bmp_mb = tot_blocks // (8 * 1024 * 1024)
        stem = f"[FileSys #{i+1:02d}] A {disk_gb} GB disk uses {blk_kb} KB blocks. How much memory does a Free-Space Bitmap require?"
        opts, idx = _pick_unique_options(f"{bmp_mb} MB", [f"{bmp_mb*2} MB", f"{max(1, bmp_mb//2)} MB", f"{bmp_mb*4} MB", f"{bmp_mb+4} MB"], rng)
        expl = f"Blocks = {disk_gb} GB / {blk_kb} KB = {tot_blocks:,} bits -> / (8*1024^2) = {bmp_mb} MB."
        _add(("14", "Numerical", "Intermediate", "HIGH", "PRACTICE", stem, opts, idx, expl))

    for i in range(40):
        # Inode Direct + Single Indirect file size
        direct_n = rng.choice([10, 12])
        blk_kb = rng.choice([1, 2, 4])
        ptr_sz = 4
        ptrs_per_blk = (blk_kb * 1024) // ptr_sz
        # Direct + Single Indirect only:
        tot_kb = (direct_n + ptrs_per_blk) * blk_kb
        stem = f"[Inode #{i+1:02d}] An inode has {direct_n} direct pointers and 1 single-indirect pointer. Block size = {blk_kb} KB, pointer = 4 B. Max addressable size (KB) with direct + 1 indirect is:"
        opts, idx = _pick_unique_options(
            f"{tot_kb:,} KB",
            [f"{direct_n * blk_kb:,} KB", f"{ptrs_per_blk * blk_kb:,} KB", f"{tot_kb + blk_kb * 4:,} KB", f"{tot_kb * 2:,} KB"],
            rng,
        )
        expl = f"Ptrs/blk = {blk_kb*1024}/4 = {ptrs_per_blk}. Total blocks = {direct_n} + {ptrs_per_blk} = {direct_n + ptrs_per_blk} -> {tot_kb:,} KB."
        _add(("14", "Numerical", "Advanced", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(50):
        # Effective Access Time with Page Fault Rate p
        p_inv = rng.choice([100000, 200000, 500000, 1000000])
        ma_ns = rng.choice([100, 200])
        pf_ms = rng.choice([5, 8, 10, 20])
        pf_ns = pf_ms * 1_000_000
        # EAT = (1 - 1/p_inv)*ma + (1/p_inv)*pf_ns  (exact enough to 1 decimal)
        p = 1.0 / p_inv
        eat = round((1 - p) * ma_ns + p * pf_ns, 1)
        stem = f"[VM-EAT #{i+1:02d}] RAM access time = {ma_ns} ns, Page Fault service time = {pf_ms} ms, Page Fault rate = 1 in {p_inv:,}. Effective Access Time is approx:"
        opts, idx = _pick_unique_options(
            f"{eat} ns",
            [f"{round(eat + 50, 1)} ns", f"{round(max(ma_ns + 5.0, eat - 40), 1)} ns", f"{ma_ns} ns", f"{round(eat * 2, 1)} ns"],
            rng,
        )
        expl = f"EAT = (1 - 1/{p_inv:,})*{ma_ns} + (1/{p_inv:,})*{pf_ns:,} = {eat} ns."
        _add(("13", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    # J. Additional multi-topic quick conceptual & comparison reinforcement (for smooth Mock distribution)
    extra_pairs = [
        ("01", "Which system call creates a brand new process in Windows (conceptually analogous to fork+exec)?", ["CreateProcess()", "ForkWait()", "SysBoot()", "MallocProc()"], 0, "Windows uses `CreateProcess()` directly rather than UNIX's two-step `fork()` + `exec()`."),
        ("02", "In Soft vs Hard Real-Time systems, Linux Kernel with PREEMPT_RT patch turns Linux closer into:", ["Batch OS", "Soft/Near-Hard RTOS", "DOS Shell", "Network Switch OS"], 1, "PREEMPT_RT reduces worst-case scheduling latency for real-time workloads."),
        ("03", "In UNIX/Linux, `strace` allows developers to trace:", ["CPU temperature", "All System Calls and Signals executed by a process", "RAID parity sectors", "DNS packets"], 1, "`strace` monitors user-kernel system call boundaries."),
        ("04", "Which Scheduling Queue holds processes residing in main memory and ready to run on the CPU?", ["Device Queue", "Job Queue", "Ready Queue", "Wait Queue"], 2, "Ready Queue stores runnable processes waiting only for CPU assignment."),
        ("04", "Which segment of a process memory layout stores uninitialized global/static C variables?", ["Text", "BSS Segment", "Heap", "Stack"], 1, "Initialized globals live in Data; uninitialized globals are zero-initialized in BSS."),
        ("06", "Why is User-Level Thread (ULT) switching faster than Kernel-Level Thread (KLT) switching?", ["ULT uses bigger TLB", "ULT switches occur entirely in User Mode via function/stack swap with ZERO trap to Kernel Mode", "KLT skips saving PC", "ULT uses DMA"], 1, "ULT management library swaps thread stack pointers without kernel trap."),
        ("07", "POSIX Message Queues attach what optional attribute to messages unlike raw byte pipes?", ["No size limit", "Discrete Message Boundaries and Priority Values", "Zero buffering", "BIOS IRQ pins"], 1, "Pipes are raw byte streams; message queues support typed/prioritized discrete messages."),
        ("08", "In the Dining Philosophers Problem with 5 philosophers, how can Circular Wait Deadlock be prevented?", ["Everyone picks left fork together", "Allow at most 4 philosophers at table simultaneously, OR make 1 philosopher pick right-first (asymmetric ordering)", "Remove all mutexes", "Use FCFS"], 1, "Limiting diners to N-1 or reversing fork pickup order for one philosopher breaks circular wait."),
        ("08", "The hardware atomic instruction `TestAndSet(&lock)` returns:", ["Only void", "The OLD value of `lock` while atomically setting `lock = true`", "Random integer", "The next PID"], 1, "`TestAndSet` reads old lock state and marks it locked in one uninterruptible bus cycle."),
        ("09", "Which Banker's data structure tells how many MORE instances each process may still ask for?", ["Allocation", "Available", "Need", "Work"], 2, "`Need = Max - Allocation` defines remaining future requests."),
        ("09", "In Deadlock Recovery via Process Termination, killing one process at a time until the cycle breaks uses what heuristic?", ["Pick process with zero locks", "Select Victim minimizing termination cost (priority, elapsed CPU time, resources held)", "Kill `init` PID 1", "Kill all drivers"], 1, "Minimum-cost victim selection reduces wasted work during rollback/abort."),
        ("10", "Which Contiguous Memory Allocation algorithm tracks Next free hole starting from WHERE the last allocation stopped?", ["First Fit", "Next Fit", "Best Fit", "Worst Fit"], 1, "Next Fit resumes searching circularly from the last allocated block."),
        ("11", "If a Page Table Entry includes an `Execute` (NX/XD) protection bit set to 0, attempting to run code from a data/stack page raises:", ["TLB Hit", "Segmentation/Protection Fault preventing buffer-overflow code execution", "Clean eviction", "Soft reboot"], 1, "NX (No-Execute) bit blocks stack/heap shellcode execution."),
        ("12", "How many memory accesses does pure Segmentation (without TLB) take for one data read?", ["1", "2 (Segment Table Lookup + Data Access)", "3", "4"], 1, "One lookup in Segment Table in RAM, followed by physical byte access."),
        ("13", "What happens during Pure Demand Paging when a process starts execution?", ["Entire `.exe` loads into RAM first", "ZERO pages are loaded until the very first instruction reference causes a Page Fault", "All pages preload asynchronously", "Swap is disabled"], 1, "Pure demand paging starts with empty frames and faults pages in one by one."),
        ("14", "Which Disk Free Space method links free blocks together using pointers inside the free blocks themselves?", ["Bitmap", "Free Linked List", "Contiguous Table", "Hashing"], 1, "Linked free space uses next-free pointers inside unused blocks (little RAM overhead, slow contiguous search)."),
        ("15", "Which Disk Scheduling algorithm is purely circular and jumps immediately from the highest requested track to the lowest requested track WITHOUT hitting `max`/`0`?", ["SCAN", "C-SCAN", "LOOK", "C-LOOK"], 3, "C-LOOK stops at the last request on both ends and wraps back only to the lowest request."),
        ("16", "In I/O Interrupt Handling, what identifies the exact service routine address for IRQ line N?", ["FAT Table", "Interrupt Vector Table (IVT / IDT)", "Page Directory", "Shell Alias"], 1, "The CPU indexes the Interrupt Vector Table using the IRQ number to jump to the matching ISR."),
        ("17", "A Buffer Overflow attack typically overwrites which stack element to hijack program control flow?", ["Heap footer", "Saved Function Return Address on the Call Stack", "Kernel CR3", "BIOS checksum"], 1, "Unchecked `strcpy`/`gets` overwrites adjacent stack frames up to the saved Return Address."),
        ("18", "In Distributed File Systems like NFS, a Stateless Server design is easier to crash-recover because:", ["It replicates RAM across continents", "Each request is self-contained with offset/handle, needing no per-client open state table rebuild on reboot", "It runs no network protocols", "Clients disable caching"], 1, "Stateless servers simply resume serving idempotent client requests after reboot."),
        ("19", "Paravirtualization (early Xen) achieves high speed on non-hardware-virtualizable CPUs by:", ["Interpreting every x86 instruction byte-by-byte", "Modifying the Guest OS kernel to issue explicit 'Hypercalls' instead of trapping privileged instructions", "Eliminating Virtual Memory", "Running Type-2 BIOS"], 1, "Guest kernels cooperate via hypercalls directly to the hypervisor."),
        ("20", "Which Linux command changes file ownership (`user:group`)?", ["`chmod`", "`chown`", "`chgrp` (changes group only) or `chown user:group`", "`pwd`"], 2, "`chown user:group file` changes owner and group; `chmod` changes permissions."),
        ("20", "What does `find /var/log -name '*.log'` do?", ["Searches lines inside every file", "Recursively searches directory tree `/var/log` for files matching pattern `*.log`", "Deletes `/var/log`", "Sorts IP addresses"], 1, "`find` searches filesystem names/attributes; `grep` searches file contents."),
        ("05", "Convoy Effect specifically reduces CPU and I/O device utilization in which algorithm?", ["SRTF", "FCFS", "Round Robin", "HRRN"], 1, "I/O-bound short jobs stall behind one long CPU-bound job in FCFS."),
        ("10", "Buddy System memory allocator splits free memory exclusively in sizes equal to:", ["Multiples of 10 KB", "Powers of 2 ($2^k$)", "Prime numbers", "Fibonacci numbers only"], 1, "Buddy allocators divide/coalesce blocks strictly in powers of 2 for $O(1)$ buddy address XOR merging."),
        ("11", "If Virtual Address = 32 bits, Page Size = 4 KB, and PTE = 4 bytes, how large is a Single-Level Page Table for ONE process?", ["1 MB", "2 MB", "4 MB", "8 MB"], 2, "Entries = $2^{32} / 2^{12} = 2^{20} = 1\\text{ M}$. Size = $1\\text{ M} \\times 4\\text{ B} = 4\\text{ MB}$."),
        ("13", "Which page replacement algorithm replaces the page present in memory for the longest clock time (oldest load)?", ["LRU", "Optimal", "FIFO", "LFU"], 2, "FIFO tracks arrival queue age regardless of how frequently a page was reused."),
        ("15", "RAID 10 (`1+0`) provides fault tolerance by:", ["Striping data across mirrored pairs (survives 1 drive failure per mirrored pair)", "Single parity disk", "Zero redundancy", "Triple software compression"], 0, "RAID 10 combines mirroring redundancy (RAID 1) at bottom with high-speed striping (RAID 0) on top."),
        ("04", "Which system call replaces the current process memory image with a brand-new program binary in UNIX?", ["`fork()`", "`exec()` family", "`wait()`", "`getpid()`"], 1, "`fork()` clones the process; `exec()` overlays its text/data/stack with a new executable."),
        ("08", "In Readers-Writers problem (First Readers-Writers / Readers Preference), what risk exists?", ["Deadlock on first read", "Writers may suffer Starvation if a continuous stream of Readers holds the database", "Zero readers can enter together", "Stack overflow"], 1, "While Readers read concurrently, continuous reader arrivals starve waiting Writers."),
    ]
    for item in extra_pairs:
        tid, stem, opts, idx, expl = item
        _add((tid, "Conceptual", "Intermediate", "HIGH", "PRACTICE", stem, opts, idx, expl))

    # K. Segmentation Physical Address & Trap Numericals (70 Qs)
    for i in range(70):
        seg = rng.randint(0, 3)
        base = rng.choice([210, 430, 1024, 1400, 2200, 3200, 4096]) + i * 7
        limit = rng.choice([250, 400, 512, 600, 800, 1000])
        is_trap = (i % 4 == 0)
        off = limit + rng.randint(5, 120) if is_trap else rng.randint(15, limit - 10)
        if is_trap:
            ans = "Addressing Trap (Segment Fault)"
            cands = [str(base + off), str(base + limit - off), str(off), str(base + 100)]
            expl = f"Offset {off} >= Limit {limit}, so hardware MMU raises a Segmentation Protection Trap."
        else:
            paddr = base + off
            ans = str(paddr)
            cands = ["Addressing Trap (Segment Fault)", str(paddr + limit), str(abs(base - off)), str(limit + off)]
            expl = f"Valid offset {off} < {limit}; Physical Address = Base ({base}) + Offset ({off}) = {paddr}."
        stem = f"[Seg #{i+1:02d}] Segment {seg} has Base = {base} and Limit = {limit}. Translate logical address (Segment={seg}, Offset={off}):"
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("12", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    # L. Page Table Entries & Size Numericals (70 Qs)
    for i in range(70):
        va_bits = rng.choice([16, 20, 24, 32])
        pg_kb = rng.choice([1, 2, 4, 8])
        pte_b = rng.choice([2, 4, 8])
        pg_bytes = pg_kb * 1024
        off_bits = int(math.log2(pg_bytes))
        entries = 2 ** (va_bits - off_bits)
        size_bytes = entries * pte_b
        if size_bytes >= 1024 * 1024:
            ans = f"{size_bytes // (1024*1024)} MB"
            cands = [f"{max(1, size_bytes // (2*1024*1024))} MB", f"{(size_bytes // (1024*1024)) * 2} MB", f"{(size_bytes // (1024*1024)) * 4} MB", "64 KB"]
        else:
            ans = f"{size_bytes // 1024} KB"
            cands = [f"{max(1, size_bytes // 2048)} KB", f"{(size_bytes // 1024) * 2} KB", f"{(size_bytes // 1024) * 4} KB", "2 MB"]
        stem = f"[PT-Size #{i+1:02d}] Virtual Address = {va_bits} bits, Page Size = {pg_kb} KB, Page Table Entry = {pte_b} bytes. What is the single-level Page Table size?"
        opts, idx = _pick_unique_options(ans, cands, rng)
        expl = f"Pages = 2^{va_bits - off_bits} = {entries:,}; Table Size = {entries:,} * {pte_b} B = {ans}."
        _add(("11", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    # M. HRRN & Response Ratio Calculations (60 Qs)
    for i in range(60):
        w_t = rng.randint(2, 24)
        b_t = rng.randint(2, 12)
        rr = round((w_t + b_t) / b_t, 2)
        stem = f"[HRRN #{i+1:02d}] In HRRN scheduling, a waiting job has waited {w_t} ms with estimated CPU burst {b_t} ms. What is its Response Ratio?"
        opts, idx = _pick_unique_options(
            f"{rr:.2f}",
            [f"{round(w_t / b_t, 2):.2f}", f"{round(rr + 0.50, 2):.2f}", f"{round(max(1.0, rr - 0.50), 2):.2f}", f"{round(rr + 1.00, 2):.2f}"],
            rng,
        )
        expl = f"Response Ratio = (W + B) / B = ({w_t} + {b_t}) / {b_t} = {rr:.2f}."
        _add(("05", "Numerical", "Intermediate", "HIGH", "PRACTICE", stem, opts, idx, expl))

    # N. Disk Rotational Latency & Transfer Time Numericals (60 Qs)
    for i in range(60):
        rpm = rng.choice([3000, 6000, 7200, 10000, 12000, 15000])
        rot_ms = round(60000.0 / rpm, 2)
        avg_lat = round(rot_ms / 2.0, 2)
        ask_full = (i % 2 == 0)
        if ask_full:
            ans = f"{avg_lat:g} ms"
            cands = [f"{rot_ms:g} ms", f"{round(avg_lat * 1.5, 2):g} ms", f"{round(avg_lat / 2, 2):g} ms", f"{round(avg_lat + 2, 2):g} ms"]
            stem = f"[DiskLat #{i+1:02d}] A hard disk spins at {rpm} RPM. What is the Average Rotational Latency?"
            expl = f"1 rev = 60,000 / {rpm} = {rot_ms:g} ms; Avg Latency = 0.5 rev = {avg_lat:g} ms."
        else:
            seek = rng.choice([4, 6, 8, 10])
            xfer = rng.choice([0.5, 1.0, 1.5, 2.0])
            tot = round(seek + avg_lat + xfer, 2)
            ans = f"{tot:g} ms"
            cands = [f"{round(seek + rot_ms + xfer, 2):g} ms", f"{round(tot + 3, 2):g} ms", f"{round(max(1.0, tot - avg_lat), 2):g} ms", f"{round(tot - 1, 2):g} ms"]
            stem = f"[DiskLat #{i+1:02d}] Disk runs at {rpm} RPM, Seek Time = {seek} ms, Transfer Time = {xfer} ms. Find Total Average Disk Access Time:"
            expl = f"Avg Rot Latency = {avg_lat:g} ms; Access Time = {seek} + {avg_lat:g} + {xfer} = {tot:g} ms."
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("15", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    all_qs = list(CONCEPTUAL_BANK) + qs
    return all_qs
