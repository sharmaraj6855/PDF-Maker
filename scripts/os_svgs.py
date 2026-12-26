"""
Comprehensive Cambria Inline SVG Diagram Library for BPSC TRE 4.0 — Operating Systems.
Covers all 28 visual diagrams listed in the OS specification cleanly with crisp contrast.
"""

F = "font-family='Cambria, Georgia, serif'"


def svg_os_layers_and_dual_mode() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='168' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>Computer System Layers &amp; OS View</text>
  <rect x='30' y='24' width='276' height='26' rx='4' fill='#EFF6FF' stroke='#1D4ED8'/><text x='168' y='41' text-anchor='middle' font-size='10' font-weight='bold' fill='#1E3A8A'>Users &amp; Application Programs (Word, Browser)</text>
  <rect x='30' y='54' width='276' height='26' rx='4' fill='#CCFBF1' stroke='#0D7377'/><text x='168' y='71' text-anchor='middle' font-size='10' font-weight='bold' fill='#0F766E'>Shell (CLI / GUI) &amp; System Call API</text>
  <rect x='30' y='84' width='276' height='30' rx='4' fill='#0F294A'/><text x='168' y='103' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FDE68A'>OS Kernel (CPU, RAM, I/O, Files Manager)</text>
  <rect x='30' y='118' width='276' height='26' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='168' y='135' text-anchor='middle' font-size='10' font-weight='bold' fill='#92400E'>Computer Hardware (CPU, RAM, Disk, I/O)</text>

  <line x1='335' y1='20' x2='335' y2='148' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='522' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>Dual-Mode Operation (Mode Bit 1 vs 0)</text>
  <rect x='358' y='30' width='325' height='46' rx='6' fill='#DCFCE7' stroke='#15803D' stroke-width='1.5'/>
  <text x='520' y='49' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#065F46'>User Mode (Mode Bit = 1) · Safe App Execution</text>
  <text x='520' y='66' text-anchor='middle' font-size='9' fill='#334155'>Privileged instruction in User Mode → Hardware TRAP to OS!</text>

  <path d='M 445,76 L 445,98' stroke='#DC2626' stroke-width='2'/><polygon points='440,95 445,103 450,95' fill='#DC2626'/>
  <text x='392' y='92' font-size='8.5' font-weight='bold' fill='#DC2626'>System Call (Trap → 0)</text>
  <path d='M 595,103 L 595,80' stroke='#15803D' stroke-width='2'/><polygon points='590,83 595,75 600,83' fill='#15803D'/>
  <text x='645' y='92' font-size='8.5' font-weight='bold' fill='#15803D'>Return (Reset → 1)</text>

  <rect x='358' y='103' width='325' height='42' rx='6' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.5'/>
  <text x='520' y='121' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#991B1B'>Kernel Mode (Mode Bit = 0) · Full Hardware Access</text>
  <text x='520' y='136' text-anchor='middle' font-size='9' fill='#7F1D1D'>Executes privileged I/O, timer, page table &amp; halt ops</text>
