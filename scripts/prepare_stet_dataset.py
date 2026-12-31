"""
Consolidate, clean, classify (17 BPSC CS subjects), and cross-check all 1,300 verified
Bihar STET Paper-II Computer Science PYQs across 2023, 2024, 2025, and 2026:
  - 2023: 3 shifts (12 Sep S1, 12 Sep S2, 18 Sep S1) = 300 Qs
  - 2024: 3 shifts (11 Jun S1, 11 Jun S2, 12 Jun S1) = 300 Qs
  - 2025: 4 shifts (03 Nov S1, 03 Nov S2, 04 Nov S2, 07 Nov S1) = 400 Qs
  - 2026: 3 shifts (07 Nov S1, 07 Nov S2, 09 Nov S1) = 300 Qs
(Note: BSEB did not conduct STET Computer Science in 2022; the 2022 notification covered Commerce only.)
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, r"f:\PDF Maker\temp")
from comp14_explanations import COMP14_EXPLS, COMP14_IMG_STEMS

RAW = Path(r"f:\PDF Maker\temp\stet_raw")

SUBJECTS = [
    (1, "Programming & OOP (C, C++, Java, Python)", "MIMP"),
    (2, "Data Structures, Algorithms & Discrete Math", "MIMP"),
    (3, "Operating Systems", "MIMP"),
    (4, "Computer Networks", "MIMP"),
    (5, "Database Management System (DBMS)", "MIMP"),
    (6, "Structured Query Language (SQL)", "MIMP"),
    (7, "Digital Logic & Number Systems", "MIMP"),
    (8, "Computer Organization & Architecture (COA)", "MIMP"),
    (9, "Software Engineering", "IMP"),
    (10, "Data Handling Using Pandas", "IMP"),
    (11, "Theory of Computation (TOC)", "IMP"),
    (12, "Society, Law & Cyber Security Ethics", "IMP"),
    (13, "Web Technologies (HTML, CSS, JS, XML)", "IMP"),
    (14, "IoT & Emerging Trends", "IMP"),
    (15, "Artificial Intelligence", "IMP"),
    (16, "E-Commerce", "IMP"),
    (17, "Multimedia & Image Processing", "IMP"),
]
PRIO_MAP = {sid: prio for sid, _, prio in SUBJECTS}


def _has(t: str, *words: str) -> bool:
    for w in words:
        if re.search(r"(?<![a-z0-9_])" + w + r"(?![a-z0-9_])", t):
            return True
    return False


def classify_stet_subject(q_txt: str, opts_txt: str) -> tuple[int, str]:
    t = (q_txt + " " + opts_txt).lower()

    # Multimedia & Image Processing (17)
    if _has(
        t, r"multimedia", r"image processing", r"digital image", r"image acquisition",
        r"morphological", r"morphing", r"authoring tools?", r"real time streaming", r"rtsp",
        r"midi", r"mp3", r"audio compression", r"audio and video compression", r"mpeg", r"animations?",
        r"raster", r"pixels?", r"bresenham", r"dda line", r"bezier", r"clipping algorithm",
        r"cohen[- ]sutherland", r"bitmap", r"jpeg", r"rgb", r"rbg", r"histogram equalization",
        r"segmentation", r"wavelets?", r"computer graphics", r"rendering", r"3d modeling",
        r"sound card", r"frame rate", r"lossy compression", r"lossless compression",
        r"aliasing", r"gray[- ]level", r"playback of a stream", r"jitter"
    ):
        return 17, "Multimedia & Image Processing"

    # E-Commerce (16)
    if _has(
        t, r"e-?commerce", r"e-?business", r"b2c", r"b2b", r"c2c", r"b2g", r"g2c",
        r"e-?marketplace", r"mro materials", r"edi", r"electronic data interchange", r"digital wallet",
        r"payment gateway", r"shopping cart", r"buying on the internet", r"online auction",
        r"supply chain", r"e-banking", r"e-procurement", r"m-commerce", r"dropshipping",
        r"mobile money", r"competitors", r"individual customers", r"products tailored",
        r"digital signature in e-commerce"
    ):
        return 16, "E-Commerce & Digital Business"

    # Artificial Intelligence (15)
    if _has(
        t, r"artificial intelligence", r"ai is about", r"father of ai", r"ai agent",
        r"expert systems?", r"inference engine", r"knowledge base", r"hill climbing",
        r"forward chaining", r"backward chaining", r"frame structure", r"frames? in ai",
        r"way of representing knowledge", r"semantic net\w*", r"predicate logic",
        r"propositional logic", r"a\* algorithm", r"alpha[- ]beta", r"minimax", r"heuristic",
        r"turing test", r"machine learning", r"supervised learning", r"unsupervised learning",
        r"reinforcement learning", r"neural networks?", r"deep learning", r"decision trees?",
        r"k-means", r"nlp", r"natural language processing", r"robotics?", r"fuzzy logic",
        r"knowledge representation", r"breadth-first search in ai", r"rule of inference", r"complementary literals"
    ):
        return 15, "Artificial Intelligence & Expert Systems"

    # IoT & Emerging Trends (14)
    if _has(
        t, r"iot", r"internet of things", r"mqtt", r"coap", r"zigbee", r"rfid", r"scada",
        r"miso pin", r"mosi", r"wsn", r"wireless sensor", r"ble", r"bluetooth low energy",
        r"iiot", r"actuators?", r"smart grid", r"edge computing", r"fog computing",
        r"cloud computing", r"saas", r"paas", r"iaas", r"6lowpan", r"lorawan", r"nfc",
        r"arduino", r"raspberry pi", r"microcontrollers?", r"embedded systems?",
        r"modbus", r"online storage drive"
    ):
        return 14, "IoT, Sensors & Cloud Trends"

    # Pandas / Python Data Handling (10)
    if _has(
        t, r"pandas", r"dataframe", r"pd\.series", r"read_csv", r"fillna", r"dropna",
        r"groupby", r"matplotlib", r"numpy"
    ):
        return 10, "Data Handling Using Pandas"

    # Theory of Computation & Compilers (11)
    if _has(
        t, r"turing machine", r"finite automata", r"finite automaton", r"dfa", r"nfa",
        r"quin-tuple", r"five tuple", r"context[- ]free", r"cfg", r"ambiguous grammar",
        r"parse tree", r"chomsky", r"regular expression", r"regular language", r"pumping lemma",
        r"pushdown automata", r"pda", r"palindromes?", r"minimum number of productions",
        r"halting problem", r"decidable", r"undecidable", r"recursively enumerable",
        r"mealy", r"moore machine", r"lexical analyzer", r"parser", r"compiler phases?",
        r"syntax analysis", r"semantic analysis", r"ll\(1\)", r"lr\(", r"shift[- ]reduce",
        r"closure properties", r"l1\s*u\s*l2", r"final states"
    ):
        return 11, "Theory of Computation & Compilers"

    # Society, Law & Cyber Security Ethics (12)
    if _has(
        t, r"cryptography", r"cipher", r"encryption", r"decryption", r"rsa", r"aes", r"des",
        r"otp", r"one[- ]time password", r"secret key", r"public key", r"private key",
        r"asymmetric key", r"symmetric key", r"hacking", r"phishing", r"malware",
        r"ransomware", r"trojan", r"virus", r"worm", r"spyware", r"firewall",
        r"sql injection", r"dos attack", r"ddos", r"man-in-the-middle", r"digital signature",
        r"it act", r"cyber ?crime", r"cyber ?security", r"risk management", r"risk assessment",
        r"software piracy", r"plagiarism", r"intellectual property", r"copyright", r"patent",
        r"digital divide", r"cia triad", r"confidentiality", r"non-repudiation", r"authentication"
    ):
        return 12, "Cyber Security, Cryptography & Ethics"

    # Web Technologies (13)
    if _has(
        t, r"html", r"css", r"media queries", r"javascript", r"xml", r"dtd",
        r"document type definition", r"fetch api", r"xmlhttprequest", r"ajax",
        r"json", r"dom", r"dreamweaver", r"hyperlink", r"url", r"uri",
        r"world wide web", r"web browser", r"web server", r"http", r"https",
        r"cookies?", r"session", r"php", r"jsp", r"servlet", r"asp\.net",
        r"bootstrap", r"responsive web", r"semantic tag", r"meta tag"
    ):
        return 13, "Web Technologies (HTML, CSS, JS, XML)"

    # Software Engineering (9)
    if _has(
        t, r"srs", r"software requirements? specification", r"white[- ]box", r"black[- ]box",
        r"glass box", r"cocomo", r"delphi", r"putnam", r"lines of code", r"\bloc\b",
        r"maintenance", r"corrective maintenance", r"adaptive maintenance", r"perfective",
        r"waterfall", r"spiral model", r"agile", r"scrum", r"prototype model",
        r"sdlc", r"software engineering", r"software testing", r"software quality",
        r"unit testing", r"integration testing", r"system testing", r"alpha testing",
        r"beta testing", r"cohesion", r"coupling", r"dfd", r"data flow diagram",
        r"cyclomatic complexity", r"staffing level", r"gantt", r"pert", r"risk analysis",
        r"uml", r"use case diagram", r"verification and validation",
        r"capability maturity model", r"cmmi", r"iso 9001"
    ):
        return 9, "Software Engineering & Testing"

    # Check DSA / Trees before Digital Logic ("binary") & DBMS ("relation")
    if _has(
        t, r"recurrence relation", r"binary search", r"merge sort", r"quick sort",
        r"linear search", r"asymptotic", r"equivalence relation",
        r"threaded binary", r"binary tree", r"binary search tree", r"traversal", r"\bdfs\b", r"\bbfs\b"
    ):
        return 2, "DSA & Discrete Mathematics"

    # SQL (6)
    if _has(
        t, r"\bsql\b", r"mysql", r"select\s+(?:distinct\s+|\*|[a-z_]+\s*(?:,|\(|from\b))",
        r"drop table", r"truncate", r"alter table", r"create table",
        r"insert into", r"update .* set", r"delete from", r"having clause", r"group by",
        r"order by", r"join", r"inner join", r"outer join", r"aggregate function",
        r"data manipulation", r"\bdml\b", r"\bddl\b", r"\bdcl\b", r"\btcl\b",
        r"commit", r"rollback", r"grant", r"revoke", r"like pattern", r"view in sql",
        r"remove a relation", r"removing.*relation", r"report generator", r"pl/sql", r"trigger", r"cursor"
    ):
        return 6, "SQL Commands, Clauses & Joins"

    # DBMS (5)
    if _has(
        t, r"dbms", r"database", r"relational model", r"relational algebra", r"tuples?", r"cardinality",
        r"degree of", r"attribute", r"er model", r"entity", r"weak entity",
        r"primary key", r"foreign key", r"candidate key", r"super key", r"composite key",
        r"one[- ]to[- ]many", r"many[- ]to[- ]many", r"one[- ]to[- ]one",
        r"normalization", r"1nf", r"2nf", r"3nf", r"bcnf", r"4nf", r"5nf",
        r"functional dependency", r"transitive dependency", r"acid", r"atomicity",
        r"serializability", r"two-phase locking", r"2pl", r"b\+ ?tree", r"b-tree",
        r"referential integrity", r"schema", r"data independence", r"three-level architecture",
        r"rows of a relation", r"the term \"?data\"? refers to"
    ):
        return 5, "DBMS Keys, Normalization & Transactions"

    # Digital Logic & Number Systems (7)
    if _has(
        t, r"boolean", r"k-map", r"karnaugh", r"sop", r"pos", r"minterms?", r"maxterms?",
        r"flip[- ]flop", r"s-r", r"j-k", r"d flip", r"t flip", r"latch", r"counter",
        r"ring counter", r"ripple counter", r"shift register", r"full[- ]adder", r"half[- ]adder",
        r"carry[- ]lookahead", r"ripple[- ]carry", r"multiplexer", r"demultiplexer",
        r"encoder", r"decoder", r"rom-based", r"pla", r"pal", r"pld", r"programmable logic",
        r"logic famil\w*", r"mosfets?", r"cmos", r"ttl", r"ecl", r"fan-out",
        r"logic gate", r"nand", r"nor", r"xor", r"xnor", r"de morgan", r"1's complement",
        r"2's complement", r"9's complement", r"binary", r"hexadecimal", r"octal", r"decimal",
        r"bcd", r"gray code", r"excess-3", r"hamming code", r"parity bit", r"fixed[- ]point",
        r"floating[- ]point", r"ieee 754", r"universal gate", r"combinational circuit",
        r"sequential circuit"
    ):
        return 7, "Digital Logic, Gates & Number Systems"

    # Computer Networks (4)
    if _has(
        t, r"osi", r"tcp/ip", r"tcp", r"udp", r"ip address", r"ipv4", r"ipv6", r"subnet\w*",
        r"cidr", r"router", r"switch", r"bridge", r"hub", r"repeater", r"gateway", r"modem",
        r"mac address", r"data link", r"media access control", r"mac protocol\w*", r"llc",
        r"network layer", r"transport layer", r"application layer", r"physical layer",
        r"session layer", r"presentation layer", r"snmp", r"smtp", r"pop3", r"imap", r"ftp",
        r"sftp", r"dns", r"dhcp", r"arp", r"rarp", r"icmp", r"ping", r"socket",
        r"frame design", r"framing", r"flow control", r"sliding window", r"stop-and-wait",
        r"crc", r"csma/cd", r"csma/ca", r"aloha", r"topology", r"star topology",
        r"mesh topology", r"bus topology", r"ring topology", r"twisted pair", r"cat-5",
        r"cat-6", r"coaxial", r"optical fiber", r"lan", r"wan", r"man", r"pan",
        r"switching", r"packet switching", r"circuit switching", r"multiplexing",
        r"data transmission", r"routing", r"dijkstra", r"bellman-ford", r"bgp", r"ospf", r"rip",
        r"unclassified email", r"spam", r"information superhighway", r"core backbone"
    ):
        return 4, "Computer Networks & Protocols"

    # Operating Systems (3)
    if _has(
        t, r"operating system", r"\bos\b", r"process", r"thread", r"pcb", r"context switch",
        r"cpu scheduling", r"fcfs", r"sjf", r"round robin", r"priority scheduling", r"turnaround",
        r"deadlock", r"banker", r"semaphore", r"mutex", r"critical section", r"mutual exclusion",
        r"paging", r"page fault", r"page replacement", r"lru", r"belady", r"thrashing",
        r"virtual memory", r"segmentation", r"fragmentation", r"internal fragmentation",
        r"external fragmentation", r"best fit", r"worst fit", r"first fit", r"next fit",
        r"overlay", r"tlb", r"inode", r"fat", r"file allocation", r"file organization",
        r"indexed allocation", r"file system",
        r"disk scheduling", r"sstf", r"scan", r"c-scan", r"spooling", r"kernel",
        r"system call", r"fork\(", r"preemptive", r"multitasking", r"time-sharing", r"real-time os"
    ):
        return 3, "Operating Systems & Memory"

    # Computer Organization & Architecture (8)
    if _has(
        t, r"alu", r"arithmetic logic unit", r"cpu", r"control unit", r"register",
        r"program counter", r"accumulator", r"instruction register", r"mar", r"mdr",
        r"addressing mode", r"immediate addressing", r"direct addressing", r"indirect addressing",
        r"indexed addressing", r"pipeline", r"pipelining", r"hazard", r"risc", r"cisc",
        r"cache memory", r"cache mapping", r"associative mapping", r"hit ratio", r"locality",
        r"dma", r"programmed i/o", r"polling", r"interrupt", r"microprocessor", r"8085", r"8086",
        r"x86", r"ram", r"rom", r"eprom", r"eeprom", r"flash memory", r"virtual address",
        r"address bus", r"address lines", r"data lines", r"data bus", r"bus", r"von neumann", r"harvard architecture",
        r"microoperation", r"rtl", r"booth", r"hardwired control", r"microprogrammed",
        r"memory hierarchy", r"memory capacity", r"clock cycle", r"oscillator", r"mips", r"instruction cycle",
        r"fetch-execute", r"microcomputer"
    ):
        return 8, "Computer Organization & Architecture"

    # Data Structures, Algorithms & Discrete Math (2)
    if _has(
        t, r"data structure", r"algorithm", r"asymptotic", r"big-o", r"omega", r"theta",
        r"time complexity", r"space complexity", r"time-space tradeoff", r"array", r"linked list",
        r"doubly linked", r"circular linked", r"stack", r"queue", r"circular queue", r"deque",
        r"priority queue", r"heap", r"min-heap", r"max-heap", r"tree", r"binary tree",
        r"binary search tree", r"bst", r"avl", r"b-tree", r"red-black", r"trie",
        r"traversal", r"inorder", r"preorder", r"postorder", r"bfs", r"dfs", r"graph",
        r"spanning tree", r"mst", r"prim", r"kruskal", r"cut property", r"shortest path",
        r"floyd", r"transitive property", r"sorting", r"merge sort", r"quick sort",
        r"heap sort", r"insertion sort", r"bubble sort", r"selection sort", r"counting sort",
        r"radix sort", r"binary search", r"linear search", r"index sequential", r"hashing",
        r"hash table", r"collision", r"chaining", r"tower of hanoi", r"recursion",
        r"sparse matrix", r"triplet", r"postfix", r"prefix", r"infix", r"dynamic programming",
        r"greedy", r"divide and conquer", r"backtracking", r"np-complete\w*", r"np-hard",
        r"permutation", r"combination", r"pigeonhole", r"recurrence", r"graph theory",
        r"chromatic", r"planar graph", r"euler", r"hamiltonian", r"poset", r"lattice",
        r"equivalence relation", r"set theory", r"tautology", r"contradiction", r"predicate",
        r"optimal average access", r"sequential access"
    ):
        return 2, "DSA & Discrete Mathematics"

    # Programming & OOP (1)
    if _has(
        t, r"c\+\+", r"java", r"python", r"oop", r"object[- ]oriented", r"inheritance",
        r"polymorphism", r"encapsulation", r"abstraction", r"abstract", r"virtual",
        r"override", r"overload", r"constructor", r"destructor", r"friend function",
        r"inline function", r"template", r"exception", r"sealed", r"final", r"static",
        r"package-private", r"access specifier", r"private", r"protected", r"public",
        r"pointer", r"malloc", r"calloc", r"free\(", r"sizeof", r"struct", r"union",
        r"printf", r"scanf", r"cout", r"cin", r"#include", r"int main", r"return ",
        r"loop", r"for ", r"while ", r"switch", r"break", r"continue", r"string",
        r"lambda", r"tuple", r"dictionary", r"list", r"module", r"file handling",
        r"compiler", r"interpreter", r"assembler", r"variable", r"identifier", r"keyword",
        r"operator", r"precedence", r"associativity", r"bitwise", r"storage class"
    ):
        return 1, "Programming & OOP Concepts"

    return 1, "General Computing & Programming"


def clean_option_text(txt: str) -> str:
    txt = txt.strip()
    txt = re.sub(r"^\)\s+", "", txt)
    return " ".join(txt.split())


def split_expl_and_note(raw_expl: str) -> tuple[str, str]:
    s = " ".join(raw_expl.split()).strip()
    note = ""
    # Preserve transparent Official Answer Key discrepancy notes cleanly in `note` without double "Note:"
    if re.search(r"official (?:answer )?key|answer key gives|none of the options", s, re.I):
        m = re.match(r"^(?:Note:\s*)([^.]+\.)\s*(.*)$", s, re.I)
        if m:
            note = re.sub(r"^Note:\s*", "", m.group(1), flags=re.I).strip()
            s = m.group(2).strip() or m.group(1).strip()
        elif "Official answer key:" in s:
            parts = s.split("Correct answer should be:", 1)
            if len(parts) == 2:
                note = re.sub(r"^Note:\s*", "", parts[0], flags=re.I).strip()
                s = "Correct answer: " + parts[1].strip()
    note = re.sub(r"^Note:\s*", "", note, flags=re.I).strip()
    return s, note


def main():
    raw_qs = json.loads((RAW / "stet_all_1300_raw.json").read_text(encoding="utf-8"))
    # Normalize & enrich
    for q in raw_qs:
        if q["shift_id"] == "2023_S3_18Sep":
            qno = q["qno"]
            if qno in COMP14_IMG_STEMS:
                q["question"] = COMP14_IMG_STEMS[qno]
            exp, nt = COMP14_EXPLS[qno]
            q["explanation"] = exp
            q["note"] = nt
        else:
            exp, nt = split_expl_and_note(q.get("explanation", ""))
            q["explanation"] = exp
            q["note"] = nt

        q["options"] = [(l, clean_option_text(t)) for l, t in q["options"]]
        q["ans_text"] = dict(q["options"]).get(q["ans_letter"], clean_option_text(q["ans_text"]))
        opts_joined = " ".join(t for _, t in q["options"])
        sid, topic = classify_stet_subject(q["question"], opts_joined)
        q["subject_id"] = sid
        q["topic"] = topic
        q["priority"] = PRIO_MAP[sid]

    # Build repeat clusters across all 1300 CS questions
    norm = lambda s: re.sub(r"\W+", "", s.lower())
    by_stem = defaultdict(list)
    for q in raw_qs:
        key = norm(q["question"])
        if len(key) >= 15:
            by_stem[key].append((q["year"], q["shift_id"], q["qno"]))

    for q in raw_qs:
        key = norm(q["question"])
        hits = by_stem.get(key, [])
        others = [f"{y} {s.split('_')[1]}" for y, s, n in hits if (s, n) != (q["shift_id"], q["qno"])]
        q["repeated_cluster"] = ", ".join(others[:4]) if others else ""

    # Sort deterministically by year, shift_id, qno
    raw_qs.sort(key=lambda x: (x["year"], x["shift_id"], x["qno"]))
    (RAW / "stet_all_1300.json").write_text(json.dumps(raw_qs, ensure_ascii=False, indent=2), encoding="utf-8")

    for yr in ("2023", "2024", "2025", "2026"):
        sub = [q for q in raw_qs if q["year"] == yr]
        (RAW / f"stet_{yr}.json").write_text(json.dumps(sub, ensure_ascii=False, indent=2), encoding="utf-8")
        sc = Counter(q["subject_id"] for q in sub)
        sh = Counter(q["shift_id"] for q in sub)
        empty_exp = sum(1 for q in sub if not q["explanation"])
        empty_q = sum(1 for q in sub if len(q["question"]) < 8)
        rep_n = sum(1 for q in sub if q["repeated_cluster"])
        print(f"\n=== STET {yr}: total={len(sub)} | shifts={dict(sh)} | repeated={rep_n} | empty_q={empty_q} | empty_exp={empty_exp} ===")
        for sid, sname, _ in SUBJECTS:
            print(f"  CH{sid:02d} {sname:44s}: {sc.get(sid, 0):3d}")

if __name__ == "__main__":
    main()
