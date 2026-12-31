"""
Domain-accurate concrete 4th distractor (Option D) generator & exact CH cleanup
for legacy BPSC TRE 1.0/2.0/3.0 A/B/C PYQs whose original Option D was 'More than one of the above'.
"""
from __future__ import annotations

import re

# Reroute known misclassified BPSC PYQs from BPSC_ALL_PYQs_With_Answers into true subjects
BPSC_CH_OVERRIDES = [
    ("8-to-1 multiplexer", 7),
    ("ios::trunc", 1),
    ("tcp/ip stack corresponds to the osi model transport layer", 4),
]


def _pick_unique(cands: list[str], opts3: list[str]) -> str:
    low3 = {o.strip().lower() for o in opts3}
    for c in cands:
        if c.strip().lower() not in low3:
            return c
    return cands[-1]


def bpsc_concrete_d4(ch: int, q_txt: str, a: str, b: str, c: str) -> str:
    """Return a realistic, unambiguous 4th wrong distractor D distinct from A, B, C."""
    ql = q_txt.lower()
    opts3 = [a.strip(), b.strip(), c.strip()]
    joined = (ql + " " + " ".join(opts3).lower())

    # Subject / Question specific exact distractors
    if "structured code" in ql:
        return _pick_unique(["COBOL", "Assembly"], opts3)
    if "valid variable name" in ql:
        return _pick_unique(["total_marks", "count2024"], opts3)
    if "libraries" in ql and "graphics" in joined:
        return _pick_unique(["Spreadsheet package", "Linker package"], opts3)
    if "shortcut key" in ql and "compile and run" in ql:
        return _pick_unique(["Ctrl+F5", "Shift+F10"], opts3)
    if "header file extension" in ql:
        return _pick_unique([".py", ".obj"], opts3)
    if "c++ statement is compiled" in ql or "not semanti" in joined:
        return _pick_unique(["The compiler allocates dynamic heap memory only", "Linker warning is ignored cleanly"], opts3)
    if "int array" in ql or "declares an array" in ql:
        return _pick_unique(["array int[10];", "dim array(10);"], opts3)
    if "#include" in ql and ("hello" in joined or "output" in ql):
        return _pick_unique(["0", "Garbage value", "Hello World"], opts3)
    if "structures and classes in c++" in ql:
        return _pick_unique(["Classes cannot define constructors", "Structures cannot contain arrays"], opts3)
    if "pointer to a float" in ql:
        return _pick_unique(["int fun(float, char);", "void *fun(float, char);"], opts3)
    if "is_array" in ql:
        return _pick_unique(["It deletes dynamic heap arrays at runtime", "It sorts elements inside the passed array"], opts3)
    if "correct about the class" in ql:
        return _pick_unique(["A class occupies heap RAM before object creation", "An object cannot contain private methods"], opts3)
    if "abstract class in the c++" in ql:
        return _pick_unique(["By declaring the class with auto", "By omitting the default constructor"], opts3)
    if "feature of oop" in ql:
        return _pick_unique(["Operator overloading only", "Exception handling"], opts3)
    if "assembly language program" in ql:
        return _pick_unique(["interpreter", "preprocessor"], opts3)
    if "high-level language" in ql and "machine" in joined:
        return _pick_unique(["linker", "debugger", "assembler"], opts3)
    if "constructor is called" in ql:
        return _pick_unique(["a static function exits", "the program terminates"], opts3)
    if "by default" in ql and ("structure" in ql or "class" in ql):
        return _pick_unique(["static", "friend"], opts3)
    if "access specifiers" in ql:
        return _pick_unique(["5", "1"], opts3)
    if "externally" in ql and "class" in ql:
        return _pick_unique(["->", "::*"], opts3)
    if "reuse the written code" in ql:
        return _pick_unique(["Abstraction", "Friend function"], opts3)
    if "output of the following program fragment" in ql:
        return _pick_unique(["10,20", "10,30"], opts3)
    if "cout in c++" in ql:
        return _pick_unique(["console output", "control output"], opts3)
    if "group of instructions" in ql:
        return _pick_unique(["register", "compiler"], opts3)
    if "keyword is used in java" in ql:
        return _pick_unique(["uses", "abstract"], opts3)
    if "access specifier" in ql and "within the same package" in ql:
        return _pick_unique(["protected", "static"], opts3)
    if "inheritance in oop allows" in ql:
        return _pick_unique(["Bypass compiler syntax checks", "Allocate fixed static memory only"], opts3)
    if "ios::trunc" in ql:
        return _pick_unique(["To seek cursor directly to byte 0 only", "To encrypt bytes written to disk"], opts3)

    # DSA (CH 2)
    if "sparse matrix" in ql:
        return _pick_unique(["total diagonal elements exceed n^2", "number of rows equals columns"], opts3)
    if "infix to postfix" in ql and "complexity" in ql:
        return _pick_unique(["O(2^N)", "O(log N)"], opts3)
    if "advantage of the array" in ql or "advantage of using arrays" in ql:
        return _pick_unique(["Dynamic automatic resizing on stack", "O(1) arbitrary middle deletion"], opts3)
    if "recursive algorithm" in ql:
        return _pick_unique(["Hash Table", "Circular Queue"], opts3)
    if "postfix expression" in ql or "prefix expression" in ql:
        return _pick_unique(["a+b*c+d*e", "abcde+*+*"], opts3)
    if "before deletion from the queue" in ql:
        return _pick_unique(["peek value", "sort flag"], opts3)
    if "final list look" in ql:
        return _pick_unique(["40 30 20 10", "15 40 30 10"], opts3)
    if "insertion and deletion" in ql and ("both ends" in ql or "either end" in ql):
        return _pick_unique(["priority stack", "binary heap"], opts3)
    if "convert infix notation" in ql:
        return _pick_unique(["Hash Map", "Graph"], opts3)
    if "circular queue is empty" in ql:
        return _pick_unique(["Rear = MAX_SIZE - 1", "Front != Rear"], opts3)
    if "functionality of the following piece" in ql:
        return _pick_unique(["Inorder traversal", "Level-order BFS"], opts3)
    if "doubly linked list" in ql:
        return _pick_unique(["Nodes contain a prev pointer", "Deletion of a known node is O(1)"], opts3)
    if "added at the rear" in ql:
        return _pick_unique(["binary tree", "hash table"], opts3)
    if "stack data structure uses" in ql:
        return _pick_unique(["Random access", "FILO-FIFO hybrid"], opts3)
    if "searching, insertion, and deletion" in ql:
        return _pick_unique(["Queue", "Circular Array"], opts3)
    if "binary search tree" in ql and "subtree" in ql:
        return _pick_unique(["Parent node", "Leaf chain only"], opts3)
    if "balanced binary tree" in ql:
        return _pick_unique(["3", "4"], opts3)
    if "configuration a, b, c, d" in ql:
        return _pick_unique(["1 deletion and 2 additions", "4 deletions and 2 additions"], opts3)
    if "preorder traversal of a binary search tree" in ql:
        return _pick_unique(["10, 11, 12, 15, 16, 18, 19, 20", "15, 12, 10, 11, 20, 16, 18, 19"], opts3)
    if "distinct binary search trees" in ql:
        return _pick_unique(["16", "12"], opts3)
    if "big-o notation" in ql:
        return _pick_unique(["Exact machine instruction count", "Best-case physical memory bytes"], opts3)
    if "merge sort" in ql:
        return _pick_unique(["Backtracking", "Branch and Bound"], opts3)
    if "spanning tree" in ql:
        return _pick_unique(["N + 1", "2N"], opts3)
    if "np-complete" in ql:
        return _pick_unique(["Graph Coloring Problem", "Hamiltonian Cycle Problem"], opts3)
    if "not a basic operation" in ql:
        return _pick_unique(["Searching", "Traversing"], opts3)
    if "disk queue" in ql:
        return _pick_unique(["650", "610"], opts3)

    # OS (CH 3)
    if "beginning of computer" in ql or "time sharing" in joined:
        return _pick_unique(["Microkernel Virtualization", "Peer-to-Peer Mesh"], opts3)
    if "shift processes" in ql:
        return _pick_unique(["Demand Paging", "Spooling"], opts3)
    if "not an operating system" in ql:
        return _pick_unique(["macOS", "Ubuntu"], opts3)
    if "serves as a platform" in ql:
        return _pick_unique(["utility script", "device BIOS only"], opts3)
    if "not a system tool" in ql:
        return _pick_unique(["Disk Defragmenter", "CHKDSK"], opts3)
    if "recycle bin" in ql:
        return _pick_unique(["Alt + Delete", "Shift + Backspace"], opts3)
    if "resides always in main memory" in ql:
        return _pick_unique(["Compiler", "Text Editor"], opts3)
    if "memory management technique" in ql:
        return _pick_unique(["Swapping", "Contiguous Allocation"], opts3)
    if "type of interrupt" in ql:
        return _pick_unique(["Timer interrupt", "I/O interrupt"], opts3)
    if "page in paging" in ql:
        return _pick_unique(["A CPU hardware register", "An open file handle"], opts3)
    if "page size of 4 kb" in ql:
        return _pick_unique(["16 bits", "20 bits"], opts3)
    if "segment base" in ql:
        return _pick_unique(["Maximum disk partition block", "Current CPU instruction pointer"], opts3)
    if "thrashing" in ql:
        return _pick_unique(["High clock frequency", "Static array allocation"], opts3)
    if "total physical memory of 8 gb" in ql:
        return _pick_unique(["8 GB", "16 GB"], opts3)
    if "tlb typically organized" in ql:
        return _pick_unique(["As a FIFO magnetic tape", "As secondary swap sectors"], opts3)
    if "thread shares" in ql:
        return _pick_unique(["stack pointer", "register set"], opts3)

    # CN (CH 4)
    if "connect networking devices" in ql or "close geog" in ql:
        return _pick_unique(["VPN", "PAN"], opts3)
    if "transmission medium" in ql or "electrical interference" in ql:
        return _pick_unique(["Twisted pair copper", "RS-232 serial wire"], opts3)
    if "topology requires a central controller" in ql:
        return _pick_unique(["Bus", "Hybrid tree"], opts3)
    if "header translation procedure" in ql:
        return _pick_unique(["IPv4 TTL decrements across intermediate hops", "IPv6 addresses use 128-bit colons"], opts3)
    if "data link layer performs" in ql:
        return _pick_unique(["Transport multiplexing sublayer", "Session control sublayer"], opts3)
    if "not a network topology" in ql:
        return _pick_unique(["Star", "Mesh"], opts3)
    if "mail server sends mail" in ql:
        return _pick_unique(["POP3 daemon", "DNS resolver"], opts3)
    if "ping command" in ql:
        return _pick_unique(["Ping translates MAC to DNS hostnames", "Ping guarantees TCP port 80 TLS delivery"], opts3)
    if "asymmetric key cryptography" in ql:
        return _pick_unique(["Certificate Authority only", "Router gateway"], opts3)
    if "highest reliability" in ql:
        return _pick_unique(["bus", "tree"], opts3)
    if "end-to-end connectivity" in ql:
        return _pick_unique(["physical layer", "data link layer"], opts3)
    if "lost or garbled messages" in ql:
        return _pick_unique(["packet jitter index", "baud skew ratio"], opts3)
    if "high-speed communication equipment" in ql:
        return _pick_unique(["real-time HD video conferencing", "cloud VM live migration"], opts3)
    if "single connection to connect all devices" in ql:
        return _pick_unique(["mesh", "hybrid"], opts3)
    if "close geographical" in ql:
        return _pick_unique(["PAN", "VPN"], opts3)
    if "size of ip address in ipv4" in ql:
        return _pick_unique(["64 bits", "128 bits"], opts3)
    if "size of mac address" in ql:
        return _pick_unique(["64 bits", "128 bits"], opts3)
    if "primary function of a router" in ql:
        return _pick_unique(["To amplify baseband voltage on one cable", "To convert analog audio into MIDI events"], opts3)
    if "connect multiple devices within the same local" in ql:
        return _pick_unique(["Modem", "Firewall gateway"], opts3)
    if "send email over the internet" in ql:
        return _pick_unique(["SNMP", "SSH"], opts3)
    if "osi model transport layer" in ql:
        return _pick_unique(["Network Interface", "Physical"], opts3)

    # DBMS & SQL (CH 5, 6)
    if "primary keys can be there" in ql:
        return _pick_unique(["At most 3", "Unlimited primary keys"], opts3)
    if "feature of dbms" in ql:
        return _pick_unique(["ACID transaction support", "Data independence"], opts3)
    if "referencing relation" in ql:
        return _pick_unique(["composite", "candidate"], opts3)
    if "matching the primary key of another" in ql:
        return _pick_unique(["super key", "alternate key"], opts3)
    if "non-key attribute is fully dependent" in ql or "every non-prime attribute" in ql:
        return _pick_unique(["Boyce-Codd Normal Form (BCNF)", "Fourth Normal Form (4NF)"], opts3)
    if "data type of values in each column" in ql:
        return _pick_unique(["tuple", "cardinality"], opts3)
    if "number of attributes of a relation" in ql:
        return _pick_unique(["cardinality", "arity-null"], opts3)
    if "degree and cardinality" in ql:
        return _pick_unique(["12, 7", "6, 8"], opts3)
    if "not a type of dbms" in ql:
        return _pick_unique(["Hierarchical DBMS", "Network DBMS"], opts3)
    if "what is a primary key" in ql:
        return _pick_unique(["A nullable temporary cursor field", "A compressed log block index"], opts3)
    if "distributed database" in ql:
        return _pick_unique(["Zero network latency", "Hardware vendor lock-in elimination"], opts3)
    if "sql views" in ql:
        return _pick_unique(["physical triggers", "binary logs"], opts3)
    if "not constraint in sql" in ql:
        return _pick_unique(["Unique", "Check"], opts3)
    if "valid aggregate function" in ql:
        return _pick_unique(["AVG", "MAX"], opts3)
    if "specified asc or desc" in ql:
        return _pick_unique(["RANDOM", "HASH"], opts3)
    if "having clause" in ql:
        return _pick_unique(["Used only for DDL constraints", "Replaces CREATE TABLE syntax"], opts3)
    if "temporary relation for the query" in ql:
        return _pick_unique(["ORDER BY", "HAVING"], opts3)
    if "round (65.726" in ql:
        return _pick_unique(["65.7", "66"], opts3)
    if "updates performed by the transaction permanent" in ql:
        return _pick_unique(["SAVEPOINT", "REVOKE"], opts3)
    if "change the attribute values" in ql:
        return _pick_unique(["Select", "Drop"], opts3)
    if "retrieve information from a database" in ql:
        return _pick_unique(["Alter", "Grant"], opts3)
    if "modify the structure of a table" in ql:
        return _pick_unique(["Select", "Insert"], opts3)
    if "pattern matching" in ql or "in / like / between" in " / ".join(opts3).lower():
        return _pick_unique(["EXISTS", "HAVING"], opts3)
    if "remove a table from a database" in ql:
        return _pick_unique(["TRUNCATE", "UPDATE"], opts3)
    if "add new rows to a database" in ql:
        return _pick_unique(["UPDATE", "ALTER"], opts3)

    # DL & COA (CH 7, 8)
    if "8-to-1 multiplexer" in ql:
        return _pick_unique(["8", "1"], opts3)
    if "y=ab+bc+ac" in ql.replace(" ", ""):
        return _pick_unique(["XOR", "NAND"], opts3)
    if "canonical forms" in ql:
        return _pick_unique(["AND and OR gates", "Gray and Excess-3"], opts3)
    if "logic circuit shown below" in ql:
        return _pick_unique(["AB + CD + E'", "A'B' + CDE"], opts3)
    if "railway stations" in ql:
        return _pick_unique(["4-bit ripple counter", "Serial shift register"], opts3)
    if "(x567)" in ql or "(11x1y)" in ql:
        return _pick_unique(["2, 5", "6, 2"], opts3)
    if "range of the numbers" in ql:
        return _pick_unique(["–256 to +255", "–64 to +63"], opts3)
    if "4-bit numbers equals its 2" in ql:
        return _pick_unique(["0110", "1100"], opts3)
    if "number of 1’s in the binary" in ql or "number of 1's" in ql:
        return _pick_unique(["6", "10"], opts3)
    if "x + x′y" in ql or "x + xy" in ql or "x(x + y)" in ql or "x′)′" in ql:
        return _pick_unique(["x′", "y′", "0"], opts3)
    if "independent of boolean variable" in ql:
        return _pick_unique(["X", "Y"], opts3)
    if "a + bc" in ql:
        return _pick_unique(["(A′ + B)(A + C)", "AB + AC"], opts3)
    if "maximum number of boolean functions" in ql:
        return _pick_unique(["4", "32"], opts3)
    if "simplified boolean function" in ql:
        return _pick_unique(["F = A + B + C", "F = A′B′C′"], opts3)
    if "universal gate" in ql:
        return _pick_unique(["XOR", "NOT"], opts3)
    if "minimum number of nand" in ql:
        return _pick_unique(["2", "5"], opts3)
    if "or gate has 4 inputs" in ql:
        return _pick_unique(["32", "64"], opts3)
    if "negative level triggered flip-flop" in ql:
        return _pick_unique(["Only at positive rising edges", "During asynchronous reset"], opts3)
    if "1010 and 1100" in ql:
        return _pick_unique(["1111", "0110"], opts3)
    if "half-adder" in ql:
        return _pick_unique(["Product and Quotient", "Carry and Borrow"], opts3)
    if "what is a pla" in ql:
        return _pick_unique(["Processor Logic Unit", "Parallel Link Adapter"], opts3)
    if "decimal number 1234" in ql:
        return _pick_unique(["Binary: 10011010000, Octal: 2320, Hex: 4D0", "Binary: 10111010010, Octal: 2722, Hex: 5D2"], opts3)
    if "booth" in ql:
        return _pick_unique(["Floating-point division", "Gray-code conversion"], opts3)
    if "don’t care" in ql or "don't care" in ql:
        return _pick_unique(["To force all outputs HIGH simultaneously", "To invert the clock input frequency"], opts3)
    if "secondary memory is the longterm" in ql:
        return _pick_unique(["Volatile", "Cache"], opts3)
    if "control unit generate" in ql:
        return _pick_unique(["Clock multipliers only", "Interrupt vectors"], opts3)
    if "overcome the difference in data transfer" in ql:
        return _pick_unique(["clock dividers", "arithmetic registers"], opts3)
    if "extend the connectivity of the processor" in ql:
        return _pick_unique(["USB hub only", "Parallel port"], opts3)
    if "memory mapped i/o" in ql:
        return _pick_unique(["I/O requires dedicated IN/OUT opcodes only", "DMA bypasses memory completely"], opts3)
    if "instruction of the form add" in ql:
        return _pick_unique(["Relative", "Register"], opts3)
    if "father of computer" in ql:
        return _pick_unique(["Alan Turing", "John von Neumann"], opts3)
    if "repeatedly checking the status" in ql:
        return _pick_unique(["DMA transfer", "Interrupt-driven I/O"], opts3)
    if "natural elements" in ql:
        return _pick_unique(["Copper", "Nitrogen"], opts3)
    if "brain of computer" in ql:
        return _pick_unique(["Hard Disk Drive", "Monitor"], opts3)
    if "intel 8085" in ql:
        return _pick_unique(["fourth", "fifth"], opts3)
    if "third generation microprocessor" in ql:
        return _pick_unique(["64 KB", "1 MB"], opts3)
    if "cpu on a single chip" in ql:
        return _pick_unique(["supercomputer", "motherboard"], opts3)
    if "computer on a single chip" in ql:
        return _pick_unique(["server blade", "cache bank"], opts3)
    if "softwares that does not update" in ql:
        return _pick_unique(["Cache", "Register"], opts3)
    if "contains a laser" in ql:
        return _pick_unique(["Solid-State Drive", "Magnetic Tape"], opts3)
    if "three main components of a digital" in ql:
        return _pick_unique(["Modem, GPU, Monitor", "Printer, Scanner, UPS"], opts3)
    if "ffff will be the last memory" in ql:
        return _pick_unique(["128K", "4K"], opts3)
    if "cost of storing a bit" in ql:
        return _pick_unique(["DRAM", "SRAM"], opts3)
    if "tera means" in ql:
        return _pick_unique(["2⁵⁰", "2¹⁰"], opts3)
    if "address of the next instruction" in ql:
        return _pick_unique(["stack pointer", "status register"], opts3)
    if "instruction that is being executed" in ql:
        return _pick_unique(["memory buffer register", "flag register"], opts3)
    if "holds the address of location of memory" in ql:
        return _pick_unique(["instruction register", "accumulator"], opts3)
    if "compensate the difference in flow" in ql:
        return _pick_unique(["ALU", "control bus"], opts3)
    if "fixed amount of time" in ql:
        return _pick_unique(["Magnetic Tape Storage", "Optical CD-ROM"], opts3)

    # SE, TOC, Ethics, Web, IoT, AI, ECom, MM (CH 9..17)
    if "computer program consists of" in ql:
        return _pick_unique(["operating system kernels only", "HTML tags exclusively"], opts3)
    if "software development requirement" in ql:
        return _pick_unique(["Non-functional requirements", "User interface constraints"], opts3)
    if "verification and validation" in ql:
        return _pick_unique(["Validation is performed solely by static compilers", "Verification runs only after customer delivery"], opts3)
    if "primary goal of software engineering" in ql:
        return _pick_unique(["To avoid documentation entirely", "To maximize hardware power consumption"], opts3)
    if "halting problem" in ql:
        return _pick_unique(["O(n log n)", "O(2^n)"], opts3)
    if "component of a turing machine" in ql:
        return _pick_unique(["Read/Write head", "Finite state control"], opts3)
    if "breach the integrity" in ql:
        return _pick_unique(["Using multi-factor authentication", "Enabling automated backups"], opts3)
    if "illegal entry to computer" in ql:
        return _pick_unique(["Compiling", "Encrypting"], opts3)
    if "without the permission of its authors" in ql:
        return _pick_unique(["patching", "debugging"], opts3)
    if "totally inaccessible when a computer virus" in ql:
        return _pick_unique(["graphics driver", "swap buffer"], opts3)
    if "hyperlinked documents on the internet" in ql:
        return _pick_unique(["intranet firewall", "FTP archive"], opts3)
    if "purpose of html" in ql:
        return _pick_unique(["To manage relational database transactions", "To encrypt network packets"], opts3)
    if "maximum data rate of bluetooth" in ql:
        return _pick_unique(["100 Mbps", "1 Gbps"], opts3)
    if "wireless communication technology" in ql:
        return _pick_unique(["Ethernet", "Fiber Optic"], opts3)
    if "iot protocol used for device" in ql:
        return _pick_unique(["SMTP", "POP3"], opts3)
    if "supervised learning algorithm" in ql:
        return _pick_unique(["DBSCAN Clustering", "Apriori Association"], opts3)
    if "b2c e-commerce website" in ql:
        return _pick_unique(["Oracle Database Cloud", "Linux Kernel Org"], opts3)
    if "multimedia authoring tool" in ql:
        return _pick_unique(["VLC Media Player", "GCC Compiler"], opts3)

    # Smart numeric/domain fallback if any unmatched item occurs
    if all(re.match(r"^-?\d+(\.\d+)?$", x) for x in opts3):
        vals = [int(float(x)) for x in opts3]
        cand = str(max(vals) + 1)
        if cand.lower() not in [x.lower() for x in opts3]:
            return cand
    return _pick_unique(["None of these configurations", "Indeterminate behavior", "Alternate system mode"], opts3)