</svg></div>"""


def svg_kernel_architectures() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 148' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='355' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>OS Kernel Architectures: Monolithic vs Layered vs Microkernel vs Hybrid/VM</text>
  <!-- Monolithic -->
  <rect x='15' y='26' width='158' height='108' rx='6' fill='#F8FAFC' stroke='#1D4ED8'/>
  <text x='94' y='41' text-anchor='middle' font-size='10' font-weight='bold' fill='#1E3A8A'>Monolithic (Linux/UNIX)</text>
  <rect x='25' y='48' width='138' height='24' rx='3' fill='#DBEAFE'/><text x='94' y='64' text-anchor='middle' font-size='9'>User Apps</text>
  <rect x='25' y='76' width='138' height='50' rx='3' fill='#0F294A'/><text x='94' y='96' text-anchor='middle' font-size='9' font-weight='bold' fill='#FFF'>ALL OS in 1 Kernel</text>
  <text x='94' y='112' text-anchor='middle' font-size='8' fill='#BAE6FD'>Fast, Less Isolated</text>

  <!-- Layered -->
  <rect x='188' y='26' width='158' height='108' rx='6' fill='#F8FAFC' stroke='#0D7377'/>
  <text x='267' y='41' text-anchor='middle' font-size='10' font-weight='bold' fill='#0D7377'>Layered (THE / OS-2)</text>
  <rect x='202' y='48' width='130' height='18' rx='2' fill='#CCFBF1'/><text x='267' y='60' text-anchor='middle' font-size='8.5'>Layer N: UI</text>
  <rect x='202' y='69' width='130' height='18' rx='2' fill='#99F6E4'/><text x='267' y='81' text-anchor='middle' font-size='8.5'>Layer 2: Memory/Files</text>
  <rect x='202' y='90' width='130' height='18' rx='2' fill='#5EEAD4'/><text x='267' y='102' text-anchor='middle' font-size='8.5'>Layer 1: CPU Sched</text>
  <rect x='202' y='111' width='130' height='16' rx='2' fill='#0D7377'/><text x='267' y='122' text-anchor='middle' font-size='8' fill='#FFF'>Layer 0: Hardware</text>

  <!-- Microkernel -->
  <rect x='361' y='26' width='162' height='108' rx='6' fill='#F8FAFC' stroke='#D97706'/>
  <text x='442' y='41' text-anchor='middle' font-size='10' font-weight='bold' fill='#B45309'>Microkernel (Mach/QNX)</text>
  <rect x='371' y='48' width='66' height='28' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='404' y='66' text-anchor='middle' font-size='8.5'>File Srv</text>
  <rect x='446' y='48' width='66' height='28' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='479' y='66' text-anchor='middle' font-size='8.5'>Drivers</text>
  <rect x='371' y='86' width='141' height='38' rx='3' fill='#92400E'/><text x='441' y='104' text-anchor='middle' font-size='9' font-weight='bold' fill='#FFF'>Tiny Core (IPC+CPU)</text>
  <text x='441' y='118' text-anchor='middle' font-size='8' fill='#FDE68A'>High Security, IPC cost</text>

  <!-- Hybrid/Modular -->
  <rect x='538' y='26' width='158' height='108' rx='6' fill='#F8FAFC' stroke='#15803D'/>
  <text x='617' y='41' text-anchor='middle' font-size='10' font-weight='bold' fill='#15803D'>Modular / Hybrid (Win/macOS)</text>
  <rect x='548' y='50' width='138' height='26' rx='3' fill='#DCFCE7' stroke='#15803D'/><text x='617' y='67' text-anchor='middle' font-size='8.8'>Dynamic Loadable Modules</text>
  <rect x='548' y='84' width='138' height='42' rx='3' fill='#15803D'/><text x='617' y='103' text-anchor='middle' font-size='9' font-weight='bold' fill='#FFF'>Fast Core + Isolated Srv</text>
  <text x='617' y='118' text-anchor='middle' font-size='8' fill='#ECFDF5'>Best of Mono + Micro</text>
</svg></div>"""


