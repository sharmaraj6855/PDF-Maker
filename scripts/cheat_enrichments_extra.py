"""
Extra High-Yield Syllabus Cards (X4, X5, X6) for the 14 BPSC TRE 4.0 subjects
that needed additional pages to land strictly within the 5-8 page target range.
Pure definitions, worked numericals, code/tracing & verified exam-style MCQs.
"""
from __future__ import annotations

from bpsc_cheat_engine import card, codeblk, mcq_block, pb, pcluster

EXTRA_CARDS: dict[str, list[tuple[str, str, str, str]]] = {
    "os": [
        ("X4. OS Types, System Calls & File Allocation", "X4. SysCalls/FS", "MIMP",
         card("7.4 OS Classifications, Booting Sequence, System Calls & Inode Allocation", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>OS Types &amp; Booting Flow</h3><ul class='pts'>"
              f"<li><b>Batch vs Time-Sharing:</b> Batch groups non-interactive jobs (`FIFO` spool); Time-Sharing (`RR`) gives rapid interactive `quantum` slices!</li>"
              f"<li><b>Hard vs Soft RTOS:</b> Hard RTOS (`VxWorks`, airbag) fails catastrophically on missed deadline; Soft RTOS drops frames gracefully.</li>"
              f"<li><b>Boot Chain:</b> Power On -> POST (ROM BIOS/UEFI) -> MBR/GPT Bootloader (`GRUB`) -> Kernel Load -> `systemd`/`init` (`PID 1`).</li></ul></div>"
              f"<div class='box box-teal'><h3>System Call Categories (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>Process:</b> `fork(), exec(), wait(), exit(), kill()` (`mode switch 1->0`).</li>"
              f"<li><b>File &amp; Device:</b> `open(), read(), write(), lseek(), ioctl()`.</li>"
              f"<li><b>File Allocation:</b> Contiguous (`fast random, ext frag`) -> Linked (`FAT, no ext frag, slow random`) -> <b>Indexed (`UNIX Inode`, direct + single/double/triple indirect)</b>!</li></ul></div></div>"
              f"<div class='fml-box'>UNIX Inode Math: 12 Direct + 1 Single-Ind (B/P) + 1 Double-Ind (B/P)^2 + 1 Triple-Ind (B/P)^3 blocks (B=Block, P=Ptr size)!</div>",
              sub="RTOS, Boot Chain, System Calls & Contiguous/Linked/Inode Allocation")),
        ("X5. Solved OS Numericals & Top 6 Exam MCQs", "X5. MCQs/Num", "MIMP",
         card("7.5 Worked TLB / SRTF Numericals & Top 6 BPSC / GATE OS PYQs", "MIMP",
              f"<div class='ex-box'><b>Solved Numericals:</b> (1) <b>TLB EMAT:</b> Hit ratio `h=0.9`, TLB `20ns`, RAM `100ns` => `0.9(20+100) + 0.1(20+2*100) = 108+22 = 130 ns`! "
              f"(2) <b>Min Deadlock-Free Resources:</b> `3` processes needing max `4` units each => `R_min = 3*(4-1)+1 = 10` units! "
              f"(3) <b>3-Step `fork()`:</b> `fork(); fork(); fork();` creates `2^3 = 8` processes (`7` new children)!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Which scheduling algorithm gives minimum average waiting time?', 'A) FCFS  B) RR  C) SRTF  D) Priority', 'C) SRTF (preemptive SJF) is provably optimal for min average WT.'),
                  ('MIMP', 'GATE PYQ', 'Belady anomaly (more frames -> more faults) can occur in?', 'A) LRU  B) Optimal  C) FIFO  D) LFU', 'C) Only non-stack algorithm FIFO suffers Belady anomaly; LRU & OPT obey stack property.'),
                  ('IMP', 'STET PYQ', 'After exec() succeeds inside a child process, what happens to PID?', 'A) New PID  B) Same PID retained  C) Zero  D) Killed', 'B) exec() overlays code/data keeping exact same PID intact.'),
                  ('MIMP', 'GATE PYQ', 'Counting Semaphore init = 7; after 20 P() and 15 V() ops, value is?', 'A) 2  B) -2  C) 12  D) 5', 'A) 7 - 20 + 15 = 2 (no blocked tasks remain).'),
                  ('IMP', 'Practice', 'Thrashing happens mainly when?', 'A) CPU > 95%  B) Excessive page swapping drops CPU utilization  C) Disk full  D) Cache hits 100%', 'B) Fix thrashing using Working-Set Model or Page-Fault Frequency.'),
                  ('MIMP', 'Practice', 'Which memory partition scheme completely eliminates external fragmentation?', 'A) Variable  B) Compaction  C) Paging  D) Buddy', 'C) Fixed-size Paging eliminates external fragmentation (leaving only <= 0.5 page internal).'),
              ])}",
              sub="TLB Math, Deadlock Bound & Verified Exam Questions")),
    ],
    "dbms": [
        ("X4. ER Mapping, Indexing & Distributed/NoSQL Models", "X4. ER/NoSQL", "MIMP",
         card("7.4 ER-to-Relational Table Rules, File Indexing & NoSQL CAP Theorem", "MIMP",
              f"<table><tr><th>Concept</th><th>Core Rule / Structure</th><th>Key Exam Takeaway</th><th>Priority</th></tr>"
              f"<tr><td><b>ER -> Tables (`PYQ`)</b></td><td>Strong Entity = 1 table; M:N Rel = <b>Separate Table</b>; 1:N = FK on N-side</td><td>Weak entity (`double rect`) combines Owner PK + Partial Key!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Dense vs Sparse</b></td><td>Dense = 1 index entry per record; Sparse = 1 per block</td><td>Sparse requires file sorted on search key (`Clustered`); less RAM!</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Views &amp; Sec</b></td><td>Virtual relation (`stored SELECT query`); Materialized stores rows</td><td>Enforces logical data independence &amp; column-level authorization.</td><td>{pb('IMP')}</td></tr>"
              f"<tr><td><b>NoSQL &amp; CAP</b></td><td>Pick any 2: <b>Consistency, Availability, Partition Tolerance</b></td><td>MongoDB (Doc), Redis (Key-Val), Cassandra (Col), Neo4j (Graph).</td><td>{pb('MIMP')}</td></tr></table>"
              f"<div class='tip-box'><b>Participation Shortcut:</b> Total (`double line`) on 1-side of 1:1 allows merging both entities safely into ONE table without NULL wastage!</div>",
              sub="ER Table Count, Sparse Index, Materialized Views & NoSQL CAP")),
        ("X5. Solved Closure/B+ Numericals & Top 6 DBMS PYQs", "X5. MCQs/Num", "MIMP",
         card("7.5 Candidate Key Closure, B+ Tree Order & Top 6 BPSC / GATE DBMS PYQs", "MIMP",
              f"<div class='ex-box'><b>Solved Numericals:</b> (1) <b>Candidate Keys:</b> Given `R(A,B,C,D)` with `A->B, B->C, C->A`. `D` never appears on RHS => `D` MUST be in every key! Test `(AD)+ = ABCD`, `(BD)+ = ABCD`, `(CD)+ = ABCD` => <b>3 Candidate Keys</b> (`AD, BD, CD`), Prime attributes = `A,B,C,D`! "
              f"(2) <b>B+ Tree Non-Leaf Order `p`:</b> Block `1024B`, Key `10B`, Block Ptr `6B` => `6*p + 10*(p-1) <= 1024 => 16p <= 1034 => p = 64`!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Which normal form eliminates transitive dependency of non-prime on candidate key?', 'A) 1NF  B) 2NF  C) 3NF  D) 4NF', 'C) 2NF removes partial dependency; 3NF removes transitive; BCNF ensures every LHS is Super Key.'),
                  ('MIMP', 'GATE PYQ', 'Maximum superkeys on relation of n attributes if only attribute A is candidate key?', 'A) 2^n  B) 2^(n-1)  C) 2^n - 1  D) n!', 'B) A must be present (1 choice), remaining n-1 attributes each in/out => 2^(n-1) superkeys!'),
                  ('MIMP', 'GATE PYQ', 'Strict 2PL protocol guarantees which schedule properties?', 'A) View only  B) Conflict Serializable & Recoverable/Cascadeless  C) Deadlock-free  D) Starvation-free', 'B) Strict 2PL guarantees Conflict Serializability + Cascadeless Recovery (deadlocks still possible).'),
                  ('IMP', 'STET PYQ', 'Division operation in Relational Algebra is used for queries involving?', 'A) OR condition  B) Pattern match  C) ALL / Universal quantifier  D) NULL removal', 'C) R / S finds tuples in R matching EVERY tuple in S (For-all queries).'),
                  ('MIMP', 'Practice', 'Which lock mode conflict breaks Durability/Dirty Read if released early?', 'A) S-S  B) X-lock dirty uncommitted read  C) Intent lock  D) Read-only', 'B) Releasing exclusive X-lock before COMMIT causes Dirty Read & Cascading Rollback.'),
                  ('IMP', 'Practice', 'B+ Tree stores actual data record pointers ONLY in?', 'A) Root  B) Internal nodes  C) Leaf nodes linked sequentially  D) Hash bucket', 'C) B+ internal nodes hold routing keys + block ptrs ONLY, giving higher fan-out & fast range scan!'),
              ])}",
              sub="Superkey Formula 2^(n-1), B+ Order & Exam Questions")),
    ],
    "sql": [
        ("X4. CTEs, Triggers, Stored Procs & Three-Valued Logic", "X4. CTE/Triggers", "MIMP",
         card("6.4 CTEs (`WITH`), Triggers, Procedures, Indexes & NULL 3-Valued Logic", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>CTEs, Views, Triggers &amp; Procedures</h3>"
              f"{codeblk('''WITH HighSal AS (
  SELECT dept_id, AVG(sal) AS av FROM Emp GROUP BY dept_id
)
SELECT e.name, h.av FROM Emp e JOIN HighSal h ON e.dept_id=h.dept_id;
-- Trigger logs salary cuts automatically (BEFORE/AFTER UPDATE)''', 'Rows above/per dept', 'SQL')}</div>"
              f"<div class='box box-teal'><h3>NULL 3-Valued Logic &amp; Index Trade-off</h3><ul class='pts'>"
              f"<li><b>NULL Trap (`PYQ`):</b> `NULL = NULL` returns `UNKNOWN` (NOT True!); always use `IS NULL` or `COALESCE(col, 0)`.</li>"
              f"<li><b>`NOT IN (10, NULL)`:</b> Evaluates `x != 10 AND x != NULL` => <b>0 rows returned!</b> Always filter NULLs or use `NOT EXISTS`!</li>"
              f"<li><b>Indexes:</b> B-Tree speeds up `SELECT/WHERE/JOIN` dramatically (`O(log N)`), but slightly slows `INSERT/UPDATE/DELETE` maintenance!</li></ul></div></div>",
              sub="Common Table Expressions, Triggers, B-Tree Indexes & NOT IN NULL Trap")),
        ("X5. Tricky SQL Query Traces & Top 6 Exam MCQs", "X5. SQL MCQs", "MIMP",
         card("6.5 Real-World SQL Snippets (`Nth Salary`, `Self-Join`) & Top 6 Exam MCQs", "MIMP",
              f"<div class='ex-box'><b>Must-Memorize Interview / Exam Queries:</b> "
              f"(1) <b>2nd Highest Salary:</b> `SELECT MAX(sal) FROM Emp WHERE sal &lt; (SELECT MAX(sal) FROM Emp);` (or `DENSE_RANK() OVER (ORDER BY sal DESC) = 2`). "
              f"(2) <b>Employee + Manager (`Self Join`):</b> `SELECT e.name, m.name FROM Emp e LEFT JOIN Emp m ON e.mgr_id = m.emp_id;` "
              f"(3) <b>Duplicate Emails:</b> `SELECT email FROM Users GROUP BY email HAVING COUNT(*) &gt; 1;`</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Which clause filters aggregated groups AFTER GROUP BY execution?', 'A) WHERE  B) HAVING  C) ORDER BY  D) DISTINCT', 'B) Execution: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT.'),
                  ('MIMP', 'GATE PYQ', 'If Table T has 5 rows (2 NULLs in col X), what does COUNT(*) vs COUNT(X) return?', 'A) 5 & 5  B) 3 & 3  C) 5 & 3  D) 3 & 5', 'C) COUNT(*) counts all 5 rows; COUNT(col) ignores NULL values returning 3!'),
                  ('MIMP', 'STET PYQ', 'Which command deletes all rows cleanly without logging individual deletes & cannot be rolled back easily?', 'A) DELETE  B) DROP  C) TRUNCATE  D) REMOVE', 'C) TRUNCATE is DDL (deallocates pages, resets identity, faster than row-by-row DML DELETE).'),
                  ('IMP', 'Practice', 'Table A (4 rows) CROSS JOIN Table B (3 rows) outputs how many rows?', 'A) 4  B) 7  C) 12  D) 1', 'C) Cartesian product M * N = 4 * 3 = 12 rows.'),
                  ('MIMP', 'GATE PYQ', 'Result of SELECT * FROM T WHERE col = NULL?', 'A) NULL rows  B) Error  C) Empty set (0 rows)  D) All rows', 'C) col = NULL evaluates to UNKNOWN, never TRUE! Use col IS NULL.'),
                  ('IMP', 'Practice', 'DCL commands in SQL used for user access rights are?', 'A) COMMIT / ROLLBACK  B) GRANT / REVOKE  C) CREATE / ALTER  D) INSERT / UPDATE', 'B) GRANT gives privileges, REVOKE removes them; COMMIT/ROLLBACK are TCL.'),
              ])}",
              sub="2nd Highest Salary, Self-Join & Verified SQL Exam Traps")),
    ],
    "coa": [
        ("X4. RTL Micro-operations, Control Unit & I/O Modes", "X4. RTL/CU/IO", "MIMP",
         card("7.4 Register Transfer Language (RTL), Hardwired vs Microprogrammed CU & I/O", "MIMP",
              f"<table><tr><th>Subsystem</th><th>Key Design / Signals</th><th>Critical COA Comparison / Fact</th><th>Priority</th></tr>"
              f"<tr><td><b>RTL &amp; Common Bus</b></td><td>`T1: AR <- PC`, MUX select `S2 S1 S0`</td><td>`n` registers of `k` bits need `k` MUXs of size `n:1`; Tri-state buffers avoid wire fan-in!</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Basic Instructions</b></td><td>`Opcode 111 + I=0` (Reg), `I=1` (I/O), `000..110` (Mem)</td><td><b>16-bit Instr:</b> `1-bit I + 3-bit Opcode + 12-bit Address` (`4K x 16` RAM = 4096 words!).</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Hardwired vs Microprog</b></td><td>Logic Gates (RISC, fast) vs Control ROM (CISC, flexible)</td><td><b>Horizontal u-Instr:</b> 1 bit/signal (`wide, zero decode delay`); <b>Vertical:</b> Encoded (`narrow, decoder`).</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>I/O Transfers (`PYQ`)</b></td><td>Programmed (CPU polls), Interrupt, <b>DMA (`Hold/HLDA`)</b></td><td>DMA steals bus cycles (`Cycle Stealing` / `Burst`) moving disk blocks directly to RAM bypassing CPU!</td><td>{pcluster()}</td></tr></table>",
              sub="16-Bit Mano Instruction Format, Horizontal/Vertical CU & DMA Cycle Stealing")),
        ("X5. Solved IEEE-754 / Cache / Pipeline Math & Top 6 COA MCQs", "X5. MCQs/Num", "MIMP",
         card("7.5 Step-by-Step COA Numericals & Top 6 BPSC / GATE COA PYQs", "MIMP",
              f"<div class='ex-box'><b>Solved Numericals:</b> (1) <b>IEEE-754 Single Precision of `-12.5`:</b> `-1100.1 = -1.1001 * 2^3` => `S=1`, Biased Exp `127+3 = 130 = 10000010`, Mantissa `100100...0` => `0xC1480000`! "
              f"(2) <b>4-Way Cache Tag Bits:</b> `32-bit` CPU addr, `64 KB` cache, `64B` block => Block Offset = `6b`, Total blocks `= 1024`, Sets `= 1024/4 = 256` => Index `= 8b`, Tag `= 32 - 8 - 6 = 18 bits`! "
              f"(3) <b>5-Stage Pipeline Speedup (`100` instrs):</b> `500 / (5 + 99) = 500/104 = 4.81x`!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Which register holds the memory address of the NEXT instruction to be fetched?', 'A) IR  B) MAR  C) PC  D) AC', 'C) Program Counter (PC) points to next instruction; MAR holds active memory read/write address.'),
                  ('MIMP', 'GATE PYQ', 'Booth multiplication performs (A - M) operation when bit pair (Q0, Q-1) equals?', 'A) 00  B) 01  C) 10  D) 11', 'C) 10 -> A = A - M; 01 -> A = A + M; 00 or 11 -> shift only!'),
                  ('MIMP', 'GATE PYQ', 'Which cache mapping has ZERO conflict misses (lowest miss rate)?', 'A) Direct  B) 2-Way Set  C) Fully Associative  D) Victimless Direct', 'C) Fully Associative allows placement in ANY cache block (high tag comparator cost).'),
                  ('IMP', 'STET PYQ', 'Write-Back cache keeps RAM updated using which extra bit per cache block?', 'A) Valid bit  B) Parity bit  C) Dirty (Modified) bit  D) Use bit', 'C) Dirty bit = 1 means block was modified in cache and must be written to RAM on eviction.'),
                  ('MIMP', 'GATE PYQ', 'Register Renaming completely eliminates which false pipeline hazards?', 'A) RAW  B) WAR & WAW  C) Structural  D) Branch Control', 'B) Anti (WAR) and Output (WAW) dependencies vanish when architectural registers map to fresh physical ones.'),
                  ('IMP', 'Practice', 'Little-Endian stores LSB (Least Significant Byte) at?', 'A) Highest memory address  B) Lowest memory address  C) CPU Flag  D) Stack base', 'B) x86 Little-Endian puts LSB at lowest address; Network byte order is Big-Endian.'),
              ])}",
              sub="IEEE-754 Trace, Cache Set-Associative Tag & Exam Questions")),
    ],
    "toc": [
        ("X4. Arden's Theorem, Pumping Lemma & Normal Forms", "X4. Arden/CNF", "MIMP",
         card("7.4 Arden's Theorem, Chomsky Normal Forms & Determinism vs Nondeterminism", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Arden's Theorem &amp; Pumping Lemma</h3><ul class='pts'>"
              f"<li><b>Arden's Thm (`DFA -> Regex`):</b> If `P` does NOT contain `epsilon`, `R = Q + R*P` has unique solution <b>`R = Q * P*`</b>!</li>"
              f"<li><b>Pumping Lemma (`Negative Proof`):</b> Splits string `w = xyz` (`|xy| <= p`, `|y| >= 1`) so `xy^i z in L`. Disproves `a^n b^n` as Regular (`1-way finite memory fails`).</li>"
              f"<li><b>CFL Pumping:</b> Splits `z = uvwxy` (`|vwx| <= p`) -> proves `a^n b^n c^n` &amp; `ww` are NOT Context-Free (`CSL`)!</li></ul></div>"
              f"<div class='box box-teal'><h3>CNF, GNF &amp; PDA Power (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>CNF (`A -> BC | a`):</b> Clean parse tree height; string of length `n` ALWAYS takes exact <b>`2n - 1` derivation steps</b>!</li>"
              f"<li><b>GNF (`A -> a alpha`):</b> Terminal first! Every derivation step generates 1 terminal (`<= n` steps).</li>"
              f"<li><b>DPDA vs NPDA:</b> Strict! `L = {{a^n b^n}}` is DCFL, while palindrome `{{ww^R}}` requires NPDA (`NPDA > DPDA`)!</li></ul></div></div>",
              sub="Arden Equation R=QP*, CNF 2n-1 Steps & DPDA vs NPDA Strict Subset")),
        ("X5. Decidability Tables & Top 6 Exam-Level TOC MCQs", "X5. TOC MCQs", "MIMP",
         card("7.5 Decidable vs Undecidable Matrix & Top 6 BPSC / GATE TOC PYQs", "MIMP",
              f"<table><tr><th>Decision Problem</th><th>Regular (DFA)</th><th>CFL (CFG)</th><th>TM (RE)</th></tr>"
              f"<tr><td><b>Emptiness (`L = phi?`) &amp; Membership</b></td><td>Decidable</td><td>Decidable (`CYK O(n^3)`)</td><td>Undecidable (`HALT`, `ATM`)</td></tr>"
              f"<tr><td><b>Equivalence (`L1 = L2?`) &amp; Ambiguity</b></td><td>Decidable (`Min DFA`)</td><td><b>UNDECIDABLE!</b></td><td>Undecidable (`Rice's Thm`)</td></tr></table>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Minimum states in DFA over {a,b} accepting strings ending with \"ab\"?', 'A) 2  B) 3  C) 4  D) 5', 'B) Pattern of length k needs k+1 states -> len(\"ab\")=2 => 2+1 = 3 states!'),
                  ('MIMP', 'GATE PYQ', 'Which language class is NOT closed under Intersection or Complementation?', 'A) Regular  B) CFL  C) DCFL  D) Recursive', 'B) CFL is closed under Union/Concat/Kleene*, NOT Intersection or Complement (DCFL IS closed under complement!).'),
                  ('MIMP', 'GATE PYQ', 'Moore machine with input length n produces output string of length?', 'A) n-1  B) n  C) n+1  D) 2n', 'C) Moore emits initial output from start state BEFORE reading first symbol -> n+1 outputs (Mealy -> n).'),
                  ('IMP', 'STET PYQ', 'Number of derivation steps to produce a string of length n in Chomsky Normal Form?', 'A) n  B) 2n  C) 2n - 1  D) n^2', 'C) (n-1) binary splits + n terminal replacements = 2n - 1 steps!'),
                  ('MIMP', 'GATE PYQ', 'Complement of Recursive language is always?', 'A) Not RE  B) Context-Free  C) Recursive  D) Regular', 'C) Recursive (Decidable) languages are closed under complement; RE is NOT unless co-RE too!'),
                  ('IMP', 'Practice', 'If every state-transition of NFA can produce 2^n subsets, subset DFA upper bound is?', 'A) n^2  B) 2^n  C) n!  D) 2n', 'B) Powerset construction produces up to 2^n states in equivalent DFA.'),
              ])}",
              sub="CYK Complexity, Undecidable CFG Ambiguity & Verified TOC MCQs")),
    ],
    "ethics": [
        ("X4. IT Act 2000 Sections, Penalties & DPDP Act 2023 Roles", "X4. IT Act/DPDP", "MIMP",
         card("6.4 Important IT Act 2000 Sections, Penalties & DPDP Act 2023 Governance", "MIMP",
              f"<table><tr><th>Section / Act</th><th>Offence / Provision</th><th>Punishment / Exam Key Fact</th><th>Priority</th></tr>"
              f"<tr><td><b>Sec 43 &amp; Sec 65</b></td><td>Unauthorized access / Virus (`43`) · Source-code tamper (`65`)</td><td>Civil compensation (`43`); up to `3 yrs` jail / `Rs 2L` fine (`65`)!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Sec 66C &amp; 66D</b></td><td><b>Identity Theft (`66C`)</b> · Cheating by Personation (`66D`)</td><td>Up to `3 yrs` jail + `Rs 1L` fine (passwords, OTP/UPI phishing scams)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Sec 66E &amp; 66F</b></td><td>Violation of bodily privacy (`66E`) · <b>Cyber Terrorism (`66F`)</b></td><td>`66F`: up to <b>Life Imprisonment</b> (critical national infra attacks!)</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Sec 70B &amp; Sec 79</b></td><td><b>CERT-In (`70B`)</b> national incident node · <b>Safe Harbour (`79`)</b></td><td>Intermediaries immune if exercising due diligence (`6h` incident report!)</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>DPDP Act 2023</b></td><td><b>Data Principal</b> (you) vs <b>Data Fiduciary</b> (company)</td><td>Explicit consent + Right to Erasure; penalties up to <b>Rs 250 Crore</b>!</td><td>{pcluster()}</td></tr></table>",
              sub="Sections 43/65/66C-F/70B/79 & Data Principal vs Fiduciary Roles")),
        ("X5. UGC Plagiarism Levels, E-Waste & Top 6 Law/Ethics MCQs", "X5. MCQs/IPR", "MIMP",
         card("6.5 Plagiarism Thresholds, IPR Terms, E-Waste & Top 6 Exam MCQs", "MIMP",
              f"<div class='ex-box'><b>Academic Plagiarism (UGC 2018):</b> <b>Level 0</b> (`<=10%` no penalty), <b>Level 1</b> (`10–40%` revise within 6 mo), <b>Level 2</b> (`40–60%` debarred 1 yr), <b>Level 3</b> (`>60%` registration cancelled!). "
              f"<b>E-Waste Management:</b> Hazardous `Pb, Hg, Cd, Cr6+` toxic metals handled via <b>3Rs</b>, <b>RoHS</b> limits &amp; <b>EPR</b> (Extended Producer Responsibility).</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Indian Information Technology Act was enacted in which year (amended in 2008)?', 'A) 1998  B) 2000  C) 2005  D) 2010', 'B) IT Act 2000 enacted (effective Oct 17, 2000); Sec 66A later struck down by SC (2015).'),
                  ('MIMP', 'BPSC PYQ', 'Stealing someone password or Aadhaar/credit identity falls under IT Act Section?', 'A) Sec 43  B) Sec 66C  C) Sec 67  D) Sec 79', 'B) Section 66C specifically covers Identity Theft; 66D covers cheating by personation.'),
                  ('MIMP', 'STET PYQ', 'In India, Patent protection term for a novel technical invention lasts?', 'A) 10 yrs  B) 20 yrs  C) 60 yrs  D) Lifetime', 'B) Patent = 20 yrs from filing; Trademark = 10 yrs (renewable); Copyright = Life + 60 yrs!'),
                  ('IMP', 'Practice', 'Which FOSS license enforces Copyleft (derivatives MUST remain open-source)?', 'A) MIT  B) BSD  C) Apache 2.0  D) GNU GPL', 'D) GNU GPL is viral Copyleft; MIT/BSD/Apache are Permissive licenses.'),
                  ('MIMP', 'Practice', 'Under DPDP Act 2023, the individual whose personal data is collected is called?', 'A) Data Processor  B) Data Fiduciary  C) Data Principal  D) Controller', 'C) Data Principal = user/citizen; Data Fiduciary determines purpose & means of processing.'),
                  ('IMP', 'Practice', 'Up to what similarity % is exempted (Level 0) under UGC Plagiarism regulations?', 'A) 5%  B) 10%  C) 25%  D) 40%', 'B) Up to 10% minor similarities incur zero penalty under UGC 2018.'),
              ])}",
              sub="UGC Levels 0-3, Patent/Copyright Terms, EPR & Verified Cyber Law MCQs")),
    ],
    "ai": [
        ("X4. Knowledge Representation, Bayes, Fuzzy Sets & NLP", "X4. KR/Bayes/NLP", "MIMP",
         card("7.4 Frames, Non-Monotonic Logic, Bayes Rule, Fuzzy Logic & NLP Pipeline", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>KR, Non-Monotonic &amp; Bayes Rule</h3><ul class='pts'>"
              f"<li><b>Semantic Net vs Frames:</b> Graph of `IS-A/HAS-A` nodes vs Object-like records with Slots, Facets &amp; Default Fillers (`Minsky 1974`).</li>"
              f"<li><b>Non-Monotonic (`TMS`):</b> New facts CAN retract old assumptions (e.g., `Bird -> flies` retracted when told `Tweety is a Penguin`)!</li>"
              f"<li><b>Bayes Formula (`PYQ`):</b> `P(H|E) = P(E|H)*P(H) / P(E)` updates belief dynamically using evidence!</li></ul></div>"
              f"<div class='box box-teal'><h3>Fuzzy Sets &amp; NLP Processing Steps</h3><ul class='pts'>"
              f"<li><b>Fuzzy Logic (`Zadeh 1965`):</b> Degree of truth in `[0, 1]`; `Union = max(A,B)`, `Inter = min(A,B)`, `Complement = 1 - A`!</li>"
              f"<li><b>NLP Stages:</b> Lexical (Tokens) -> Syntactic (Parse Tree) -> Semantic (Meaning) -> Discourse -> Pragmatic (Context)!</li>"
              f"<li><b>TF-IDF (`IR`):</b> Down-weights frequent common words (`the`) &amp; boosts rare topic terms!</li></ul></div></div>",
              sub="Frames, Belief Retraction, Bayes Posterior, Fuzzy Max/Min & 5 NLP Stages")),
        ("X5. Confusion Matrix, Search Trace & Top 6 Exam AI MCQs", "X5. AI MCQs", "MIMP",
         card("7.5 Solved A* / Confusion Matrix Calculations & Top 6 BPSC / GATE AI PYQs", "MIMP",
              f"<div class='ex-box'><b>Solved Confusion Matrix (`TP=40, FP=10, FN=20, TN=30`, Total=100):</b> "
              f"<b>Accuracy</b> = `(40+30)/100 = 70%`; <b>Precision</b> = `40/(40+10) = 80%`; <b>Recall (Sensitivity)</b> = `40/(40+20) = 66.7%`; <b>F1-Score</b> = `2*0.80*0.667 / (0.80+0.667) = 72.7%`! "
              f"<b>Fuzzy Check (`mu_A=0.7, mu_B=0.4`):</b> `A OR B = 0.7`, `A AND B = 0.4`, `NOT A = 0.3`.</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Who coined the term \"Artificial Intelligence\" at the 1956 Dartmouth Conference?', 'A) Alan Turing  B) John McCarthy  C) Marvin Minsky  D) Geoffrey Hinton', 'B) John McCarthy coined AI (1956) and created LISP; Alan Turing proposed the Imitation Game (1950).'),
                  ('MIMP', 'GATE PYQ', 'Which uninformed search uses linear O(b*d) memory while remaining complete and optimal?', 'A) BFS  B) DFS  C) IDDFS  D) Greedy Best-First', 'C) Iterative Deepening DFS matches BFS optimality/completeness with DFS O(b*d) space!'),
                  ('MIMP', 'GATE PYQ', 'A* search is guaranteed optimal on graph search when heuristic h(n) is?', 'A) Zero only  B) Inconsistent  C) Admissible & Consistent  D) Overestimating', 'C) Admissible h(n) <= h*(n) guarantees tree optimality; Consistency (triangle ineq) secures graph optimality.'),
                  ('MIMP', 'STET PYQ', 'In Expert Systems, backward chaining starts from goal and works toward facts. Best example?', 'A) DENDRAL  B) MYCIN  C) XCON  D) ELIZA', 'B) MYCIN (medical blood-infection diagnosis) used backward chaining with Certainty Factors (CF).'),
                  ('IMP', 'Practice', 'Which reasoning adds new facts WITHOUT invalidating previously derived conclusions?', 'A) Non-monotonic  B) Monotonic  C) Abductive  D) Fuzzy', 'B) Classical Propositional/FOL logic is Monotonic; Default/TMS reasoning is Non-monotonic.'),
                  ('MIMP', 'Practice', 'Single-layer Perceptron fails on which linearly inseparable Boolean gate?', 'A) AND  B) OR  C) NOT  D) XOR', 'D) Minsky & Papert (1969) proved 1-layer Perceptron cannot learn XOR/XNOR without hidden layers!'),
              ])}",
              sub="Accuracy/Precision/Recall/F1 Math & Verified AI Exam Questions")),
    ],
    "dl": [
        ("X4. Number Systems, Codes & Hamming Error Detection", "X4. Num/Hamming", "MIMP",
         card("6.4 Signed Complements, Excess-3/Gray Codes & Hamming Distance Math", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Number System &amp; Complement Ranges (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>n-bit Signed Ranges:</b> Sign-Mag &amp; 1's Comp: `-(2^(n-1)-1)` to `+(2^(n-1)-1)` (two zeros `+0/-0`); <b>2's Comp:</b> `-(2^(n-1))` to `+(2^(n-1)-1)` (unique zero!).</li>"
              f"<li><b>Overflow Rule:</b> Occurs ONLY if adding same-sign numbers gives opposite sign (`C_in != C_out` into MSB)!</li>"
              f"<li><b>Binary <-> Gray:</b> `G_n = B_n`, `G_i = B_(i+1) XOR B_i` (`1-bit unit-distance change prevents race glitch!`).</li></ul></div>"
              f"<div class='box box-teal'><h3>BCD, Excess-3 &amp; Hamming Code</h3><ul class='pts'>"
              f"<li><b>BCD (8421):</b> Invalid states `1010..1111`; correction adds `+6 (0110)` when digit &gt; 9 or carry=1!</li>"
              f"<li><b>Self-Complementing Codes:</b> <b>Excess-3 (`BCD + 3`)</b> and `2421` (`9's comp = bitwise 1's comp`)!</li>"
              f"<li><b>Hamming SEC:</b> Parity bits `r` satisfy <b>`2^r >= m + r + 1`</b>; `d_min >= 2t+1` corrects `t`-bit errors!</li></ul></div></div>",
              sub="2's Complement Overflow, Unit-Distance Gray, BCD +6 & Hamming 2^r Rule")),
        ("X5. Universal Gate Counts, Flip-Flops, Counters & DAC/ADC", "X5. Gates/FF/ADC", "MIMP",
         card("6.5 Minimal NAND/NOR Counts, Flip-Flop Excitation & Counters/ADC", "MIMP",
              f"<table><tr><th>Circuit / Gate</th><th>Minimal Universal Count (`NAND` / `NOR`)</th><th>Key Characteristic / State Equation</th><th>Priority</th></tr>"
              f"<tr><td><b>NOT / AND / OR</b></td><td>NOT: `1/1` · AND: `2/3` · OR: `3/2`</td><td>NAND = Bubbled-OR; NOR = Bubbled-AND (DeMorgan's dual!)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>XOR / XNOR (`PYQ`)</b></td><td>XOR: <b>`4 NAND / 5 NOR`</b> · XNOR: `5 NAND / 4 NOR`</td><td>Odd-1s detector (`A XOR 1 = A'`, `A XOR A = 0`)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>JK / D / T Flip-Flop</b></td><td>`Q(t+1) = JQ' + K'Q` · `Q(t+1) = D` · `T XOR Q`</td><td><b>Race-Around (`J=K=1`):</b> Fixed by Edge-Triggering or <b>Master-Slave JK</b>!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Counters &amp; Shift Reg</b></td><td><b>Mod-N Ripple</b> (`ceil(log2 N)` FFs); <b>Ring (`N`) vs Johnson (`2N`)</b></td><td>N-bit ADC comparators: <b>Flash = `2^N - 1`</b> (fastest!); Dual-Slope (most noise immune).</td><td>{pb('MIMP')}</td></tr></table>",
              sub="4-NAND XOR Rule, Master-Slave Race Fix, Johnson 2N & Flash ADC")),
        ("X6. Solved Conversion/K-Map Examples & Top 6 DL MCQs", "X6. DL MCQs", "MIMP",
         card("6.6 Worked Base Conversions, MUX Realization & Top 6 BPSC / GATE DL PYQs", "MIMP",
              f"<div class='ex-box'><b>Worked Solutions:</b> (1) `(101101)_2 -> Gray`: `1 (1^0=1) (0^1=1) (1^1=0) (1^0=1) (0^1=1) = 111011_G`! "
              f"(2) <b>Hamming Bits for `m=7` data bits:</b> Try `r=4 => 2^4 = 16 >= 7 + 4 + 1 = 12` (YES -> 4 parity bits)! "
              f"(3) <b>3-Var Function via `4:1 MUX`:</b> Connect `A,B` to Select lines `S1,S0` and express each input `I0..I3` in `{{0, 1, C, C'}}`!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Minimum number of 2-input NAND gates needed to build one 2-input XOR gate?', 'A) 2  B) 3  C) 4  D) 5', 'C) 4 NAND gates (and 5 NOR gates) implement 2-input XOR.'),
                  ('MIMP', 'GATE PYQ', 'Range of 8-bit numbers in 2 complement representation is?', 'A) -127 to +127  B) -128 to +127  C) -256 to +255  D) 0 to 255', 'B) -2^(8-1) to +2^(8-1)-1 = -128 to +127.'),
                  ('MIMP', 'STET PYQ', 'How many Flip-Flops are minimum to build a MOD-10 (Decade) asynchronous counter?', 'A) 3  B) 4  C) 5  D) 10', 'B) 2^n >= 10 => n = 4 Flip-Flops (6 unused states 1010..1111 skipped via NAND reset).'),
                  ('IMP', 'GATE PYQ', 'For a 4-bit Johnson counter, total number of valid used states equals?', 'A) 4  B) 8  C) 15  D) 16', 'B) Twisted ring (Johnson) uses 2n = 8 states; plain Ring uses n = 4 states!'),
                  ('MIMP', 'Practice', 'Which code is BOTH unweighted AND self-complementing?', 'A) Gray  B) 8421 BCD  C) Excess-3  D) ASCII', 'C) Excess-3 is unweighted (BCD + 3) and self-complementing (1s comp gives 9s comp).'),
                  ('IMP', 'Practice', 'Race-around condition happens in level-triggered JK Flip-Flop when?', 'A) J=0,K=0  B) J=0,K=1  C) J=1,K=0  D) J=1,K=1 & Clock width > t_pd', 'D) Output toggles uncontrollably inside single clock pulse unless Master-Slave or Edge trigger used.'),
              ])}",
              sub="Gray XOR Trace, Hamming 4-Bit Check & Verified Digital Logic MCQs")),
    ],
    "se": [
        ("X4. SRS Qualities, Feasibility & Cohesion/Coupling Scales", "X4. SRS/Design", "MIMP",
         card("6.4 IEEE 830 SRS Standards, TELOS Feasibility & Cohesion/Coupling Order", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>SRS Document &amp; Feasibility Study</h3><ul class='pts'>"
              f"<li><b>IEEE 830 SRS Qualities:</b> Correct, Unambiguous, Complete, Consistent, Verifiable, Modifiable &amp; Traceable (`RTM` matrix).</li>"
              f"<li><b>Functional vs Non-Functional:</b> Functional = WHAT system does (`login, pay`); NFR = HOW fast/secure (`latency < 200ms, 99.9% uptime`).</li>"
              f"<li><b>TELOS Feasibility:</b> Technical, Economic (`ROI/NPV`), Legal, Operational &amp; Schedule (`done BEFORE design!`).</li></ul></div>"
              f"<div class='box box-teal'><h3>Cohesion &amp; Coupling Order (`MIMP PYQ`)</h3><ul class='pts'>"
              f"<li><b>Cohesion (Intra-module, HIGHEST Best):</b> <b>Functional (Best!)</b> &gt; Sequential &gt; Communicational &gt; Procedural &gt; Temporal &gt; Logical &gt; Coincidental (Worst).</li>"
              f"<li><b>Coupling (Inter-module, LOWEST Best):</b> <b>Data (Best!)</b> &gt; Stamp (struct) &gt; Control (flag) &gt; Common (global) &gt; Content (Worst!).</li></ul></div></div>",
              sub="High Cohesion + Low Coupling Design Rule & Requirements Traceability")),
        ("X5. White vs Black Box Testing, CMMI & Maintenance Types", "X5. Testing/CMMI", "MIMP",
         card("6.5 Software Testing Pyramid, Maintenance Types & CMMI 5 Maturity Levels", "MIMP",
              f"<table><tr><th>Topic</th><th>Categories / Levels</th><th>Key Exam Distinction</th><th>Priority</th></tr>"
              f"<tr><td><b>Verification vs Validn</b></td><td><b>Verify:</b> \"Building product right?\" (Static) · <b>Valid:</b> \"Right product?\" (Dynamic)</td><td>Inspection/Walkthrough = Verification; System/UAT Testing = Validation!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Testing Levels</b></td><td><b>Unit</b> (Devs, White) -> <b>Integration</b> -> <b>System</b> -> <b>Acceptance</b> (Alpha dev-site vs Beta client-site)</td><td>Regression Testing re-runs past cases after ANY bug fix or code change!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>4 Maintenance Types</b></td><td><b>Corrective</b> (Bugs 20%), <b>Adaptive</b> (OS/Env 25%), <b>Perfective</b> (New features 50%!), Preventive</td><td>Perfective Maintenance takes the BIGGEST (~50%) lifecycle budget!</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>CMMI 5 Levels</b></td><td>1. Initial -> 2. Managed -> 3. Defined -> 4. Quantitatively Managed -> 5. Optimizing</td><td>ISO 9001 certifies quality process; CMMI grades capability maturity 1–5!</td><td>{pb('MIMP')}</td></tr></table>",
              sub="Verification vs Validation, Alpha/Beta, Perfective Cost & CMMI Levels 1-5")),
        ("X6. Solved COCOMO/McCabe Numericals & Top 6 SE MCQs", "X6. SE MCQs", "MIMP",
         card("6.6 Worked McCabe Complexity & COCOMO Formulas + Top 6 Exam MCQs", "MIMP",
              f"<div class='ex-box'><b>Solved Numericals:</b> (1) <b>McCabe Cyclomatic Complexity `V(G)`:</b> Flow graph has `N=10` nodes, `E=13` edges, `P=1` component => `V(G) = E - N + 2P = 13 - 10 + 2 = 5` independent test paths! (Wait: also equals `Decision_Nodes + 1`!) "
              f"(2) <b>Boundary Value Analysis (`BVA`):</b> Valid integer `1..100` generates `4n+1` (`4*1+1=5`) inputs: `{{0, 1, 2, 50, 99, 100, 101}}` (`robust 6n+1`). "
              f"(3) <b>COCOMO Organic (`a=2.4, b=1.05`):</b> For `10 KLOC` => `Effort = 2.4 * 10^1.05 = 26.9 PM`!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Which SDLC model handles high risks via iterative Risk Analysis quadrants?', 'A) Waterfall  B) V-Model  C) Spiral Model (Boehm)  D) Big Bang', 'C) Boehm Spiral model explicitly adds Risk Analysis in every loop quadrant.'),
                  ('MIMP', 'GATE PYQ', 'Most desirable Cohesion & most desirable Coupling in modular design are?', 'A) Logical & Content  B) Functional & Data  C) Coincidental & Common  D) Temporal & Stamp', 'B) High Functional Cohesion + Low Data Coupling yields cleanest modularity.'),
                  ('MIMP', 'GATE PYQ', 'McCabe Cyclomatic Complexity V(G) of graph with E=14 edges, N=10 nodes, P=1?', 'A) 4  B) 5  C) 6  D) 7', 'C) V(G) = E - N + 2P = 14 - 10 + 2(1) = 6 basis paths!'),
                  ('IMP', 'STET PYQ', 'Beta testing of commercial software is conducted by?', 'A) Developers at office  B) Real end-users at customer site  C) Compilers  D) QA team alone', 'B) Alpha = customer at developer site; Beta = real users at customer environment.'),
                  ('MIMP', 'Practice', 'Which software maintenance modifies system to run on newer OS/Cloud hardware?', 'A) Corrective  B) Adaptive  C) Perfective  D) Preventive', 'B) Adaptive adapts to changing environment; Corrective fixes bugs; Perfective adds features.'),
                  ('IMP', 'Practice', 'In Agile Scrum, who prioritizes and owns the Product Backlog?', 'A) Scrum Master  B) Product Owner  C) Tester  D) CEO', 'B) Product Owner owns backlog ROI; Scrum Master removes team impediments.'),
              ])}",
              sub="V(G)=E-N+2P Math, BVA Rule & Verified Software Engg PYQs")),
    ],
    "pandas": [
        ("X4. Index Alignment, String/Datetime Methods & Reshaping", "X4. Reshape/Dt", "MIMP",
         card("6.4 Index Alignment Rules, `.str`/`.dt` Accessors, Pivot Tables & Melt", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Index Alignment &amp; `.str` / `.dt` Accessors</h3><ul class='pts'>"
              f"<li><b>Vector Alignment (`PYQ`):</b> Adding two Series aligns by INDEX labels first; unmatched indices yield `NaN` (fix with `s1.add(s2, fill_value=0)`)!</li>"
              f"<li><b>String Ops:</b> `df['city'].str.strip().str.upper()` vectorizes across strings safely ignoring `NaN`.</li>"
              f"<li><b>Date Ops:</b> `df['dt'] = pd.to_datetime(df['date'])` unlocks `df['dt'].dt.year`, `.month_name()`, `.dayofweek`!</li></ul></div>"
              f"<div class='box box-teal'><h3>`pivot_table()` vs `melt()` (`Reshaping`)</h3>"
              f"{codeblk('''# Long -> Wide Summary with Aggregation
pv = df.pivot_table(index='Dept', columns='Year', values='Sal', aggfunc='mean', fill_value=0)
# Wide -> Long Tidy Format (Unpivot)
tidy = pd.melt(df, id_vars=['Name'], value_vars=['Math','Sci'], var_name='Sub', value_name='Marks')''', 'Clean pivot vs melt', 'Python')}</div></div>",
              sub="NaN Index Alignment, .str/.dt Accessors, pivot_table vs melt")),
        ("X5. Data Cleaning Pipeline, GroupBy Multi-Agg & SQL I/O", "X5. Clean/Group", "MIMP",
         card("6.5 Complete Data Cleaning Pipeline, `groupby().agg()` & Multi-Format I/O", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-amber'><h3>5-Step Exam Data Cleaning Flow</h3>"
              f"{codeblk('''df.isna().sum()                  # 1. Inspect missing counts
df['Age'] = df['Age'].fillna(df['Age'].median()) # 2. Impute
df = df.dropna(subset=['Email']) # 3. Drop key nulls
df = df.drop_duplicates(subset=['ID'], keep='first') # 4. Dedup
df['Score'] = df['Score'].astype('float32')          # 5. Cast''', 'Clean DataFrame', 'Pandas')}</div>"
              f"<div class='box box-blue'><h3>GroupBy, Apply vs Map &amp; SQL Connection</h3><ul class='pts'>"
              f"<li><b>Multi-Agg:</b> `df.groupby('Dept').agg(Avg=('Sal','mean'), Max=('Sal','max'))` names output columns cleanly!</li>"
              f"<li><b>`map()` vs `apply()`:</b> `Series.map()` maps element-wise dicts/funcs; `df.apply(fn, axis=1)` acts per row/col!</li>"
              f"<li><b>CSV vs SQL:</b> `pd.read_csv('a.csv', usecols=['ID','Sal'], chunksize=5000)` · `pd.read_sql(query, conn)`.</li></ul></div></div>",
              sub="Imputation, drop_duplicates, groupby().agg() & read_csv Parameters")),
        ("X6. Pandas Output Tracing & Top 6 Exam MCQs", "X6. Pandas MCQs", "MIMP",
         card("6.6 Output Tracing Code Questions & Top 6 BPSC / CBSE IP Pandas PYQs", "MIMP",
              f"<div class='ex-box'><b>Code Tracing Check:</b> `s = pd.Series([10, 20, 30, 40], index=['a','b','c','d'])` => "
              f"`s['a':'c']` prints <b>3 items (`a, b, c` — label slicing is INCLUSIVE!)</b>, whereas `s.iloc[0:2]` prints <b>2 items (`10, 20` — integer slicing is EXCLUSIVE of stop!)</b>! "
              f"And `s[s &gt; 15]` uses Boolean Mask returning `b:20, c:30, d:40`!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Which attribute returns tuple (rows, columns) of a Pandas DataFrame?', 'A) df.size  B) df.ndim  C) df.shape  D) df.axes', 'C) df.shape -> (rows, cols); df.size -> total cells (rows*cols); df.ndim -> 2.'),
                  ('MIMP', 'CBSE/BPSC', 'With df.loc[1:3], how many rows are selected if index is [0,1,2,3,4]?', 'A) 2 rows  B) 3 rows  C) 4 rows  D) Error', 'B) loc[] is label-based and INCLUSIVE of both start and stop -> rows 1, 2, 3 (3 rows)!'),
                  ('MIMP', 'Practice', 'Default missing value marker used by Pandas for numeric floats is?', 'A) None only  B) 0  C) np.nan (NaN)  D) NullStr', 'C) Pandas stores numeric missing data as IEEE floating-point NaN (isna() detects both None & NaN).'),
                  ('IMP', 'Practice', 'Which join in pd.merge(A, B, how=...) preserves ALL rows from A even if unmatched in B?', 'A) inner  B) right  C) left  D) cross', 'C) how=\"left\" preserves all left DataFrame rows filling unmatched right columns with NaN.'),
                  ('MIMP', 'Practice', 'Method used to convert columns into row variables (wide -> long DataFrame)?', 'A) pivot()  B) melt()  C) groupby()  D) sort_index()', 'B) pd.melt() unpivots wide columns into tidy variable/value rows.'),
                  ('IMP', 'Practice', 'Calling df.drop(\"Age\", axis=1) WITHOUT inplace=True does what?', 'A) Deletes permanently  B) Returns NEW DataFrame, original unchanged  C) Drops row \"Age\"  D) Syntax error', 'B) Default inplace=False returns a new copy; assign df = df.drop(...) or pass inplace=True.'),
              ])}",
              sub="loc vs iloc Slice Trap, shape vs size & Verified Pandas Exam MCQs")),
    ],
    "web": [
        ("X4. URL Anatomy, HTML5 Forms/Media & CSS Grid vs Flexbox", "X4. HTML5/CSS3", "MIMP",
         card("6.4 URL Components, HTML5 Semantic Tags/Forms & CSS Flexbox vs Grid", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>URL Anatomy &amp; HTML5 Semantics/Forms</h3><ul class='pts'>"
              f"<li><b>URL (`RFC 3986`):</b> `https://user@host.com:443/path?k=v#frag` (`Scheme + Authority + Port + Path + Query + Fragment`).</li>"
              f"<li><b>HTML5 Semantics:</b> `&lt;header&gt;, &lt;nav&gt;, &lt;main&gt;, &lt;article&gt;, &lt;section&gt;, &lt;aside&gt;, &lt;footer&gt;` replace generic `&lt;div&gt;` tags improving SEO &amp; screen readers!</li>"
              f"<li><b>HTML5 Inputs &amp; Media:</b> `email, date, range, number, pattern, required`; native `&lt;video&gt;/&lt;audio&gt;/&lt;canvas&gt;/&lt;svg&gt;` need zero Flash!</li></ul></div>"
              f"<div class='box box-teal'><h3>CSS Box Model, Flexbox vs Grid (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>Box Model Order (Inner->Out):</b> Content -> Padding -> Border -> Margin (`box-sizing: border-box` includes pad+border inside `width`!).</li>"
              f"<li><b>Flexbox (`1D`):</b> `display: flex` lays items along 1 axis (`row/col`) with `justify-content` &amp; `align-items`!</li>"
              f"<li><b>CSS Grid (`2D`):</b> `display: grid; grid-template-columns: repeat(3, 1fr);` builds full 2D row+column page layouts!</li></ul></div></div>",
              sub="URL Parts, Semantic HTML5, Border-Box & 1D Flexbox vs 2D Grid")),
        ("X5. JavaScript ES6+, Event Loop, Storage & PHP/REST Security", "X5. JS/Security", "MIMP",
         card("6.5 JS Scope (`var/let/const`), Async/Await, Browser Storage & Security Fixes", "MIMP",
              f"<table><tr><th>Feature / Threat</th><th>Mechanism / Behavior</th><th>Exam Distinction / Defense</th><th>Priority</th></tr>"
              f"<tr><td><b>`var` vs `let` / `const`</b></td><td>`var`: function-scoped, hoisted (`undefined`); `let/const`: block-scoped (`TDZ`)</td><td>`const` forbids reassignment (`object` properties still mutable!).</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Event Loop (`PYQ`)</b></td><td>Call Stack -> <b>Microtask Queue (`Promise.then`)</b> -> Macrotask (`setTimeout`)</td><td>Microtasks ALWAYS drain completely before next `setTimeout`!</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Client Storage</b></td><td><b>localStorage</b> (`5MB`, permanent) vs <b>sessionStorage</b> (tab) vs <b>Cookie</b> (`4KB`, sent on HTTP!)</td><td>Keep JWT/Session IDs in `HttpOnly; Secure; SameSite=Strict` cookies!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>XSS / CSRF / SQLi</b></td><td>Script inject (`XSS`), Forged req (`CSRF`), Query inject (`SQLi`)</td><td>Fix: Escape HTML/CSP (`XSS`), Anti-CSRF Token (`CSRF`), Prepared Stmt (`SQLi`).</td><td>{pcluster()}</td></tr></table>",
              sub="TDZ Hoisting, Microtask vs Macrotask, Cookies vs localStorage & OWASP Top 3")),
        ("X6. CSS/JS Output Snippets & Top 6 Web Tech Exam MCQs", "X6. Web MCQs", "MIMP",
         card("6.6 CSS Specificity Math, JS Trace & Top 6 BPSC / GATE Web Tech MCQs", "MIMP",
              f"<div class='ex-box'><b>Worked Traces:</b> (1) <b>CSS Specificity `(Inline, ID, Class/Attr, Tag)`:</b> `#nav .item a:hover` = `(0, 1, 2, 1) = 121`, beating `.nav ul li a` `(0, 0, 1, 4) = 14`! "
              f"(2) <b>JS Equality (`==` vs `===`):</b> `\"5\" == 5` is `true` (coercion), `\"5\" === 5` is `false` (strict type check!), `typeof null === \"object\"` (historic JS quirk!). "
              f"(3) <b>PHP Superglobals:</b> `$_GET, $_POST, $_SESSION, $_COOKIE`.</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'Which HTTP method is idempotent and used to completely replace an existing REST resource?', 'A) POST  B) PUT  C) PATCH  D) CONNECT', 'B) PUT replaces resource idempotently; POST is NOT idempotent (creates duplicate records).'),
                  ('MIMP', 'BPSC PYQ', 'Default port numbers for HTTP vs HTTPS (TLS) are respectively?', 'A) 21 & 22  B) 25 & 110  C) 80 & 443  D) 53 & 8080', 'C) HTTP uses TCP port 80; HTTPS uses TCP port 443.'),
                  ('MIMP', 'Practice', 'Which CSS selector wins between #header p (A) vs .top .menu p (B)?', 'A) Selector B  B) Selector A  C) Last written  D) Equal tie', 'B) ID (#header = 100) outweighs any number of classes (0+20 = 20)!'),
                  ('IMP', 'Practice', 'What does HTTP status code 403 Forbidden mean compared to 401?', 'A) Server crashed  B) Not found  C) Authenticated/known client lacks permission  D) Redirect', 'C) 401 = Unauthorized (missing/bad login); 403 = Forbidden (role lacks access right).'),
                  ('MIMP', 'Practice', 'Which browser storage persists even after closing and reopening the entire browser?', 'A) sessionStorage  B) JS variable  C) localStorage  D) Call stack', 'C) localStorage has no expiration across browser restarts (origin-scoped ~5-10MB).'),
                  ('IMP', 'Practice', 'Best defense against SQL Injection (SQLi) in backend PHP/Python/Java web apps?', 'A) Hide HTML source  B) Prepared Statements / Parameterized queries  C) CSS display:none  D) Use GET', 'B) Parameterized queries strictly separate SQL syntax from user-supplied data!'),
              ])}",
              sub="CSS Specificity Score 121 vs 14, JS Strict === & Verified Web MCQs")),
    ],
    "iot": [
        ("X4. Wireless IoT Protocols, Sensors & RFID Frequencies", "X4. Radio/RFID", "MIMP",
         card("6.4 Low-Power Wireless IoT Matrix (`BLE/Zigbee/LoRa/NB-IoT`) & RFID Bands", "MIMP",
              f"<table><tr><th>Technology</th><th>IEEE Std / Band</th><th>Range &amp; Data Rate</th><th>Best IoT Use Case</th><th>Priority</th></tr>"
              f"<tr><td><b>RFID (`LF/HF/UHF`)</b></td><td>`125kHz / 13.56MHz / 900MHz`</td><td>`10cm – 12m` (`Passive`)</td><td>Toll FASTag (`UHF`), Smart Cards (`NFC 13.56MHz`)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>BLE (`Bluetooth Low`)</b></td><td>`IEEE 802.15.1` (`2.4 GHz`)</td><td>`~50m`, `1–2 Mbps`</td><td>Smartwatches, Glucose sensors (coin-cell years)</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Zigbee (`Mesh`)</b></td><td>`IEEE 802.15.4` (`2.4 GHz`)</td><td>`10–100m`, `250 kbps`</td><td>Smart Home bulbs/switches (`65,000` mesh nodes!)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>LoRaWAN (`LPWAN`)</b></td><td>Unlicensed `Sub-GHz (865 IN)`</td><td><b>`5–15 km`</b>, `0.3–50 kbps`</td><td>Smart Agriculture, Water/Power meters (rural!)</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>NB-IoT / 5G mMTC</b></td><td>Licensed Cellular LTE/5G</td><td>`10+ km`, deep indoor</td><td>Urban parking sensors, Asset tracking (`1M nodes/km2`)</td><td>{pb('IMP')}</td></tr></table>",
              sub="FASTag UHF vs NFC 13.56MHz, Zigbee 802.15.4 Mesh & LoRa 15km LPWAN")),
        ("X5. Arduino vs Raspberry Pi, 6LoWPAN & Cloud/Fog/Edge", "X5. Edge/HW", "MIMP",
         card("6.5 Microcontroller (`Arduino`) vs SBC (`RPi`), 6LoWPAN & Cloud/Fog Stack", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Arduino Uno vs Raspberry Pi 4 (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>Arduino (`MCU`):</b> `ATmega328P` `16MHz`, `32KB` Flash, NO OS (`setup()/loop()`), native `10-bit ADC` analog pins (`A0..A5`), ultra-low mW power!</li>"
              f"<li><b>Raspberry Pi (`SBC`):</b> Quad-core ARM `64-bit`, `GBs RAM`, runs Linux OS + Python/OpenCV, HDMI/Wi-Fi, Digital-only `40-pin GPIO` (needs external ADC)!</li></ul></div>"
              f"<div class='box box-teal'><h3>6LoWPAN, Fog &amp; Industry 4.0 Digital Twin</h3><ul class='pts'>"
              f"<li><b>6LoWPAN (`RFC 6282`):</b> Compresses huge `1280B` minimum IPv6 packet headers to fit inside tiny `127-byte` `IEEE 802.15.4` sensor frames!</li>"
              f"<li><b>Fog (`Cisco`):</b> Local gateway nodes filter noisy sensor streams (`ms` latency) before sending aggregates to Cloud (`IaaS/PaaS/SaaS`).</li>"
              f"<li><b>Digital Twin:</b> Live virtual 3D replica synced with factory machine sensors for predictive maintenance!</li></ul></div></div>",
              sub="ATmega328P vs ARM Linux, 6LoWPAN 127B Frame Adaptation & Digital Twin")),
        ("X6. IoT Port Numbers, QoS Levels & Top 6 Exam MCQs", "X6. IoT MCQs", "MIMP",
         card("6.6 IoT Protocol Quick Checklist (MQTT QoS / CoAP) & Top 6 Exam MCQs", "MIMP",
              f"<div class='ex-box'><b>Fast Port &amp; QoS Recall:</b> <b>MQTT</b> (`TCP 1883`, TLS `8883`) uses <b>Publish-Subscribe</b> with `Broker`; <b>QoS 0</b> = At most once (fire &amp; forget), <b>QoS 1</b> = At least once (`PUBACK`), <b>QoS 2</b> = Exactly once (4-step handshake!). <b>CoAP</b> (`UDP 5683`) uses REST verbs `GET/POST/PUT/DELETE` with Confirmable (`CON`) / Non-confirmable (`NON`) msgs!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC/GATE', 'Who coined the term \"Internet of Things\" in 1999 for Procter & Gamble supply chains?', 'A) Vint Cerf  B) Kevin Ashton  C) Tim Berners-Lee  D) John McCarthy', 'B) Kevin Ashton coined IoT in 1999 connecting RFID tags to internet supply chains.'),
                  ('MIMP', 'Practice', 'Which lightweight IoT protocol runs over TCP port 1883 using Publish-Subscribe Broker?', 'A) CoAP  B) HTTP  C) MQTT  D) Zigbee', 'C) MQTT uses TCP 1883 Pub/Sub; CoAP runs REST over UDP port 5683!'),
                  ('MIMP', 'Practice', 'Which protocol allows IPv6 packets to travel over 127-byte IEEE 802.15.4 frames?', 'A) ARP  B) 6LoWPAN  C) DHCP  D) LoRa', 'B) 6LoWPAN provides adaptation + header compression bridging IPv6 & 802.15.4.'),
                  ('IMP', 'Practice', 'Between Arduino Uno & Raspberry Pi, which has built-in analog-to-digital (ADC) pins & no OS?', 'A) Raspberry Pi  B) Arduino Uno  C) Both  D) Neither', 'B) Arduino Uno (ATmega328P MCU) has 6x 10-bit ADC pins & runs bare-metal C loop().'),
                  ('MIMP', 'Practice', 'Which computing layer sits closest to sensors for ultra-low latency local decisions?', 'A) Cloud  B) Edge / Fog  C) Data Warehouse  D) Mainframe', 'B) Edge/Fog processes locally avoiding WAN round-trip delay & bandwidth waste.'),
                  ('IMP', 'Practice', 'Which MQTT QoS level guarantees message delivery EXACTLY ONCE via 4-way handshake?', 'A) QoS 0  B) QoS 1  C) QoS 2  D) QoS 3', 'C) QoS 2 = Exactly once; QoS 1 = At least once; QoS 0 = At most once.'),
              ])}",
              sub="MQTT 1883 QoS 0/1/2 vs CoAP UDP 5683 & Verified IoT Questions")),
    ],
    "ecom": [
        ("X4. Revenue Models, Supply Chain & Market Mechanisms", "X4. Rev/SCM", "MIMP",
         card("6.4 E-Commerce Revenue Models, Dynamic Auctions & Supply Chain Management", "MIMP",
              f"<table><tr><th>Revenue / SCM Concept</th><th>How It Works &amp; Real Example</th><th>Key Exam Point</th><th>Priority</th></tr>"
              f"<tr><td><b>5 Revenue Models</b></td><td><b>Transaction/Commission</b> (Flipkart), <b>Subscription</b> (Netflix), <b>Ad</b> (YouTube), <b>Affiliate</b> (CashKaro), <b>Freemium</b> (Canva)</td><td>`B2B` commands ~80% of total global e-commerce value (`IndiaMART`, `Alibaba`).</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>E-Auctions (`PYQ`)</b></td><td><b>English</b> (bid up), <b>Dutch</b> (price drops until 1st buy), <b>Reverse (`B2G GeM`)</b> (sellers bid DOWN!)</td><td>Government e-Marketplace (`GeM`) uses Reverse Auction cutting procurement costs!</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>EDI &amp; SCM Flows</b></td><td>Computer-to-computer structured docs (`ANSI X12` US, `UN/EDIFACT` Global) over VAN/AS2</td><td>Eliminates manual invoicing &amp; prevents supply-chain <b>Bullwhip Effect</b>!</td><td>{pcluster()}</td></tr></table>",
              sub="5 Revenue Models, GeM Reverse Auction & ANSI X12 / EDIFACT Standards")),
        ("X5. Indian Payment Rails, Crypto PKI & Marketing Funnel", "X5. Pay/PKI", "MIMP",
         card("6.5 NPCI Payment Rails Comparison, SET Dual Signature & Marketing Metrics", "MIMP",
              f"<table><tr><th>Rail / Security</th><th>Settlement &amp; Min/Max Limit</th><th>Key Distinction / Security Role</th><th>Priority</th></tr>"
              f"<tr><td><b>UPI (`NPCI`)</b></td><td>Instant 24x7 (`VPA`), Cap `Rs 1L` (`Rs 5L` tax/hospital)</td><td>Real-time Interbank push/pull via QR &amp; Mobile PIN (`UPI Lite` offline!)</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>IMPS vs NEFT vs RTGS</b></td><td>IMPS (`<=5L`, instant) · NEFT (`24x7` 30m, <b>No Min</b>) · <b>RTGS (`Min Rs 2L`!)</b></td><td>RTGS settles high-value `>= Rs 2 Lakh` instantly &amp; individually!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>SSL/TLS vs SET</b></td><td>SSL secures channel (`HTTPS 443`); <b>SET uses Dual Signature</b></td><td>SET hides credit card from Merchant &amp; hides order items from Bank!</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Digital Metrics</b></td><td><b>CTR</b> (`Clicks/Impr`), <b>CAC</b>, <b>Bounce Rate</b>, <b>ROI</b>, `SEO` (organic) vs `SEM` (paid PPC)</td><td>Shopping cart abandonment (~70%) reduced via Guest Checkout + 1-click UPI!</td><td>{pb('IMP')}</td></tr></table>",
              sub="RTGS Min 2L vs NEFT vs UPI, SET Privacy & SEO/SEM/CTR Formulas")),
        ("X6. Indian E-Com Governance, Escrow & Top 6 Exam MCQs", "X6. ECom MCQs", "MIMP",
         card("6.6 Indian E-Commerce Legal Rules (CPA 2020 / RBI) & Top 6 Exam MCQs", "MIMP",
              f"<div class='ex-box'><b>Legal &amp; Compliance Recall:</b> <b>IT Act Sec 10A</b> gives full legal validity to electronic contracts (`Clickwrap` enforceable); <b>CPA (E-Commerce) Rules 2020</b> ban Flash-Sale fraud, mandate Country-of-Origin labels &amp; Grievance Officer ack within <b>48 hours</b> (resolve in <b>1 month</b>); <b>RBI CoFT Tokenization</b> replaces saved 16-digit card numbers with merchant tokens; <b>CGST Sec 52</b> collects <b>0.5% TCS</b>!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC/Exam', 'Which e-commerce model generates the largest share (~80%) of global transaction volume?', 'A) B2C  B) B2B  C) C2C  D) C2B', 'B) B2B (Business-to-Business) bulk supply procurement dominates revenue globally.'),
                  ('MIMP', 'Exam PYQ', 'Minimum transfer amount required for an RTGS transaction in India (RBI)?', 'A) Re 1  B) Rs 10,000  C) Rs 1 Lakh  D) Rs 2 Lakh', 'D) RTGS is for high-value real-time gross settlement >= Rs 2 Lakh (no upper cap).'),
                  ('MIMP', 'Practice', 'Dual Signature cryptographic technique belongs to which payment protocol?', 'A) SMTP  B) SET (Secure Electronic Transaction)  C) FTP  D) Telnet', 'B) Visa/Mastercard SET uses Dual Signature to split PII from payment details.'),
                  ('IMP', 'Practice', 'Which international EDI standard is maintained by the United Nations for global trade?', 'A) ANSI X12  B) UN/EDIFACT  C) JSON-LD  D) IEEE 802.3', 'B) UN/EDIFACT is the global UN standard; ANSI X12 is primary in North America.'),
                  ('MIMP', 'Practice', 'What does asymmetric encryption need in a network of N communicating parties vs symmetric?', 'A) N(N-1)/2 keys  B) 2N keys  C) N^2 keys  D) 2 keys', 'B) Asymmetric PKI needs just 2N (1 public + 1 private per user); Symmetric needs N(N-1)/2!'),
                  ('IMP', 'Practice', 'Under Consumer Protection E-Commerce Rules 2020, Grievance Officer must acknowledge complaints within?', 'A) 24 hrs  B) 48 hrs  C) 7 days  D) 30 days', 'B) 48 hours acknowledgement and 1 month full redressal mandate.'),
              ])}",
              sub="Sec 10A E-Contract, CoFT Tokenization & Verified E-Commerce MCQs")),
    ],
    "multimedia": [
        ("X4. Typography, Color Models & Graphics Formats Matrix", "X4. Color/Img", "MIMP",
         card("6.4 Fonts (`Serif/Sans`), Color Models (`RGB/CMYK/YCbCr`) & Image Format Matrix", "MIMP",
              f"<div class='grid2'>"
              f"<div class='box box-navy'><h3>Typography &amp; Graphics Types</h3><ul class='pts'>"
              f"<li><b>Serif vs Sans-Serif:</b> Serif (`Cambria`, decorative ticks) eases dense printed books; Sans-Serif (`Arial/Roboto`) stays crisp on low-DPI screens!</li>"
              f"<li><b>Spacing Metrics:</b> <b>Kerning</b> (pair gap `AV`), <b>Tracking</b> (uniform letter space), <b>Leading</b> (line-to-line vertical gap).</li>"
              f"<li><b>Raster vs Vector:</b> Pixels (`W*H`, pixelates on zoom, photos) vs Mathematical Bezier paths (`SVG`, infinitely sharp icons/logos!).</li></ul></div>"
              f"<div class='box box-teal'><h3>Color Spaces &amp; Image Formats (`PYQ`)</h3><ul class='pts'>"
              f"<li><b>RGB (Additive 0..255)</b> for screens (`16.7M colors @ 24-bit`); <b>CMYK (Subtractive)</b> for ink printers (`K=Black` saves CMY).</li>"
              f"<li><b>YCbCr:</b> Separates brightness `Y` from color `CbCr` — JPEG/MPEG subsample color (`4:2:0`) cleanly!</li>"
              f"<li><b>Formats:</b> `PNG` (`Lossless + Alpha`), `JPEG` (`Lossy DCT`), `GIF` (`256 colors LZW anim`), `WebP` (modern compact web).</li></ul></div></div>",
              sub="Kerning/Leading, Additive RGB vs Subtractive CMYK & Raster vs Vector")),
        ("X5. Audio Sampling, Optical Media & Compression Algorithms", "X5. Audio/Comp", "MIMP",
         card("6.5 Nyquist Audio Formula, Optical Disc Lasers, MPEG Frames & Compression", "MIMP",
              f"<table><tr><th>Domain</th><th>Formula / Standard Values</th><th>Technical Exam Summary</th><th>Priority</th></tr>"
              f"<tr><td><b>Audio Sizing (`PYQ`)</b></td><td>`Size = Rate * Bits * Ch * Sec / 8`</td><td>Nyquist `f_s >= 2*f_max` (`44.1 kHz` covers `20 kHz` hearing); MIDI notes `<<` WAV/MP3!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>CD / DVD / Blu-Ray</b></td><td>CD `700MB (780nm)` · DVD `4.7GB (650nm)` · Blu-Ray `25GB (405nm)`</td><td>Shorter blue-violet laser wavelength packs pits much tighter (`~36x` CD capacity)!</td><td>{pcluster()}</td></tr>"
              f"<tr><td><b>Video &amp; MPEG GOP</b></td><td><b>India PAL = `25 fps, 625L`</b> · US NTSC = `29.97 fps, 525L`</td><td><b>I-frame</b> (full JPEG-like keyframe) &gt; <b>P</b> (forward diff) &gt; <b>B</b> (tiny bi-dir diff!).</td><td>{pb('MIMP')}</td></tr>"
              f"<tr><td><b>Lossless vs Lossy</b></td><td>Lossless (`RLE, Huffman, LZW, PNG, FLAC`) vs Lossy (`JPEG, MP3, H.264`)</td><td>Huffman assigns shortest binary codes to highest-frequency symbols (prefix-free)!</td><td>{pcluster()}</td></tr></table>",
              sub="CD 780nm vs Blu-Ray 405nm, PAL 25fps, MPEG I/P/B & Huffman Prefix Tree")),
        ("X6. Solved Media Size/RLE Calculations & Top 6 Exam MCQs", "X6. MM MCQs", "MIMP",
         card("6.6 Uncompressed Media Size / RLE Math & Top 6 Multimedia Exam MCQs", "MIMP",
              f"<div class='ex-box'><b>Solved Numericals:</b> (1) <b>Uncompressed Image Size:</b> `1024 x 768` True Color (`24-bit = 3 Bytes/px`) => `1024 * 768 * 3 = 2,359,296 B` = <b>`2.25 MB`</b>! "
              f"(2) <b>10s Stereo CD Audio:</b> `44,100 * 16 * 2 * 10 / 8 = 1,764,000 B` = <b>`1.68 MB`</b>! "
              f"(3) <b>RLE Encoding:</b> `AAAAABBBCCCCCC` (`14` chars) -> `5A3B6C` (`6` chars) => Ratio `14:6 = 2.33x`!</div>"
              f"{mcq_block([
                  ('MIMP', 'BPSC PYQ', 'According to Nyquist Theorem, minimum sampling rate for 20 kHz human audio must be?', 'A) 10 kHz  B) 20 kHz  C) >= 40 kHz (44.1 kHz)  D) 8 kHz', 'C) Nyquist rate >= 2 * f_max (at least 40 kHz; CD uses 44.1 kHz preventing aliasing).'),
                  ('MIMP', 'Exam PYQ', 'India television standard PAL uses how many frames per second and scan lines?', 'A) 30 fps, 525 lines  B) 25 fps, 625 lines  C) 60 fps, 1080 lines  D) 24 fps, 480 lines', 'B) PAL = 25 fps / 625 lines (India/Europe); NTSC = 29.97(30) fps / 525 lines (USA/Japan).'),
                  ('MIMP', 'Practice', 'Which multimedia file format stores musical instrument instructions rather than recorded audio?', 'A) WAV  B) MP3  C) MIDI  D) FLAC', 'C) MIDI stores note/pitch/tempo instructions (~1000x smaller than WAV), no human vocals!'),
                  ('IMP', 'Practice', 'Which optical disc uses a 405 nm blue-violet laser achieving 25 GB single-layer capacity?', 'A) CD-ROM  B) DVD-R  C) Blu-Ray Disc  D) Floppy', 'C) Shorter 405 nm laser enables higher track density -> 25 GB SL / 50 GB DL.'),
                  ('MIMP', 'Practice', 'Which image file format supports lossless compression AND 24-bit full alpha transparency?', 'A) JPEG  B) BMP  C) PNG  D) PCX', 'C) PNG uses lossless Deflate compression + full 8-bit alpha channel (GIF has 1-bit transparency).'),
                  ('IMP', 'Practice', 'MPEG compression frame that can be decoded independently without past/future frames?', 'A) P-frame  B) B-frame  C) I-frame (Intra)  D) D-frame', 'C) I-frames are standalone anchor frames enabling seeking/random playback.'),
              ])}",
              sub="Image/Audio Byte Sizing, RLE Compression & Verified Multimedia MCQs")),
    ],
}

