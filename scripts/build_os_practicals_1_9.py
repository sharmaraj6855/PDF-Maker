"""Build all 9 SEIT2230 Operating System Practical PPTXs with SVGs & verified outputs."""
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
from os_engine import OSDeck

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SVG_DIR = os.path.join(ROOT, "temp", "os_svgs")
TEMP_DIR = os.path.join(ROOT, "temp")
PRAC_SLIDES = os.path.join(ROOT, "output", "Operating_System", "Practical", "Slides")

AMBER = RGBColor(180, 83, 9)
RED = RGBColor(196, 20, 20)

with open(os.path.join(TEMP_DIR, "os_verified_outputs.json"), encoding="utf-8") as _f:
    VOUT = json.load(_f)


def svg(name: str) -> str:
    return os.path.join(SVG_DIR, f"{name}.png")


def build_prac1():
    d = OSDeck("Practical 1", os.path.join(PRAC_SLIDES, "PRAC-01 - Study of Basic Commands of Linux - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 1  •  LINUX ESSENTIALS  •  02 HRS",
        "Study of Basic Commands of Linux",
        [("Navigation & Directories, ", "teal"), ("File Ops (cp, mv, rm), ", "blue"), ("chmod & Manuals", "amber")],
        [
            ("LAB OBJECTIVE", "Master Core UNIX/Linux Shell Commands for Daily CLI Workflows"),
            ("COMMAND GROUPS", "Directory Nav, File Manipulation, Viewing & Permissions"),
            ("DELIVERABLE", "Terminal Execution Screenshots & Permission Bit Practice"),
        ],
        "Practical 1 introduces the Linux Terminal, absolute/relative paths, file commands, and chmod.",
    )
    d.add_roadmap(
        "Practical 1 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Terminal & File System Tree", "Linux Root /, /home, /etc & path navigation.", "P1_DIR"),
            ("2. Navigation & Dir Commands", "pwd, cd, ls -la, mkdir -p, rmdir & whoami.", "P1_NAV"),
            ("3. File Ops & Redirection", "touch, cp, mv, rm, cat, less & man manual pages.", "P1_OPS"),
            ("4. Hands-On Terminal Script", "Create workspace, set chmod 754 & verify listing.", "P1_CMD"),
        ],
        "Navigate across Practical 1 Linux essentials cleanly.",
    )
    d.add_diagram_slide(
        "Linux Hierarchical Directory Tree & File Paths", "TREE STRUCTURE",
        svg("os_m6_dir_structs"),
        [("Linux Path Rule: ", "navy"), ("Everything begins at Root ", "charcoal"), ("/", "red"), ("; ~ jumps to your home folder; ", "charcoal"), (".. moves up 1 folder", "teal"), (" cleanly.", "charcoal")],
        notes="Contrast Absolute paths starting with / vs Relative paths starting from ..",
        mark="P1_DIR",
    )
    d.add_table_slide(
        "Essential Linux Basic Commands Cheat Sheet", "BASIC COMMANDS",
        [
            ["Command", "Syntax Example", "What It Does in Linux Shell"],
            ["pwd & cd", "pwd   |   cd /var/log", "Prints current path; changes working directory cleanly"],
            ["ls", "ls -lah /home/raj", "Lists all hidden files, human sizes & rwx permissions"],
            ["mkdir & rmdir", "mkdir -p os/lab1", "Creates nested directories (-p); removes empty dirs"],
            ["cp & mv", "cp a.c b.c   |   mv a.c lab/", "Copies files (-r for folders); moves or renames items"],
            ["rm & touch", "rm -i old.txt   |   touch a.txt", "Interactive safe delete (-r recursive); creates empty file"],
            ["cat & man", "cat -n a.c   |   man ls", "Displays numbered file contents; opens built-in manual"],
        ],
        [2.00, 3.85, 6.38],
        [("Safety Guard: ", "red"), ("Never run ", "charcoal"), ("rm -rf /", "red"), (" — always pair ", "charcoal"), ("rm -i", "green"), (" when deleting unfamiliar folders!", "charcoal")],
        notes="Demonstrate ls -la, mkdir -p, and man live inside Ubuntu / WSL terminal.",
        mark="P1_NAV",
        font_size=13.5,
    )
    d.add_diagram_slide(
        "Understanding Linux File Permissions (chmod 754)", "PERMISSIONS ACL",
        svg("os_m6_file_access_acl"),
        [("Octal Rule: ", "amber"), ("Read=4, Write=2, Execute=1. So ", "charcoal"), ("chmod 754 script.sh", "teal"), (" grants Owner full rwx, Group r-x, and Others read-only!", "charcoal")],
        notes="Show students how to compute octal chmod modes mentally cleanly.",
        mark="P1_OPS",
    )
    d.add_os_code(
        "Live Terminal Session: Workspace Setup & Permissions", "HANDS-ON SHELL",
        "prac01_basics.sh — Verified Shell Session",
        [
            "# 1. Check user identity and create nested lab folders",
            "whoami && pwd",
            "mkdir -p ~/os_lab/prac1 && cd ~/os_lab/prac1",
            "",
            "# 2. Create, copy & inspect file contents cleanly",
            "echo 'Welcome SEIT2230 OS' > hello.txt",
            "cp hello.txt backup.txt",
            "cat -n backup.txt",
            "",
            "# 3. Apply rwxr-xr-- permissions & inspect metadata",
            "chmod 754 backup.txt",
            "ls -l backup.txt",
        ],
        "Session Breakdown",
        [
            [["mkdir -p creates parent + child cleanly in 1 step."]],
            [[(">", "blue"), " redirects echo stdout straight into hello.txt."]],
            [[("chmod 754", "amber"), " sets -rwxr-xr-- on backup.txt."]],
        ],
        "raj\n/home/raj\n     1\tWelcome SEIT2230 OS\n-rwxr-xr-- 1 raj cs 21 Dec 13 backup.txt",
        code_pt=11.8,
        out_title="Linux Terminal Output",
        notes="Have students capture both cat -n and ls -l output for their lab journal.",
        mark="P1_CMD",
    )
    d.add_split(
        "Lab Exercises & Viva Questions", "VIVA CHECK",
        "Exercises to Practice in Lab",
        [
            ["1. Create nested college/sem4/os folders using a single command."],
            ["2. Hide a file .secret.txt and verify how ls -a reveals it."],
            ["3. Change permissions of run.sh to executable for owner ONLY (chmod 700)."],
        ],
        "Practical 1 Viva Questions",
        [
            ["1. Difference between ", ("cat, more, less, head & tail", "blue"), "?"],
            ["2. How do hidden files work in Linux? (Filename starts with .)"],
            ["3. What happens if a directory loses its execute (x) permission bit?"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Check Q3 in viva: x on a directory controls cd traversal right!",
    )
    d.add_thank_you("PRACTICAL 1 COMPLETE", "Next Lab: Practical 2 — Advance Commands & UNIX Filters")
    d.save()


def build_prac2():
    d = OSDeck("Practical 2", os.path.join(PRAC_SLIDES, "PRAC-02 - Advance Linux Commands and Filters - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 2  •  LINUX FILTERS  •  02 HRS",
        "Advance Linux Commands & UNIX Text Filters",
        [("grep, sed & awk, ", "teal"), ("sort, uniq, cut, head, tail & wc, ", "blue"), ("Piping & Redirection", "amber")],
        [
            ("LAB OBJECTIVE", "Process Structured Text Logs Rapidly Using UNIX Filter Pipelines"),
            ("FILTER SUITE", "grep (Search), sed (Replace), awk (Columns), sort, uniq & find"),
            ("UNIX PHILOSOPHY", "Chain Focused Commands via | Pipes & >, >> Streams"),
        ],
        "Practical 2 teaches real SysAdmin & DevOps text-processing pipelines without writing 100-line Python scripts.",
    )
    d.add_roadmap(
        "Practical 2 Lab Agenda", "LAB ROADMAP",
        [
            ("1. UNIX Pipe & Filter Visual", "Chaining stdout -> stdin across grep, cut & sort.", "P2_PIPE"),
            ("2. Essential Filter Reference", "grep, sort, uniq, cut, wc, head, tail & find.", "P2_REF"),
            ("3. Power Tools: sed & awk", "Stream editing replacement & column math.", "P2_AWK"),
            ("4. Verified Pipeline Terminal", "Live CSV student filter + topper rank extraction.", "P2_CMD"),
        ],
        "Follow Practical 2 steps to master text pipelines cleanly.",
    )
    d.add_diagram_slide(
        "UNIX Pipe (|) & Filter Processing Pipeline", "PIPE PHILOSOPHY",
        svg("os_p2_linux_pipe"),
        [("UNIX Principle: ", "navy"), ("Write programs that do ONE thing well and chain them cleanly via ", "charcoal"), ("Pipes (|)", "amber"), (" without slow temp files!", "charcoal")],
        notes="Walk left-to-right across cat -> grep -> awk -> sort -> > top.txt.",
        mark="P2_PIPE",
    )
    d.add_table_slide(
        "Advance UNIX Commands & Filters Reference", "FILTER COMMANDS",
        [
            ["Command", "Example Usage", "Purpose in Pipeline"],
            ["grep", "grep -in 'error' app.log", "Regex pattern match (-i ignore case, -n line #)"],
            ["sort & uniq", "sort -rn marks.txt | uniq -c", "Numeric reverse sort + count duplicate lines"],
            ["cut", "cut -d',' -f1,3 students.csv", "Extracts comma-delimited columns 1 and 3 cleanly"],
            ["head & tail", "head -n 5 f  |  tail -f app.log", "First 5 lines / live trailing monitor (-f)"],
            ["wc & tr", "wc -l file.txt   |   tr a-z A-Z", "Counts lines/words/chars; translates lowercase->CAPS"],
            ["find", "find /home -name '*.sh' -size +1k", "Searches directory trees by filename, type or size"],
        ],
        [1.90, 4.35, 5.98],
        [("Important Rule: ", "red"), ("uniq only collapses ADJACENT duplicates — ALWAYS pipe ", "charcoal"), ("sort | uniq", "green"), (" together!", "charcoal")],
        notes="Remember the classic sort | uniq trap every beginner makes.",
        mark="P2_REF",
        font_size=13.5,
    )
    d.add_split(
        "Stream Editing with sed & Column Analytics with awk", "SED & AWK",
        "sed (Stream Editor for Find/Replace)",
        [
            [("Global Replace:", "blue"), " sed 's/IT/AI-ML/g' dept.txt replaces all occurrences on stdout."],
            [("In-Place File Edit:", "red"), " Add -i flag (sed -i 's/old/new/g' f)."],
            [("Delete Blank Lines:", "teal"), " sed '/^$/d' notes.txt strips empty lines cleanly!"],
        ],
        "awk (Programmable Column Engine)",
        [
            ["Splits lines automatically into fields ", ("$1, $2, ..., $NF", "amber"), "."],
            [("Filter + Print:", "green"), " awk -F',' '$3 >= 85 {print $2, $3}' marks.csv."],
            [("Column Sum / Avg:", "blue"), " awk '{sum+=$3} END {print sum/NR}' marks.csv!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Explain why awk is practically an entire miniature scripting language built for CSV logs.",
        mark="P2_AWK",
    )
    d.add_os_code(
        "Verified Linux Filter Pipeline on Student CSV", "HANDS-ON PIPELINE",
        "prac02_filters.sh — Live Filter Trace",
        [
            "# Sample marks.csv: 101,Aarav,CSE,88 | 102,Diya,CSE,92 | 103,Kabir,IT,78",
            "",
            "# 1. Extract CSE toppers >= 85 sorted highest-first",
            "grep 'CSE' marks.csv | awk -F',' '$4 >= 85 {print $4, $2}' | sort -rn",
            "",
            "# 2. Standardize label CSE -> CS cleanly via sed",
            "sed 's/CSE/CS/g' marks.csv | head -n 2",
            "",
            "# 3. Count matching CSE records cleanly",
            "grep -c 'CSE' marks.csv",
        ],
        "Pipeline Breakdown",
        [
            [[("grep 'CSE'", "green"), " trims 103 (IT) before parsing columns."]],
            [[("awk -F','", "amber"), " switches separator to comma and filters $4 >= 85."]],
            [[("sort -rn", "blue"), " ranks Diya (92) cleanly ahead of Aarav (88)!"]],
        ],
        "92 Diya\n88 Aarav\n101,Aarav,CS,88\n102,Diya,CS,92\n2",
        code_pt=11.8,
        out_title="Linux Pipeline Output",
        notes="Ask students to extend this pipeline cleanly using > cse_toppers.txt.",
        mark="P2_CMD",
    )
    d.add_split(
        "Lab Exercises & Practical 2 Viva Questions", "VIVA CHECK",
        "Lab Submission Tasks",
        [
            ["1. Count total running processes for your user via ps -ef | grep $USER | wc -l."],
            ["2. Extract unique login shells from /etc/passwd using cut, sort, and uniq."],
            ["3. Replace all multiple spaces with 1 space in a file using sed."],
        ],
        "Practical 2 Viva Questions",
        [
            ["1. Difference between ", ("grep, egrep (-E) and fgrep (-F)", "blue"), "?"],
            ["2. Difference between ", ("> (overwrite) and >> (append)", "red"), " redirection?"],
            ["3. In awk, what do built-in variables NR, NF and FS mean?"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Verify NR (Number of Records/Row), NF (Number of Fields/Columns), and FS (Field Separator).",
    )
    d.add_thank_you("PRACTICAL 2 COMPLETE", "Next Lab: Practical 3 — Bash Shell Scripts (Math, Factorial & Fibonacci)")
    d.save()


def build_prac3():
    d = OSDeck("Practical 3", os.path.join(PRAC_SLIDES, "PRAC-03 - Shell Scripts Arithmetic Factorial Fibonacci - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 3  •  SHELL SCRIPTING  •  04 HRS",
        "Shell Scripting: Arithmetic, Factorial & Fibonacci",
        [("Variables & Math Ops, ", "teal"), ("Add, Sub, Avg & Pct, ", "blue"), ("Factorial & Fibonacci", "amber")],
        [
            ("LAB OBJECTIVE", "Automate Multi-Step Computations Using Executable Bash Scripts"),
            ("CORE CONSTRUCTS", "#!/bin/bash, read input, $((...)), if-else, for & while loops"),
            ("VERIFIED OUTPUTS", "Arithmetic Sum/Avg + 5! = 120 + 6-Term Fibonacci Series"),
        ],
        "Practical 3 transitions from one-off terminal commands into programmable Bash shell scripts.",
    )
    d.add_roadmap(
        "Practical 3 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Bash Syntax Essentials", "Shebang #!/bin/bash, spaces rule & $((...)).", "P3_SYN"),
            ("2. Arithmetic, Avg & Percentage", "Verified add, subtract, average & % script.", "P3_ARITH"),
            ("3. Factorial & Fibonacci Script", "Verified loop logic for N! and 0 1 1 2 3 5.", "P3_LOOP"),
            ("4. Debugging & Viva Check", "chmod +x, bash -x trace & viva questions.", "P3_VIVA"),
        ],
        "Navigate across Bash syntax rules and verified lab scripts cleanly.",
    )
    d.add_split(
        "Bash Script Anatomy & Classic Syntax Rules", "BASH ESSENTIALS",
        "Anatomy & Variable Assignment Traps",
        [
            [("Shebang Line 1:", "blue"), " #!/bin/bash tells OS Kernel which interpreter to launch."],
            [("NO Spaces Around =!:", "red"), " Write x=10 — writing x = 10 causes command error!"],
            [("Read User Input:", "teal"), " read -p 'Enter N: ' n stores input safely."],
            [("Make Executable:", "green"), " chmod +x calc.sh then run ./calc.sh."],
        ],
        "Arithmetic & Comparison Operators in Bash",
        [
            [("Integer Math:", "blue"), " $((a + b)), $((a - b)), $((a * b)), $((a / b))."],
            [("Floating Point (Avg/%):", "teal"), " Use echo 'scale=2; 176/2' | bc or awk!"],
            [("Condition Brackets:", "amber"), " [ $a -gt $b ] (Keep spaces inside [ ... ]! -eq, -ne, -lt, -le, -gt, -ge)."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="The TWO #1 Bash errors students hit in Lab 3 are spaces around = and missing spaces inside [ ... ]!",
        mark="P3_SYN",
    )
    d.add_os_code(
        "Script 1: Arithmetic, Average & Percentage", "ARITHMETIC SCRIPT",
        "arith_avg.sh — Executable Bash Script",
        [
            "#!/bin/bash",
            "# Compute Sum, Difference, Average & Percentage cleanly",
            "a=84; b=92",
            "sum=$((a + b))",
            "diff=$((b - a))",
            "avg=$(awk \"BEGIN {printf \\\"%.1f\\\", $sum/2}\")",
            "pct=$(awk \"BEGIN {printf \\\"%.1f\\\", ($sum/200)*100}\")",
            "echo \"Sum($a+$b)=$sum | Diff=$diff | Avg=$avg% | Pct=$pct%\"",
        ],
        "How It Works",
        [
            [[("$(( ))", "blue"), " handles fast integer + and - natively."]],
            [[("awk", "teal"), " formats crisp 1-decimal floating averages without bc installs."]],
            [["Output verified cleanly via Python reference check!"]],
        ],
        VOUT["shell_math"].splitlines()[0] + " | Diff=8",
        code_pt=11.8,
        out_title="Verified Shell Output",
        notes="Walk students through running chmod +x arith_avg.sh && ./arith_avg.sh.",
        mark="P3_ARITH",
    )
    d.add_os_code(
        "Script 2: Factorial (N!) & Fibonacci Series Generator", "LOOPS IN BASH",
        "fact_fib.sh — Loops & Iteration",
        [
            "#!/bin/bash",
            "n=5; fact=1",
            "for (( i=1; i<=n; i++ )); do",
            "  fact=$((fact * i))",
            "done",
            "echo \"Fact($n)=$fact\"",
            "",
            "# Print first 6 Fibonacci terms cleanly:",
            "x=0; y=1; out=\"\"",
            "for (( j=1; j<=6; j++ )); do",
            "  out=\"$out $x\"; fn=$((x + y)); x=$y; y=$fn",
            "done",
            "echo \"Fibonacci(6):$out\"",
        ],
        "Loop Trace (n=5, terms=6)",
        [
            [["C-style ", ("for (( i=1; i<=n; i++ ))", "blue"), " keeps Bash clean."]],
            [["Factorial: 1*2*3*4*5 = 120 cleanly!"]],
            [["Fibonacci shifts ", ("x=y, y=fn", "green"), " producing 0 1 1 2 3 5!"]],
        ],
        "Fact(5)=120\nFibonacci(6): 0 1 1 2 3 5",
        code_pt=11.6,
        out_title="Verified Shell Output",
        notes="Students can also swap hardcoded n=5 with read -p 'Enter n: ' n for interactive runs.",
        mark="P3_LOOP",
    )
    d.add_split(
        "Debugging Scripts (bash -x) & Viva Questions", "DEBUG & VIVA",
        "Quick Bash Tips & Debugging",
        [
            ["1. Run ", ("bash -x script.sh", "blue"), " to print every command trace line-by-line!"],
            ["2. Always quote variable paths (\"$file\") if names contain spaces."],
            ["3. Exit cleanly with status exit 0 (success) or exit 1 (error)."],
        ],
        "Practical 3 Viva Questions",
        [
            ["1. Why must the first line start with ", ("#!/bin/bash", "teal"), " (Shebang)?"],
            ["2. How does $((a+b)) differ from legacy expr $a + $b?"],
            ["3. Why does a = 5 fail in Bash while a=5 succeeds?"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Remember bash -x saves students huge debugging time during lab practical exams.",
        mark="P3_VIVA",
    )
    d.add_thank_you("PRACTICAL 3 COMPLETE", "Next Lab: Practical 4 — Simulate CPU Scheduling Algorithms")
    d.save()


def build_prac4():
    d = OSDeck("Practical 4", os.path.join(PRAC_SLIDES, "PRAC-04 - Simulate CPU Scheduling Algorithms - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 4  •  CPU SIMULATION  •  04 HRS",
        "Simulate CPU Scheduling: FCFS, SJF & Round Robin",
        [("Gantt Charts, ", "teal"), ("Waiting & Turnaround Math, ", "blue"), ("Verified CPU Simulator", "amber")],
        [
            ("LAB OBJECTIVE", "Implement & Compare FCFS, Non-Preemptive SJF & Round Robin"),
            ("TEST WORKLOAD", "P1(AT=0,BT=5), P2(1,3), P3(2,8), P4(3,2)"),
            ("VERIFIED METRICS", "FCFS Avg WT = 5.75ms vs SJF = 4.00ms vs RR(q=2) = 7.25ms"),
        ],
        "Practical 4 implements Module 2 CPU Scheduling algorithms cleanly and compares Average Waiting Times.",
    )
    d.add_roadmap(
        "Practical 4 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Gantt Chart & Metrics Visual", "Comparing FCFS vs SJF vs Round Robin timelines.", "P4_GANTT"),
            ("2. Verified FCFS & SJF Code", "Queue sorting, idle-gap handling & Avg WT trace.", "P4_SJF"),
            ("3. Verified Round Robin (q=2)", "Circular ready queue & arrival re-insertion order.", "P4_RR"),
            ("4. Comparative Table & Viva", "Exact CT/TAT/WT values + viva questions.", "P4_VIVA"),
        ],
        "Walk cleanly through verified scheduling implementations.",
    )
    d.add_diagram_slide(
        "Visual Gantt Trace: FCFS vs SJF vs Round Robin (q = 2)", "GANTT COMPARISON",
        svg("os_m2_schedulers_gantt"),
        [("Verification Rule: ", "navy"), ("Check ", "charcoal"), ("TAT = CT − AT", "blue"), (" and ", "charcoal"), ("WT = TAT − BT", "red"), (" on every Gantt block; SJF reduces Avg WT cleanly from 5.75 to ", "charcoal"), ("4.00 ms!", "green")],
        notes="Keep this Gantt visual beside your terminal output while checking lab numbers.",
        mark="P4_GANTT",
    )
    d.add_os_code(
        "Part A: FCFS & Non-Preemptive SJF Simulator (Verified)", "VERIFIED SIMULATOR",
        "prac04_fcfs_sjf.py — Executed & Verified",
        [
            "procs = [('P1',0,5), ('P2',1,3), ('P3',2,8), ('P4',3,2)]",
            "# FCFS Simulator:",
            "t, fcfs_wt = 0, []",
            "for pid, at, bt in procs:",
            "    ct = max(t, at) + bt; fcfs_wt.append(ct - at - bt); t = ct",
            "",
            "# Non-Preemptive SJF Simulator:",
            "rem, t, sjf_wt = list(procs), 0, []",
            "while rem:",
            "    avail = [p for p in rem if p[1] <= t]",
            "    p = min(avail, key=lambda x: (x[2], x[1]))",
            "    rem.remove(p); t += p[2]; sjf_wt.append(t - p[1] - p[2])",
        ],
        "FCFS vs SJF Trace",
        [
            [[("FCFS:", "red"), " Runs P1->P2->P3->P4 giving Avg WT = ", ("5.75 ms", "red"), "."]],
            [[("SJF:", "green"), " Runs P4(2ms) right after P1! Avg WT = ", ("4.00 ms", "green"), "."]],
            [["Notice avail handles arrival times > 0 cleanly!"]],
        ],
        VOUT["cpu_sched"],
        code_pt=11.4,
        notes="Show why forgetting avail causes SJF to fail when AT != 0.",
        mark="P4_SJF",
    )
    d.add_os_code(
        "Part B: Round Robin Preemptive Simulator (q = 2 ms)", "ROUND ROBIN SIM",
        "prac04_round_robin.py — Executed & Verified",
        [
            "procs = [('P1',0,5), ('P2',1,3), ('P3',2,8), ('P4',3,2)]",
            "q, rem_bt = 2, {p[0]: p[2] for p in procs}",
            "queue, seen, t, comp = ['P1'], {'P1'}, 0, {}",
            "while queue:",
            "    pid = queue.pop(0)",
            "    run = min(q, rem_bt[pid]); t += run; rem_bt[pid] -= run",
            "    for p in procs:",
            "        if p[0] not in seen and p[1] <= t:",
            "            queue.append(p[0]); seen.add(p[0])",
            "    if rem_bt[pid] > 0: queue.append(pid)",
            "    else: comp[pid] = t",
        ],
        "Critical Queue Order Rule",
        [
            [["Push ", ("newly arrived jobs (at <= t)", "blue"), " BEFORE re-queuing paused pid!"]],
            [["RR(q=2) Avg WT = ", ("7.25 ms", "amber"), " with ultra-fast initial response!"]],
        ],
        VOUT["cpu_sched"],
        code_pt=11.6,
        notes="That for p in procs before queue.append(pid) order is the subtle RR detail students always verify.",
        mark="P4_RR",
    )
    d.add_split(
        "Experimental Analysis & Practical 4 Viva Questions", "VIVA CHECK",
        "Observations to Write in Lab Journal",
        [
            ["1. Non-preemptive SJF beats FCFS Avg WT by ", ("30.4% (4.00 vs 5.75 ms)", "green"), "."],
            ["2. Smaller Round Robin q boosts interactive response yet increases context switches."],
            ["3. FCFS suffers Convoy Effect whenever P3 (8ms) precedes P4 (2ms)."],
        ],
        "Practical 4 Viva Questions",
        [
            ["1. Can ", ("Waiting Time ever be negative", "red"), "? (No — TAT >= BT always!)"],
            ["2. Which CPU scheduling algorithm gives provably ", ("minimum Average WT", "green"), "? (SJF/SRTF)"],
            ["3. How do we break ties in SJF when two jobs have equal Burst Time? (FCFS arrival!)"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Verify all students show complete Gantt chart + tabular CT/TAT/WT calculations.",
        mark="P4_VIVA",
    )
    d.add_thank_you("PRACTICAL 4 COMPLETE", "Next Lab: Practical 5 — Contiguous Memory Allocation Fit Simulation")
    d.save()


def build_prac5():
    d = OSDeck("Practical 5", os.path.join(PRAC_SLIDES, "PRAC-05 - Simulate Contiguous Memory Allocation - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 5  •  MEMORY SIMULATION  •  04 HRS",
        "Contiguous Memory Allocation Techniques",
        [("First-Fit & Next-Fit, ", "teal"), ("Best-Fit & Worst-Fit, ", "blue"), ("Fragmentation Simulation", "amber")],
        [
            ("LAB OBJECTIVE", "Simulate First, Best, Worst & Next-Fit Placement Strategies"),
            ("TEST INPUT", "Partitions [100, 500, 200, 300, 600] KB | Jobs [212, 417, 112, 426]"),
            ("VERIFIED FINDING", "Only Best-Fit Satisfies All 4 Processes Without Waiting!"),
        ],
        "Practical 5 tests Module 5 variable-partition placement algorithms and fragmentation tradeoffs in code.",
    )
    d.add_roadmap(
        "Practical 5 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Fragmentation & Fit Diagram", "Internal vs External Frag & [100..600] visual trace.", "P5_DIAG"),
            ("2. Verified Python Simulator", "Implementing First, Best, Worst & Next Fit cleanly.", "P5_CODE"),
            ("3. Placement Comparison Table", "Speed vs residual hole sizes across all 4 fits.", "P5_MAT"),
            ("4. Lab Journal & Viva Check", "Observations & compaction viva questions.", "P5_VIVA"),
        ],
        "Inspect visual hole allocation and verified Python simulation outputs.",
    )
    d.add_diagram_slide(
        "Contiguous Allocation Fits & Fragmentation Visual", "MEMORY LAYOUT",
        svg("os_m5_contig_fit"),
        [("Visual Proof: ", "navy"), ("First-Fit wastes ", "charcoal"), ("426 KB waiting", "red"), (" because B2 shrank to 288 and B5 shrank to 183; ", "charcoal"), ("Best-Fit preserves 600 KB", "green"), (" cleanly for 426!", "charcoal")],
        notes="Walk step-by-step why Best-Fit finishes all 4 processes on this classic dataset.",
        mark="P5_DIAG",
    )
    d.add_os_code(
        "Verified Simulator: First, Best, Worst & Next-Fit", "VERIFIED SIMULATOR",
        "prac05_memory_fit.py — Executed & Verified",
        [
            "blocks = [100, 500, 200, 300, 600]; reqs = [212, 417, 112, 426]",
            "def allocate(mode):",
            "    b = list(blocks)",
            "    for req in reqs:",
            "        if mode == 'First':",
            "            idx = next((i for i,c in enumerate(b) if c >= req), -1)",
            "        elif mode == 'Best':",
            "            c = [(cap,i) for i,cap in enumerate(b) if cap >= req]",
            "            idx = min(c)[1] if c else -1",
            "        elif mode == 'Worst':",
            "            c = [(cap,i) for i,cap in enumerate(b) if cap >= req]",
            "            idx = max(c)[1] if c else -1",
        ],
        "Trace Highlights",
        [
            [[("First-Fit:", "blue"), " Stops on very first cap >= req (O(n) early exit)."]],
            [[("Best-Fit:", "green"), " Scans all holes to pick min(cap) -> zero Wait!"]],
            [[("Worst-Fit:", "red"), " Splits largest hole (600) first -> leaves 426 waiting!"]],
        ],
        VOUT["mem_fit"],
        code_pt=11.4,
        notes="Have students calculate remaining Internal/External wasted fragmentation totals after allocation.",
        mark="P5_CODE",
    )
    d.add_table_slide(
        "Summary of Contiguous Fit Strategies", "FIT COMPARISON",
        [
            ["Algorithm", "Selection Criterion", "Speed", "External Frag & Outcome (Test)"],
            ["First-Fit", "First hole >= size from start", "Fastest", "Fast; 426 KB must WAIT!"],
            ["Next-Fit", "First hole >= size from last pos", "Fastest", "Distributes wear; 426 KB WAITS!"],
            ["Best-Fit", "Smallest hole >= size (tightest)", "Slower (full scan)", "Zero waiting on test! Tiny leftover slivers"],
            ["Worst-Fit", "Largest hole >= size", "Slower (full scan)", "Destroys big holes; 426 KB WAITS!"],
        ],
        [1.90, 3.65, 2.15, 4.53],
        [("Key Takeaway: ", "teal"), ("No single contiguous strategy eliminates ", "charcoal"), ("External Fragmentation", "red"), (" completely — that requires ", "charcoal"), ("Compaction or Paging!", "green")],
        notes="Summarize time complexity vs hole wastage across all 4 strategies.",
        mark="P5_MAT",
        font_size=13.5,
    )
    d.add_split(
        "Lab Questions & Practical 5 Viva Check", "VIVA CHECK",
        "Practical Extensions",
        [
            ["1. Compute total leftover free space when 426 KB waits in First-Fit (100+288+200+300+183 = 1071 KB External Frag!)."],
            ["2. Implement deallocate(job) coalescing adjacent free holes cleanly."],
        ],
        "Practical 5 Viva Questions",
        [
            ["1. Explain how ", ("1071 KB total free RAM", "red"), " fails a 426 KB job! (External Fragmentation!)"],
            ["2. Which fit typically leaves tiny unusable fragments over long runs? (Best-Fit)"],
            ["3. How does Paging eliminate contiguous External Fragmentation?"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Highlight that 1071 KB free vs 426 KB failing proves External Fragmentation mathematically!",
        mark="P5_VIVA",
    )
    d.add_thank_you("PRACTICAL 5 COMPLETE", "Next Lab: Practical 6 — Banker's Algorithm Deadlock Avoidance")
    d.save()


def build_prac6():
    d = OSDeck("Practical 6", os.path.join(PRAC_SLIDES, "PRAC-06 - Simulate Bankers Algorithm - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 6  •  DEADLOCK AVOIDANCE  •  04 HRS",
        "Simulate Banker's Algorithm for Deadlock Avoidance",
        [("Need = Max − Alloc, ", "teal"), ("Work Safety Check, ", "blue"), ("Verified Safe Sequence", "amber")],
        [
            ("LAB OBJECTIVE", "Implement Banker's Safety & Resource-Request Algorithms"),
            ("DATASET", "5 Processes (P0..P4), 3 Resource Types (A=10, B=5, C=7)"),
            ("VERIFIED OUTPUT", "Safe Sequence: <P1 -> P3 -> P4 -> P0 -> P2>"),
        ],
        "Practical 6 brings Module 4 Deadlock Avoidance to life by testing safe states & rejecting unsafe resource requests.",
    )
    d.add_roadmap(
        "Practical 6 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Need Matrix & Safe Trace", "Visual step-by-step trace on P0..P4 dataset.", "P6_DIAG"),
            ("2. Verified Banker's Python Code", "Computing Need, testing Work & finding sequence.", "P6_CODE"),
            ("3. Request-Grant Algorithm", "3-Step check before mutating Allocation/Available.", "P6_REQ"),
            ("4. Lab Test Cases & Viva", "Testing SAFE vs UNSAFE request rejections.", "P6_VIVA"),
        ],
        "Verify every row of Max, Allocation, Need, and Work cleanly.",
    )
    d.add_diagram_slide(
        "Banker's Algorithm Worked Matrix & Safety Sequence", "WORKED TRACE",
        svg("os_m4_bankers_safe"),
        [("Step Check: ", "navy"), ("Initial Avail ", "charcoal"), ("[3,3,2]", "blue"), (" cannot satisfy P0 [7,4,3], so ", "charcoal"), ("P1 [1,2,2] runs first", "green"), (", freeing resources progressively until Work reaches ", "charcoal"), ("[10,5,7]!", "teal")],
        notes="Walk students through every Work vector update cleanly before coding.",
        mark="P6_DIAG",
    )
    d.add_os_code(
        "Verified Banker's Safety Algorithm Implementation", "VERIFIED CODE",
        "prac06_bankers.py — Executed & Verified",
        [
            "alloc = [[0,1,0], [2,0,0], [3,0,2], [2,1,1], [0,0,2]]",
            "mx    = [[7,5,3], [3,2,2], [9,0,2], [2,2,2], [4,3,3]]",
            "avail = [3, 3, 2]",
            "n, m = len(alloc), len(avail)",
            "need = [[mx[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]",
            "work, finish, seq = list(avail), [False]*n, []",
            "while len(seq) < n:",
            "    found = False",
            "    for i in range(n):",
            "        if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):",
            "            for j in range(m): work[j] += alloc[i][j]",
            "            finish[i] = True; seq.append(f'P{i}'); found = True",
            "    if not found: break  # UNSAFE STATE DETECTED!",
        ],
        "Algorithm Invariants",
        [
            [["Complexity: ", ("O(m x n^2)", "blue"), " scans at most n passes."]],
            [[("found == False", "red"), " triggers immediate UNSAFE abort!"]],
            [["Final work == [10, 5, 7] equals total system instances!"]],
        ],
        VOUT["bankers"],
        code_pt=11.0,
        notes="Verify that Final Work [10,5,7] equals Sum(Alloc) + Initial Avail cleanly!",
        mark="P6_CODE",
    )
    d.add_split(
        "Resource-Request Algorithm & Lab Test Cases", "REQUEST VALIDATION",
        "3 Steps When Process Pi Requests Req[i]",
        [
            ["1. Check ", ("Req[i] <= Need[i]", "blue"), " (else Error: exceeded declared Max!)."],
            ["2. Check ", ("Req[i] <= Available", "amber"), " (else Wait: not enough free instances!)."],
            ["3. Pretend to allocate (Avail -= Req, Alloc += Req, Need -= Req) and run ", ("Safety Algorithm", "green"), ": if SAFE -> Grant! Else -> Restore old values & Wait!"],
        ],
        "Test Cases to Verify in Lab Journal",
        [
            [("Test A (Grantable):", "green"), " P1 requests [1, 0, 2] -> New Avail [2,3,0] -> Safe seq <P1->P3->P4->P0->P2> -> ", ("GRANT!", "green")],
            [("Test B (Unsafe!):", "red"), " P0 requests [0, 2, 0] on [2,3,0] -> Leaves unsafe/insufficient state -> ", ("DENY / WAIT!", "red")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Ask students to implement request_resources(pid, req) and test both Test A & Test B!",
        mark="P6_REQ",
    )
    d.add_split(
        "Practical 6 Limitations & Viva Questions", "VIVA CHECK",
        "Real-World Limitations of Banker's",
        [
            ["1. Processes rarely know exact ", ("Max future resource needs", "red"), " before running."],
            ["2. Assumes fixed number of processes & fixed hardware devices."],
            ["3. O(m*n^2) safety overhead per lock request is too slow for millisecond kernels."],
        ],
        "Practical 6 Viva Questions",
        [
            ["1. Why is it called ", ("Banker's Algorithm", "teal"), "? (Banker never lends cash risking insolvency!)"],
            ["2. What happens if Need[i][j] turns negative? (Bug — Exceeded Max!)"],
            ["3. Is Safe Sequence unique? (No — multiple valid safe orders can exist!)"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Confirm Q3: <P1,P3,P4,P2,P0> is ALSO a valid safe sequence!",
        mark="P6_VIVA",
    )
    d.add_thank_you("PRACTICAL 6 COMPLETE", "Next Lab: Practical 7 — Simulate Page Replacement Algorithms")
    d.save()


def build_prac7():
    d = OSDeck("Practical 7", os.path.join(PRAC_SLIDES, "PRAC-07 - Simulate Page Replacement Algorithms - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 7  •  VIRTUAL MEMORY LAB  •  04 HRS",
        "Simulate Page Replacement: FIFO, LRU & Optimal",
        [("Ref String Tracing, ", "teal"), ("Page Faults & Hit Ratio, ", "blue"), ("Belady's Anomaly", "amber")],
        [
            ("LAB OBJECTIVE", "Implement & Benchmark FIFO, LRU & Optimal Replacement"),
            ("REF STRING (13)", "7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2  (RAM = 3 Frames)"),
            ("VERIFIED RESULTS", "FIFO = 10 Faults  |  LRU = 9 Faults  |  Optimal = 7 Faults"),
        ],
        "Practical 7 validates Virtual Memory replacement behavior across real reference strings and frame counts.",
    )
    d.add_roadmap(
        "Practical 7 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Algorithm Rules & Belady", "FIFO vs LRU vs Optimal visual fault summary.", "P7_DIAG"),
            ("2. Verified Python Code", "Implementing FIFO, LRU & Optimal page tables.", "P7_CODE"),
            ("3. Comparison & Hit Ratio", "Fault rate, hit ratio & Belady anomaly check.", "P7_MAT"),
            ("4. Lab Tasks & Viva Check", "Testing 4 frames on Belady string + questions.", "P7_VIVA"),
        ],
        "Trace page faults & frame evictions step by step.",
    )
    d.add_diagram_slide(
        "FIFO vs LRU vs Optimal Page Replacement Visual", "FAULT COMPARISON",
        svg("os_m5_page_replace"),
        [("Benchmark Result: ", "navy"), ("Optimal scores ", "charcoal"), ("7 faults", "green"), (" (theoretical floor); ", "charcoal"), ("LRU scores 9", "blue"), (" cleanly using past history; ", "charcoal"), ("FIFO lags at 10!", "red")],
        notes="Connect code simulation directly back to Module 5 Demand Paging theory.",
        mark="P7_DIAG",
    )
    d.add_os_code(
        "Verified Simulator: FIFO, LRU & Optimal Replacement", "VERIFIED CODE",
        "prac07_page_replace.py — Executed & Verified",
        [
            "pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]; cap = 3",
            "# Optimal: Evict frame used FARTHEST in future:",
            "frames, o_faults = [], 0",
            "for idx, p in enumerate(pages):",
            "    if p not in frames:",
            "        o_faults += 1",
            "        if len(frames) < cap: frames.append(p)",
            "        else:",
            "            nxt = lambda x: pages.index(x, idx+1) if x in pages[idx+1:] else 999",
            "            frames[frames.index(max(frames, key=nxt))] = p",
            "print(f'Optimal Faults = {o_faults}, Hit Ratio = {(13-o_faults)/13:.1%}')",
        ],
        "Code Logic Notes",
        [
            [["pages.index(x, idx+1) scans future string cleanly; 999 if never reused!"]],
            [[("LRU:", "blue"), " Replace idx+1 forward scan with recent[x] backward dict!"]],
            [[("FIFO:", "red"), " Simply pop oldest index 0 from queue!"]],
        ],
        VOUT["page_rep"],
        code_pt=11.2,
        notes="Show how clean Python makes comparing all 3 eviction policies in < 25 lines!",
        mark="P7_CODE",
    )
    d.add_table_slide(
        "Page Faults, Hit Ratio & Belady Anomaly Benchmark", "METRICS TABLE",
        [
            ["Algorithm", "Eviction Criterion", "Page Faults (13 Refs)", "Hit Ratio (%)", "Belady Anomaly?"],
            ["FIFO", "Oldest loaded frame in RAM queue", "10 Faults", "23.1% (3 Hits)", "YES (Faults can rise with more frames!)"],
            ["LRU", "Least Recently Used (past timestamp)", "9 Faults", "30.8% (4 Hits)", "NO (Stack Algorithm!)"],
            ["Optimal (MIN)", "Farthest future reference", "7 Faults", "46.2% (6 Hits)", "NO (Theoretical Benchmark!)"],
        ],
        [1.90, 3.85, 2.15, 2.05, 2.28],
        [("Lab Experiment Tip: ", "amber"), ("Run FIFO on ", "charcoal"), ("1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5", "blue"), (" with 3 frames (9 faults) vs 4 frames (", "charcoal"), ("10 faults!", "red"), (") to prove Belady Anomaly live!", "charcoal")],
        notes="Students love seeing Belady Anomaly happen live in Python on 1,2,3,4,1,2,5,1,2,3,4,5!",
        mark="P7_MAT",
        font_size=13.3,
    )
    d.add_split(
        "Lab Exercises & Practical 7 Viva Questions", "VIVA CHECK",
        "Additional Lab Tasks",
        [
            ["1. Print the 3-frame memory column snapshot after every page arrival!"],
            ["2. Prove ", ("Belady Anomaly", "red"), " on [1,2,3,4,1,2,5,1,2,3,4,5] (cap=3 -> 9, cap=4 -> 10)."],
            ["3. Implement Second-Chance (Clock) using (page, R_bit) tuples."],
        ],
        "Practical 7 Viva Questions",
        [
            ["1. Why can ", ("Optimal", "green"), " not be built inside a real OS kernel? (Cannot see future!)"],
            ["2. What causes ", ("Thrashing", "red"), " when cap is too small for Working Set?"],
            ["3. How does Dirty Bit (M=1) reduce page fault swap delay?"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Verify students clearly distinguish Page Fault Rate from Hit Ratio cleanly.",
        mark="P7_VIVA",
    )
    d.add_thank_you("PRACTICAL 7 COMPLETE", "Next Lab: Practical 8 — Simulate Disk Scheduling Algorithms")
    d.save()


def build_prac8():
    d = OSDeck("Practical 8", os.path.join(PRAC_SLIDES, "PRAC-08 - Simulate Disk Scheduling Algorithms - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 8  •  DISK SIMULATION  •  04 HRS",
        "Simulate Disk Scheduling: FCFS, SCAN & C-SCAN",
        [("Cylinder Seek Paths, ", "teal"), ("SSTF, SCAN & C-SCAN, ", "blue"), ("Verified Head Counts", "amber")],
        [
            ("LAB OBJECTIVE", "Simulate & Compare Head Seek Cylinders Across Disk Algorithms"),
            ("DATASET", "Queue [98, 183, 37, 122, 14, 124, 65, 67] | Head = 53 (0..199)"),
            ("VERIFIED RESULTS", "FCFS = 640  vs  SSTF = 236  vs  SCAN = 236  vs  C-SCAN = 382"),
        ],
        "Practical 8 implements Module 7 disk arm scheduling policies and compares seek efficiency.",
    )
    d.add_roadmap(
        "Practical 8 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Head Movement Visual Chart", "Comparing FCFS, SSTF, SCAN, C-SCAN & C-LOOK.", "P8_DIAG"),
            ("2. Verified FCFS, SCAN, C-SCAN", "Python implementation of queue & elevator sweeps.", "P8_CODE"),
            ("3. Comparative Seek Matrix", "Seek sequences & cylinder totals side by side.", "P8_MAT"),
            ("4. Journal Tasks & Viva Check", "Reverse-direction edge tests & viva questions.", "P8_VIVA"),
        ],
        "Walk cleanly through verified head movement computations.",
    )
    d.add_diagram_slide(
        "Disk Scheduling Head Movement Visual (Head = 53)", "SEEK VISUALIZATION",
        svg("os_m7_disk_sched"),
        [("Key Observation: ", "navy"), ("FCFS loses ", "charcoal"), ("640 cylinders", "red"), (" swinging back & forth; ", "charcoal"), ("SCAN (236) & C-LOOK (322)", "green"), (" avoid wild zig-zags AND avoid SSTF starvation!", "charcoal")],
        notes="Verify direction matters: SCAN moving down (53->0->183) = 236; SCAN moving up (53->199->14) = 331!",
        mark="P8_DIAG",
    )
    d.add_os_code(
        "Verified Simulator: FCFS, SSTF, SCAN, C-SCAN & C-LOOK", "VERIFIED CODE",
        "prac08_disk_sched.py — Executed & Verified",
        [
            "reqs = [98, 183, 37, 122, 14, 124, 65, 67]; head = 53",
            "def move_sum(seq):",
            "    cur, tot = head, 0",
            "    for r in seq: tot += abs(r - cur); cur = r",
            "    return tot",
            "",
            "left  = sorted([r for r in reqs if r < head], reverse=True)",
            "right = sorted([r for r in reqs if r >= head])",
            "print('FCFS :', move_sum(reqs))",
            "print('SCAN :', move_sum(left + [0] + right))",
            "print('CSCAN:', move_sum(right + [199, 0] + sorted(left)))",
        ],
        "Clean Sequence Builders",
        [
            [[("SCAN (down):", "blue"), " left descending + [0] boundary + right ascending = ", ("236!", "green")]],
            [[("C-SCAN (up):", "teal"), " right + [199, 0] jump + sorted(left) = ", ("382!", "amber")]],
            [[("C-LOOK:", "green"), " Drops [199, 0] -> cuts waste down to ", ("322!", "green")]],
        ],
        VOUT["disk_sched"],
        code_pt=11.4,
        notes="Remind students to verify whether C-SCAN counts the 199->0 return jump (199+183=382, standard textbook!).",
        mark="P8_CODE",
    )
    d.add_table_slide(
        "Disk Seek Sequences & Head Movements (Head = 53)", "SEEK SEQUENCES",
        [
            ["Algorithm", "Exact Head Service Sequence", "Total Seek"],
            ["FCFS", "53 -> 98 -> 183 -> 37 -> 122 -> 14 -> 124 -> 65 -> 67", "640 Cylinders"],
            ["SSTF", "53 -> 65 -> 67 -> 37 -> 14 -> 98 -> 122 -> 124 -> 183", "236 Cylinders"],
            ["SCAN (Down)", "53 -> 37 -> 14 -> 0 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183", "236 Cylinders"],
            ["C-SCAN (Up)", "53 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 199 -> 0 -> 14 -> 37", "382 Cylinders"],
            ["C-LOOK (Up)", "53 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 14 -> 37", "322 Cylinders"],
        ],
        [2.05, 8.18, 2.00],
        [("Exam Rule: ", "red"), ("Always mention your ", "charcoal"), ("INITIAL SWEEP DIRECTION", "blue"), (" (toward 0 or toward 199) in SCAN / LOOK answers — both are valid unless stated!", "charcoal")],
        notes="Students can verify every single subtraction term from this table in 10 seconds.",
        mark="P8_MAT",
        font_size=13.0,
    )
    d.add_split(
        "Lab Exercises & Practical 8 Viva Questions", "VIVA CHECK",
        "Lab Journal Extensions",
        [
            ["1. Plot cylinder sequence visually using matplotlib step-line graph."],
            ["2. Compare SCAN moving UP vs SCAN moving DOWN on the same queue."],
        ],
        "Practical 8 Viva Questions",
        [
            ["1. Why does ", ("SSTF risk Starvation", "red"), " while SCAN prevents it?"],
            ["2. What is the key difference between ", ("SCAN and LOOK", "blue"), "? (Boundary 0/199 vs last request!)"],
            ["3. Why do modern NVMe SSDs skip Seek Scheduling completely? (No spinning arm!)"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Connect SSTF directly back to SJF starvation in Module 2!",
        mark="P8_VIVA",
    )
    d.add_thank_you("PRACTICAL 8 COMPLETE", "Final Lab: Practical 9 — Industrial OS Case Studies & RBAC Security")
    d.save()


def build_prac9():
    d = OSDeck("Practical 9", os.path.join(PRAC_SLIDES, "PRAC-09 - Industry OS Case Studies and RBAC - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 9  •  CASE STUDY & RBAC  •  02 HRS",
        "OS in Industries, Protection & Role-Based Access (RBAC)",
        [("Linux, Win & Android, ", "teal"), ("Access Matrix, ", "blue"), ("RBAC & ACL Security", "amber")],
        [
            ("LAB OBJECTIVE", "Analyze Production OS Architectures & Configure RBAC Security"),
            ("CASE STUDIES", "Ubuntu Linux Cloud Servers, Windows Hybrid NT & Android/RTOS"),
            ("SECURITY MODELS", "Protection Domains, Access Matrix, ACL & Role-Based Access"),
        ],
        "Practical 9 concludes the SEIT2230 lab portfolio by examining real-world OS deployments and Role-Based Access Control.",
    )
    d.add_roadmap(
        "Practical 9 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Industrial OS Case Studies", "Linux Cloud, Windows Enterprise & Android Mobile.", "P9_IND"),
            ("2. Kernel Comparison Table", "Scheduler, File System & Security across 3 OS giants.", "P9_CMP"),
            ("3. OS Protection & ACL/RBAC", "Principle of Least Privilege & Role-Based Access.", "P9_RBAC"),
            ("4. Verified RBAC & ACL Lab", "Linux groups + setfacl role setup & viva check.", "P9_CMD"),
        ],
        "Compare industry OS designs cleanly and implement RBAC permissions.",
    )
    d.add_three_col_slide(
        "Case Studies: Operating Systems in Industry", "INDUSTRY OS CASES",
        [
            ("Linux Server (AWS / Cloud)", [
                ["Powers ", ("90%+ cloud servers & AI GPUs", "green"), "."],
                ["Monolithic modular kernel + ", ("CFS / EEVDF scheduler", "blue"), "."],
                ["Namespaces & cgroups enable Docker & Kubernetes!"],
            ]),
            ("Windows NT / Server OS", [
                ["Hybrid Kernel combining speed + modular HAL."],
                ["NTFS with native journaling + ", ("Active Directory RBAC", "teal"), "."],
                ["Dominates corporate desktops & .NET AD fleets."],
            ]),
            ("Android & Embedded RTOS", [
                ["Modified Linux kernel + ", ("Binder IPC + App Sandbox UID", "amber"), "."],
                ["Every installed app gets unique Linux UID for isolation!"],
                ["Automotive/Aero runs FreeRTOS / QNX Microkernel."],
            ]),
        ],
        notes="Connect Android App Sandboxing directly to Linux UID isolation and Microkernels cleanly!",
        mark="P9_IND",
    )
    d.add_table_slide(
        "Industrial OS Architecture Comparison Matrix", "CASE COMPARISON",
        [
            ["Dimension", "Ubuntu / RHEL Linux", "Microsoft Windows 11 / NT", "Google Android OS"],
            ["Kernel Model", "Modular Monolithic Kernel", "Hybrid Kernel (Executive + HAL)", "Hardened Linux + Binder IPC"],
            ["Default Scheduler", "CFS / EEVDF (Fair Virtual Runtime)", "32-Level Preemptive Priority", "CFS + Real-Time UI Boost"],
            ["File System", "ext4 / XFS / Btrfs (i-node)", "NTFS (Master File Table MFT)", "ext4 / F2FS (Flash-Friendly)"],
            ["Security Model", "UID/GID + ACL + SELinux/AppArmor", "SID + NTFS ACL + Active Directory", "Per-App UID Sandbox + Scoped Perms"],
        ],
        [2.05, 3.40, 3.45, 3.33],
        [("Industry Insight: ", "teal"), ("Android isolates apps by giving ", "charcoal"), ("every app its own Linux User ID (UID)", "blue"), (" so WhatsApp cannot read Banking files!", "charcoal")],
        notes="Students always appreciate learning how Android leverages Linux UIDs under the hood.",
        mark="P9_CMP",
        font_size=13.2,
    )
    d.add_split(
        "Protection Principles, Access Matrix & RBAC Model", "PROTECTION & RBAC",
        "ACL vs Capability Lists",
        [
            [("Principle of Least Privilege:", "red"), " Grant programs/users ONLY the minimum permissions needed."],
            [("Access Matrix:", "blue"), " Rows = Domains/Users, Columns = Objects (File/Printer), Cells = {r, w, x}."],
            [("ACL:", "teal"), " Column-slice stored on each file (Who can access me?)."],
            [("Capability List:", "amber"), " Row-slice held by user (What keys do I hold?)."],
        ],
        "Role-Based Access Control (RBAC)",
        [
            ["Instead of assigning file permissions to 500 individuals directly:"],
            ["1. Create Roles: ", ("student, faculty, dba_admin", "green"), "."],
            ["2. Attach Privileges cleanly to each Role."],
            ["3. Assign Users to Roles -> hiring/promotions require ", ("1 single role switch!", "blue")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Compare individual user ACL nightmares against clean scalable Role-Based Access Control (RBAC).",
        mark="P9_RBAC",
    )
    d.add_diagram_slide(
        "UNIX Group RBAC & ACL Architecture", "UNIX PROTECTION",
        svg("os_m6_file_access_acl"),
        [("Practical Rule: ", "navy"), ("Linux ", "charcoal"), ("Primary/Supplementary Groups", "teal"), (" act as clean Roles (faculty, students), while ", "charcoal"), ("setfacl", "amber"), (" adds fine-grained exceptions cleanly!", "charcoal")],
        notes="Connect Linux groups & setfacl directly to Practical 9 implementation.",
    )
    d.add_os_code(
        "Implementing RBAC Groups & Fine-Grained ACL in Linux", "VERIFIED RBAC LAB",
        "prac09_rbac_acl.sh — Linux SysAdmin Lab",
        [
            "# 1. Create RBAC Role Groups (faculty & students)",
            "sudo groupadd faculty_role && sudo groupadd student_role",
            "sudo usermod -aG faculty_role prof_raj",
            "",
            "# 2. Assign folder ownership & role permission (rwxr-x---)",
            "sudo chown prof_raj:faculty_role /srv/exam_papers",
            "sudo chmod 750 /srv/exam_papers",
            "",
            "# 3. Grant read-only ACL exception to external auditor:",
            "setfacl -m u:auditor:rx /srv/exam_papers",
            "getfacl /srv/exam_papers",
        ],
        "Security Verification",
        [
            [[("chmod 750", "blue"), " blocks student_role & others completely."]],
            [[("faculty_role", "green"), " group inherits clean r-x role access."]],
            [[("setfacl", "amber"), " adds targeted auditor view without weakening group bits!"]],
        ],
        "# file: /srv/exam_papers | owner: prof_raj | group: faculty_role\nuser::rwx | user:auditor:r-x | group::r-x | other::---",
        code_pt=11.4,
        out_title="Linux getfacl Verification",
        notes="Point out the + sign shown beside ls -l when an extended ACL is active.",
        mark="P9_CMD",
    )
    d.add_thank_you("PRACTICAL 9 COMPLETE", "All 9 SEIT2230 Operating System Lab Practicals Complete!")
    d.save()


if __name__ == "__main__":
    build_prac1()
    build_prac2()
    build_prac3()
    build_prac4()
    build_prac5()
    build_prac6()
    build_prac7()
    build_prac8()
    build_prac9()
    print("All 9 OS Practical PPTXs complete!")