def svg_process_states_and_pcb() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 170' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='235' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>7-State Process Transition &amp; 3 Schedulers (LTS / STS / MTS)</text>
  <rect x='15' y='52' width='68' height='32' rx='14' fill='#E0F2FE' stroke='#0369A1' stroke-width='1.5'/><text x='49' y='72' text-anchor='middle' font-size='10' font-weight='bold'>New</text>
  <rect x='125' y='52' width='80' height='32' rx='6' fill='#DCFCE7' stroke='#15803D' stroke-width='1.6'/><text x='165' y='72' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>Ready</text>
  <rect x='255' y='52' width='88' height='32' rx='6' fill='#0F294A'/><text x='299' y='72' text-anchor='middle' font-size='10' font-weight='bold' fill='#FFF'>Running</text>
  <rect x='390' y='52' width='82' height='32' rx='14' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.5'/><text x='431' y='72' text-anchor='middle' font-size='10' font-weight='bold' fill='#991B1B'>Terminated</text>

  <rect x='240' y='118' width='115' height='32' rx='6' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/><text x='297' y='138' text-anchor='middle' font-size='10' font-weight='bold' fill='#92400E'>Waiting / Blocked</text>
  <rect x='95' y='118' width='115' height='32' rx='6' fill='#F3E8FF' stroke='#7E22CE' stroke-width='1.4'/><text x='152' y='138' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#5B21B6'>Suspended Ready/Wait</text>

  <line x1='83' y1='68' x2='121' y2='68' stroke='#334155' stroke-width='1.6'/><polygon points='119,64 126,68 119,72' fill='#334155'/>
  <text x='104' y='44' text-anchor='middle' font-size='8' font-weight='bold' fill='#0369A1'>LTS (Admit)</text>
  <line x1='205' y1='64' x2='250' y2='64' stroke='#15803D' stroke-width='1.6'/><polygon points='248,60 255,64 248,68' fill='#15803D'/>
  <text x='228' y='44' text-anchor='middle' font-size='8' font-weight='bold' fill='#15803D'>STS Dispatch</text>
  <line x1='255' y1='76' x2='210' y2='76' stroke='#D97706' stroke-width='1.4'/><polygon points='212,72 205,76 212,80' fill='#D97706'/>
  <text x='228' y='94' text-anchor='middle' font-size='7.8' fill='#B45309'>Quantum/Preempt</text>
  <line x1='343' y1='68' x2='386' y2='68' stroke='#DC2626' stroke-width='1.6'/><polygon points='384,64 391,68 384,72' fill='#DC2626'/>

  <line x1='310' y1='84' x2='310' y2='114' stroke='#D97706' stroke-width='1.5'/><polygon points='306,112 310,119 314,112' fill='#D97706'/>
  <text x='352' y='103' font-size='8' fill='#B45309'>I/O Wait</text>
  <path d='M 240,130 L 214,102 L 185,88' fill='none' stroke='#15803D' stroke-width='1.5'/><polygon points='188,84 180,85 185,92' fill='#15803D'/>
  <text x='152' y='107' text-anchor='middle' font-size='8' font-weight='bold' fill='#7E22CE'>MTS Swap Out/In</text>

  <!-- PCB + Memory Layout -->
  <line x1='485' y1='18' x2='485' y2='160' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='598' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>PCB Contents &amp; Memory</text>
  <rect x='500' y='24' width='95' height='132' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='547' y='39' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1E3A8A'>PCB Fields</text>
  <text x='547' y='56' text-anchor='middle' font-size='8.5'>PID &amp; State</text>
  <text x='547' y='72' text-anchor='middle' font-size='8.5'>Program Counter</text>
  <text x='547' y='88' text-anchor='middle' font-size='8.5'>CPU Registers</text>
  <text x='547' y='104' text-anchor='middle' font-size='8.5'>Scheduling Prio</text>
  <text x='547' y='120' text-anchor='middle' font-size='8.5'>Page Table Ptr</text>
  <text x='547' y='136' text-anchor='middle' font-size='8.5'>Open Files / I/O</text>

  <rect x='605' y='24' width='92' height='132' rx='5' fill='#F8FAFC' stroke='#0D7377'/>
  <text x='651' y='39' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0D7377'>RAM Layout</text>
  <rect x='613' y='46' width='76' height='22' fill='#FEE2E2' stroke='#DC2626'/><text x='651' y='61' text-anchor='middle' font-size='8.5' font-weight='bold'>Stack ↓</text>
  <rect x='613' y='74' width='76' height='22' fill='#EDE9FE' stroke='#7E22CE'/><text x='651' y='89' text-anchor='middle' font-size='8.5' font-weight='bold'>Heap ↑</text>
  <rect x='613' y='102' width='76' height='22' fill='#CCFBF1' stroke='#0D7377'/><text x='651' y='117' text-anchor='middle' font-size='8.5' font-weight='bold'>Data / BSS</text>
  <rect x='613' y='128' width='76' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='651' y='143' text-anchor='middle' font-size='8.5' font-weight='bold'>Text (Code)</text>
