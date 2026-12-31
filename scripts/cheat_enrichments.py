"""
High-Yield Revision Enrichments (Definitions, Worked Examples, Full Forms & Extra Comparisons)
for all 16 BPSC TRE 4.0 Cheat Books so every file fills 5-8 dense A4 pages cleanly without sparse white gaps.
"""
from __future__ import annotations

from bpsc_cheat_engine import card, codeblk, pb, pcluster

ENRICH_SPECS: dict[str, list[tuple[str, str, str, str]]] = {
    "prog_oop": [
        ("X1. Important Definitions & Cross-Language Quick Examples", "X1. Defs & Ex", "MIMP",
         card("7.1 Must-Know C, C++, Java & Python Definitions + Live Worked Examples", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Simple Student-Friendly Definitions</h3><ul class='pts'>"
              f"<li><b>l-value vs r-value (`PYQ`):</b> `l-value` identifies a mutable RAM location (`x = 5`), whereas `r-value` is a temporary literal/expression (`5` cannot be on LHS!).</li>"
              f"<li><b>Function Prototype (`C`):</b> Declares return &amp; param types upfront so compiler checks calls before body appears.</li>"
              f"<li><b>Message Passing (`OOP`):</b> Invoking `acc.deposit(500)` asks an object cleanly to run its encapsulated method.</li>"
              f"<li><b>Iterator &amp; Decorator (`Python/STL`):</b> Iterator traverses containers via `begin()/end()` or `next()`; Python `@abstractmethod` locks abstract contract.</li></ul></div>"
              f"<div class='box box-teal'><h3>Worked File &amp; OOP Code Checks</h3>"
              f"{codeblk('''import pickle
with open(\"data.dat\", \"wb\") as f:
    pickle.dump([10, 20, 30], f)  # Serialize binary list
with open(\"data.dat\", \"rb\") as f:
    f.seek(0, 0); print(f.tell(), pickle.load(f))''', '0 [10, 20, 30]', 'Python')}</div></div>"
              f"<table><tr><th>Comparison Pair</th><th>C / Procedural / Value</th><th>C++ / Java / Python / Ref</th><th>Priority</th></tr>"
              f"<tr><td><b>Overload vs Override</b></td><td>Same name, diff params (Compile-Time)</td><td>Same signature + `virtual` (Runtime `vtable`)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Abstract vs Interface</b></td><td>Abstract class can hold fields + constructors</td><td>Java `interface`: contract allowing multiple `implements`</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>`static` vs `auto` (C)</b></td><td>`auto`: Stack garbage, dies on return</td><td>`static`: BSS `0`, persists across ALL function calls!</td><td>{pcluster()}</td></tr></table>",
              sub="l-value/r-value, Prototype, File seek/pickle & Key Comparisons")),
        ("X2. Cross-Language Matrix & Debug Checklist", "X2. All-4 Matrix", "IMP",
         card("7.2 Master 4-Language Comparison Matrix (C vs C++ vs Java vs Python)", "MIMP",
              f"<table><tr><th>Feature</th><th>C (`1972`)</th><th>C++ (`1979`)</th><th>Java (`1995`)</th><th>Python (`1991`)</th></tr>"
              f"<tr><td><b>Compilation / Run</b></td><td>Compiled native `.exe`</td><td>Compiled native `.exe`</td><td>`javac` -&gt; `.class` Bytecode -&gt; JVM</td><td>Interpreted bytecode (`.pyc`)</td></tr>"
              f"<tr><td><b>Memory Management</b></td><td>Manual `malloc/free`</td><td>`new/delete[]` + Dtors</td><td>Automatic Garbage Collector</td><td>Ref Count + Cyclic GC (`with`)</td></tr>"
              f"<tr><td><b>OOP &amp; Multi-Inherit</b></td><td>No Classes (`struct`)</td><td>Multiple + `virtual` Base</td><td>1 `extends` + N `implements`</td><td>Multiple + `C3 MRO (mro())`</td></tr>"
              f"<tr><td><b>Strings &amp; Pointers</b></td><td>`char[] + \\0` · Full ptrs</td><td>`std::string` · Ptrs &amp; `&amp;ref`</td><td>Immutable `String` · No raw ptr</td><td>Immutable `str` · Dynamic refs</td></tr></table>"
              f"<div class='tip-box'><b>Debug Quick Rule:</b> Syntax Error -&gt; fix semicolons/colons/indent; Linker Error -&gt; check missing header library (`-lm`); Runtime -&gt; guard `ptr != NULL`, denominator `!= 0`, list bounds; Logical Error -&gt; trace variable table line-by-line!</div>",
              sub="Side-by-Side Execution, Memory, Inheritance & String Rules")),
    ],
    "os": [
        ("X1. Worked Scheduling, Bankers & Page Replacement Traces", "X1. Traces", "MIMP",
         card("7.1 Step-by-Step Numerical Traces (Banker, LRU Page Faults & Disk Seek)", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-blue'><h3>Worked LRU vs FIFO Page Faults (`3 Frames`)</h3>"
              f"<p style='margin:1px 0'>Ref string: `1, 2, 3, 4, 1, 2` (3 empty frames -&gt; 1st 3 miss).</p>"
              f"<ul class='pts'><li><b>FIFO:</b> `[1,2,3]`(3F) -&gt; `4` evicts oldest `1` `[4,2,3]`(4F) -&gt; `1` evicts `2` `[4,1,3]`(5F) -&gt; `2` evicts `3` `[4,1,2]` = <b>`6` Faults</b>!</li>"
              f"<li><b>LRU:</b> Tracks least recently used timestamp cleanly minimizing repeated hits!</li></ul></div>"
              f"<div class='box box-amber'><h3>Worked Disk SCAN vs FCFS (`Start Head = 50`)</h3>"
              f"<p style='margin:1px 0'>Queue on `0..199`: `[95, 180, 34, 119]`, moving UP first.</p>"
              f"<ul class='pts'><li><b>FCFS:</b> `|50-95|+|95-180|+|180-34|+|34-119| = 45+85+146+85 = 361` tracks.</li>"
              f"<li><b>SCAN (to end 199):</b> `50-&gt;95-&gt;119-&gt;180-&gt;199-&gt;34` = `(199-50)+(199-34) = 149+165 = 314` (`LOOK` skips 199 -> `276`!).</li></ul></div></div>",
              sub="FIFO Fault Trace, Disk FCFS vs SCAN vs LOOK Seek Count & Formulas")),
        ("X2. UNIX Commands, IPC, Thrashing & Master Formula Card", "X2. UNIX & Formula", "IMP",
         card("7.2 Inter-Process Communication, Protection & Master OS Equations", "IMP",
              f"<table><tr><th>OS Subsystem</th><th>Key Mechanism / Command</th><th>Concise Exam Fact</th><th>Priority</th></tr>"
              f"<tr><td><b>IPC Channels</b></td><td><b>Pipes</b> (`unidirectional parent-child`), Shared Memory (`fastest!`), Msg Queue</td><td>Shared Memory needs Mutex/Semaphore sync (`Zero kernel copy after attach`)</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>UNIX Commands</b></td><td>`ls, chmod 755` (`r=4,w=2,x=1`), `ps, kill -9, grep, fork(), exec()`</td><td>`exec()` replaces current memory image WITHOUT changing PID!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>RAID Levels</b></td><td>RAID 0 (`Stripe`), <b>RAID 1 (`Mirror`)</b>, RAID 5 (`Parity`)</td><td>RAID 0 = zero fault tolerance; RAID 1 = 100% redundancy; RAID 5 min `3` disks!</td><td>{pb('IMP')}</td></tr></table>"
              f"<div class='fml-box'>Master OS Math: `Processes(n fork) = 2^n` | `TAT = CT - AT` | `WT = TAT - BT` | `Safe Res = k*(m-1)+1` | `PTE Size * Pages`</div>",
              sub="Pipes/Shared Memory, chmod Bits, exec() PID & RAID 0/1/5")),
    ],
    "cn": [
        ("X1. Worked Subnetting, CRC Division & TCP Congestion Trace", "X1. Subnet & CRC", "MIMP",
         card("8.1 Worked IPv4 Subnetting, CRC Modulo-2 Check & Sliding Window Math", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Worked Subnetting Problem (`192.168.10.0/26`)</h3><ul class='pts'>"
              f"<li><b>Subnet Mask:</b> 26 ones -&gt; `255.255.255.192`. Block size = `256 - 192 = 64`!</li>"
              f"<li><b>4 Subnets:</b> `.0–.63`, `.64–.127`, `.128–.191`, `.192–.255`.</li>"
              f"<li><b>Usable Host Range (`Subnet 2`):</b> `.65` to `.126` (`Network=.64, Broadcast=.127`)!</li></ul></div>"
              f"<div class='box box-teal'><h3>TCP Congestion Phases (`Slow Start vs CA`)</h3><ul class='pts'>"
              f"<li><b>Slow Start:</b> `cwnd` starts `1 MSS` &amp; <b>DOUBLES every RTT</b> (`1, 2, 4, 8...`) up to `ssthresh`!</li>"
              f"<li><b>Congestion Avoidance (`AIMD`):</b> Grows linearly `+1 MSS/RTT`.</li>"
              f"<li><b>Timeout vs 3-Dup-ACK:</b> Timeout drops `cwnd = 1`; Fast Retransmit halves `cwnd = ssthresh` (`TCP Reno`)!</li></ul></div></div>",
              sub="Subnet Block Size 256-Mask, Network/Broadcast & TCP Slow Start/AIMD")),
        ("X2. Transmission Media, Switching & Multiplexing Quick Summary", "X2. Media & Switch", "IMP",
         card("8.2 Guided/Unguided Media, Circuit vs Packet Switching & TDM/FDM/WDM", "IMP",
              f"<table><tr><th>Topic</th><th>Type / Variant</th><th>Technical Explanation &amp; Key Distinction</th><th>Priority</th></tr>"
              f"<tr><td><b>Guided Media</b></td><td>UTP (`Cat6`), Coax, <b>Optical Fiber (`TIR`)</b></td><td>Fiber ignores EMI lightning, lowest attenuation &amp; spans Tbps via Total Internal Reflection!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Switching (`PYQ`)</b></td><td><b>Circuit</b> (dedicated path) vs <b>Packet</b> (Store-&amp;-Forward)</td><td>Telephone PSTN = Circuit (`fixed delay`); Internet = Packet (`statistical sharing`)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Multiplexing</b></td><td><b>FDM</b> (Analog freq) · <b>WDM</b> (Fiber light) · <b>TDM</b> (Digital time slots)</td><td>CDMA separates users orthogonally via unique spreading chip codes!</td><td>{pb('IMP')}</td></tr></table>",
              sub="Fiber TIR, PSTN Circuit vs Internet Packet Switching & FDM/TDM/WDM")),
    ],
    "dbms": [
        ("X1. Worked FD Closure, Candidate Key & Normalization Example", "X1. FD & Norm Ex", "MIMP",
         card("7.1 Step-by-Step Candidate Key & BCNF Decomposition Example", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Worked Closure &amp; Key Finder (`R(A,B,C,D)`)</h3><ul class='pts'>"
              f"<li>FDs: `A -&gt; B`, `B -&gt; C`, `C -&gt; A`. Notice <b>`D` never appears on ANY RHS</b> -&gt; `D` MUST be in every Key!</li>"
              f"<li>Test `(AD)+`: `A-&gt;B-&gt;C`, plus `D` = `ABCD`! Also `(BD)+ = ABCD` and `(CD)+ = ABCD`!</li>"
              f"<li><b>3 Candidate Keys:</b> `AD, BD, CD` (`Prime = {{A,B,C,D}}`, ZERO non-prime -&gt; auto-3NF, check BCNF!).</li></ul></div>"
              f"<div class='box box-teal'><h3>Conflict Serializability Precedence Graph Test</h3><ul class='pts'>"
              f"<li>Schedule `S`: `R1(X), W2(X), R2(Y), W1(Y)`.</li>"
              f"<li>Conflicts: `R1(X)` before `W2(X)` =&gt; edge `T1 -&gt; T2`; `R2(Y)` before `W1(Y)` =&gt; edge `T2 -&gt; T1`!</li>"
              f"<li><b>Cycle `T1 &lt;-&gt; T2` exists =&gt; NOT Conflict Serializable!</b></li></ul></div></div>",
              sub="RHS Missing-Attr Key Rule, Three CKs & Cycle Conflict Graph Trace")),
        ("X2. Recovery (`ARIES / Undo-Redo`), SQL Warehousing & Master Keys", "X2. Recovery & BI", "IMP",
         card("7.2 Database Recovery (`Log Undo/Redo`), Deadlock Prevention & OLAP", "IMP",
              f"<table><tr><th>DBMS Subsystem</th><th>Mechanism / Strategy</th><th>Concise Exam Fact</th><th>Priority</th></tr>"
              f"<tr><td><b>Log Recovery</b></td><td><b>Write-Ahead Logging (`WAL`)</b>: Flush log BEFORE dirty page</td><td>Deferred Update (`Redo only`); Immediate Update (`Undo + Redo`); ARIES `Analysis-&gt;Redo-&gt;Undo`</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Deadlock Prevention</b></td><td><b>Wait-Die</b> (Non-preemptive) vs <b>Wound-Wait</b> (Preemptive)</td><td>Both compare timestamps `TS(Ti)` vs `TS(Tj)` favouring <b>Older Txn (`Zero Starvation`)</b>!</td><td>{pb('IMP')}</td></tr>"
              f"<tr><td><b>OLTP vs OLAP Warehouse</b></td><td>OLTP = live normalized daily txns; OLAP = historical Star/Snowflake Cube</td><td>Roll-up, Drill-down, Slice &amp; Dice support business intelligence!</td><td>{pb('IMP')}</td></tr></table>",
              sub="WAL Logging, Wait-Die vs Wound-Wait & OLTP vs Star Schema OLAP")),
    ],
    "sql": [
        ("X1. Important SQL Idioms, Subqueries & Output Drills", "X1. Queries Ex", "MIMP",
         card("6.1 Practical SQL Queries, Joins Output Tracing & Python DB Connectivity", "MIMP",
              f"<div class='grid2'>"
              f"{codeblk('''-- Find Employees earning MORE than their Dept average:
SELECT e.name, e.sal
FROM Emp e
WHERE e.sal > (SELECT AVG(sal) FROM Emp WHERE dept = e.dept);
-- Nth Highest Salary (e.g., 3rd Highest with OFFSET):
SELECT DISTINCT sal FROM Emp ORDER BY sal DESC LIMIT 1 OFFSET 2;''', 'Correlated nested check + LIMIT OFFSET Nth max', 'SQL')}"
              f"{codeblk('''import mysql.connector as mc
con = mc.connect(host=\"localhost\", user=\"root\", database=\"school\")
cur = con.cursor()
cur.execute(\"UPDATE student SET marks = marks + 5 WHERE grade = 'A'\")
con.commit()          # Mandatory to save DML permanently!
cur.execute(\"SELECT name, marks FROM student\"); rows = cur.fetchall()''', 'BPSC Syllabus Python-SQL Connector flow', 'Python')}</div>",
              sub="Correlated Salary Avg, Nth Max OFFSET & mysql.connector commit()")),
        ("X2. SQL Shortcuts, Indexes, Transactions & Pitfalls Summary", "X2. Traps Matrix", "IMP",
         card("6.2 Quick SQL Reference: Constraints, `JOIN` Row Counts & Exam Pitfalls", "IMP",
              f"<table><tr><th>Trap Scenario</th><th>Common Wrong Assumption</th><th>Exact SQL Rule (`PYQ`!)</th><th>Priority</th></tr>"
              f"<tr><td><b>`col = NULL`</b></td><td>Matches rows containing NULL</td><td>Always UNKNOWN (`0 rows`); MUST write `col IS NULL`!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>`SELECT * ... GROUP BY dept`</b></td><td>Any column allowed in SELECT</td><td>Non-grouped columns MUST wrap inside aggregates (`SUM/MAX/COUNT`)!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>`UNION` vs `UNION ALL`</b></td><td>Identical output</td><td>`UNION` sorts &amp; deduplicates; `UNION ALL` keeps duplicates faster</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>`CHAR(10)` vs `VARCHAR(10)`</b></td><td>Both allocate same bytes</td><td>`CHAR` pads spaces fixed (`10B`); `VARCHAR` stores variable actual length!</td><td>{pb('IMP')}</td></tr></table>",
              sub="IS NULL Rule, CHAR vs VARCHAR, UNION Dedupe & GROUP BY Columns")),
    ],
    "dl": [
        ("X1. Worked K-Map Reduction, Binary Arithmetic & Parity Drills", "X1. KMap & Add", "MIMP",
         card("6.1 Worked Binary Math, 2's Complement Overflow & K-Map Grouping Rules", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>2's Complement Subtraction &amp; Overflow</h3><ul class='pts'>"
              f"<li><b>Formula `A - B`:</b> Compute `A + (2's Complement of B)`. Discard end-carry out of MSB!</li>"
              f"<li><b>Signed Overflow Rule (`PYQ`):</b> Occurs ONLY when adding two <b>SAME-SIGN</b> numbers yields the <b>OPPOSITE sign</b> (or `C_in != C_out` at MSB)!</li></ul></div>"
              f"<div class='box box-teal'><h3>K-Map Size vs Literal Elimination (`n=4` vars)</h3><ul class='pts'>"
              f"<li><b>Quad (`4` cells = `2^2`):</b> Eliminates `2` variables -> leaves 2 literals.</li>"
              f"<li><b>Octet (`8` cells = `2^3`):</b> Eliminates `3` variables -> leaves 1 single literal!</li>"
              f"<li><b>Priority Order:</b> Circle largest octets first, then quads, then pairs covering essential minterms!</li></ul></div></div>",
              sub="MSB Carry-In != Carry-Out Overflow & Octet/Quad Simplification")),
        ("X2. Shift Registers, Encoders/Comparators & Flip-Flop Excitation Matrix", "X2. Seq & Reg", "IMP",
         card("6.2 Combinational Blocks, Shift Registers (`SISO..PIPO`) & FF Transitions", "IMP",
              f"<table><tr><th>Circuit / Register</th><th>Clock / Behavior Formula</th><th>Practical Use</th><th>Priority</th></tr>"
              f"<tr><td><b>SISO / PIPO Shifts</b></td><td>`n`-bit SISO load=`n` clocks, out=`n-1`; <b>PIPO = `1` clock!</b></td><td>Serial-to-Parallel UART, Hardware Delays</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Priority Encoder / Comp</b></td><td>`2^n -&gt; n` lines (`8:3` highest wins!) · Comparator `A&gt;B, A=B, A&lt;B`</td><td>Interrupt prioritization &amp; CPU flag compare</td><td>{pb('IMP')}</td></tr>"
              f"<tr><td><b>Look-Ahead Carry Adder</b></td><td>`G_i = A_i B_i` (Generate), `P_i = A_i ^ B_i` (Propagate)</td><td><b>`O(1)` gate delay!</b> Eliminates Ripple-Carry wait!</td><td>{pcluster()}</td></tr></table>",
              sub="Shift Clocks, Priority Encoder & Carry Look-Ahead Generate/Propagate")),
    ],
    "coa": [
        ("X1. Worked Booth / Cache / Virtual Memory Page-Table Numericals", "X1. Cache & VM", "MIMP",
         card("7.1 Worked Virtual Memory Page Table, Speedup & Interrupt Calculations", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Virtual Memory Split &amp; Table Size (`PYQ`)</h3><ul class='pts'>"
              f"<li>`32-bit` VA, `4 KB` (`2^12`) page size, `4 B` PTE -&gt; Offset = `12` bits, VPN = `32 - 12 = 20` bits -&gt; `2^20 = 1M` entries -&gt; Page Table size = `1M * 4 B = 4 MB`!</li>"
              f"<li><b>TLB Role:</b> Caches hot VPN-&gt;PFN translations inside CPU hardware (`&gt;98%` hit rate!).</li></ul></div>"
              f"<div class='box box-teal'><h3>Amdahl's Law &amp; Little's Speedup Formula</h3><ul class='pts'>"
              f"<li><b>Formula:</b> `Speedup = 1 / ((1 - f) + f / S)` where `f` = parallel/enhanced fraction, `S` = speedup of that part!</li>"
              f"<li>Even with `S = inf`, max total speedup is bounded cleanly by `1 / (1 - f)`!</li></ul></div></div>",
              sub="VPN/Offset Bit Split, 4MB Page Table Size & Amdahl's Speedup Bound")),
        ("X2. Control Unit Micro-Op Comparison & Bus Arbitration Modes", "X2. CU & Bus", "IMP",
         card("7.2 Hardwired vs Horizontal/Vertical CU + Bus & Instruction Formats", "IMP",
              f"<table><tr><th>Feature</th><th>Horizontal Microprogramming</th><th>Vertical Microprogramming</th></tr>"
              f"<tr><td><b>Control Signals Representation</b></td><td>1 bit directly per control signal (`long word!`)</td><td>Encoded fields passed via Decoder (`short compact word!`)</td></tr>"
              f"<tr><td><b>Parallelism &amp; Speed (`PYQ`)</b></td><td><b>High parallelism &amp; FASTER execution</b> (zero decode delay)</td><td>Limited parallelism, slower decode step, cheaper ROM</td></tr></table>"
              f"<div class='tip-box'><b>Bus Arbitration Modes:</b> <b>Daisy Chaining</b> (cheap, fixed priority, propagation delay), <b>Polling</b> (controller queries ID lines), <b>Independent Request</b> (separate BR/BG pairs -&gt; fastest!).</div>",
              sub="Horizontal vs Vertical Control ROM & Daisy/Polling Bus Arbitration")),
    ],
    "se": [
        ("X1. Worked COCOMO & PERT Critical Path Calculations", "X1. PERT & COCOMO", "MIMP",
         card("6.1 Worked Estimation (`COCOMO`, `PERT`) & Software Risk Management (`RMMM`)", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>PERT Expected Time &amp; Variance (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>Formula:</b> `TE = (O + 4*M + P) / 6`, `SD = (P - O) / 6`.</li>"
              f"<li><b>Example:</b> Optimistic `O=2d`, Most Likely `M=5d`, Pessimistic `P=14d` -&gt; `TE = (2 + 20 + 14) / 6 = 6 days`, `SD = 2 days`!</li>"
              f"<li><b>Critical Path (`CPM`):</b> Longest zero-slack path determining minimum total project duration!</li></ul></div>"
              f"<div class='box box-teal'><h3>Risk Management (`RMMM`) &amp; ISO 9001</h3><ul class='pts'>"
              f"<li><b>Reactive vs Proactive Risk:</b> Proactive (`RMMM`: Mitigation, Monitoring &amp; Management plan) anticipates scope creep &amp; attrition early!</li>"
              f"<li><b>ISO 9001:</b> International Quality Management (`documentation + audit conformance`), whereas <b>CMMI</b> grades engineering process maturity `Levels 1–5`.</li></ul></div></div>",
              sub="PERT (O+4M+P)/6, Critical Path Zero Slack, RMMM & ISO 9001 vs CMMI")),
        ("X2. Software Quality Factors (McCall) & White-Box Coverage Hierarchy", "X2. QA & Testing", "IMP",
         card("6.2 White-Box Coverage Strictness Hierarchy & Software Metrics Matrix", "IMP",
              f"<table><tr><th>Testing / Metric Concept</th><th>Strict Rule / Inclusion Hierarchy</th><th>Practical Purpose</th></tr>"
              f"<tr><td><b>Coverage Subsumption</b></td><td><b>Path Cov `=&gt;` Condition/Branch Cov `=&gt;` Statement Cov</b></td><td>`100%` Statement does NOT guarantee `100%` Branch coverage!</td></tr>"
              f"<tr><td><b>Stub vs Driver (`Integration`)</b></td><td><b>Stub:</b> Dummy child called in Top-Down · <b>Driver:</b> Dummy caller in Bottom-Up</td><td>Simulates missing modules during incremental integration testing!</td></tr>"
              f"<tr><td><b>Alpha vs Beta vs Smoke</b></td><td>Alpha (dev QA), Beta (end users), <b>Smoke</b> (quick build sanity check!)</td><td>Smoke testing rejects broken builds prior to deep regression runs</td></tr></table>",
              sub="Branch vs Statement Coverage, Top-Down Stubs vs Bottom-Up Drivers")),
    ],
    "pandas": [
        ("X1. Important Method Signatures, Axis Trap & Vectorized Pitfalls", "X1. Axis & Pitfalls", "MIMP",
         card("6.1 Understanding `axis=0` vs `axis=1`, Boolean Masks & Chained Assignment", "MIMP",
              f"<div class='fml-box'>Axis Golden Rule (`PYQ`!): `axis=0` walks DOWN across ROWS (`column-wise sum/mean` &amp; `dropna(axis=0)` drops rows!) &nbsp;|&nbsp; `axis=1` walks ACROSS COLUMNS (`row-wise sum` &amp; `drop('col', axis=1)` drops a column!)</div>"
              f"<div class='grid2'>"
              f"{codeblk('''import pandas as pd
d = pd.DataFrame({'A': [10, None, 30], 'B': [1, 2, 3]})
print(d.sum(axis=0)['B'], d['A'].count()) # NaN skipped!
print(d.fillna(0).astype({'A': int}).dtypes['A'])''', '6  2  int64', 'Python')}"
              f"<div class='box box-amber'><h3>3 Common Pandas Exam Traps</h3><ul class='pts'>"
              f"<li><b>`inplace=True`:</b> Returns `None` — NEVER write `df = df.dropna(inplace=True)` (sets `df` to `None`!)</li>"
              f"<li><b>`Series.count()` vs `len(s)`:</b> `count()` ignores `NaN`; `len()` counts every row including `NaN`!</li>"
              f"<li><b>Copy Warning:</b> Always edit slices cleanly via `df.loc[mask, 'col'] = val`!</li></ul></div></div>",
              sub="axis=0 vs axis=1 Memory Trick, inplace=True Returns None & NaN count()")),
        ("X2. NumPy vs Pandas Comparison & Quick Plotting Cheat Table", "X2. NumPy & Plots", "IMP",
         card("6.2 Pandas vs NumPy + `merge` Join Types (`Inner/Left/Right/Outer`) Matrix", "IMP",
              f"<table><tr><th>Join / Comparison</th><th>Syntax / Behavior</th><th>Key Output Result</th></tr>"
              f"<tr><td><b>Pandas vs NumPy</b></td><td>NumPy `ndarray`: homogeneous N-D fast math · Pandas: tabular labels + mixed dtypes + missing `NaN` tools</td><td>Pandas uses NumPy arrays under the hood for speed!</td></tr>"
              f"<tr><td><b>`how='inner'` / `'outer'`</b></td><td>`pd.merge(A, B, on='id', how=...)`</td><td>`inner` = intersection matches only; `outer` = union with `NaN`s</td></tr>"
              f"<tr><td><b>`crosstab()` vs `pivot_table()`</b></td><td>`pd.crosstab(df.Gender, df.Pass)`</td><td>Computes 2D frequency contingency table automatically!</td></tr></table>",
              sub="NumPy Homogeneous vs Pandas Labeled Missing Data & Merge Joins")),
    ],
    "toc": [
        ("X1. Worked NFA-&gt;DFA Subset Construction & Arden's Regex Conversion", "X1. Arden & Min", "MIMP",
         card("7.1 Worked Arden's Theorem Conversion & DFA Minimization (Myhill-Nerode)", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Arden's Theorem (`State -&gt; Regex`) Example</h3><ul class='pts'>"
              f"<li>Equation: `R = Q + R*P` (with `epsilon not in P`) has unique solution <b>`R = Q * P*`</b>!</li>"
              f"<li>Example: `q0 = eps + q0*a + q1*b` -&gt; substitute iteratively into final state equation solving inside-out for compact Regex!</li>"
              f"<li>Requires **zero epsilon loops** cleanly to remain unique!</li></ul></div>"
              f"<div class='box box-teal'><h3>Left vs Right-Linear Regular Grammars</h3><ul class='pts'>"
              f"<li><b>Right-Linear (`A -&gt; aB | a`):</b> Strictly generates Regular Languages!</li>"
              f"<li><b>Left-Linear (`A -&gt; Ba | a`):</b> Strictly generates Regular Languages!</li>"
              f"<li><b>Mixed Warning (`PYQ`):</b> Mixing BOTH `A -&gt; aB` AND `B -&gt; Ca` inside one grammar (`S -&gt; aSb`) leaves Type 3 and builds <b>Context-Free Languages</b>!</li></ul></div></div>",
              sub="Arden's Q P*, Right vs Left-Linear & Mixing Trap")),
        ("X2. Master Decidability Matrix (Regular vs CFL vs Recursive vs RE)", "X2. Decidability", "MIMP",
         card("7.2 Complete Decidability & Complexity Cheat Table (`GATE / TRE PYQ`!)", "MIMP",
              f"<table><tr><th>Decision Problem</th><th>Regular (`DFA`)</th><th>Context-Free (`CFG`)</th><th>Turing Machine (`RE`)</th></tr>"
              f"<tr><td><b>Membership (`w in L?`)</b></td><td><b>YES (`O(|w|)`)</b></td><td><b>YES (`O(n^3)` CYK)</b></td><td><b>NO (`Halting problem!`)</b></td></tr>"
              f"<tr><td><b>Emptiness (`L == empty?`) &amp; Finiteness</b></td><td><b>YES</b></td><td><b>YES (Reachable check)</b></td><td><b>NO (Undecidable!)</b></td></tr>"
              f"<tr><td><b>Equivalence (`L1 == L2?`) &amp; Ambiguity</b></td><td><b>YES (`DFA min`)</b></td><td><b>NO!! (Undecidable!)</b></td><td><b>NO!! (Rice's Thm!)</b></td></tr></table>"
              f"<div class='tip-box'><b>3-Step Cheat Rule:</b> Almost ALL structural questions on <b>Regular DFAs</b> are Decidable! For <b>CFGs</b> ONLY Membership, Emptiness, Finiteness are Decidable (Equivalence, Universality `Sigma*`, Ambiguity are ALL Undecidable!). For general <b>TMs</b>, Rice's Theorem makes every non-trivial semantic property Undecidable!</div>",
              sub="DFA All-Yes vs CFG 3-Yes vs TM Rice's Theorem All-No!")),
    ],
    "ethics": [
        ("X1. E-Governance Models, Digital Signatures & Social Impact", "X1. eGov & DigSig", "MIMP",
         card("6.1 E-Governance Portals in India, Open Standards & Online Safety Rules", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Indian E-Governance Ecosystem</h3><ul class='pts'>"
              f"<li><b>G2C (`UMANG, DigiLocker, IRCTC`):</b> Paperless verified Aadhaar/DL/Degrees (`IT Act valid equals original!`).</li>"
              f"<li><b>G2B / B2G (`GeM, MCA21, GSTN`):</b> Transparent procurement tenders &amp; digital company filings.</li>"
              f"<li><b>Digital Signature (`Certifying Authority CA`):</b> Uses Sender's Private Key inside USB e-Token ensuring <b>Authentication + Integrity + Non-Repudiation</b>!</li></ul></div>"
              f"<div class='box box-teal'><h3>Safe Computing &amp; Workplace Ethics</h3><ul class='pts'>"
              f"<li><b>Strong Auth:</b> Password Manager + <b>2FA / MFA</b> (Hardware token/Authenticator App beats SMS OTP).</li>"
              f"<li><b>Cookies vs Tracking:</b> Accept necessary session cookies only; reject invasive third-party ad trackers.</li>"
              f"<li><b>Ergonomics (`Health`):</b> 20-20-20 eye rule, neutral lumbar chair height &amp; glare-free lighting.</li></ul></div></div>",
              sub="UMANG/DigiLocker, USB e-Token Digital Sig, 2FA & Ergonomics")),
        ("X2. Creative Commons (CC) Attributes & Key Indian Cyber Penalties Table", "X2. CC & Penalties", "IMP",
         card("6.2 Creative Commons Licences (`BY/NC/SA/ND`) & IT Act Quick Penalty Matrix", "IMP",
              f"<table><tr><th>CC Flag / IT Penalty</th><th>Meaning / Statute Section</th><th>Key Permission or Statutory Punishment</th></tr>"
              f"<tr><td><b>`CC BY` / `BY-SA` / `BY-NC`</b></td><td>Attribution / ShareAlike / NonCommercial</td><td>`ND` = No Derivatives; `SA` mimics GPL share-alike for media/docs!</td></tr>"
              f"<tr><td><b>`Sec 66` / `66C` / `66D`</b></td><td>Hacking / ID Theft / Impersonation</td><td>Up to <b>3 Years jail &amp;/or Rs 1–5 Lakh fine</b></td></tr>"
              f"<tr><td><b>`Sec 43A` -&gt; `DPDP 2023`</b></td><td>Sensitive Personal Data Breach Failure</td><td>Data Fiduciary faces up to <b>Rs 250 Crore</b> penalty for lack of reasonable security!</td></tr></table>",
              sub="CC Licences BY/SA/NC/ND & Statutory Jail/Fine Reference")),
    ],
    "web": [
        ("X1. Worked HTML5/CSS/JS Code Traces & DOM Event Propagation", "X1. Code Traces", "MIMP",
         card("6.1 Practical HTML5/CSS Layout & JavaScript ES6 Output Examples", "MIMP",
              f"<div class='grid2'>"
              f"{codeblk('''// JS Event Loop & Strict Coercion Check:
console.log(\"1\");
setTimeout(() => console.log(\"2\"), 0);  // Macrotask!
Promise.resolve().then(() => console.log(\"3\")); // Microtask!
console.log(\"4\");''', '1  4  3  2 (Microtasks ALWAYS beat setTimeout!)', 'JS')}"
              f"{codeblk('''/* Flexbox Centering & Responsive Rule: */
.box { display: flex; justify-content: center; align-items: center; }
@media (max-width: 768px) { .grid { grid-template-columns: 1fr; } }''', 'Centers item & stacks 1-column cleanly on mobile screens', 'CSS')}</div>",
              sub="JS Microtask vs Macrotask Order, Flexbox Centering & @media Query")),
        ("X2. REST vs SOAP, SEO Meta Tags & Web Hosting Types Matrix", "X2. REST & Hosting", "IMP",
         card("6.2 REST vs SOAP APIs, Hosting (`Shared/VPS/Cloud`) & Technical SEO", "IMP",
              f"<table><tr><th>Topic</th><th>Comparison / Tag</th><th>Exam Fact / Performance Benefit</th></tr>"
              f"<tr><td><b>REST vs SOAP</b></td><td>REST (`JSON/HTTP`, fast stateless) vs SOAP (`XML/WSDL`, strict enterprise)</td><td>REST caches cleanly via HTTP `GET` &amp; fits mobile apps!</td></tr>"
              f"<tr><td><b>Web Hosting</b></td><td>Shared (cheap neighbors) · VPS (isolated slice) · Cloud (elastic CDN scale)</td><td>SSL/TLS Cert (`Let's Encrypt`) upgrades site from `http://` to `https://`</td></tr>"
              f"<tr><td><b>On-Page SEO</b></td><td>`&lt;title&gt;`, `&lt;meta name='description'&gt;`, semantic `h1`, `alt` attributes</td><td>Clean semantic HTML + fast Core Web Vitals lift organic Google rank!</td></tr></table>",
              sub="REST JSON vs SOAP XML, Shared/VPS/Cloud Hosting & Technical SEO")),
    ],
    "iot": [
        ("X1. Worked Arduino Sensor Code & IoT Protocol Port/Power Matrix", "X1. Code & Specs", "MIMP",
         card("6.1 Practical Arduino Sketch Example & IoT Protocol Trade-Off Matrix", "MIMP",
              f"<div class='grid2'>"
              f"{codeblk('''// Read Analog Temp Sensor (A0) & Trigger Relay Actuator (Pin 7):
void setup() { pinMode(7, OUTPUT); Serial.begin(9600); }
void loop() {
    int raw = analogRead(A0); // 10-bit ADC: 0..1023 (0..5V)
    digitalWrite(7, (raw > 512) ? HIGH : LOW); delay(1000);
}''', 'Reads 10-bit ADC 0..1023 & actuates relay safely', 'C/Arduino')}"
              f"<div class='box box-teal'><h3>IoT Protocol Bandwidth &amp; Range Summary</h3><ul class='pts'>"
              f"<li><b>NFC (`13.56 MHz`):</b> `&lt;10 cm` contactless Metro/Tap-to-Pay cards.</li>"
              f"<li><b>BLE &amp; Zigbee:</b> `10–100 m` ultra-low battery personal/home mesh.</li>"
              f"<li><b>LoRaWAN &amp; NB-IoT:</b> `5–15 km` low-bitrate city/farm telemetry on AA cells (`years!`).</li>"
              f"<li><b>5G URLLC &amp; Wi-Fi 6:</b> Ultra-reliable `&lt;1 ms` factory robots &amp; HD cameras!</li></ul></div></div>",
              sub="10-bit ADC 0..1023 Arduino Sketch & NFC/BLE/Zigbee/LoRaWAN/5G Ranges")),
        ("X2. Digital Twins, Smart Grid & AIoT Convergence Summary", "X2. AIoT & Trends", "IMP",
         card("6.2 Next-Gen Engineering Trends: Digital Twins, Quantum & Smart Infrastructure", "IMP",
              f"<table><tr><th>Emerging Trend</th><th>Core Definition &amp; Stack</th><th>Real-World Engineering Application</th></tr>"
              f"<tr><td><b>Digital Twin</b></td><td>Live virtual 3D replica continuously fed by physical IoT sensors</td><td>Simulates jet engine / wind-turbine wear BEFORE physical breakdown!</td></tr>"
              f"<tr><td><b>AIoT (`AI + IoT`)</b></td><td>Edge ML models running directly on smart camera/sensor nodes</td><td>Smart traffic signal timing &amp; defect detection on conveyor belts</td></tr>"
              f"<tr><td><b>Quantum Computing (`Qubit`)</b></td><td>Superposition &amp; Entanglement (`0 &amp; 1` simultaneously)</td><td>Threatens RSA public-key encryption (`Shor's algo`) -&gt; Post-Quantum Crypto!</td></tr></table>",
              sub="Digital Twins, Edge AIoT & Quantum Qubits Impact")),
    ],
    "ai": [
        ("X1. Worked A* Trace, Minimax Cutoff & Bayes Uncertainty Drills", "X1. A* & Bayes", "MIMP",
         card("7.1 Step-by-Step A*, Alpha-Beta Pruning & Bayes' Conditional Rule Trace", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Worked Bayes &amp; Fuzzy Uncertainty (`Syllabus`!)</h3><ul class='pts'>"
              f"<li><b>Bayes Theorem:</b> `P(H|E) = [P(E|H) * P(H)] / P(E)` updates belief given evidence!</li>"
              f"<li><b>Certainty Factor (`MYCIN`):</b> `CF in [-1, +1]` balances belief (`MB`) minus disbelief (`MD`).</li>"
              f"<li><b>Fuzzy Logic (`Zadeh`):</b> Partial truth degree `mu in [0, 1]` (unlike crisp `{{0, 1}}`!), e.g., `'Warm' = 0.7`.</li></ul></div>"
              f"<div class='box box-teal'><h3>STRIPS Planning &amp; Non-Monotonic Logic</h3><ul class='pts'>"
              f"<li><b>STRIPS Operator:</b> <b>Preconditions</b> + <b>Add List</b> + <b>Delete List</b> transforms world state cleanly!</li>"
              f"<li><b>Non-Monotonic Logic (`Default Logic`):</b> Adding a new fact ('Tweety is a penguin') can INVALIDATE an older conclusion ('Tweety flies'), unlike classical monotonic logic!</li></ul></div></div>",
              sub="Bayes Rule, Fuzzy [0,1], MYCIN CF, STRIPS Add/Delete & Non-Monotonic")),
        ("X2. Activation Functions & ML Algorithm Selection Quick Table", "X2. Activ & ML", "IMP",
         card("7.2 Neural Activation Ranges & When to Pick Which ML Algorithm", "IMP",
              f"<table><tr><th>Activation / ML Algo</th><th>Output Range / Learning Type</th><th>Best Use Case &amp; Key Exam Caveat</th><th>Priority</th></tr>"
              f"<tr><td><b>Sigmoid &amp; Softmax</b></td><td>`(0, 1)` · Vector summing to `1.0`</td><td>Sigmoid = Binary Prob; <b>Softmax = Multi-class Output Layer!</b></td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Tanh &amp; ReLU</b></td><td>`(-1, 1)` · `max(0, z) in [0, inf)`</td><td><b>ReLU (`fastest!`)</b> stops vanishing gradient in deep CNNs!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Linear vs Logistic Reg</b></td><td>Continuous numeric vs Binary `0/1` class</td><td><b>Logistic Regression = CLASSIFICATION (`NOT Regression`)!</b></td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>KNN, SVM &amp; K-Means</b></td><td>Supervised Lazy / Margin / Unsupervised</td><td><b>KNN</b> (`no training cost, lazy`); <b>SVM</b> (`max-margin hyperplane`); <b>K-Means</b> (`K` clusters)</td><td>{pb('IMP')}</td></tr></table>",
              sub="Sigmoid/Softmax/ReLU Ranges & Linear vs Logistic Regression Trap")),
    ],
    "ecom": [
        ("X1. Worked Funnel KPI, Key Count & GST TCS Calculations", "X1. KPI & Tax Math", "MIMP",
         card("6.1 Step-by-Step E-Commerce Metrics, Key Math & GST TCS Calculations", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Worked Asymmetric vs Symmetric Keys (`N = 12`)</h3><ul class='pts'>"
              f"<li><b>Pairwise Symmetric Keys:</b> `N*(N-1)/2 = 12 * 11 / 2 = 66` shared secret keys (`O(N^2)`).</li>"
              f"<li><b>Asymmetric PKI Keys:</b> `2 * N = 2 * 12 = 24` keys (`1` Public + `1` Private per user, `O(N)`).</li>"
              f"<li><b>Non-Repudiation:</b> Symmetric CANNOT prove who signed; Digital Signature (`Sender Priv Key`) CAN!</li></ul></div>"
              f"<div class='box box-teal'><h3>Worked CGST Sec 52 TCS &amp; Conversion Funnel</h3><ul class='pts'>"
              f"<li><b>CGST TCS:</b> ECO collects `0.5%` (`0.25% CGST + 0.25% SGST`) on net taxable supplies (`Rs 2,00,000 -&gt; Rs 1,000` TCS).</li>"
              f"<li><b>Funnel KPI (`30,000 visits -&gt; 6,000 carts -&gt; 1,500 orders = Rs 18L`):</b> Conv = `5.0%`, Abandon = `75%`, `AOV = Rs 1,200`!</li></ul></div></div>",
              sub="N(N-1)/2 vs 2N Key Scaling, CGST TCS 0.5% & AOV/Abandonment Math")),
        ("X2. Abbreviations, Firewalls & Indian E-Contract Types Quick Matrix", "X2. Laws & Firewalls", "IMP",
         card("6.2 Firewall Defense Tiers, E-Contract Validity & Must-Know Full Forms", "IMP",
              f"<table><tr><th>Concept / Statute</th><th>Mechanism / Rule</th><th>Critical Exam Distinction</th></tr>"
              f"<tr><td><b>3 Firewall Types</b></td><td>Packet Filter (`L3/L4`) · Stateful (`TCP table`) · Application Proxy (`L7 WAF`)</td><td>Public web storefront sits inside <b>DMZ</b>; PAN/Card DB inside Internal LAN!</td></tr>"
              f"<tr><td><b>Clickwrap vs Browsewrap</b></td><td>Clickwrap (`'I Agree' tick`) · Browsewrap (`footer link`) · Shrinkwrap (`box seal`)</td><td><b>Clickwrap gives strongest legal assent!</b> Validated by IT Act Sec 10A!</td></tr>"
              f"<tr><td><b>Key Full Forms</b></td><td><b>EDI</b> (Elec Data Interchange), <b>SET</b> (Secure Elec Tx), <b>PKI</b>, <b>VPA</b>, <b>RTO</b>, <b>BOPIS</b>, <b>ORM</b></td><td><b>ONDC</b> = Open Network for Digital Commerce; <b>GeM</b> = Govt e-Marketplace!</td></tr></table>",
              sub="Packet/Stateful/Proxy Firewalls, Clickwrap vs Browsewrap & Full Forms")),
    ],
    "multimedia": [
        ("X1. Worked Image, Audio & Video Uncompressed File Size Examples", "X1. Size Math", "MIMP",
         card("6.1 Step-by-Step Image, Audio, Video & RLE Compression Worked Calculations", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Worked Audio &amp; Image Size Examples</h3><ul class='pts'>"
              f"<li><b>CD Audio (60s, `44.1 kHz, 16-bit, Stereo`):</b> `44,100 * 2B * 2ch * 60 = 10,584,000 B` (`= 10.09 MiB`, Bitrate `1411.2 kbps`).</li>"
              f"<li><b>Full HD Image (`1920 x 1080`, `24-bit` RGB):</b> `2,073,600 * 3 B = 6,220,800 B` (`= 5.93 MiB`).</li>"
              f"<li><b>Grayscale (`8-bit`):</b> Uses `1 Byte/px` (`256` shades); Monochrome (`1-bit`): `8` pixels per byte!</li></ul></div>"
              f"<div class='box box-teal'><h3>Worked Video Size &amp; RLE Ratio (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>Raw Video (`640x480 RGB, 30fps, 10s`):</b> `921,600 B/frame * 30 * 10 = 276.48 MB`! Shows why `H.264/MPEG` cuts size `50x+`!</li>"
              f"<li><b>RLE Check:</b> `'WWWWWWWWWWBBB'` (`13` chars) -&gt; `'10W3B'` (`5` chars) -&gt; `CR = 13 / 5 = 2.6:1`, Saved `61.5%`!</li></ul></div></div>",
              sub="CD Audio Bytes, 1080p Raw Image, Raw Video vs MPEG & RLE Ratio")),
        ("X2. Broadcast, Typography, Authoring & Codecs Quick Matrix", "X2. Summary Matrix", "IMP",
         card("6.2 Complete Multimedia Formats, Authoring Metaphors & Team Roles Summary", "IMP",
              f"<table><tr><th>Category</th><th>Key Items To Memorize</th><th>Fast Memory Verdict</th></tr>"
              f"<tr><td><b>Image vs Audio vs Video</b></td><td>Image: `JPEG, PNG, GIF, BMP, TIFF, SVG` · Audio: `WAV, FLAC, MP3, AAC, MID`</td><td>Vector = `SVG`; Lossless = `PNG/FLAC`; Commands = `MIDI`; Video = `MP4/MKV`</td></tr>"
              f"<tr><td><b>4 Authoring Styles</b></td><td>Card (`HyperCard`), Icon/Event (`Authorware`), Time (`Animate`), Script (`JS`)</td><td>Design always starts with <b>Planning -&gt; Storyboarding -&gt; Alpha -&gt; Beta</b>!</td></tr>"
              f"<tr><td><b>Animation Terms</b></td><td>Keyframes, Tweening (`poses`), Morphing (`shape A-&gt;B`), FK (`root-&gt;tip`), IK (`tip-&gt;root`)</td><td>Cinema = `24 fps`, India PAL = `25 fps (625L)`, US NTSC = `30 fps (525L)`!</td></tr></table>",
              sub="Formats, Storyboarding, FK vs IK & PAL vs NTSC One-Glance Matrix")),
    ],
}

# Rich Student-Friendly Analogies, Definitions & Last-Minute Concept Recaps for ALL 16 Subjects (X3)
_X3_DATA: dict[str, tuple[str, list[tuple[str, str]], list[str]]] = {
    "prog_oop": (
        "Simple Analogies, Core Keywords & 5-Point Last-Minute Revision",
        [
            ("Class vs Object", "Architectural Blueprint of a house vs Physical brick-and-mortar houses built from it."),
            ("Encapsulation & Abstraction", "Encapsulation = locked medicine capsule; Abstraction = ATM screen buttons hiding bank servers."),
            ("Pointers & References", "Pointer = paper slip storing a friend's street address (`*p` visits the house); Reference = permanent nickname."),
            ("Inheritance & Polymorphism", "Child inherits surname + upgrades skills; single `draw()` command adapts automatically per shape!"),
        ],
        [
            "`sizeof('A') = 4` in C (`1` in C++); `static` variables zero-initialize and retain values across calls.",
            "`calloc(n, sz)` initializes heap to `0` (`malloc` leaves garbage); `free(p); p = NULL;` clears dangling pointers.",
            "`union` shares memory (`max field`); C macros MUST wrap arguments `((x)*(x))`.",
            "C++: `virtual` unlocks runtime `vtable`; always add `virtual ~Base()`; `catch(...)` goes LAST.",
            "Java: `JDK > JRE > JVM`, `s1.equals(s2)`, `.start()` threads; Python: `2**3**2=512`, `for..else`, `L=None`, `LEGB`.",
        ],
    ),
    "os": (
        "OS Analogies, Memory Traps & Last-Minute Concept Recap",
        [
            ("Process vs Thread", "Process = independent factory kitchen; Threads = multiple chefs inside sharing the same pantry & stove (Heap/Globals) while keeping private knives (Stack/PC)."),
            ("Thrashing", "Like a student spending 55 minutes flipping textbook pages and only 5 minutes reading!"),
            ("Banker's Safety Check", "Loan officer ensures every customer's remaining credit need can be fulfilled sequentially using current cash reserves."),
            ("Locality of Reference", "Temporal (reusing recent items soon) & Spatial (using nearby memory addresses sequentially)."),
        ],
        [
            "`n` sequential `fork()` calls create `2^n` total processes (`2^n - 1` children); `exec()` replaces image keeping SAME PID.",
            "SRTF guarantees minimum average waiting time; FCFS suffers Convoy Effect; Aging stops Priority starvation.",
            "Deadlock requires ALL 4 Coffman conditions simultaneously; single-instance RAG cycle = deadlocked!",
            "Paging ends External Fragmentation (Internal still <= 1 page); **FIFO suffers Belady's Anomaly**, LRU/OPT do NOT.",
            "EMAT = `h*(c+m) + (1-h)*(c+2m)`; UNIX `chmod 755` = `rwxr-xr-x`; SCAN sweeps like an elevator.",
        ],
    ),
    "cn": (
        "CN Layer Analogies, Port Shortcuts & Rapid Exam Recap",
        [
            ("Encapsulation (`OSI Layers`)", "Letter (Data) -> Envelope+Port (Segment) -> City Route IP (Packet) -> Local Gate MAC (Frame) -> Radio/Copper Pulses (Bits)."),
            ("Circuit vs Packet Switching", "Circuit = reserving an empty dedicated lane for a VIP motorcade; Packet = courier vans sharing public highways hop-by-hop."),
            ("ARP vs DNS", "DNS = global Yellow Pages (`Domain -> IP`); ARP = shouting inside a classroom `'Whose desk IP is 192.168.1.5? Tell me your MAC!'`"),
            ("TCP 3-Way Handshake", "'Hello, can you hear me?' (`SYN`) -> 'Yes, can you hear me?' (`SYN-ACK`) -> 'Yes, start talking!' (`ACK`)."),
        ],
        [
            "Full Mesh links = `N*(N-1)/2`, ports/node = `N-1`; Layer 1 Hub, L2 Switch (`MAC`), L3 Router (`IP`).",
            "Hamming: detect `s` errors needs `d_min >= s+1`, correct `t` needs `d_min >= 2t+1`, parity `2^r >= m+r+1`.",
            "Class C `/24` -> `/26` yields `4` subnets with `2^6 - 2 = 62` usable hosts; `127.0.0.1` is Loopback!",
            "RIP hops max `15` (Bellman-Ford); OSPF = Dijkstra Link State; BGP = Inter-AS TCP `179` backbone.",
            "Ports: FTP `20/21`, SSH `22`, Telnet `23`, SMTP `25`, DNS `53`, DHCP `67/68`, HTTP `80`, POP3 `110`, IMAP `143`, HTTPS `443`.",
        ],
    ),
    "dbms": (
        "DBMS Analogies, Key Counting & Concurrency Rapid Recap",
        [
            ("3-Schema Architecture", "External Views = customized student vs admin portals; Conceptual = college blueprint tables; Internal = actual disk B+Tree files."),
            ("Weak Entity (`ER Model`)", "An Order Line-Item or Dependent Child in HR that cannot exist uniquely without its Owner Parent PK!"),
            ("ACID Bank Transfer", "Debiting Rs 500 from A and crediting B MUST both succeed or both undo (`Atomicity`), preserving total balance (`Consistency`)."),
            ("Strict 2PL & Dirty Reads", "Holding write locks until Commit ensures nobody makes decisions using cancelled/uncommitted draft numbers!"),
        ],
        [
            "Logical Data Independence changes tables without breaking user views; M:N ER relations ALWAYS create a new table.",
            "`n` columns with single `1`-col Candidate Key have `2^(n-1)` Super Keys; Foreign Keys CAN be NULL/duplicate.",
            "Relational Algebra Division (`÷`) answers `'ALL'` queries; SQL `SELECT` keeps duplicates unlike Algebra `π`.",
            "2NF removes Partial Dep; 3NF removes Transitive (Lossless + Dep Preserving); BCNF requires LHS = Super Key.",
            "B+ Tree puts ALL record pointers inside doubly-linked leaves enabling ultra-fast range scans (`BETWEEN`).",
        ],
    ),
    "sql": (
        "SQL Everyday Mental Models, Join Hints & Exam Pitfalls",
        [
            ("`WHERE` vs `HAVING`", "`WHERE` inspects raw apples BEFORE putting them in baskets (`GROUP BY`); `HAVING` throws out small baskets AFTER counting!"),
            ("`LEFT JOIN` vs `INNER JOIN`", "Left Join keeps ALL students on left even if they took 0 exams (`NULL` on right); Inner Join keeps ONLY students who appeared."),
            ("Window Ranks (`100,100,90`)", "Gold ties at #1 twice: Olympic `RANK()` jumps to #3 (`Bronze`), whereas `DENSE_RANK()` awards #2 (`Silver`)."),
            ("Subquery vs CTE (`WITH`)", "CTE names a clean temporary helper table at top of query so complex multi-step reports stay readable."),
        ],
        [
            "DDL (`CREATE/DROP/TRUNCATE`) auto-commits permanently; DML (`DELETE/UPDATE`) obeys `COMMIT/ROLLBACK`.",
            "`COUNT(*)` counts NULLs; `COUNT(col)` ignores NULLs; `NULL = NULL` is UNKNOWN -> always write `IS NULL`!",
            "Logical Order: `FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT`.",
            "Like `%` matches zero+ chars, `_` matches single char; `BETWEEN 10 AND 20` is INCLUSIVE both sides.",
            "Python `mysql.connector`: DML writes require `conn.commit()` before closing cursor!",
        ],
    ),
    "dl": (
        "Digital Logic Analogies, Circuit Mental Models & Rapid Recap",
        [
            ("Latch vs Flip-Flop", "Latch = open window letting breeze inside continuously while enabled (`Level`); Flip-Flop = DSLR shutter snapping ONLY on clock edge!"),
            ("Multiplexer (`MUX`)", "Railway track switch funneling 8 incoming rails cleanly onto 1 main line based on 3 binary select switches."),
            ("Gray Code (`1-bit jump`)", "Rotary mechanical dial ensuring no false intermediate spike occurs when multiple shaft contacts switch simultaneously!"),
            ("PLA vs PAL Memory", "PLA customizes BOTH AND + OR arrays (`flexible!`); PAL fixes OR plane to switch faster at lower chip cost."),
        ],
        [
            "Unsigned `0..2^n-1` vs Signed 2's Comp `-2^(n-1)..+(2^(n-1)-1)` (single zero!); Overflow iff `C_in != C_out`.",
            "Universal Gates: `XOR = 4 NAND` (`5 NOR`), `XNOR = 5 NAND` (`4 NOR`); `AND = 2 NAND`, `OR = 3 NAND`.",
            "K-Map Quad (`4` cells) drops `2` vars; Octet (`8` cells) drops `3` vars; `n` vars yield `2^(2^n)` Boolean functions.",
            "JK Flip-Flop `J=K=1` toggles (`Q'`); Race-Around prevented via Edge-Trigger or Master-Slave!",
            "Johnson Counter gives `2n` states (Ring gives `n`); `MOD-25` counter requires min `5` Flip-Flops (`2^5 = 32`).",
        ],
    ),
    "coa": (
        "COA Analogies, Cache/Pipeline Mental Tricks & Rapid Recap",
        [
            ("Memory Hierarchy", "Registers = hands holding active pen; Cache = study desk; RAM = bookshelf; SSD/HDD = school library warehouse!"),
            ("Pipelining (`k stages`)", "Car-wash assembly line: washing 1 car still takes 50 mins, yet 1 clean car exits every 10 mins once filled!"),
            ("Direct vs Associative Cache", "Direct = fixed assigned roll-number seat (fast lookup, collisions possible); Fully Associative = sit anywhere vacant!"),
            ("DMA Cycle Stealing", "Hiring a courier assistant to unload 1,000 warehouse boxes straight into storage so the CEO (`CPU`) keeps working!"),
        ],
        [
            "Harvard separates Instruction & Data busses (fixing Von Neumann bottleneck); RISC = Load/Store fixed-length.",
            "IEEE 754 Single (`1+8+23`, Bias `127`); Double (`1+11+52`, Bias `1023`).",
            "`AMAT = H*Tc + (1-H)*(Tc+Tm)` (Sequential); 4-way set associative reduces conflict thrashing cleanly.",
            "Pipeline `n` instructions in `k` stages take `(k + n - 1)*Tp` cycles; Forwarding cures `RAW` data stalls.",
            "Horizontal microcode = zero decode delay (fast, wide); Daisy Chain gives highest priority closest to CPU.",
        ],
    ),
    "se": (
        "SE Analogies, Quality Assurance Rules & Quick Revision",
        [
            ("Cohesion vs Coupling", "Good Kitchen Crew (`High Cohesion, Low Coupling`): Chef focuses purely on cooking while Waiter serves tables cleanly via order slips!"),
            ("Verification vs Validation", "Verification = 'Are we building the bridge per engineering drawings?' Validation = 'Does a real truck safely cross it?'"),
            ("Black-Box vs White-Box", "Black-Box tests sealed ATM UI buttons/inputs without opening it; White-Box opens cover to trace every `if/else` wire!"),
            ("Stub vs Driver", "Top-Down testing calls dummy child `Stub`; Bottom-Up testing uses dummy caller `Driver`."),
        ],
        [
            "Waterfall = fixed clear scope; Spiral (Boehm) = explicit iterative **Risk Analysis**; Agile Scrum = `1-4 wk` Sprints.",
            "IEEE 830 SRS distinguishes Functional ('what') from Non-Functional (`latency < 2s, 99.9% uptime`).",
            "COCOMO: Organic (`2.4, 1.05`), Semi-Detached (`3.0, 1.12`), Embedded (`3.6, 1.20`); PERT `TE = (O+4M+P)/6`.",
            "Cyclomatic Complexity `V(G) = E - N + 2 = P + 1` gives exact minimum independent basis test paths!",
            "Maintenance: Corrective (bugs), Adaptive (new OS/cloud), Perfective (~60% features), Preventive; CMMI `1 -> 5`.",
        ],
    ),
    "pandas": (
        "Pandas Analogy Guide, Data Cleaning & Quick Revision",
        [
            ("Series vs DataFrame", "Series = single tagged column (like an Excel column with row labels); DataFrame = full labeled Excel sheet combining columns!"),
            ("`loc` vs `iloc` Trick", "`loc` stops AT the exact named label (`inclusive`); `iloc` acts like standard Python `range` (`stop exclusive`)!"),
            ("`groupby()` Pipeline", "Split student list into class houses (`Split`) -> compute average scores (`Apply`) -> assemble summary sheet (`Combine`)!"),
            ("`melt()` vs `pivot()`", "`pivot` widens tall log rows into readable matrix; `melt` flattens wide spreadsheets back into clean tidy long tables!"),
        ],
        [
            "`s1 + s2` aligns automatically by index labels filling mismatched positions with `NaN` (not positional error!).",
            "`df.to_csv('f.csv', index=False)` prevents annoying `'Unnamed: 0'` extra column on reload.",
            "`axis=0` operates vertically down rows (`column sums, drop rows`); `axis=1` operates across columns (`row sums, drop col`).",
            "Boolean filters MUST use `&`, `|`, `~` with parentheses `(df.A > 5) & (df.B < 9)` (never `and`/`or`!).",
            "`inplace=True` modifies `df` returning `None`; `Series.count()` ignores `NaN` while `len(Series)` counts it!",
        ],
    ),
    "toc": (
        "Automata Intuition, Grammar Traps & Rapid Exam Recap",
        [
            ("DFA vs PDA vs TM", "DFA = zero extra scratchpad memory; PDA = 1 LIFO cafeteria plate stack; Turing Machine = infinite two-way read/write tape!"),
            ("Ambiguous Grammar", "Like English `'I saw a man with a telescope'` — two valid Parse Trees yield two distinct meanings!"),
            ("Pumping Lemma", "Pigeonhole Proof by Contradiction: any sufficiently long string in finite-state loop MUST repeat a cycle safely!"),
            ("Halting Problem", "Self-referential paradox: no universal debugger algorithm can always predict if EVERY arbitrary program loops forever."),
        ],
        [
            "Chomsky: Regular (`T3`) < CFL (`T2`) < CSL (`T1`) < RE (`T0`); `a^n b^n` is CFL while `a^n b^n c^n` is CSL!",
            "`n`-state NFA expands to at most `2^n` DFA states; **NPDA is strictly stronger than DPDA (`ww^R`)!**",
            "CNF derives string of length `n` in exact `2n - 1` steps (`GNF` takes `n` steps); Simplify Useless -> Null -> Unit.",
            "CFLs are NOT closed under Intersection or Complement; DCFL IS closed under Complement!",
            "`L` & `L'` both RE => `L` is Recursive (`Decidable`); Rice's Theorem makes all semantic TM properties Undecidable.",
        ],
    ),
    "ethics": (
        "Legal & Ethics Analogies, Statutes & Rapid Revision",
        [
            ("IT Act Sec 79 (`Safe Harbour`)", "Like a postal service: courier isn't jailed for illegal parcel contents UNLESS it knew and refused lawful takedown notice!"),
            ("DPDP Principal vs Fiduciary", "You (patient/citizen) = Data Principal owning privacy rights; Hospital/App = Data Fiduciary safeguarding consent!"),
            ("GPL Copyleft vs MIT", "GPL = viral 'Pay-It-Forward' (`share code back open!`); MIT = generous gift (`use freely even inside paid closed apps`)."),
            ("Digital Footprints", "Active = deliberate Instagram upload; Passive = invisible browser ad-pixel tracking IP & dwell time."),
        ],
        [
            "IT Act `2000` (2008): `Sec 4/5` (E-Rec/Sig), `10A` (E-Contracts), `66C` (ID Theft), `66D` (Personation), `79` Safe Harbour.",
            "DPDP Act `2023` mandates explicit withdrawable consent + Data Protection Board penalties up to `Rs 250 Cr`.",
            "Indian Patent = `20 yrs`, Trademark = `10 yrs` renewable, Copyright = Author Lifetime + `60 yrs`.",
            "Social Engineering scams: Phishing (Email), Smishing (SMS), Vishing (Phone Call); defend via MFA!",
            "E-Waste (`Lead, Mercury, Cadmium`): follow Reduce-Reuse-Recycle & EPR authorized recyclers.",
        ],
    ),
    "web": (
        "Web Stack Analogies, Security Rules & Quick Revision",
        [
            ("HTML vs CSS vs JS", "HTML = steel building skeleton; CSS = paint, layout & lighting; JavaScript = working elevators, doors & interactive switches!"),
            ("Cookies vs Session vs JWT", "Session Cookie = cloakroom paper ticket ID (`data sits safely on server`); `localStorage` = browser's local notebook."),
            ("XSS vs CSRF", "XSS = tricking site into running attacker's `<script>` in victim browser; CSRF = tricking logged-in browser into sending unwanted click!"),
            ("CSS Box Model", "Framed photo: Image (`Content`) -> Matte border (`Padding`) -> Wooden frame (`Border`) -> Wall gap to next frame (`Margin`)."),
        ],
        [
            "HTTP `GET` is idempotent URL query; `POST` sends payload body; `PUT` updates full resource; `401` Auth vs `403` Forbid.",
            "CSS Specificity: Inline (`1000`) > `#id` (`100`) > `.class` / `:hover` (`10`) > `tag` (`1`); `border-box` prevents overflow.",
            "JS: `let/const` block-scoped (`TDZ`), `var` hoisted; `===` checks value + type; Event loop runs Microtasks (`Promise`) first!",
            "Defenses: escape output + `HttpOnly` cookie (`XSS`), CSRF tokens + `SameSite`, Parameterized SQL `?` (`SQLi`).",
            "REST uses fast stateless JSON over HTTP; Semantic `<nav>/<main>/<footer>` improves accessibility & SEO!",
        ],
    ),
    "iot": (
        "IoT Analogies, Hardware Roles & Rapid Exam Recap",
        [
            ("Sensors vs Actuators", "Sensors = human Eyes/Ears measuring temp/light into voltages; Actuators = Muscles/Hands turning relays, valves & motors!"),
            ("MQTT vs HTTP (`CoAP`)", "MQTT = group chat news channel (`Broker`) publishing alerts instantly with tiny `2B` headers; HTTP = mailing full letters per poll."),
            ("Edge vs Fog vs Cloud", "Edge = reflex on finger pulling off hot stove in `1ms`; Cloud = writing full medical diagnosis to distant hospital server!"),
            ("Blockchain Provenance", "Public glass ledger where every supplier block locks `Prev_Hash` mathematically so tampering breaks the entire chain."),
        ],
        [
            "Kevin Ashton coined IoT (`1999`); 4 Pillars: `RFID, WSN, M2M, SCADA`; 5 Layers: Perception -> Net -> Middleware -> App -> Biz.",
            "MQTT = TCP `1883` Publish/Subscribe; CoAP = UDP `5683` RESTful; Zigbee runs atop `IEEE 802.15.4` mesh (`2.4 GHz`).",
            "Arduino Uno (`ATmega328P MCU`, no OS, analog ADC pins) vs Raspberry Pi (`ARM SBC`, Linux OS, digital GPIO).",
            "Big Data `5 Vs`: Volume, Velocity, Variety, Veracity, Value; Cloud = IaaS (`VMs`), PaaS (`runtime`), SaaS (`apps`).",
            "IoT Top Threat = default passwords (`Mirai botnet`) -> fix with unique keys, DTLS/TLS & signed OTA firmware!",
        ],
    ),
    "ai": (
        "AI Intuitions, Logic Shortcuts & Last-Minute Checklist",
        [
            ("Admissible `h(n)` Intuition", "An optimistic GPS straight-line bird-fly distance never overestimates true driving miles, so A* never overlooks the shortest highway!"),
            ("Forward vs Backward Chaining", "Forward (`XCON`) = seeing flour + eggs and baking pancakes (`Data -> Goal`); Backward (`MYCIN`) = wanting diagnosis and checking symptoms (`Goal -> Facts`)."),
            ("Precision vs Recall Trap", "Precision = 'How clean were spam alarms?'; Recall = 'How many real cancer cases did we catch?' `F1` balances both!"),
            ("Single Perceptron XOR Limit", "A single straight line cannot separate diagonal corners `(0,1)/(1,0)` vs `(0,0)/(1,1)` — requires a hidden non-linear MLP layer!"),
        ],
        [
            "1956 Dartmouth (`McCarthy`); Turing Test (`1950`); Chinese Room (`Searle 1980`: Weak vs Strong AI); `PEAS` + 5 Agents.",
            "BFS `O(b^d)` RAM, DFS `O(b*m)`, **IDDFS combines complete+optimal+`O(b*d)` linear RAM**; Bidir = `O(b^(d/2))`.",
            "Alpha-Beta prunes when `alpha >= beta` slashing `O(b^m) -> O(b^(m/2))` preserving identical Minimax move!",
            "FOL `ForAll/Exists`, Modus Tollens (`P->Q, ~Q => ~P`), Resolution refutes CNF; Frames = slots/fillers.",
            "Softmax sums to `1.0`; Logistic Regression = Classification; Stemming chops vs Lemmatization uses dictionary (`better->good`).",
        ],
    ),
    "ecom": (
        "E-Commerce Analogies, Payment Traps & Rapid Revision",
        [
            ("SSL vs SET (`Dual Signature`)", "SSL puts your card & shopping list inside one sealed courier bag for the shopkeeper; SET uses two locked pouches so shopkeeper sees ONLY items & bank sees ONLY card!"),
            ("Marketplace vs Inventory", "Marketplace (`Amazon IN`) = Shopping Mall renting stalls to independent shops; Inventory = Big Bazaar owning every shelf item."),
            ("Bullwhip Effect (`SCM`)", "One shopper sneeze at retail becomes a 10x panic warehouse order upstream unless automated EDI shares live POS demand!"),
            ("Clickwrap vs Browsewrap", "Clickwrap makes you actively tick `'I Agree'` before paying; Browsewrap hides rules in tiny unread footer links."),
        ],
        [
            "**B2B generates ~80% revenue** (`IndiaMART`); `OLX/eBay` = C2C; `boAt` = D2C; `Upwork` = C2B; `E-Business > E-Commerce`.",
            "Kalakota 4 Layers + I-way (`NSFNET`, `ISOC/IETF/ICANN`); EDI = **ANSI X12** (US) & **UN/EDIFACT** (Global) via VAN/AS2.",
            "UPI (`Rs 1L` / `5L` tax), IMPS (`Rs 5L` instant), NEFT (`24x7` 48 batches, no min), **RTGS (`Min Rs 2L`!)**; Chaum Blind Sig.",
            "Symmetric keys = `N(N-1)/2` vs Asymmetric `2N`; DMZ sits between outer & inner firewalls (`PCI-DSS` bans CVV storage).",
            "IT Act `2000` (`Sec 10A` e-contracts, `66C/D`, `79`), CPA Rules `2020` (`48h ack/1mo`), DPDP `2023`, CGST `Sec 52` (`0.5%` TCS), `BOPIS`.",
        ],
    ),
    "multimedia": (
        "Multimedia Analogies, Math Shortcuts & Exam Recap",
        [
            ("Nyquist & Aliasing (`44.1 kHz`)", "Filming a spinning car wheel too slowly makes spokes look like they spin backward (`Aliasing`) — capture at `>= 2x` top frequency!"),
            ("MIDI vs MP3 (`PYQ`)", "MIDI is musical sheet notes (`~30 KB`) telling a piano which keys to hit; MP3 is the actual live studio recording (`~4 MB`) preserving voice!"),
            ("RGB vs CMYK", "RGB mixes colored stage spotlights (`R+G+B = White`); CMYK mixes paint buckets (`absorbs light -> Key Black K crispness`)."),
            ("FK vs IK Rigging", "FK = rotating upper arm then forearm robotically; IK = grabbing a puppet's hand so elbow & shoulder follow naturally!"),
        ],
        [
            "5 Elements: Text, Graphics (static) + Audio, Video, Animation (time-based); Hypermedia links rich interactive nodes.",
            "Optical Lasers: **CD** `700MB (780nm)`, **DVD** `4.7/8.5GB (650nm)`, **Blu-Ray** `25GB (405nm)` — shorter wavelength = higher GB!",
            "Kerning (`pair AV`), Tracking (`word`), Leading (`line gap`); Image bytes = `(W*H*bpp)/8`; Print `>= 300 DPI`; SVG infinite scale.",
            "Video: **India = PAL (`25 fps, 625L`)**, US = NTSC (`30 fps, 525L`); MPEG `I` (standalone) > `P` > `B`; `H.265` halves bitrate.",
            "Compression: RLE/Huffman/PNG/FLAC (`Lossless`); JPEG DCT/MP3/MPEG (`Lossy`); Lifecycle: Plan -> Storyboard -> Alpha -> Beta!",
        ],
    ),
}

for _k, (_title, _analogies, _pts) in _X3_DATA.items():
    _an_html = "".join(f"<li><b>{lbl}:</b> {txt}</li>" for lbl, txt in _analogies)
    _pt_html = "".join(f"<li>{p}</li>" for p in _pts)
    _card_html = card(
        _title,
        "MIMP",
        f"<div class='ex-box'><b>Easy Analogies &amp; Core Concepts:</b><ul class='pts'>{_an_html}</ul></div>"
        f"<div class='tip-box'><b>5-Point Exam Hall Checklist:</b><ol class='pts'>{_pt_html}</ol></div>",
        sub="Student-Friendly Mental Models & Rapid Revision Check",
    )
    ENRICH_SPECS[_k].append(("X3. Simple Analogies & Quick Recap", "X3. Recap", "MIMP", _card_html))

from cheat_enrichments_extra import EXTRA_CARDS

for _ek, _ecards in EXTRA_CARDS.items():
    ENRICH_SPECS[_ek].extend(_ecards)

