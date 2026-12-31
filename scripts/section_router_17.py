"""Deterministic section classifier (sec = 1..5) for all 17 Part III CS-80 subjects."""
import re


def route_section(sid: int, item: dict) -> int:
    b = str(item.get("bucket", "")).strip()
    t = (b + " " + str(item.get("topic", "")) + " " + str(item.get("q", ""))).lower()

    # Exact module-number helper
    m_num = re.search(r"(?:^|Mock\d+-)(?:M|CH)?0?(\d+)", b, re.I)
    m_id = int(m_num.group(1)) if m_num else None

    if sid == 1:
        if any(k in t for k in ("python", "pandas", "list", "tuple", "dict", "pickle", "slice", "lebg", "legb", "def ", "lambda", "mro", "__init__")):
            return 5
        if any(k in t for k in ("java", "jvm", "jdk", "jre", "interface", "extends", "implements", "stringbuilder", "autobox", "system.out")):
            return 4
        if any(k in t for k in ("c++", "class", "object", "constructor", "destructor", "virtual", "vtable", "friend", "template", "overload", "inherit", "polymorph", "encapsul", "fstream", "cin", "cout", "::")):
            return 3
        if any(k in t for k in ("pointer", "malloc", "calloc", "realloc", "free(", "struct ", "union ", "fopen", "fseek", "printf", "scanf", "strcmp", "strlen", "bitwise", "#define", "switch", "loop", "array")):
            return 2
        if m_id in (1, 2):
            return 1
        if m_id in (3, 4, 5, 6):
            return 2
        if m_id in (7, 8, 9, 10, 11):
            return 3
        if m_id in (12, 13):
            return 4
        if m_id == 14:
            return 5
        return 1

    if sid == 2:
        if b.startswith("CH01") or any(k in t for k in ("big-o", "asymptot", "master theorem", "recurrence", "row-major", "column-major", "sparse matrix", "hanoi", "theta", "omega")):
            return 1
        if b.startswith("CH02") or any(k in t for k in ("linked list", "sll", "dll", "circular", "stack", "postfix", "prefix", "infix", "queue", "deque", "lifo", "fifo", "push", "pop")):
            return 2
        if b.startswith("CH03") or any(k in t for k in ("tree", "bst", "avl", "heap", "b-tree", "b+ tree", "huffman", "inorder", "preorder", "postorder", "rotation", "height")):
            return 3
        if b.startswith("CH04") or any(k in t for k in ("graph", "bfs", "dfs", "adjacency", "hash", "probing", "chaining", "binary search", "linear search", "spanning", "kruskal", "prim", "dijkstra", "topological", "cycle")):
            return 4
        if b.startswith("CH05") or b.startswith("CH06") or any(k in t for k in ("sort", "quicksort", "mergesort", "bubble", "insertion", "selection", "greedy", "dynamic programming", "dp", "knapsack", "lcs", "np-complete", "bellman", "floyd")):
            return 5
        return 2 if "array" in t else 1

    if sid == 3:
        if b in ("01", "02", "03") or any(k in t for k in ("kernel", "shell", "boot", "post", "system call", "interrupt", "dual mode", "batch", "real-time")):
            return 1
        if b in ("04", "05", "06") or any(k in t for k in ("pcb", "process state", "thread", "fcfs", "sjf", "srtf", "round robin", "quantum", "turnaround", "waiting time", "convoy", "context switch")):
            return 2
        if b in ("07", "08", "09", "10") or any(k in t for k in ("semaphore", "mutex", "critical section", "race condition", "peterson", "deadlock", "coffman", "banker", "safe state", "starvation", "monitor")):
            return 3
        if b in ("11", "12", "13", "14", "15") or any(k in t for k in ("paging", "page fault", "belady", "lru", "fifo", "optimal", "tlb", "virtual memory", "thrashing", "fragmentation", "segmentation", "best fit", "worst fit")):
            return 4
        return 5

    if sid == 4:
        if b in ("01", "02") or any(k in t for k in ("topology", "star", "mesh", "bus", "ring", "pan", "lan", "man", "wan", "circuit switching", "packet switching", "arpanet")):
            return 1
        if b in ("03", "04", "05", "17") or any(k in t for k in ("osi", "tcp/ip", "physical", "session", "presentation", "fiber", "coaxial", "twisted", "baud", "bandwidth", "attenuation", "simplex", "duplex")):
            return 2
        if b in ("06", "07", "08", "16") or any(k in t for k in ("mac", "ethernet", "crc", "checksum", "hamming", "csma", "aloha", "stop-and-wait", "sliding window", "switch", "bridge", "hub", "router", "repeater", "gateway")):
            return 3
        if b in ("09", "10") or any(k in t for k in ("ipv4", "ipv6", "subnet", "cidr", "arp", "rarp", "icmp", "nat", "ospf", "rip", "bgp", "routing", "class a", "class b", "class c", "mask")):
            return 4
        return 5

    if sid == 5:
        if b in ("Intro_Arch",) or any(k in t for k in ("architecture", "3-level", "ansi-sparc", "data independence", "codd", "metadata", "data dictionary", "file system", "dba")):
            return 1
        if b in ("Data_ER", "Rel_Keys") or any(k in t for k in ("er ", "entity", "weak entity", "cardinality", "degree", "primary key", "foreign key", "candidate key", "super key", "superkey", "referential")):
            return 2
        if b in ("RA_RC", "SQL") or any(k in t for k in ("relational algebra", "relational calculus", "select", "project", "cartesian", "natural join", "division", "tuple calculus", "domain calculus")):
            return 3
        if b in ("FD", "Norm") or any(k in t for k in ("normal", "1nf", "2nf", "3nf", "bcnf", "4nf", "5nf", "functional dependency", "armstrong", "transitive", "lossless", "closure")):
            return 4
        return 5

    if sid == 6:
        if b in ("DDL_DML", "Constraints_TCL") or any(k in t for k in ("create ", "alter ", "drop ", "truncate", "insert ", "update ", "delete ", "commit", "rollback", "savepoint", "grant", "revoke", "constraint", "check(", "primary key", "foreign key")):
            return 1
        if b in ("DQL_Ops",) or any(k in t for k in ("where", "like ", "between", "distinct", "order by", "is null", "wildcard", "in (")):
            return 2
        if b in ("Agg_Group", "SQL_Funcs") or any(k in t for k in ("group by", "having", "count(", "sum(", "avg(", "min(", "max(", "round(", "mod(", "substr", "instr", "now(", "monthname", "trim(")):
            return 3
        if b in ("Joins",) or any(k in t for k in ("join", "equi", "self join", "cross join")):
            return 4
        return 5

    if sid == 7:
        if any(k in t for k in ("gray", "bcd", "excess-3", "ascii", "isc", "utf", "unicode", "ebcdic", "parity", "hamming code")):
            return 2
        if any(k in t for k in ("decimal", "binary", "octal", "hex", "radix", "base ", "complement", "signed", "overflow")):
            return 1
        if any(k in t for k in ("k-map", "karnaugh", "de morgan", "boolean", "sop", "pos", "minterm", "maxterm", "universal gate", "nand", "nor", "xor", "xnor", "prime implicant")):
            return 3
        if any(k in t for k in ("adder", "subtractor", "multiplexer", "mux", "demux", "encoder", "decoder", "comparator")):
            return 4
        if any(k in t for k in ("flip-flop", "jk", "sr", "d flip", "t flip", "register", "counter", "pla", "pal", "ttl", "cmos", "ecl", "dac", "adc")):
            return 5
        return 1

    if sid == 8:
        if m_id == 1 or any(k in t for k in ("von neumann", "harvard", "stored program", "generation", "cpu", "instruction cycle")):
            return 1
        if m_id == 2 or any(k in t for k in ("ieee 754", "floating", "fixed-point", "booth", "restoring", "carry look", "alu", "endian")):
            return 2
        if m_id in (3, 4, 5) or any(k in t for k in ("register", "pc", "mar", "mdr", "ir ", "bus", "addressing mode", "immediate", "indirect", "indexed", "risc", "cisc", "isa")):
            return 3
        if m_id in (6, 7, 8) or any(k in t for k in ("cache", "amat", "associative", "direct map", "sram", "dram", "eeprom", "eprom", "tlb", "virtual memory", "locality")):
            return 4
        return 5

    if sid == 9:
        if m_id in (1, 2, 12) or any(k in t for k in ("waterfall", "spiral", "agile", "scrum", "kanban", "rad", "prototype", "sdlc", "myth", "crisis")):
            return 1
        if m_id == 3 or any(k in t for k in ("srs", "requirement", "feasibility", "rtm", "elicitation")):
            return 2
        if m_id in (4, 5) or any(k in t for k in ("cohesion", "coupling", "dfd", "uml", "use case", "sequence diagram", "class diagram", "modular")):
            return 3
        if m_id == 6 or any(k in t for k in ("testing", "black-box", "white-box", "unit test", "integration", "regression", "alpha", "beta", "bva", "equivalence", "debug", "cyclomatic")):
            return 4
        return 5

    if sid == 10:
        if m_id in (1, 2) or any(k in t for k in ("series", "numpy", "ndarray", "vector")):
            return 1
        if m_id == 3 or any(k in t for k in ("dataframe", "loc", "iloc", "at[", "iat[", "head(", "tail(", "shape", "ndim", "dtypes", "rename")):
            return 2
        if m_id == 5 or any(k in t for k in ("isna", "notna", "dropna", "fillna", "missing", "nan", "duplicat")):
            return 3
        if m_id in (6, 7, 8) or any(k in t for k in ("groupby", "agg", "merge", "concat", "pivot", "melt", "sort_values", "sort_index", "boolean")):
            return 4
        return 5

    if sid == 11:
        if m_id == 1 or any(k in t for k in ("chomsky", "alphabet", "kleene", "string", "closure", "hierarchy")):
            return 1
        if m_id == 2 or any(k in t for k in ("dfa", "nfa", "finite automata", "moore", "mealy", "minimiz")):
            return 2
        if m_id == 3 or any(k in t for k in ("regular expression", "arden", "pumping lemma", "myhill-nerode", "regular language")):
            return 3
        if m_id in (4, 5) or any(k in t for k in ("cfg", "context-free", "cnf", "gnf", "pda", "pushdown", "parse tree", "ambigu")):
            return 4
        return 5

    if sid == 12:
        if m_id in (1, 9, 10) or any(k in t for k in ("footprint", "netiquette", "digital divide", "society", "ergonomic")):
            return 1
        if m_id in (2, 6, 7) or any(k in t for k in ("copyright", "patent", "trademark", "ipr", "plagiarism", "gpl", "foss", "open source", "creative commons", "apache", "mit")):
            return 2
        if m_id in (3, 4) or any(k in t for k in ("it act", "section 66", "dpdp", "privacy", "digital signature", "intermediary", "sec 43")):
            return 3
        if any(k in t for k in ("e-waste", "ewaste", "recycling", "accessibility", "health")):
            return 5
        return 4

    if sid == 13:
        if m_id in (1, 2) or any(k in t for k in ("http", "https", "dns", "url", "uri", "status code", "client-server", "www")):
            return 1
        if m_id == 3 or any(k in t for k in ("html", "<form", "<table", "<input", "semantic", "alt=", "doctype")):
            return 2
        if m_id == 4 or any(k in t for k in ("css", "selector", "specificity", "box model", "flexbox", "margin", "padding")):
            return 3
        if m_id in (5, 6, 7) or any(k in t for k in ("javascript", "dom", "jquery", "xml", "dtd", "xsd", "event", "json", "promise")):
            return 4
        return 5

    if sid == 14:
        if m_id in (1, 2, 3) or any(k in t for k in ("pillar", "wot", "industry 4", "3-layer", "5-layer", "architecture", "dna of iot")):
            return 1
        if any(k in t for k in ("sensor", "actuator", "arduino", "raspberry", "middleware", "embedded", "dht", "ultrasonic")):
            return 2
        if m_id == 4 or any(k in t for k in ("mqtt", "coap", "zigbee", "6lowpan", "scada", "modbus", "bacnet", "knx", "rfid", "lorawan", "802.15.4")):
            return 3
        if m_id in (5, 6, 7, 11) or any(k in t for k in ("cloud", "saas", "paas", "iaas", "fog", "edge", "armet", "smart grid", "iiot")):
            return 4
        return 5

    if sid == 15:
        if m_id in (1, 2) or any(k in t for k in ("turing", "dartmouth", "chinese room", "peas", "agent", "rational", "observable", "episodic", "strong ai")):
            return 1
        if m_id in (3, 4, 5, 6) or any(k in t for k in ("bfs", "dfs", "iddfs", "a*", "heuristic", "admissible", "hill climbing", "annealing", "csp", "minimax", "alpha-beta")):
            return 2
        if m_id == 7 or any(k in t for k in ("logic", "predicate", "resolution", "semantic net", "frame", "unification", "forward chaining", "backward", "non-monotonic")):
            return 3
        if any(k in t for k in ("bayes", "fuzzy", "dempster", "uncertainty", "probability", "markov")):
            return 4
        return 5

    if sid == 16:
        if m_id in (1, 2) or any(k in t for k in ("b2b", "b2c", "c2c", "c2b", "d2c", "g2c", "revenue", "marketplace", "e-business")):
            return 1
        if m_id in (3, 7, 8) or any(k in t for k in ("i-way", "nsfnet", "isoc", "mercantile", "framework", "supply chain")):
            return 2
        if m_id in (6,) or any(k in t for k in ("firewall", "dmz", "encryption", "rsa", "digital signature", "pki", "security")):
            return 3
        if m_id in (4, 5) or any(k in t for k in ("payment", "e-cash", "smart card", "credit card", "upi", "set ", "ssl", "dual signature", "token")):
            return 4
        return 5

    if sid == 17:
        if m_id in (1, 2, 3) or any(k in t for k in ("hardware", "sound card", "cd-rom", "dvd", "blu-ray", "font", "serif", "kerning", "hypertext", "linear")):
            return 1
        if m_id == 5 or any(k in t for k in ("audio", "nyquist", "sampling", "quantization", "midi", "mp3", "pcm", "decibel")):
            return 2
        if m_id == 4 or any(k in t for k in ("rgb", "cmyk", "hsv", "ycbcr", "bitmap", "vector", "bezier", "pixel", "dpi", "png", "gif", "tiff")):
            return 3
        if m_id in (6, 7) or any(k in t for k in ("animation", "tween", "kinematics", "morphing", "ntsc", "pal", "secam", "video", "frame rate")):
            return 4
        return 5