</svg></div>"""


def svg_threads_and_ipc() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 148' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>Multithreading Models (M:1 · 1:1 · M:N)</text>
  <!-- M:1 -->
  <rect x='15' y='26' width='95' height='110' rx='5' fill='#F8FAFC' stroke='#DC2626'/>
  <text x='62' y='41' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#991B1B'>Many-to-One</text>
  <circle cx='35' cy='62' r='8' fill='#DBEAFE' stroke='#1D4ED8'/><circle cx='62' cy='62' r='8' fill='#DBEAFE' stroke='#1D4ED8'/><circle cx='89' cy='62' r='8' fill='#DBEAFE' stroke='#1D4ED8'/>
  <line x1='35' y1='70' x2='62' y2='96' stroke='#475569'/><line x1='62' y1='70' x2='62' y2='96' stroke='#475569'/><line x1='89' y1='70' x2='62' y2='96' stroke='#475569'/>
  <circle cx='62' cy='104' r='9' fill='#DC2626'/><text x='62' y='128' text-anchor='middle' font-size='8' fill='#991B1B'>1 block blocks all!</text>

  <!-- 1:1 -->
  <rect x='122' y='26' width='95' height='110' rx='5' fill='#F8FAFC' stroke='#15803D'/>
  <text x='169' y='41' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>One-to-One</text>
  <circle cx='142' cy='62' r='8' fill='#DCFCE7' stroke='#15803D'/><circle cx='169' cy='62' r='8' fill='#DCFCE7' stroke='#15803D'/><circle cx='196' cy='62' r='8' fill='#DCFCE7' stroke='#15803D'/>
  <line x1='142' y1='70' x2='142' y2='96' stroke='#15803D'/><line x1='169' y1='70' x2='169' y2='96' stroke='#15803D'/><line x1='196' y1='70' x2='196' y2='96' stroke='#15803D'/>
  <circle cx='142' cy='104' r='8' fill='#15803D'/><circle cx='169' cy='104' r='8' fill='#15803D'/><circle cx='196' cy='104' r='8' fill='#15803D'/>
  <text x='169' y='128' text-anchor='middle' font-size='8' fill='#065F46'>Linux/Win Multicore [OK]</text>

  <!-- M:N -->
  <rect x='229' y='26' width='95' height='110' rx='5' fill='#F8FAFC' stroke='#1D4ED8'/>
  <text x='276' y='41' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1E3A8A'>Many-to-Many</text>
  <circle cx='249' cy='62' r='7' fill='#DBEAFE' stroke='#1D4ED8'/><circle cx='276' cy='62' r='7' fill='#DBEAFE' stroke='#1D4ED8'/><circle cx='303' cy='62' r='7' fill='#DBEAFE' stroke='#1D4ED8'/>
  <line x1='249' y1='69' x2='262' y2='96' stroke='#1D4ED8'/><line x1='276' y1='69' x2='262' y2='96' stroke='#1D4ED8'/><line x1='303' y1='69' x2='290' y2='96' stroke='#1D4ED8'/>
  <circle cx='262' cy='104' r='8' fill='#1D4ED8'/><circle cx='290' cy='104' r='8' fill='#1D4ED8'/>
  <text x='276' y='128' text-anchor='middle' font-size='8' fill='#1E3A8A'>M User → N Kernel</text>

  <!-- IPC -->
  <line x1='340' y1='18' x2='340' y2='142' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='525' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>IPC Models: Shared Memory vs Message Passing</text>
  <rect x='358' y='28' width='162' height='108' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='439' y='43' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>Shared Memory (Fast RAM)</text>
  <rect x='370' y='52' width='55' height='22' rx='3' fill='#FFF' stroke='#0F294A'/><text x='397' y='66' text-anchor='middle' font-size='9' font-weight='bold'>Proc A</text>
  <rect x='452' y='52' width='55' height='22' rx='3' fill='#FFF' stroke='#0F294A'/><text x='479' y='66' text-anchor='middle' font-size='9' font-weight='bold'>Proc B</text>
  <rect x='382' y='88' width='114' height='26' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='439' y='105' text-anchor='middle' font-size='9' font-weight='bold'>Shared RAM Region</text>
  <text x='439' y='129' text-anchor='middle' font-size='8' fill='#065F46'>Kernel only setup (Sync needed)</text>

  <rect x='532' y='28' width='164' height='108' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='614' y='43' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1E3A8A'>Message Passing (send/recv)</text>
  <rect x='544' y='52' width='55' height='22' rx='3' fill='#FFF' stroke='#0F294A'/><text x='571' y='66' text-anchor='middle' font-size='9' font-weight='bold'>Proc A</text>
  <rect x='628' y='52' width='55' height='22' rx='3' fill='#FFF' stroke='#0F294A'/><text x='655' y='66' text-anchor='middle' font-size='9' font-weight='bold'>Proc B</text>
  <rect x='555' y='88' width='118' height='26' rx='4' fill='#0F294A'/><text x='614' y='105' text-anchor='middle' font-size='9' font-weight='bold' fill='#FFF'>Kernel Queue (Pipes/Sockets)</text>
  <text x='614' y='129' text-anchor='middle' font-size='8' fill='#1E3A8A'>Syscall per message, Distributed [OK]</text>
</svg></div>"""