_MORE_10: dict[str, list[tuple[str, str, str, str]]] = {
    "sql": [
        ("X6. Subqueries, Correlated EXISTS & Scalar Functions", "X6. Funcs/EXISTS", "MIMP",
         card("6.6 Correlated Subqueries vs EXISTS & String/Date/Numeric Functions", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>Scalar String, Numeric &amp; Date Functions (`PYQ`)</h3><ul class='pts'>"
              "<li><b>String:</b> `UPPER/LOWER`, `LENGTH('BPSC')=4`, `SUBSTR('Bihar',2,3)='iha'`, `INSTR`, `TRIM`, `CONCAT`, `REPLACE`.</li>"
              "<li><b>Numeric:</b> `ROUND(45.678, 1)=45.7`, `MOD(17,5)=2`, `POWER(2,3)=8`, `ABS(-9)=9`, `FLOOR/CEIL`.</li>"
              "<li><b>Date:</b> `NOW()`, `CURDATE()`, `DATEDIFF(d1,d2)`, `YEAR(d)`, `MONTH(d)`.</li></ul></div>"
              "<div class='box box-teal'><h3>Correlated Subquery vs `EXISTS` Speed</h3><ul class='pts'>"
              "<li><b>Uncorrelated:</b> Inner query runs ONCE returning a list (`IN / ANY / ALL`).</li>"
              "<li><b>Correlated (`O(N*M)`):</b> Inner runs PER outer row referencing outer alias (`WHERE e2.dept = e1.dept`).</li>"
              "<li><b>`EXISTS` (`Short-Circuit`):</b> Stops at FIRST matching inner row (`TRUE/FALSE`), completely immune to inner `NULL` traps unlike `NOT IN`!</li></ul></div></div>",
              sub="SUBSTR/ROUND/DATEDIFF Reference & Short-Circuit EXISTS vs IN")),
        ("X7. Foreign Keys, Transactions (ACID), Procedures & Cursors", "X7. FK/Proc/ACID", "MIMP",
         card("6.7 Referential Integrity Actions, Stored Procedures, Functions & Cursors", "MIMP",
              "<table><tr><th>Feature</th><th>Syntax / Behavior</th><th>Exam Distinction</th><th>Priority</th></tr>"
              "<tr><td><b>FK Referential Action</b></td><td>`ON DELETE CASCADE` vs `SET NULL` vs `RESTRICT`</td><td>`CASCADE` deletes dependent child rows automatically; `RESTRICT` blocks delete!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>Procedure vs Function</b></td><td>`CALL proc(IN/OUT)` vs `SELECT fn(x)` inside query</td><td>Function MUST `RETURN` single value (`usable in WHERE`); Proc does DML/TCL cleanly!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>Cursor Lifecycle</b></td><td>`DECLARE` -> `OPEN` -> `FETCH INTO` loop -> `CLOSE`</td><td>Reads multi-row query results sequentially row-by-row inside PL/SQL blocks!</td><td>" + pb('IMP') + "</td></tr>"
              "<tr><td><b>TCL Control (`ACID`)</b></td><td>`COMMIT` (save), `SAVEPOINT sp1`, `ROLLBACK TO sp1`</td><td>Saves/reverts DML only; DDL (`CREATE/TRUNCATE`) fires auto-commit!</td><td>" + pcluster() + "</td></tr></table>",
              sub="ON DELETE CASCADE, Stored Proc vs Function & Cursor 4 Steps")),
    ],
    "dl": [
        ("X7. MUX, DEMUX, Decoders, Priority Encoders & Adders", "X7. MUX/Adders", "MIMP",
         card("6.7 Combinational Blocks: MUX/DEMUX, 3:8 Decoder, Encoder & CLA Adder", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>MUX, DEMUX, Decoder &amp; Encoder (`PYQ`)</h3><ul class='pts'>"
              "<li><b>`2^n : 1` MUX:</b> Data Selector (`n` select lines) — <b>Universal logic</b> implementing ANY `n`-var or `(n+1)`-var Boolean fn!</li>"
              "<li><b>`n : 2^n` Decoder:</b> Converts `n`-bit binary into `2^n` minterms (e.g., `3:8` builds Full Adder `Sum = m(1,2,4,7)` using OR gate!).</li>"
              "<li><b>Priority Encoder (`4:2` / `8:3`):</b> Resolves simultaneous `1` inputs giving binary code of HIGHEST priority line (`Valid=1`).</li></ul></div>"
              "<div class='box box-teal'><h3>Half/Full Adder &amp; Carry Look-Ahead (`CLA`)</h3><ul class='pts'>"
              "<li><b>Half Adder:</b> `S = A ^ B`, `C = A*B` (adds 2 bits); <b>Full Adder:</b> `S = A^B^Cin`, `Cout = AB + Cin(A^B)` (`2 HA + 1 OR`!).</li>"
              "<li><b>CLA Fast Adder:</b> Precomputes Carry via Generate `G_i = A_i*B_i` &amp; Propagate `P_i = A_i^B_i` => `C_(i+1) = G_i + P_i*C_i` (beats ripple delay!).</li></ul></div></div>",
              sub="MUX Universal Logic, 3:8 Decoder, Priority Encoder & CLA G/P Equations")),
        ("X8. PLDs (`ROM/PLA/PAL`), FSM Minimization & DAC Step Math", "X8. PLD/DAC", "MIMP",
         card("6.8 Programmable Logic Arrays (`PROM/PLA/PAL`), FSM & DAC Resolution", "MIMP",
              "<table><tr><th>PLD / Converter</th><th>AND Array / OR Array (`Architecture`)</th><th>Key Formula / Exam Fact</th><th>Priority</th></tr>"
              "<tr><td><b>PROM / ROM</b></td><td><b>Fixed AND</b> decoder + <b>Programmable OR</b></td><td>Stores full Look-Up Table (`2^n` words); best for fixed firmware / multi-var truth tables!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>PLA vs PAL (`PYQ`)</b></td><td><b>PLA: Prog AND + Prog OR</b> · <b>PAL: Prog AND + Fixed OR</b></td><td>PAL is faster &amp; cheaper (`fixed OR`); PLA shares product terms maximally across outputs!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>Moore vs Mealy FSM</b></td><td>Moore out = `f(State)` · Mealy out = `f(State, Input)`</td><td>Mealy reacts 1 clock cycle faster with FEWER states (`<= Moore`); glitches possible!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>N-bit DAC Math</b></td><td>`Step = V_ref / (2^N - 1)` · `Res% = 100/(2^N - 1)`</td><td>8-bit DAC (`V_ref = 5V`): `Step = 5/255 = 19.6 mV`; max out = `5V - Step`!</td><td>" + pb('MIMP') + "</td></tr></table>",
              sub="PROM vs PLA vs PAL Programmability, Mealy Speed & DAC 19.6mV Worked Step")),
    ],
    "se": [
        ("X7. DFDs, Structure Charts, Decision Tables & FP Estimation", "X7. DFD/FP", "MIMP",
         card("6.7 Data Flow Diagrams (`DFD`), Decision Tables & Function Point (`FP`) Math", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>DFD Levels &amp; Design Modeling Tools</h3><ul class='pts'>"
              "<li><b>DFD 4 Symbols (`Yourdon/Gane`):</b> Bubble/Circle (`Process`), Arrow (`Data Flow`), Open Rect (`Data Store`), Box (`External Entity`).</li>"
              "<li><b>Level 0 (Context):</b> Single central bubble showing whole system boundary; Levels `1, 2` decompose sub-processes balancing inflows/outflows!</li>"
              "<li><b>Decision Table vs Tree:</b> Compact Condition-Action matrix checking exhaustive combinations avoiding contradictory rules (`ELSE` rule catches!).</li></ul></div>"
              "<div class='box box-teal'><h3>Function Point (`FP`) Language-Independent Sizing</h3><ul class='pts'>"
              "<li><b>5 Counted Units:</b> `EI` (Inputs), `EO` (Outputs), `EQ` (Inquiries), `ILF` (Internal Files), `EIF` (External Interfaces).</li>"
              "<li><b>Worked Formula (`PYQ`):</b> `FP = UFP * [0.65 + 0.01 * Sum(F_i)]`, where `14` General System Characteristics `F_i` range `0..5` (`CAF in 0.65..1.35`)!</li></ul></div></div>",
              sub="DFD Level-0 Balancing, Decision Tables & Allan Albrecht FP Formula")),
        ("X8. SQA Reviews, Risk RMMM & Legacy Re-Engineering", "X8. SQA/Risk", "MIMP",
         card("6.8 Formal Technical Reviews, Risk Exposure (`RMMM`) & Reverse Engineering", "MIMP",
              "<table><tr><th>Management Area</th><th>Core Components / Formula</th><th>Key Exam Takeaway</th><th>Priority</th></tr>"
              "<tr><td><b>Formal Tech Review (`FTR`)</b></td><td>Walkthrough &amp; Fagan Inspection (`Before Coding/Test`)</td><td>Finds defects cheapest! Cost to fix post-release = `10x–100x` requirements stage!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>Risk Mgmt (`RMMM`)</b></td><td><b>Risk Exposure: `RE = P * Cost`</b> (Mitigate, Monitor, Manage)</td><td>Proactive plan avoids schedule slip before scope creep or key staff turnover strikes!</td><td>" + pb('IMP') + "</td></tr>"
              "<tr><td><b>Re-Engineering Cycle</b></td><td>Reverse Engg (`Code -> Design`) -> Restructure -> Forward Engg</td><td>Cleanroom / Refactoring modernizes legacy COBOL/monoliths preserving behavior!</td><td>" + pb('IMP') + "</td></tr>"
              "<tr><td><b>Boehm Cone / Effort</b></td><td>Effort `E` (PM), Schedule `D = 2.5 * E^0.38`, People `= E / D`</td><td>Brooks' Law: Adding staff to a late software project makes it LATER (`N(N-1)/2` comms)!</td><td>" + pcluster() + "</td></tr></table>",
              sub="FTR 100x Cost Savings, Risk Exposure P*C & Brooks' Law")),
    ],
    "pandas": [
        ("X7. Time Series Resampling, Rolling Windows & Categoricals", "X7. Time/Cat", "MIMP",
         card("6.7 Datetime Resampling (`resample`), Moving Averages (`rolling`) & Memory Tuning", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>Time Series `resample()` &amp; `rolling()` (`MIMP`)</h3>"
              + codeblk(
                  "idx = pd.date_range('2025-01-01', periods=6, freq='D')\n"
                  "s = pd.Series([10, 12, 14, 18, 20, 22], index=idx)\n"
                  "s.rolling(window=3).mean()   # 3-day Moving Average -> NaN, NaN, 12.0...\n"
                  "s.resample('3D').sum()       # Downsample 3-day bucket sums!",
                  "Smooth trends & bucket sums",
                  "Pandas",
              )
              + "</div>"
              "<div class='box box-teal'><h3>MultiIndex &amp; Categorical RAM Optimization</h3><ul class='pts'>"
              "<li><b>MultiIndex:</b> `df.set_index(['State', 'City'])` enables hierarchical `.loc[('Bihar', 'Patna')]` fast lookup!</li>"
              "<li><b>`astype('category')`:</b> Stores repeating strings (`Gender, Dept`) as compact integer codes cutting DataFrame RAM up to <b>80–90%</b>!</li>"
              "<li><b>`df.info(memory_usage='deep')`:</b> Measures exact Python string RAM footprint!</li></ul></div></div>",
              sub="date_range, rolling(3) vs resample('3D'), MultiIndex & Category RAM Cut")),
        ("X8. Plotting, Correlation Stats & SettingWithCopyWarning Fix", "X8. Plot/Stats", "MIMP",
         card("6.8 Built-In `df.plot()`, Correlation/IQR Math & Safe Slice Assignment", "MIMP",
              "<table><tr><th>Operation</th><th>Exact Pandas Syntax</th><th>Key Exam / Debugging Rule</th><th>Priority</th></tr>"
              "<tr><td><b>Descriptive Stats</b></td><td>`df.describe()`, `df.corr()`, `df.quantile([.25,.75])`</td><td>`IQR = Q3 - Q1`; points `&lt; Q1 - 1.5*IQR` or `&gt; Q3 + 1.5*IQR` are Boxplot Outliers!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>Charts (`Matplotlib`)</b></td><td>`df.plot(kind='bar'|'line'|'hist'|'box'|'scatter')`</td><td>Histogram (`hist`) shows numeric distribution bins; `bar` compares categories!</td><td>" + pb('IMP') + "</td></tr>"
              "<tr><td><b>Slice Assign Trap</b></td><td><b>BAD:</b> `df[df.A&gt;0]['B']=5` · <b>GOOD:</b> `df.loc[df.A&gt;0, 'B']=5`</td><td>Chained indexing triggers `SettingWithCopyWarning` and may drop your edit silently!</td><td>" + pcluster() + "</td></tr></table>",
              sub="1.5*IQR Outlier Bound, Histogram vs Bar & Safe .loc Slice Assignment")),
    ],
    "toc": [
        ("X6. Mealy <-> Moore, Myhill-Nerode & Regex Identities", "X6. FSM/Regex", "MIMP",
         card("6.6 Mealy-to-Moore Conversion, Myhill-Nerode Minimization & Regex Laws", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>Mealy <-> Moore &amp; State Minimization</h3><ul class='pts'>"
              "<li><b>Mealy -> Moore:</b> If state `q` receives transitions emitting `k` distinct outputs, split `q` into `q_o1..q_ok` (`<= m * n` states!).</li>"
              "<li><b>Moore -> Mealy:</b> Push node output onto incoming edges (`<= same states`, 1st initial output skipped!).</li>"
              "<li><b>Myhill-Nerode Theorem (`PYQ`):</b> Minimum DFA states = exact number of equivalence classes of `R_L` (`no 2 distinct classes mergeable`)!</li></ul></div>"
              "<div class='box box-teal'><h3>Essential Regular Expression Identities (`MIMP`)</h3><ul class='pts'>"
              "<li><b>Empty vs Epsilon:</b> `phi + R = R`, `phi * R = phi`, <b>`phi* = epsilon`</b> (`0` copies of empty = empty string!), `(epsilon)* = epsilon`.</li>"
              "<li><b>Idempotence &amp; Absorption:</b> `(R*)* = R*`, `R + R* = R*`, `(a* b*)* = (a + b)*`, `R* R = R R* = R+`.</li>"
              "<li><b>Sliding Rule:</b> `(a b)* a = a (b a)*` (`frequent GATE simplification step!`).</li></ul></div></div>",
              sub="Myhill-Nerode Equivalence Classes, phi*=eps & (ab)*a = a(ba)*")),
        ("X7. Left Recursion Removal, CYK O(n^3), LBA & PCP", "X7. CFG/LBA/PCP", "MIMP",
         card("6.7 Eliminating Left Recursion/Factoring, CYK Parsing & Linear Bounded Automata", "MIMP",
              "<table><tr><th>Concept</th><th>Rule / Algorithm</th><th>Time / Power Classification</th><th>Priority</th></tr>"
              "<tr><td><b>Left Recursion (`LL(1)`)</b></td><td>`A -> A alpha | beta` becomes `A -> beta A'`, `A' -> alpha A' | eps`</td><td>Mandatory before top-down LL(1) predictive parsing (`prevents infinite loop`)!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>Left Factoring</b></td><td>`A -> a b1 | a b2` => `A -> a A'`, `A' -> b1 | b2`</td><td>Defers ambiguous prefix choice until next lookahead token arrives!</td><td>" + pb('IMP') + "</td></tr>"
              "<tr><td><b>CYK Algorithm (`PYQ`)</b></td><td>Bottom-up DP table testing CNF membership of string length `n`</td><td>Runs in <b>`O(n^3 * |G|)`</b> time (`deterministic polynomial check for ANY CFG!`).</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>LBA &amp; Post Corr (`PCP`)</b></td><td>Type-1 CSG (`LBA` tape bounded `c*n`); `PCP` domino match</td><td><b>PCP &amp; MPCP are UNDECIDABLE!</b> (`L = {a^n b^n c^n}` is CSL decided by LBA).</td><td>" + pb('MIMP') + "</td></tr></table>",
              sub="A->beta A' Left Recursion Transform, CYK O(n^3) & Undecidable PCP")),
    ],
    "ethics": [
        ("X6. Malware Taxonomy, Social Engineering & Cyber Forensics", "X6. Malware/Foren", "MIMP",
         card("6.6 Threat Vectors (`Phishing/Ransomware/DDoS`), Security Controls & Forensics", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>Malware &amp; Social Engineering Traps (`PYQ`)</h3><ul class='pts'>"
              "<li><b>Virus vs Worm vs Trojan:</b> Virus needs host file/click; <b>Worm self-replicates across network</b>; Trojan masquerades as harmless utility!</li>"
              "<li><b>Ransomware (`WannaCry`):</b> Encrypts victim files demanding crypto ransom (`fix: verified offline 3-2-1 backups!`).</li>"
              "<li><b>Phishing / Vishing / Smishing:</b> Fake login Email / Voice OTP call / SMS link stealing credentials (`Spear Phishing` targets VIPs).</li></ul></div>"
              "<div class='box box-teal'><h3>Security Controls &amp; Cyber Forensics</h3><ul class='pts'>"
              "<li><b>DDoS (`Botnet`):</b> Floods bandwidth/SYN queue exhausting server availability (`mitigate: CDN/WAF rate-limiting`).</li>"
              "<li><b>Zero Trust &amp; MFA:</b> Something you KNOW (PIN) + HAVE (Phone OTP) + ARE (Fingerprint/Iris)!</li>"
              "<li><b>Digital Forensics (`Sec 65B BSA/IEA`):</b> Bit-stream imaging + `SHA-256` hash + unbroken <b>Chain of Custody</b>!</li></ul></div></div>",
              sub="Self-Replicating Worm vs Trojan, MFA 3 Factors & Forensic Hash Integrity")),
        ("X7. Digital Signature PKI, Accessibility (`WCAG`) & Ethical AI", "X7. PKI/AI Ethics", "MIMP",
         card("6.7 IT Act Digital Signatures (`Sec 3/3A`), Netiquette, WCAG & AI Fairness", "MIMP",
              "<table><tr><th>Governance Pillar</th><th>Mechanism / Legal Backing</th><th>Key Exam / Practical Principle</th><th>Priority</th></tr>"
              "<tr><td><b>Digital Signature (`Sec 3`)</b></td><td>`SHA-256(Doc)` encrypted with Sender <b>Private Key</b> (`PKI CA`)</td><td>Guarantees <b>Authentication + Integrity + Non-Repudiation</b> (sender cannot deny!).</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>Accessibility (`WCAG 2.1`)</b></td><td><b>POUR:</b> Perceivable (`alt` text), Operable (keyboard), Understandable, Robust</td><td>Empowers visually/motor-impaired citizens (`RPwD Act 2016`, Indian govt portals!).</td><td>" + pb('IMP') + "</td></tr>"
              "<tr><td><b>Ethical AI &amp; Deepfakes</b></td><td>Fairness (unbiased training sets), Transparency (`XAI`), Accountability</td><td>Deepfakes (`GANs`) violate Sec 66C/66D/66E &amp; demand watermarking + human oversight!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>Digital Divide Bridges</b></td><td>SWAYAM, DIKSHA, BharatNet Fiber, CSC (`Digital India`)</td><td>Closes urban-rural bandwidth, affordability &amp; regional-language literacy gaps!</td><td>" + pb('MIMP') + "</td></tr></table>",
              sub="Private-Key Sign Non-Repudiation, POUR Accessibility & Ethical AI Deepfake Law")),
    ],
    "web": [
        ("X6. HTML5 Tables/Media, CSS Positioning & Responsive Media", "X6. Layout/Media", "MIMP",
         card("6.6 HTML Tables (`rowspan/colspan`), CSS `position` & `@media` Queries", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>HTML Tables, Links &amp; Semantic Attributes</h3><ul class='pts'>"
              "<li><b>Table Merging:</b> `colspan='2'` merges horizontally across columns; `rowspan='3'` merges vertically down rows (`&lt;thead&gt;/&lt;tbody&gt;`).</li>"
              "<li><b>Anchor Targets &amp; Accessibility:</b> `&lt;a href='...' target='_blank' rel='noopener'&gt;`; ALWAYS add meaningful `alt=''` on `&lt;img&gt;`!</li>"
              "<li><b>Viewport Meta (`Responsive`):</b> `&lt;meta name='viewport' content='width=device-width, initial-scale=1.0'&gt;` prevents mobile zoom shrinking!</li></ul></div>"
              "<div class='box box-teal'><h3>CSS Positioning (`5 Modes`) &amp; `@media`</h3><ul class='pts'>"
              "<li><b>`static` (default) vs `relative`:</b> `relative` shifts visually via `top/left` keeping original document gap.</li>"
              "<li><b>`absolute` vs `fixed` vs `sticky`:</b> `absolute` pins inside nearest positioned ancestor; `fixed` pins to browser window; `sticky` locks on scroll!</li>"
              "<li><b>`@media (max-width: 768px)`:</b> Switches desktop grid cleanly into 1-column mobile stack (`Mobile-First` uses `min-width`)!</li></ul></div></div>",
              sub="rowspan/colspan, Viewport Meta Tag, 5 CSS Position Modes & @media Breakpoints")),
        ("X7. XML vs JSON, AJAX `fetch()`, JWT Auth, DNS Records & SEO", "X7. AJAX/DNS/SEO", "MIMP",
         card("6.7 XML vs JSON, Asynchronous `fetch()`, JWT Structure, DNS Records & SEO", "MIMP",
              "<table><tr><th>Web Layer</th><th>Technical Standard / Format</th><th>Core Exam Point</th><th>Priority</th></tr>"
              "<tr><td><b>XML vs JSON (`PYQ`)</b></td><td>XML (`&lt;tag&gt;verbose&lt;/tag&gt;, XSD/DTD`) vs <b>JSON (`{\"k\":\"v\"}`)</b></td><td>JSON parses natively with `JSON.parse()` in JS, ~2–3x smaller bandwidth for REST APIs!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>AJAX / `fetch()`</b></td><td>Updates page parts asynchronously in background without full page reload</td><td>`fetch(url)` returns a <b>Promise</b> resolving Response (`res.json()` also returns Promise!).</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>JWT Stateless Auth</b></td><td><b>3 Dot-Separated Base64 Parts:</b> `Header.Payload.Signature`</td><td>Server verifies HMAC/RSA signature without storing session RAM; never put secrets in Payload!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>DNS Records &amp; SEO</b></td><td>`A` (`IPv4`), `AAAA` (`IPv6`), `CNAME` (alias), `MX` (email), `NS`</td><td>SEO boosts ranking via clean semantic tags `&lt;h1&gt;`, fast Core Web Vitals, `robots.txt` &amp; HTTPS!</td><td>" + pcluster() + "</td></tr></table>",
              sub="XML vs JSON, 3-Part JWT Header.Payload.Sig, DNS A/CNAME/MX & On-Page SEO")),
    ],
    "iot": [
        ("X6. M2M vs IoT, WSN Routing Topologies & WoT Standards", "X6. WSN/WoT", "MIMP",
         card("6.6 M2M vs IoT Architecture, WSN Clustering (`LEACH`) & Web of Things (`WoT`)", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>M2M vs IoT &amp; SCADA (`Control Systems`)</h3><ul class='pts'>"
              "<li><b>M2M vs IoT (`PYQ`):</b> M2M uses closed point-to-point cellular/wired links cleanly solving 1 telemetry job (`ATM/Vending`); <b>IoT</b> bridges heterogeneous devices over IPv6/Cloud analytics!</li>"
              "<li><b>SCADA &amp; RTU/PLC:</b> Industrial Supervisory Control polls factory PLCs/RTUs via `Modbus / DNP3` managing power grids &amp; pipelines.</li>"
              "<li><b>Web of Things (`W3C WoT`):</b> Wraps hardware protocols behind unified HTTP/JSON-LD Thing Descriptions (`TD`) so web apps talk easily!</li></ul></div>"
              "<div class='box box-teal'><h3>WSN Nodes, Topologies &amp; Energy Conservation</h3><ul class='pts'>"
              "<li><b>Sensor Node Anatomy:</b> Sensing Unit + ADC + MCU + Transceiver + Battery (`duty-cycled deep sleep saves 95% mAh!`).</li>"
              "<li><b>WSN Topologies:</b> Star (1-hop, hub bottleneck), Cluster-Tree, Mesh (self-healing multi-hop!).</li>"
              "<li><b>LEACH Protocol:</b> Rotates Cluster-Head (`CH`) role stochastically among sensor nodes preventing one node's battery from dying early!</li></ul></div></div>",
              sub="Closed M2M vs Open IP IoT, SCADA Modbus, LEACH Battery Balancing & W3C WoT")),
        ("X7. Smart Domain Use Cases, Cloud Big Data & IoT Security", "X7. Smart/Sec", "MIMP",
         card("6.7 Real-Life Smart Systems (`Grid/Agri/Health`), Big Data Pipeline & Attacks", "MIMP",
              "<table><tr><th>Domain / Attack</th><th>Architecture &amp; Flow</th><th>Exam / Practical Key Insight</th><th>Priority</th></tr>"
              "<tr><td><b>Smart Grid &amp; Agri</b></td><td>Smart Meter (`AMI`, NB-IoT) · Soil NPK/Moisture + Valve PWM</td><td>Two-way grid Demand Response cuts peak blackouts; precision drip saves 40–60% water!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>Smart Healthcare</b></td><td>Wearable ECG/SpO2 (BLE) -> Phone Edge Alert -> Doctor Cloud</td><td>Edge detects arrhythmia inside milliseconds even if 4G drops briefly!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>WSN / IoT Attacks</b></td><td><b>Mirai Botnet</b> (default telnet), <b>Sybil</b> (fake IDs), <b>Sinkhole</b> (steal route), Replay</td><td>Enforce DTLS/TLS certs, Secure Boot signed OTA updates, network VLAN isolation &amp; Nonces!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>IoT Analytics Pipe</b></td><td>Ingest (`MQTT/Kafka`) -> Stream (`Spark/Flink`) -> Store (`TimeScale/HDFS`)</td><td>Separates Hot real-time anomaly alerts from Cold historical ML training!</td><td>" + pb('IMP') + "</td></tr></table>",
              sub="Smart Grid AMI, BLE Wearable Edge, Mirai/Sybil/Sinkhole Defenses")),
    ],
    "ai": [
        ("X6. CSP (`AC-3 / MRV`), Hill Climbing Traps & AO* Search", "X6. CSP/Hill/AO*", "MIMP",
         card("6.6 Constraint Satisfaction (`CSP`), Local Search Maxima & AO* AND-OR Graphs", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>CSP Backtracking + Smart Heuristics (`PYQ`)</h3><ul class='pts'>"
              "<li><b>CSP Components:</b> Variables `X`, Domains `D`, Constraints `C` (e.g., Sudoku, 8-Queens, Map Coloring `4 colors`).</li>"
              "<li><b>MRV (`Fail-First`):</b> Pick variable with FEWEST legal values left; <b>LCV:</b> Pick value ruling out fewest neighbor choices!</li>"
              "<li><b>Forward Check &amp; AC-3:</b> Prunes inconsistent domain values immediately detecting dead-ends BEFORE deep search!</li></ul></div>"
              "<div class='box box-teal'><h3>Hill Climbing Traps, Annealing &amp; AO* (`MIMP`)</h3><ul class='pts'>"
              "<li><b>3 Local Search Traps:</b> <b>Local Maximum</b> (peak smaller than global), <b>Plateau</b> (flat `h`), <b>Ridge</b> (diagonal slope steps).</li>"
              "<li><b>Simulated Annealing:</b> Accepts downhill worst moves with prob `P = exp(-DeltaE / T)` early when temp `T` is high!</li>"
              "<li><b>AO* Search:</b> Solves decomposable <b>AND-OR graphs</b> updating parent heuristic estimates bottom-up (`NOT A*`!).</li></ul></div></div>",
              sub="MRV/LCV/AC-3 Heuristics, Local Max/Plateau/Ridge & Simulated Annealing")),
        ("X7. Bias-Variance Tradeoff, Deep Nets (`CNN/RNN/Transformer`) & GenAI", "X7. ML/DL/GenAI", "MIMP",
         card("6.7 Overfitting vs Underfitting, Neural Activations, CNN/RNN & Transformers", "MIMP",
              "<table><tr><th>AI/ML Topic</th><th>Mechanism / Formula</th><th>Key Exam Distinction</th><th>Priority</th></tr>"
              "<tr><td><b>Bias vs Variance (`PYQ`)</b></td><td><b>Underfit:</b> High Bias (too simple) · <b>Overfit:</b> High Variance (memorizes noise)</td><td>Fix Overfitting: <b>More data, Dropout, L1/L2 Regularization, Early Stopping, k-Fold CV</b>!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>Activation Functions</b></td><td><b>Sigmoid:</b> `1/(1+e^-x) in (0,1)` · <b>ReLU:</b> `max(0, x)` · <b>Softmax:</b> probs sum `1`</td><td>ReLU cures Sigmoid Vanishing Gradient (`gradient 0..0.25`) in deep layers!</td><td>" + pcluster() + "</td></tr>"
              "<tr><td><b>CNN vs RNN vs Transf.</b></td><td><b>CNN</b> (spatial Conv+Pool), <b>RNN/LSTM</b> (sequential gates), <b>Transformer</b> (Self-Attention)</td><td>Transformers attend ALL tokens in parallel (`Q*K^T / sqrt(d_k)`), powering LLMs &amp; GPT!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>GenAI &amp; Hallucination</b></td><td>Zero/Few-Shot Prompting + <b>RAG</b> (grounds LLM in real docs!)</td><td>Always verify factual claims (`Hallucination`), cite sources &amp; block PII prompts!</td><td>" + pb('IMP') + "</td></tr></table>",
              sub="Overfitting Fixes (Dropout/L2), ReLU vs Sigmoid, CNN/LSTM & RAG Grounding")),
    ],
    "ecom": [
        ("X7. M-Commerce, E-CRM, E-Procurement & Cloud Scaling", "X7. MCom/CRM", "MIMP",
         card("6.7 Mobile Commerce (`NFC/QR`), E-CRM Funnels, E-Procurement & Cloud Scaling", "MIMP",
              "<div class='grid2'>"
              "<div class='box box-navy'><h3>M-Commerce &amp; Omnichannel (`BOPIS`)</h3><ul class='pts'>"
              "<li><b>5 M-Commerce Traits:</b> <b>Ubiquity</b> (buy anywhere), <b>Localization</b> (`GPS/Geofence`), Instant Connectivity (`UPI QR`), Personalization &amp; Biometric Face/Finger auth!</li>"
              "<li><b>BOPIS / Click-&amp;-Collect:</b> Buy Online, Pick Up In Store merges e-commerce speed with zero shipping delay!</li>"
              "<li><b>NFC (`13.56 MHz`):</b> Tap-and-pay mobile wallets (`< 4cm` touchless encryption with dynamic cryptograms!).</li></ul></div>"
              "<div class='box box-teal'><h3>E-CRM, E-Procurement &amp; Traffic Scaling</h3><ul class='pts'>"
              "<li><b>E-CRM (`RFM`):</b> Scores <b>Recency, Frequency, Monetary</b> customer value driving personalized retention emails &amp; AI chatbots!</li>"
              "<li><b>E-Procurement:</b> Automates `RFP / RFQ` tenders, e-Catalogs &amp; Purchase Orders (`cuts maverick B2B spending!`).</li>"
              "<li><b>Flash-Sale Architecture:</b> CDN edge cache + Load Balancer + Auto-Scaling groups + Redis cart state!</li></ul></div></div>",
              sub="5 M-Commerce Traits, NFC 13.56MHz, RFM E-CRM & Flash-Sale Load Balancing")),
        ("X8. Digital Wallets (`PPI`), ONDC Open Network & Cyber Security", "X8. ONDC/PPI", "MIMP",
         card("6.8 RBI Wallet Types (`PPI`), ONDC Unbundled Commerce & Fraud Defenses", "MIMP",
              "<table><tr><th>Ecosystem Concept</th><th>Classification / Mechanism</th><th>Exam &amp; Industry Key Point</th><th>Priority</th></tr>"
              "<tr><td><b>RBI PPI Wallets (`PYQ`)</b></td><td><b>Closed</b> (Amazon Pay single merchant) · <b>Semi-Closed</b> (Paytm/PhonePe KYC) · <b>Open</b> (Bank Rupay/Visa)</td><td>Closed PPI CANNOT withdraw cash; Semi-Closed enables P2P/merchant spend across partners!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>ONDC (`Open Network`)</b></td><td>Open interoperable protocol separating Buyer App, Seller App &amp; Logistics</td><td>Like UPI did for payments, ONDC breaks closed platform monopolies enabling kirana discovery!</td><td>" + pb('MIMP') + "</td></tr>"
              "<tr><td><b>3-D Secure &amp; Chargeback</b></td><td><b>2FA Step-up</b> (`Visa/RuPay OTP` / App PIN) reduces CNP card fraud!</td><td>Chargeback reverses unauthorized/undelivered card debit via Issuing Bank arbitration!</td><td>" + pb('IMP') + "</td></tr>"
              "<tr><td><b>Phishing &amp; Magecart</b></td><td>Spoofed checkout page or JS card-skimmer script inside checkout</td><td>Mandate HTTPS HSTS, Content Security Policy (`CSP`), Subresource Integrity (`SRI`) &amp; PCI-DSS!</td><td>" + pcluster() + "</td></tr></table>",
              sub="Closed vs Semi-Closed vs Open PPI, ONDC Architecture & 3-D Secure Chargeback")),
    ],
}

for _mk, _mcards in _MORE_10.items():
    EXTRA_CARDS[_mk].extend(_mcards)