def svg_sync_critical_and_classical() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 148' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='165' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>Critical Section Structure &amp; 3 Criteria</text>
  <rect x='25' y='28' width='280' height='24' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='165' y='44' text-anchor='middle' font-size='9.5' font-weight='bold'>1. Entry Section: wait(mutex) / lock()</text>
  <rect x='25' y='56' width='280' height='28' rx='4' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.8'/><text x='165' y='74' text-anchor='middle' font-size='10' font-weight='bold' fill='#991B1B'>2. Critical Section (Shared Data Update)</text>
  <rect x='25' y='88' width='280' height='24' rx='4' fill='#DCFCE7' stroke='#15803D'/><text x='165' y='104' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>3. Exit Section: signal(mutex) + Remainder</text>
  <text x='165' y='132' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#0F294A'>Must satisfy: Mutual Exclusion · Progress · Bounded Waiting</text>

  <line x1='330' y1='18' x2='330' y2='142' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='520' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>Classical Sync: Producer-Consumer &amp; Dining Philosophers</text>
  <rect x='348' y='30' width='80' height='32' rx='5' fill='#DBEAFE' stroke='#1D4ED8'/><text x='388' y='50' text-anchor='middle' font-size='9.5' font-weight='bold'>Producer</text>
  <rect x='445' y='30' width='135' height='32' rx='5' fill='#F8FAFC' stroke='#0D7377'/><text x='512' y='44' text-anchor='middle' font-size='8.8' font-weight='bold'>Buffer [ N slots ]</text>
  <text x='512' y='57' text-anchor='middle' font-size='8' fill='#0D7377'>empty=N, full=0, mutex=1</text>
  <rect x='598' y='30' width='92' height='32' rx='5' fill='#DCFCE7' stroke='#15803D'/><text x='644' y='50' text-anchor='middle' font-size='9.5' font-weight='bold'>Consumer</text>
  <line x1='428' y1='46' x2='443' y2='46' stroke='#1D4ED8' stroke-width='1.6'/>
  <line x1='580' y1='46' x2='596' y2='46' stroke='#15803D' stroke-width='1.6'/>

  <rect x='348' y='78' width='342' height='58' rx='6' fill='#FAF5FF' stroke='#7E22CE'/>
  <text x='519' y='96' text-anchor='middle' font-size='9.8' font-weight='bold' fill='#5B21B6'>Dining Philosophers (5 Phils, 5 Forks) &amp; Readers-Writers</text>
  <text x='519' y='112' text-anchor='middle' font-size='8.8' fill='#334155'>• Deadlock if all grab Left fork together → Fix: max 4 seated OR odd/even order!</text>
  <text x='519' y='127' text-anchor='middle' font-size='8.8' fill='#334155'>• Readers-Writers: Multiple Readers OK together; Writer requires exclusive mutex.</text>
</svg></div>"""


def svg_deadlock_rag_and_banker() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 152' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='165' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>Resource Allocation Graph (RAG Cycle Check)</text>
  <circle cx='90' cy='58' r='18' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/><text x='90' y='62' text-anchor='middle' font-size='11' font-weight='bold'>P1</text>
  <circle cx='240' cy='58' r='18' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/><text x='240' y='62' text-anchor='middle' font-size='11' font-weight='bold'>P2</text>
  <rect x='74' y='108' width='32' height='26' rx='3' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/><text x='90' y='125' text-anchor='middle' font-size='10' font-weight='bold'>R1</text>
  <rect x='224' y='108' width='32' height='26' rx='3' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/><text x='240' y='125' text-anchor='middle' font-size='10' font-weight='bold'>R2</text>
  <!-- Cycle arrows -->
  <line x1='90' y1='108' x2='90' y2='79' stroke='#15803D' stroke-width='1.8'/><polygon points='86,82 90,74 94,82' fill='#15803D'/>
  <line x1='240' y1='108' x2='240' y2='79' stroke='#15803D' stroke-width='1.8'/><polygon points='236,82 240,74 244,82' fill='#15803D'/>
  <line x1='108' y1='64' x2='222' y2='114' stroke='#DC2626' stroke-width='1.8'/><polygon points='217,116 225,115 220,108' fill='#DC2626'/>
  <line x1='222' y1='64' x2='108' y2='114' stroke='#DC2626' stroke-width='1.8'/><polygon points='113,116 105,115 110,108' fill='#DC2626'/>
  <text x='165' y='146' text-anchor='middle' font-size='8.6' font-weight='bold' fill='#991B1B'>Single-Instance Cycle = DEADLOCK! (Multi-Inst: May/May Not)</text>

  <!-- Banker Flowchart -->
  <line x1='335' y1='18' x2='335' y2='144' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='522' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>Banker&apos;s Safety Algorithm Flowchart (O(m·n²))</text>
  <rect x='358' y='28' width='145' height='32' rx='4' fill='#EFF6FF' stroke='#1D4ED8'/><text x='430' y='48' text-anchor='middle' font-size='9.2' font-weight='bold'>Need = Max - Allocation</text>
  <rect x='525' y='28' width='162' height='32' rx='4' fill='#CCFBF1' stroke='#0D7377'/><text x='606' y='48' text-anchor='middle' font-size='9.2' font-weight='bold'>Work = Available, Finish=[F]</text>
  <rect x='358' y='72' width='329' height='32' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='522' y='92' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#92400E'>Find Pi where Finish[i]==False AND Need[i] ≤ Work</text>
  <rect x='358' y='112' width='158' height='30' rx='4' fill='#DCFCE7' stroke='#15803D'/><text x='437' y='131' text-anchor='middle' font-size='9' font-weight='bold' fill='#065F46'>Found: Work += Alloc[i], Loop</text>
  <rect x='528' y='112' width='159' height='30' rx='4' fill='#FEE2E2' stroke='#DC2626'/><text x='607' y='131' text-anchor='middle' font-size='9' font-weight='bold' fill='#991B1B'>All True? SAFE : UNSAFE</text>
</svg></div>"""


def svg_paging_and_tlb() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='355' y='15' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#0F294A'>Paging Address Translation + TLB Fast Hardware Cache</text>
  <rect x='22' y='52' width='54' height='30' fill='#DBEAFE' stroke='#1D4ED8'/><text x='49' y='71' text-anchor='middle' font-size='10.5' font-weight='bold'>p (pg)</text>
  <rect x='76' y='52' width='54' height='30' fill='#CCFBF1' stroke='#0D7377'/><text x='103' y='71' text-anchor='middle' font-size='10.5' font-weight='bold'>d (off)</text>
  <text x='76' y='44' text-anchor='middle' font-size='9' font-weight='bold' fill='#1E3A8A'>Logical Addr (p, d)</text>

  <!-- TLB -->
  <line x1='49' y1='52' x2='49' y2='30' stroke='#DC2626' stroke-width='1.5'/>
  <line x1='49' y1='30' x2='175' y2='30' stroke='#DC2626' stroke-width='1.5'/>
  <rect x='175' y='24' width='142' height='46' rx='5' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/>
  <text x='246' y='42' text-anchor='middle' font-size='9.8' font-weight='bold' fill='#92400E'>TLB (Associative)</text>
  <text x='246' y='58' text-anchor='middle' font-size='8.5'>p → frame f (Hit = fast!)</text>

  <!-- Page Table -->
  <line x1='49' y1='82' x2='49' y2='108' stroke='#1D4ED8' stroke-width='1.5'/>
  <line x1='49' y1='108' x2='175' y2='108' stroke='#1D4ED8' stroke-width='1.5'/>
  <rect x='175' y='88' width='142' height='48' rx='5' fill='#EFF6FF' stroke='#1D4ED8' stroke-width='1.6'/>
  <text x='246' y='106' text-anchor='middle' font-size='9.8' font-weight='bold' fill='#1E3A8A'>Page Table (in RAM)</text>
  <text x='246' y='122' text-anchor='middle' font-size='8.5'>On TLB Miss: Base + p</text>

  <line x1='317' y1='47' x2='395' y2='68' stroke='#15803D' stroke-width='1.8'/>
  <line x1='317' y1='112' x2='395' y2='76' stroke='#1D4ED8' stroke-width='1.8'/>

  <rect x='398' y='52' width='58' height='30' fill='#DCFCE7' stroke='#15803D' stroke-width='1.7'/><text x='427' y='71' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#065F46'>f</text>
  <rect x='456' y='52' width='58' height='30' fill='#CCFBF1' stroke='#0D7377' stroke-width='1.7'/><text x='485' y='71' text-anchor='middle' font-size='10.5' font-weight='bold'>d</text>
  <text x='456' y='44' text-anchor='middle' font-size='9' font-weight='bold' fill='#065F46'>Physical Addr = f·Size + d</text>

  <!-- Demand Paging & Segmentation summary -->
  <rect x='535' y='26' width='162' height='114' rx='6' fill='#FAF5FF' stroke='#7E22CE'/>
  <text x='616' y='44' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#5B21B6'>Key Formula Check</text>
  <text x='616' y='63' text-anchor='middle' font-size='8.5'>Page Size = 2^d bytes</text>
  <text x='616' y='80' text-anchor='middle' font-size='8.5'>EAT = h(c+m) + (1-h)(c+2m)</text>
  <text x='616' y='98' text-anchor='middle' font-size='8.5'>Seg Trap if offset ≥ Limit!</text>
  <text x='616' y='116' text-anchor='middle' font-size='8.5' fill='#DC2626' font-weight='bold'>Valid=0 → Page Fault Trap!</text>
</svg></div>"""


def svg_files_inode_and_disk() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>UNIX Inode Structure &amp; File Allocation</text>
  <rect x='22' y='28' width='130' height='112' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='87' y='43' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1E3A8A'>Inode Block</text>
  <text x='87' y='59' text-anchor='middle' font-size='8.3'>Permissions, Owner, Size</text>
  <text x='87' y='77' text-anchor='middle' font-size='8.5' font-weight='bold'>10-12 Direct Ptrs →</text>
  <text x='87' y='94' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#0D7377'>Single Indirect →</text>
  <text x='87' y='111' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#B45309'>Double Indirect →</text>
  <text x='87' y='128' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#DC2626'>Triple Indirect →</text>

  <rect x='175' y='28' width='148' height='112' rx='5' fill='#F8FAFC' stroke='#0D7377'/>
  <text x='249' y='44' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0D7377'>3 Allocation Methods</text>
  <text x='249' y='64' text-anchor='middle' font-size='8.5'>1. Contiguous: Fast seq,</text>
  <text x='249' y='77' text-anchor='middle' font-size='8.2' fill='#DC2626'>Ext fragmentation!</text>
  <text x='249' y='96' text-anchor='middle' font-size='8.5'>2. Linked (FAT): Zero ext</text>
  <text x='249' y='109' text-anchor='middle' font-size='8.2' fill='#DC2626'>frag, slow random access!</text>
  <text x='249' y='128' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#15803D'>3. Indexed: Direct random [OK]</text>

  <!-- Disk Geometry + RAID -->
  <line x1='340' y1='18' x2='340' y2='146' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='525' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>Disk Geometry &amp; RAID Levels Summary</text>
  <circle cx='425' cy='82' r='48' fill='#E2E8F0' stroke='#475569' stroke-width='1.6'/>
  <circle cx='425' cy='82' r='32' fill='#DBEAFE' stroke='#1D4ED8' stroke-dasharray='3,2'/>
  <circle cx='425' cy='82' r='14' fill='#0F294A'/>
  <line x1='425' y1='82' x2='465' y2='55' stroke='#DC2626' stroke-width='1.8'/>
  <text x='425' y='142' text-anchor='middle' font-size='8.8' font-weight='bold'>Track · Sector · Cylinder (R/W Head)</text>

  <rect x='495' y='28' width='202' height='112' rx='5' fill='#FFF7ED' stroke='#EA580C'/>
  <text x='596' y='44' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#C2410C'>RAID Usable Capacity (N Disks)</text>
  <text x='596' y='62' text-anchor='middle' font-size='8.5'>RAID 0 (Stripe): N · Cap (0 fault tol)</text>
  <text x='596' y='79' text-anchor='middle' font-size='8.5'>RAID 1 (Mirror): (N/2) · Cap</text>
  <text x='596' y='96' text-anchor='middle' font-size='8.5'>RAID 5 (Dist Parity): (N - 1) · Cap</text>
  <text x='596' y='113' text-anchor='middle' font-size='8.5'>RAID 6 (Dual Parity): (N - 2) · Cap</text>
  <text x='596' y='130' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#15803D'>RAID 10 (1+0): Fast + Safe (N/2)</text>
</svg></div>"""


def svg_vm_vs_container() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 142' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='355' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>Virtual Machines (Type 1 &amp; Type 2 Hypervisor) vs Docker Containers</text>
  <rect x='25' y='26' width='208' height='104' rx='6' fill='#F8FAFC' stroke='#1D4ED8'/>
  <text x='129' y='41' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1E3A8A'>Type 1 Hypervisor (ESXi/KVM)</text>
  <rect x='38' y='48' width='84' height='46' rx='3' fill='#DBEAFE'/><text x='80' y='68' text-anchor='middle' font-size='8.5' font-weight='bold'>App + Guest OS</text><text x='80' y='84' text-anchor='middle' font-size='8'>VM 1</text>
  <rect x='134' y='48' width='84' height='46' rx='3' fill='#CCFBF1'/><text x='176' y='68' text-anchor='middle' font-size='8.5' font-weight='bold'>App + Guest OS</text><text x='176' y='84' text-anchor='middle' font-size='8'>VM 2</text>
  <rect x='38' y='98' width='180' height='24' rx='3' fill='#0F294A'/><text x='128' y='114' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Bare-Metal Hypervisor + HW</text>

  <rect x='250' y='26' width='208' height='104' rx='6' fill='#F8FAFC' stroke='#D97706'/>
  <text x='354' y='41' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#B45309'>Type 2 Hypervisor (VirtualBox)</text>
  <rect x='262' y='48' width='184' height='26' rx='3' fill='#FEF3C7'/><text x='354' y='65' text-anchor='middle' font-size='8.8' font-weight='bold'>VM Apps + Heavy Guest OS</text>
  <rect x='262' y='77' width='184' height='21' rx='3' fill='#F59E0B'/><text x='354' y='91' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Hosted Hypervisor App</text>
  <rect x='262' y='101' width='184' height='22' rx='3' fill='#92400E'/><text x='354' y='116' text-anchor='middle' font-size='8.5' fill='#FFF'>Host OS + Hardware</text>

  <rect x='475' y='26' width='212' height='104' rx='6' fill='#ECFDF5' stroke='#15803D'/>
  <text x='581' y='41' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>Docker Containers (Lightweight)</text>
  <rect x='488' y='48' width='88' height='32' rx='3' fill='#DCFCE7' stroke='#15803D'/><text x='532' y='68' text-anchor='middle' font-size='8.5' font-weight='bold'>App A + Bins</text>
  <rect x='586' y='48' width='88' height='32' rx='3' fill='#DCFCE7' stroke='#15803D'/><text x='630' y='68' text-anchor='middle' font-size='8.5' font-weight='bold'>App B + Bins</text>
  <rect x='488' y='84' width='186' height='18' rx='3' fill='#15803D'/><text x='581' y='96' text-anchor='middle' font-size='8' font-weight='bold' fill='#FFF'>Container Engine (No Guest OS!)</text>
  <rect x='488' y='105' width='186' height='18' rx='3' fill='#0F294A'/><text x='581' y='117' text-anchor='middle' font-size='8' fill='#FDE68A'>Shared Host OS Kernel + HW</text>
</svg></div>"""
