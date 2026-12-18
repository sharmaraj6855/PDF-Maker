# -*- coding: utf-8 -*-
"""Expanded SECE2240 Computer Networks Lecture Modules 5, 6 & 7 (Full Comprehensive Coverage)."""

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
from cn_engine import CNDeck, build_cn_notes_pdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SVG_DIR = os.path.join(ROOT, "temp", "cn_svgs")
TEMP_DIR = os.path.join(ROOT, "temp")
LEC_SLIDES = os.path.join(ROOT, "output", "Computer_Network", "Lecture", "Slides")
LEC_NOTES = os.path.join(ROOT, "output", "Computer_Network", "Lecture", "PDFs")

AMBER = RGBColor(180, 83, 9)
RED = RGBColor(196, 20, 20)

with open(os.path.join(TEMP_DIR, "cn_verified_outputs.json"), encoding="utf-8") as _f:
    VOUT = json.load(_f)


def svg(name: str) -> str:
    p = os.path.join(SVG_DIR, f"{name}.png")
    if not os.path.exists(p):
        raise FileNotFoundError(p)
    return p


# ==============================================================================
# MODULE 5: NETWORK LAYER (Expanded ~26 Slides — 09 Hrs | 20%)
# Covers ALL 79 Module_5.pptx slides: Design, IPv4 Notations/Classes/Ex4/CIDR,
# Worked /28 & /24 & /20 & /26, Longest Prefix Forwarding, IPv6, ARP/ICMP/IGMP,
# Static/Flooding/DV/Dijkstra, RIP/OSPF/BGP, Leaky/Token Bucket & QoS
# ==============================================================================
def build_mod5():
    d = CNDeck(
        "Module 5",
        os.path.join(LEC_SLIDES, "MOD-05 - Network Layer - Slides.pptx"),
        26,
    )
    # 1
    d.add_cover(
        "MODULE 5  •  ROUTING & IP  •  09 HRS | 20%",
        "Network Layer: IPv4/IPv6, CIDR, OSPF & BGP",
        [("Classful & CIDR Subnetting, ", "teal"), ("Forwarding, IPv6 & ARP, ", "blue"), ("Dijkstra, RIP/OSPF/BGP & QoS", "amber")],
        [
            ("HIGHEST WEIGHTAGE", "SECE2240 Core Unit (09 Hrs | 20% Theory Exam Share)"),
            ("ADDRESSING MATH", "IPv4 Classes A–E, CIDR /n Blocks, Subnet Design & Longest Prefix"),
            ("ROUTING & QOS", "Flooding, DV/Bellman-Ford, Dijkstra OSPF, BGP & Token Bucket"),
        ],
        "Complete uncompressed coverage of SECE2240 Module 5: IPv4/IPv6, worked CIDR math, forwarding, routing & congestion.",
    )
    # 2
    d.add_roadmap(
        "Module 5 Learning Roadmap (Complete Coverage)", "MODULE 5 OUTLINE",
        [
            ("1. L3 Duties & Datagram vs VC", "Packetizing, Forwarding vs Routing & Subnets.", "M5_DES"),
            ("2. IPv4 Classes, Masks & Ex4", "Notations, A–E Space, Default Masks & Private IPs.", "M5_CLS"),
            ("3. CIDR Subnetting & Math", "First/Last IP, /28 & /24 & /20 splits & /26 Python.", "M5_CIDR"),
            ("4. Longest-Prefix Forwarding", "R1 Forwarding Table + IPv6, ARP, ICMP & IGMP.", "M5_IP6"),
            ("5. Routing Algos & Dijkstra", "Static/Flooding, Bellman-Ford DV & SPF Trace.", "M5_ALG"),
            ("6. RIP, OSPF, BGP & Shaping", "IGP vs EGP, Leaky/Token Buckets, QoS & Recap.", "M5_QOS"),
        ],
        "Jump smoothly across Subnetting, Forwarding, IPv6, Dijkstra, or Congestion Shaping.",
    )
    # 3
    d.add_story_hero_slide(
        "Postal PIN Codes & Highway Routing (Network Layer)", "INTUITION FIRST",
        "MAC Addresses Only Work Next Door — You Need IP Routing to Cross Cities!",
        [
            "An Ethernet ", ("MAC address", "amber"), " is like your Passport ID — globally unique yet gives ",
            ("ZERO hint of which city or street you live on", "red"), "! Your ", ("IPv4 / IPv6 Address", "blue"),
            " acts like ", ("Country + City + PIN Code (192.168.10.x)", "teal"),
            ". Every Router inspects destination prefixes in its Forwarding Table and steers packets hop-by-hop globally!",
        ],
        [
            ("1. Routing = Global GPS", [["Background algorithms (", ("RIP, OSPF, BGP", "teal"), ") compute optimal map tables."]]),
            ("2. Forwarding = Turn Now", [["Router strips incoming link, matches ", ("Longest Prefix", "green"), ", sends out port."]]),
            ("3. CIDR Subnetting", [["Splits one large IP block cleanly into exact-sized department LANs."]]),
        ],
        notes="Connect flat local MACs cleanly against hierarchical routable IP prefixes.",
        mark="M5_DES",
    )
    # 4
    d.add_split(
        "Network Layer Responsibilities & Switching Models", "L3 DUTIES & MODELS",
        "Core Network Layer Duties (S2–S7)",
        [
            [("1. Packetizing:", "blue"), " Wraps L4 Segments inside IP Packets with Src/Dst IP headers without inspecting payload."],
            [("2. Routing & Forwarding:", "green"), " Finds least-cost path across routers & steers each incoming packet out correct port."],
            [("3. Supporting Services:", "teal"), " Congestion management, QoS delay guarantees & IPsec Security."],
        ],
        "Forwarding vs Routing & Datagram vs Virtual Circuit",
        [
            [("Forwarding (Data Plane):", "blue"), " Local nanosecond table lookup per packet at router input port."],
            [("Routing (Control Plane):", "teal"), " Network-wide route computation across ALL interconnected routers."],
            [("Datagram (Internet IP):", "amber"), " Independent self-routed packets vs ", ("Virtual Circuit (MPLS/ATM)", "green"), " fixed-label paths."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Covers Module_5.pptx Slides 2–7 and Slide 60 cleanly.",
    )
    # 5
    d.add_split(
        "IPv4 Address Space (32-Bit) & Three Notations", "IPV4 BASICS",
        "32-Bit Address Space & Two-Level Hierarchy (S8–S13)",
        [
            ["Every Internet interface needs a unique ", ("32-bit IPv4 identifier", "blue"), " -> Total space = ", ("2^32 = 4,294,967,296 addresses!", "red")],
            ["Binary structure divides 32 bits into: Left ", ("Prefix (n bits = Network)", "teal"), " + Right ", ("Suffix (32−n = Host)", "green"), "."],
        ],
        "Three Equivalent Notations (Same 32 Bits! S12)",
        [
            [("1. Binary (32 bits):", "blue"), " 10000000 00001011 00000011 00011111 (hardware format)."],
            [("2. Dotted-Decimal:", "green"), " ", ("128.11.3.31", "green"), " (human standard; 4 octets 0..255)."],
            [("3. Hexadecimal:", "amber"), " 0x800B031F (8 hex digits -> used inside OS routing tools)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Covers Module_5.pptx Slides 8–13 completely.",
        mark="M5_CLS",
    )
    # 6
    d.add_table_slide(
        "Classful IPv4 Addressing: Binary, Ranges & Masks", "CLASSFUL IPv4",
        [
            ["Class", "Leading Bits", "1st Octet Range", "Default Mask & Split", "Address Share / Purpose"],
            ["Class A", "0...", "1 – 126 (127 Loopback)", "255.0.0.0 (/8) — 1N : 3H", "50% space (~16.7M hosts/net)"],
            ["Class B", "10..", "128 – 191", "255.255.0.0 (/16) — 2N : 2H", "25% space (65,534 hosts/net)"],
            ["Class C", "110.", "192 – 223", "255.255.255.0 (/24) — 3N : 1H", "12.5% space (254 hosts/net)"],
            ["Class D", "1110", "224 – 239", "No Host/Net Mask Split", "6.25% — IPv4 Multicast Groups"],
            ["Class E", "1111", "240 – 255", "Reserved (Experimental)", "6.25% — Research / Future Use"],
        ],
        [1.35, 1.45, 2.55, 3.10, 3.78],
        [("Classful Wastage Problem: ", "red"), ("Mid-sized companies needing 500 IPs outgrew Class C (254) and wasted ", "charcoal"), ("65,000+ idle IPs", "red"), (" inside a Class B grant — prompting Classless CIDR!", "charcoal")],
        notes="Includes Binary prefixes, decimal bounds, space share percentages, and Default Masks (S14–S21).",
        font_size=12.8,
    )
    # 7
    d.add_split(
        "Solved Class ID Exercise (S18), RFC 1918 & NAT", "CLASS ID & NAT",
        "Solved Example 4: Classify Each Address (S18)",
        [
            ["a. ", ("0", "blue"), "0000001 00001011... -> Starts with '0' -> ", ("Class A", "blue"), "."],
            ["b. ", ("110", "green"), "00001 10000011... -> Starts with '110' -> ", ("Class C", "green"), "."],
            ["c. ", ("14", "blue"), ".23.120.8 -> First byte 14 in [1..126] -> ", ("Class A", "blue"), "."],
            ["d. ", ("252", "red"), ".5.15.111 -> First byte 252 in [240..255] -> ", ("Class E!", "red")],
        ],
        "Private RFC 1918 IPs, Loopback & NAT",
        [
            [("Private Ranges (Free LAN use, NOT routed on public WAN):", "teal"), " 10.0.0.0/8, 172.16.0.0–172.31.255.255 (/12), & 192.168.0.0/16."],
            [("NAT (Network Address Translation):", "green"), " Edge Wi-Fi router translates thousands of private LAN IPs onto ONE shared ISP public IP cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Solved Example 4 from Module_5.pptx S18 + NAT conservation.",
    )
    # 8
    d.add_split(
        "Classless Addressing (CIDR) & Block Restrictions", "CIDR FOUNDATIONS",
        "CIDR Notation & Why It Replaced Classes (S23–S28)",
        [
            ["Format: ", ("x.y.z.t / n", "blue"), " where n (0..32) explicitly declares network prefix bits (slash notation!)."],
            [("Three Mandatory CIDR Block Rules (S27):", "red")],
            ["1. Addresses inside a block MUST be ", ("contiguous", "blue"), "."],
            ["2. Block size MUST be a ", ("power of 2 (2^k)", "teal"), "."],
            ["3. First address MUST be evenly ", ("divisible by block size!", "green")],
        ],
        "Worked CIDR Range Formulas (S29–S35: /28 Example)",
        [
            ["Given IP in block: ", ("205.16.37.39 / 28", "blue"), " -> Prefix n = 28, Host bits = 32 − 28 = 4."],
            [("Block Size:", "teal"), " 2^(32−28) = ", ("16 addresses", "teal"), "."],
            [("First Address (Net ID):", "blue"), " Zero out last 4 bits of .39 (00100111 -> 00100000 = 32) -> ", ("205.16.37.32", "blue"), "."],
            [("Last Address (Bcast):", "red"), " Set last 4 bits to 1s (00101111 = 47) -> ", ("205.16.37.47!", "red")],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Exact worked 205.16.37.39/28 block calculation from Module_5.pptx Slides 31–35!",
        mark="M5_CIDR",
    )
    # 9
    d.add_diagram_slide(
        "IPv4 Classes & Worked /26 CIDR Subnetting Visual", "CIDR /26 VISUAL",
        svg("cn_m5_ipv4_cidr"),
        [("Subnet Formula Shortcut: ", "navy"), ("Borrow k bits -> ", "charcoal"), ("2^k subnets", "teal"), ("; remaining h host bits give ", "charcoal"), ("2^h − 2 usable host IPs", "green"), (" (excluding Network & Broadcast IDs!)", "charcoal")],
        notes="Walk left (Class A–E summary) then right (4 equal /26 subnets of 62 usable hosts each).",
    )
    # 10
    d.add_split(
        "Subnetting Design Exercises (S41, S47, S59)", "SUBNETTING LABS",
        "Ex 1: Split 14.24.74.0/24 Equal Subnets (S41–S46)",
        [
            ["Total IPs = 256. Need e.g. 4 equal subnets (64 each):"],
            ["New prefix n_sub = 24 + log2(4) = ", ("/26 (255.255.255.192)", "blue"), " -> Usable = 62/subnet!"],
            [("ISP Grant S47:", "teal"), " 16.12.64.0/20 (4096 IPs) divided into 8 orgs x 256 IPs -> each org gets ", ("/24!", "green")],
        ],
        "Ex 2: 130.56.0.0/16 -> 1024 Subnets (S59)",
        [
            ["How many extra prefix bits for 1024 subnets? ", ("2^10 = 1024 -> Borrow 10 bits!", "red")],
            ["New Subnet Mask Prefix = 16 + 10 = ", ("/26 (255.255.255.192)", "blue"), "."],
            ["Remaining host bits = 32 − 26 = 6 -> Addresses/subnet = ", ("64 (62 usable)!", "green")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="All three major subnetting problems from Module_5.pptx S41, S47, and S59 solved explicitly!",
    )
    # 11
    d.add_cn_code(
        "Verified Python /26 CIDR Subnetting Solver", "VERIFIED SUBNETTING",
        "subnet_calc.py — Executed & Verified",
        [
            "import ipaddress",
            "net = ipaddress.ip_network('192.168.10.0/24')",
            "# Borrow 2 host bits -> 4 equal /26 subnets of 62 usable hosts each:",
            "for idx, sub in enumerate(net.subnets(prefixlen_diff=2), 1):",
            "    hosts = list(sub.hosts())",
            "    print(f'Sub{idx}: {sub} | {hosts[0]}..{hosts[-1]}')",
            "print('Mask:', list(net.subnets(prefixlen_diff=2))[0].netmask)",
        ],
        "Exam & Lab Verification",
        [
            [["prefixlen_diff=2 builds ", ("/26 = 255.255.255.192", "blue"), "."]],
            [["Each subnet reserves First IP = Net ID & Last IP = Broadcast."]],
            [["Matches Practical 4 Packet Tracer configuration directly!"]],
        ],
        VOUT["subnet"],
        code_pt=11.4,
        notes="Verified Python output matching manual binary CIDR splits.",
    )
    # 12
    d.add_diagram_slide(
        "Longest-Prefix Match Forwarding & Dijkstra Trace", "FORWARDING & SPF",
        svg("cn_m5_dijkstra_trace"),
        [("Longest-Prefix Rule: ", "navy"), ("Among all matching subnet masks (e.g., ", "charcoal"), ("/25 vs /16 vs /0", "blue"), ("), Router MUST select the ", "charcoal"), ("MOST SPECIFIC / LONGEST prefix match (/25 -> m0)!", "green")],
        notes="Covers exact Forwarding Table example 180.70.65.140 from Module_5.pptx Slides 50–54 AND Dijkstra SPF steps.",
        mark="M5_IP6",
    )
    # 13
    d.add_diagram_slide(
        "IPv6 128-Bit Architecture & ARP, ICMP, IGMP Helpers", "IPV6 & HELPERS",
        svg("cn_m5_ipv6_arp"),
        [("Companion Protocols: ", "navy"), ("ARP turns ", "charcoal"), ("IP -> MAC", "blue"), (" locally; ICMP powers ", "charcoal"), ("ping / traceroute TTL", "amber"), (" errors; IGMP joins Multicast IPTV groups cleanly!", "red")],
        notes="Explain why IPv6 shrinks routing lookup work (fixed 40B header, zero header checksum, source-only fragmentation).",
    )
    # 14
    d.add_cn_code(
        "Verified IPv6 RFC 5952 Zero-Compression Solver", "VERIFIED IPV6",
        "ipv6_compress.py — Executed & Verified",
        [
            "import ipaddress",
            "full = '2001:0db8:0000:0000:0000:ff00:0042:8329'",
            "addr = ipaddress.IPv6Address(full)",
            "# Rule 1: Drop LEADING zeros per 4-hex group (0042 -> 42; NEVER drop trailing!)",
            "# Rule 2: Collapse ONE longest contiguous 0000 group run to :: ONCE!",
            "print('Compressed:', addr.compressed)",
        ],
        "IPv6 Migration Strategies",
        [
            [["Never write ", (":: TWICE", "red"), " in one IPv6 address!"]],
            [[("Dual-Stack:", "blue"), " Routers run both IPv4 & IPv6 simultaneously."]],
            [[("Tunneling:", "teal"), " Wraps IPv6 inside IPv4 headers across legacy hops."]],
        ],
        VOUT["ipv6"],
        code_pt=11.6,
        notes="Exact verified RFC 5952 canonical zero-compression output.",
    )
    # 15
    d.add_split(
        "Routing: Optimality Principle, Static & Flooding", "ROUTING BASICS",
        "Optimality Principle & Static (Non-Adaptive)",
        [
            [("Optimality Principle:", "blue"), " If Router J lies on the optimal path I -> K, then the J -> K portion is ALSO optimal -> forms a ", ("Sink Tree!", "green")],
            [("Non-Adaptive / Static Routing (S62):", "amber"), " Manually preloaded tables at boot — zero live adaptation when cables break!"],
        ],
        "Flooding & Random Walk (S63)",
        [
            [("Flooding:", "red"), " Sends every incoming packet out ALL ports except the arriving port! Guaranteed shortest latency yet creates infinite packet storms unless guarded by a ", ("Hop Counter (TTL) + Sequence #!", "red")],
            ["Adaptive Routing (Bellman-Ford & Dijkstra) updates tables dynamically when traffic or topology shifts!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Covers Module_5.pptx Slides 61–64 completely.",
        mark="M5_ALG",
    )
    # 16
    d.add_split(
        "Distance Vector (Bellman-Ford) vs Link-State Routing", "DV VS LINK STATE",
        "Distance Vector (Bellman-Ford Equation)",
        [
            ["Each router maintains a 1D distance array and shares its table ", ("ONLY with immediate neighbors", "blue"), " periodically."],
            ["D_x(y) = min over neighbors v of [ c(x,v) + D_v(y) ]."],
            [("Fatal Flaw:", "red"), " Slow bad-news propagation causes ", ("Count-to-Infinity loops", "red"), " -> mitigated via Split Horizon & Route Poisoning!"],
        ],
        "Link-State Routing (Dijkstra SPF Core S66–S72)",
        [
            ["Each router discovers direct link costs -> ", ("FLOODS small LSAs to ALL routers", "green"), " in the area."],
            ["Every router holds the EXACT full graph map -> independently runs ", ("Dijkstra's Shortest Path First (SPF)", "teal"), "!"],
            ["Fast convergence, zero routing loops!"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Key rule: Distance Vector = 'Tell neighbors everything you know'; Link-State = 'Tell everyone only your direct links'!",
    )
    # 17
    d.add_cn_code(
        "Live Verified OSPF Dijkstra Shortest-Path Solver", "VERIFIED DIJKSTRA",
        "dijkstra_ospf.py — Executed & Verified",
        [
            "import heapq",
            "g = {'R1':[('R2',2),('R3',5)], 'R2':[('R1',2),('R3',1),('R4',7)],",
            "     'R3':[('R1',5),('R2',1),('R4',3)], 'R4':[('R2',7),('R3',3)]}",
            "dist = {k: 999 for k in g}; dist['R1'] = 0; pq = [(0, 'R1')]",
            "while pq:",
            "    d, u = heapq.heappop(pq)",
            "    for v, w in g[u]:",
            "        if d + w < dist[v]:",
            "            dist[v] = d + w; heapq.heappush(pq, (dist[v], v))",
        ],
        "SPF Output & Complexity",
        [
            [["Direct R1->R2->R4 costs 2+7=", ("9", "red"), "; via R3 costs 2+1+3=", ("6!", "green")]],
            [["Runs in ", ("O(E log V)", "blue"), " using min-heap PQ."]],
            [["Verified directly against Practical 9 Cisco OSPF lab!"]],
        ],
        VOUT["ospf"],
        code_pt=11.0,
        notes="Verified Python shortest-path solver matching Practical 9.",
    )
    # 18
    d.add_diagram_slide(
        "Hierarchical Routing (RIP, OSPF, BGP) & Shaping", "PROTOCOLS & SHAPING",
        svg("cn_m5_routing_qos"),
        [("Autonomous System Hierarchy: ", "navy"), ("Large networks divide into ", "charcoal"), ("Regions / ASes", "blue"), (" so edge routers run Intra-AS ", "charcoal"), ("IGP (RIP / OSPF)", "green"), (" inside while border routers run Inter-AS ", "charcoal"), ("EGP (BGP-4)!", "amber")],
        notes="Links Hierarchical Routing directly to RIP (Prac 8), OSPF (Prac 9), BGP (Prac 10), and Leaky/Token Bucket shaping.",
        mark="M5_QOS",
    )
    # 19
    d.add_split(
        "Congestion Control & Traffic Shaping Bucket Math", "CONGESTION & QOS",
        "Leaky Bucket vs Token Bucket Traffic Shaping",
        [
            [("Leaky Bucket (Rigid Drip):", "blue"), " Fixed queue drains at constant output rate R regardless of bursty input (drops overflow cleanly — smooths spiky video!)."],
            [("Token Bucket (Burst-Friendly):", "green"), " Bucket accumulates Tokens at rate r up to capacity B; idle credits let apps burst rapidly without violating average rate!"],
        ],
        "Congestion Recovery & QoS Architectures",
        [
            [("Closed-Loop Signals:", "amber"), " Choke Packets, ", ("ECN IP Header bits", "teal"), ", & RED early random router drops before tail-drop collapse."],
            [("QoS Models:", "blue"), " ", ("IntServ (RSVP)", "blue"), " hard per-flow reservations vs ", ("DiffServ (DSCP)", "green"), " scalable per-hop traffic priority classes!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Contrast Token Bucket burst tolerance against strict constant Leaky Bucket pacing.",
    )
    # 20
    d.add_split(
        "Module 5 Complete Recap & Viva Exam Check", "RECAP & EXAM PREP",
        "Must-Remember Module 5 Exam Tools",
        [
            [("CIDR Math:", "blue"), " Count = 2^(32−n); First = zero suffix; Last = all-1s suffix."],
            [("Longest Prefix:", "teal"), " Match most specific /longest mask before /0 default."],
            [("Routing Algos:", "red"), " DV = Bellman-Ford (RIP Max 15 hops); LS = Dijkstra (OSPF)."],
            [("Traffic Shaping:", "green"), " Leaky = steady flow; Token = burst credits allowed."],
        ],
        "Top University Exam Questions",
        [
            ["1. Given ", ("205.16.37.39/28", "blue"), ", compute First, Last & Block count."],
            ["2. Split ", ("192.168.10.0/24", "green"), " into 4 subnets & verify longest-prefix table."],
            ["3. Trace ", ("Dijkstra SPF", "teal"), " step by step & explain Count-to-Infinity fixes."],
            ["4. Compare IPv4 vs IPv6, RIP vs OSPF vs BGP, & Leaky vs Token Bucket."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Module 5 completely covered — highest-weight 20% module!",
    )
    # 21
    d.add_thank_you("MODULE 5 COMPLETE", "Next Up: Module 6 — Transport Layer (Ports, UDP, TCP Handshake & Congestion)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 5",
            "title": "Network Layer (IPv4/IPv6, CIDR, Routing & QoS)",
            "subtitle": "SECE2240 CN — Classful/CIDR, Forwarding, IPv6, ARP/ICMP, Dijkstra OSPF, RIP, BGP & Shaping",
            "weightage": "09 Hrs | 20%",
            "sections": [
                {
                    "badge": "IPv4, CIDR & IPv6",
                    "title": "Classes A–E, CIDR Block Math, Forwarding & IPv6 Compression",
                    "formula": "Block Size = 2^(32-n) | Usable = 2^(32-n)-2 | /28 (205.16.37.39) -> .32 .. .47",
                    "bullets": [
                        '<span class="kb">CIDR & Forwarding:</span> Routers sort masks /32 down to /0 and apply Longest-Prefix Match (e.g. /25 wins over /16); NAT maps RFC 1918 LANs cleanly.',
                        '<span class="kt">IPv6 & Helpers:</span> 128-bit hex groups drop leading 0s and apply single ::; ARP maps IP->MAC; ICMP handles ping/TTL; IGMP manages Multicast.',
                    ],
                    "diagram": svg("cn_m5_ipv4_cidr"),
                    "code": {
                        "title": "Verified /26 CIDR & IPv6 Outputs",
                        "body": "ipaddress.ip_network('192.168.10.0/24').subnets(2) | IPv6 Compress",
                        "output": VOUT["subnet"].replace("\n", " | ") + " || " + VOUT["ipv6"].replace("\n", " | "),
                    },
                },
                {
                    "badge": "Routing & Congestion",
                    "title": "Dijkstra Link-State, Bellman-Ford DV, RIP/OSPF/BGP & Shaping",
                    "bullets": [
                        '<span class="kb">DV vs Link-State:</span> Bellman-Ford (RIP, AD=120, Max 15 hops) suffers Count-to-Infinity; OSPF Dijkstra (AD=110) floods LSAs and runs O(E log V).',
                        '<span class="kg">BGP & QoS:</span> Inter-AS Path-Vector BGP (TCP 179, AD=20, AS_PATH loop check); Leaky Bucket smooths drip vs Token Bucket permits idle bursts.',
                    ],
                    "diagram": svg("cn_m5_dijkstra_trace"),
                },
            ],
            "quiz": [
                ("Find First Address, Last Address & Count for 205.16.37.39/28.", "Block=2^(32-28)=16; Mask last 4 bits -> First=205.16.37.32, Last=205.16.37.47."),
                ("Packet arrives for 180.70.65.140 matching both /16 and /25 routes. Which interface wins?", "Longest-Prefix Match picks /25 because 25-bit mask is more specific than /16."),
                ("Compress IPv6 2001:0db8:0000:0000:0000:ff00:0042:8329 via RFC 5952.", "2001:db8::ff00:42:8329 (drop leading zeros, collapse single longest run of 0000s with ::)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-05 - Network Layer Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 6: TRANSPORT LAYER (Expanded ~21 Slides — 07 Hrs | 15%)
# Covers ALL 89 Module_6.pdf pages: Ports/ICANN/Sockets, Mux/Demux, Buffers/Window,
# UDP Packet/Length/Pseudoheader/Apps, TCP Stream/5000B/Flags/3-Way/FIN/Half-Close,
# Slow Start/AIMD/BDP, SCTP, Nagle/Silly Window, Open/Closed Congestion & QoS
# ==============================================================================
def build_mod6():
    d = CNDeck(
        "Module 6",
        os.path.join(LEC_SLIDES, "MOD-06 - Transport Layer - Slides.pptx"),
        21,
    )
    # 1
    d.add_cover(
        "MODULE 6  •  END-TO-END  •  07 HRS | 15%",
        "Transport Layer: UDP, TCP & Congestion",
        [("Ports, ICANN & Sockets, ", "teal"), ("UDP 8B & TCP 3-Way/Half-Close, ", "blue"), ("AIMD, SCTP & QoS", "amber")],
        [
            ("PROCESS DELIVERY", "Host-to-Host vs Process-to-Process, Ports, ICANN & Mux/Demux"),
            ("UDP & TCP CORE", "8B UDP + Pseudoheader, 20B TCP Flags, 5000B Seq & 3-Way/FIN"),
            ("CONGESTION & QOS", "Slow Start, AIMD, BDP Throughput, Nagle, SCTP & QoS"),
        ],
        "Complete uncompressed coverage of SECE2240 Module 6: all 89 Module_6.pdf pages spanning UDP, TCP, SCTP & QoS.",
    )
    # 2
    d.add_roadmap(
        "Module 6 Learning Roadmap (Complete Coverage)", "MODULE 6 OUTLINE",
        [
            ("1. Ports, ICANN & Sockets", "Process-to-Process delivery, IANA ranges & Mux.", "M6_PORT"),
            ("2. Transport Design Mechanics", "Buffers, Error/Flow Control & Sliding Window.", "M6_MECH"),
            ("3. UDP Header, Length & Apps", "8B Datagram, Pseudoheader & Real-Time Apps.", "M6_UDP"),
            ("4. TCP Segments, Seq & Flags", "Byte-stream 5000B numerical & 6 Control Flags.", "M6_TCP"),
            ("5. 3-Way Handshake & FIN Close", "SYN setup, 4-Way teardown & Half-Close mode.", "M6_SYN"),
            ("6. Congestion, SCTP & QoS", "Slow Start, AIMD, BDP, Nagle & Transport QoS.", "M6_CONG"),
        ],
        "Jump smoothly across Port Muxing, UDP, TCP Handshakes, Congestion Curves, or QoS.",
    )
    # 3
    d.add_story_hero_slide(
        "Building Extensions & Signed Courier vs Postcard (L4)", "INTUITION FIRST",
        "IP Reaches Building Reception — Transport Delivers Inside Desk Extension #443!",
        [
            "Your laptop runs ", ("Chrome, Spotify, Zoom & VS Code", "blue"), " sharing ONE Network IP! IP delivers mail strictly to the ",
            ("Office Reception Desk (Host-to-Host)", "teal"), "; 16-bit ", ("Port Numbers (:443, :53, :22)", "red"),
            " act as internal ", ("Desk Extensions (Process-to-Process)", "green"),
            "! Pick fast stamped ", ("UDP Postcards", "amber"), " for live Zoom calls, or tracked ",
            ("TCP Registered Couriers", "blue"), " for zero-loss downloads!",
        ],
        [
            ("1. Ephemeral vs Server Ports", [["Browser picks temporary port >49152; Server listens on :80/:443."]]),
            ("2. UDP vs TCP Tradeoff", [["Minimal 8B header + zero delay vs Reliable 20B + ACKs."]]),
            ("3. Dual Rate Control", [[("rwnd", "blue"), " guards slow PC; ", ("cwnd", "red"), " protects crowded Internet routers!"]]),
        ],
        notes="Contrast Host-to-Host L3 vs Process-to-Process L4 delivery right away.",
        mark="M6_PORT",
    )
    # 4
    d.add_split(
        "Port Numbers, IANA/ICANN Ranges & Socket Addressing", "PORTS & SOCKETS",
        "Three IANA / ICANN Port Ranges (0..65535, P5–P10)",
        [
            [("Well-Known (0 – 1023):", "blue"), " Fixed OS/Internet standards (21 FTP, 22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS)."],
            [("Registered (1024 – 49151):", "teal"), " Apps registered with IANA (3306 MySQL, 1521 Oracle, 8080 Alt-HTTP)."],
            [("Dynamic / Ephemeral (49152 – 65535):", "amber"), " Short-lived client ports assigned dynamically per connection!"],
        ],
        "Socket Pairs & Mux / Demultiplexing (P11–P13)",
        [
            [("Socket Address:", "navy"), " IP Address + Port Number (e.g., 192.168.1.5:51422)."],
            [("UDP Demux (2-Tuple):", "green"), " Routed cleanly using ONLY (Dest IP, Dest Port)."],
            [("TCP Demux (4-Tuple):", "red"), " Identified uniquely by (SrcIP, SrcPort, DstIP, DstPort) — keeping two Chrome tabs strictly separate!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Covers Module_6.pdf Pages 3–13 cleanly.",
    )
    # 5
    d.add_split(
        "Transport Error, Flow Control & Service Modes", "TRANSPORT MECHANICS",
        "Why End-to-End Controls Are Needed Above L2/L3",
        [
            ["Data Link fixes 1 single wire hop — packets STILL get ", ("dropped inside congested Routers!", "red")],
            [("Sending & Receiving Buffers:", "blue"), " Producer–Consumer RAM rings smoothing app write vs network read speeds."],
            [("Seq Numbers & Sliding Window:", "teal"), " Track ordered packets, discard duplicates & limit unacked bytes in flight."],
        ],
        "Connectionless vs Connection-Oriented Services",
        [
            [("Connectionless (UDP):", "amber"), " Zero handshake, independent datagrams; cannot cleanly enforce flow, error, or congestion control."],
            [("Connection-Oriented (TCP / SCTP):", "green"), " Setup Handshake -> Stateful Ordered Transfer -> Clean Teardown!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_6.pdf Pages 15–23 contrasting Data Link hop control vs Transport end-to-end control.",
        mark="M6_MECH",
    )
    # 6
    d.add_diagram_slide(
        "UDP 8-Byte Header, Pseudoheader & 5000B TCP Seq Math", "UDP & STREAM SEQ",
        svg("cn_m6_udp_sctp"),
        [("Checksum Safety Note: ", "navy"), ("Adding the ", "charcoal"), ("12-Byte IP Pseudoheader", "amber"), (" (Src/Dst IP + Proto 17 + Len) stops IP router bugs from delivering corrupted packets to the wrong application process!", "red")],
        notes="Explains Module_6.pdf Pages 26–35 (UDP header, pseudoheader, length formula) and Pages 47–48 (5000B Seq example) + SCTP!",
        mark="M6_UDP",
    )
    # 7
    d.add_split(
        "UDP Services, Length Calculation & Real Apps (P25–P37)", "UDP DEEP DIVE",
        "UDP Length Numerical & 8 Services Overview",
        [
            ["Formula (P31): ", ("UDP Length = Total IP Length − IP Header Length", "blue"), "; ", ("Data = UDP Len − 8", "teal"), "."],
            ["Example: IP Total = 100B, IP Hdr = 20B -> UDP Length = 80B -> Pure Payload = ", ("72 Bytes!", "green")],
            ["Characteristics: Process ports, Connectionless, ", ("Zero Flow / Zero Error / Zero Congestion", "red"), " control -> Minimal overhead!"],
        ],
        "When Engineers Pick UDP vs TCP (P36–P37 Cases)",
        [
            [("Large Text / Web Download:", "red"), " Must use ", ("TCP", "green"), " (cannot tolerate missing words!)."],
            [("Live Skype Audio / Zoom / Gaming:", "green"), " Uses ", ("UDP", "amber"), " (a delayed retransmit arrives too late anyway!)."],
            [("Short Request-Reply (DNS / SNMP / DHCP):", "blue"), " Single small message skips 3-way SYN delay!"],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Direct Module_6.pdf Pages 28–37 numerical & real-world protocol selection answers.",
    )
    # 8
    d.add_diagram_slide(
        "UDP vs TCP 20-Byte Segment & 3-Way Handshake", "TCP FORMAT & SETUP",
        svg("cn_m6_tcp_udp"),
        [("Sequence Number Consumption Rule (P60–P66): ", "navy"), ("Pure ", "charcoal"), ("SYN, SYN+ACK & FIN", "red"), (" carry 0 data bytes yet consume ", "charcoal"), ("1 Sequence Number", "green"), ("; bare ", "charcoal"), ("ACK", "blue"), (" consumes ZERO!", "charcoal")],
        notes="Drill exact Module_6.pdf Notes P60–P66 cleanly!",
        mark="M6_TCP",
    )
    # 9
    d.add_split(
        "TCP Byte-Stream Seq & All 6 Control Flags", "SEQ & FLAGS",
        "Byte-Stream Seq & ACK Rules (P47–P53)",
        [
            ["TCP numbers every ", ("byte", "blue"), " starting at a random Initial Sequence Number (ISN)."],
            ["Worked (P47): 5000B from ISN ", ("10001", "teal"), " across 5 x 1000B segments -> Seq = ", ("10001, 11001, 12001, 13001, 14001", "blue"), "; Receiver replies ", ("ACK = 15001!", "green")],
            ["Rule: ", ("Seq = First byte sent; ACK = Next byte expected!", "red")],
        ],
        "Six Mandatory TCP Flags + Urgent Pointer (P54–P56)",
        [
            [("SYN:", "blue"), " Synchronize ISNs (setup)  |  ", ("ACK:", "green"), " Acknowledgment field valid."],
            [("FIN:", "amber"), " Sender finished (teardown) |  ", ("RST:", "red"), " Abort broken connection instantly!"],
            [("PSH / URG:", "teal"), " Deliver immediately without buffering; URG + Urgent Pointer marks out-of-band priority byte."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="All 6 TCP control flags plus Urgent Pointer covered cleanly.",
    )
    # 10
    d.add_split(
        "TCP 3-Way Handshake, 4-Way FIN & Half-Close (P57–P68)", "TCP LIFECYCLE",
        "3-Way Setup & Why 2-Way Setup Fails",
        [
            ["1. Client sends ", ("SYN (seq=x)", "blue"), " (consumes 1 seq; no data)."],
            ["2. Server sends ", ("SYN+ACK (seq=y, ack=x+1)", "amber"), "."],
            ["3. Client replies ", ("ACK (ack=y+1)", "green"), " — Prevents stray old duplicate SYNs from corrupting new sockets!"],
        ],
        "4-Way Teardown & Half-Close Concept (P64–P68)",
        [
            ["Either side sends ", ("FIN", "amber"), " -> Peer ACKs -> ", ("Half-Closed State", "red"), " (Client stops uploading yet KEEPS receiving remaining server results cleanly!)."],
            ["Peer later sends its own FIN -> Final ", ("ACK + 2*MSL TIME_WAIT", "teal"), " prevents late stray segments from poisoning next socket!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Covers Module_6.pdf Pages 57–68 including Half-Close scenario (e.g. client finishes SQL query upload and waits for sorted DB results).",
        mark="M6_SYN",
    )
    # 11
    d.add_diagram_slide(
        "TCP Congestion Control (Slow Start, AIMD & Recovery)", "CONGESTION CURVES",
        svg("cn_m6_tcp_cong"),
        [("Dual Window Guard: ", "navy"), ("Effective Flight Bytes = ", "charcoal"), ("min(rwnd, cwnd)", "red"), (" -> ", "charcoal"), ("Slow Start (2x exponential)", "teal"), (" climbs cleanly to ssthresh, then ", "charcoal"), ("AIMD (+1 linear)", "green"), (" probes safely!", "charcoal")],
        notes="Trace Timeout (crashes cwnd -> 1) vs 3x Dup-ACK (halves cwnd -> cwnd/2 Fast Recovery).",
        mark="M6_CONG",
    )
    # 12
    d.add_split(
        "SCTP Protocol, Nagle's Algorithm & Silly Window", "SCTP & EFFICIENCY",
        "SCTP: Multi-Streaming & Multi-Homing (P69–P75)",
        [
            ["Combines UDP message preservation + TCP reliability cleanly!"],
            [("Multi-Streaming:", "blue"), " Separates logical streams inside ONE connection so 1 lost frame never blocks unrelated streams (Zero Head-of-Line block!)."],
            [("Multi-Homing:", "green"), " Binds 2+ ISP/NIC IPs per endpoint for automatic seamless carrier failover!"],
        ],
        "Silly Window Syndrome & Nagle's Algorithm",
        [
            [("Silly Window Problem:", "red"), " Slow reader/writer sending 1-byte segments wrapped in 40B IP+TCP headers wastes ", ("97% bandwidth!", "red")],
            [("Nagle & Clark Fixes:", "teal"), " Buffer tiny chunks until previous unacked packet completes OR >= 1 MSS / 50% window opens cleanly!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Covers SCTP completely from Module_6.pdf P69–P75 + classic TCP tuning rules.",
    )
    # 13
    d.add_split(
        "Open-Loop vs Closed-Loop Congestion & QoS (P77–P88)", "OPEN/CLOSED QOS",
        "Open-Loop vs Closed-Loop Congestion (P78–P83)",
        [
            [("Open-Loop (Prevent Before Happening):", "blue"), " Retransmission timers, Window/Discard policies, & Admission/Resource reservation before traffic bursts."],
            [("Closed-Loop (Detect & React Live):", "teal"), " Router Backpressure (VC links), ICMP ", ("Choke Packets", "amber"), ", Implicit RTT/Drop detection & ", ("Explicit ECN bits!", "green")],
        ],
        "Transport Layer QoS Tuning (P84–P88)",
        [
            ["Key QoS Metrics: ", ("Bandwidth, Low Delay, Low Jitter, Low Loss", "blue"), "."],
            ["Improvements: Packet priority queues, Window Scaling (RFC 7323 > 64KB), ", ("ECN router feedback", "teal"), ", & picking TCP vs UDP per app need cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_6.pdf Pages 77–88 word-for-word!",
    )
    # 14
    d.add_cn_code(
        "Verified TCP Window Bandwidth-Delay Product Math", "VERIFIED BDP",
        "tcp_throughput.py — Executed & Verified",
        [
            "# Max Throughput using standard unscaled 16-bit TCP Window (65,535 B):",
            "win_bytes = 65535",
            "rtt_sec   = 0.040    # 40 ms WAN Round-Trip Time",
            "max_mbps  = (win_bytes * 8) / (rtt_sec * 1_000_000)",
            "print(f'Max Unscaled TCP Throughput = {max_mbps:.2f} Mbps')",
        ],
        "Bandwidth-Delay Lessons",
        [
            [["Even on a ", ("1 Gbps fiber line", "blue"), ", 64KB rwnd caps at ", ("13.11 Mbps", "red"), " across 40ms WAN!"]],
            [["Enable ", ("TCP Window Scale Option", "green"), " to reach full multi-Gbps throughput!"]],
        ],
        VOUT["aloha_tcp"],
        code_pt=11.6,
        notes="Demonstrates practically why BDP matters on modern high-speed WANs.",
    )
    # 15
    d.add_table_slide(
        "Complete UDP vs TCP vs SCTP Protocol Matrix (P73–P75)", "PROTOCOL MATRIX",
        [
            ["Dimension", "UDP", "TCP", "SCTP"],
            ["Connection Mode", "Connectionless (0-RTT)", "Connection-Oriented (3-Way)", "Connection-Oriented (4-Way Init)"],
            ["Data Unit / Framing", "Discrete Messages", "Unstructured Byte Stream", "Discrete Multi-Stream Messages!"],
            ["Header Size", "Fixed 8 Bytes", "20 to 60 Bytes", "12B Common + Chunks"],
            ["Reliability / Order", "Unreliable / Unordered", "100% Ordered Byte Stream", "Reliable + Multi-Stream (Zero HOL)"],
            ["Multi-Homing Failover", "No", "Single IP Pair (4-Tuple)", "Native Multi-Homing Support!"],
        ],
        [2.35, 3.00, 3.40, 3.48],
        [("Selection Rule: ", "teal"), ("Choose ", "charcoal"), ("UDP", "amber"), (" for small/live telemetry, ", "charcoal"), ("TCP", "blue"), (" for reliable Web/Files, & ", "charcoal"), ("SCTP", "green"), (" for redundant Telco/5G signaling!", "charcoal")],
        notes="Three-way Transport comparison wrapping up Module_6.pdf P73–P75.",
        font_size=12.8,
    )
    # 16
    d.add_split(
        "Module 6 Complete Recap & Viva Exam Check", "RECAP & EXAM PREP",
        "Must-Remember Transport Facts",
        [
            [("Sockets:", "blue"), " TCP 4-Tuple vs UDP 2-Tuple; Ephemeral >= 49152."],
            [("Handshake:", "teal"), " SYN(x), SYN+ACK(y,x+1), ACK(y+1); SYN/FIN take 1 Seq."],
            [("Congestion:", "red"), " Slow Start (2x) -> AIMD (+1); Timeout=1, 3-DupACK=cwnd/2."],
        ],
        "Top University Exam Questions",
        [
            ["1. Draw ", ("UDP 8B vs TCP 20B", "blue"), " Headers & compute UDP Data Len."],
            ["2. Trace ", ("3-Way Handshake, 4-Way FIN & Half-Close", "teal"), "."],
            ["3. Solve TCP 5000B Sequence Numbering + ", ("Slow Start/AIMD cwnd", "red"), " graph."],
            ["4. Compare ", ("UDP vs TCP vs SCTP", "green"), " & Open/Closed Congestion QoS."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Every concept in Module_6.pdf (89 pages) covered cleanly!",
    )
    # 17
    d.add_thank_you("MODULE 6 COMPLETE", "Next Up: Module 7 — Application Layer (DNS, WWW/HTTP, DHCP, FTP & Email)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 6",
            "title": "Transport Layer (UDP, TCP, SCTP & Congestion QoS)",
            "subtitle": "SECE2240 CN — Ports/ICANN, UDP 8B, TCP 20B, Seq/ACK, 3-Way/Half-Close, AIMD, Nagle & SCTP",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "UDP, TCP & SCTP",
                    "title": "Ports, 8B UDP, Byte-Stream TCP & Handshake/Half-Close",
                    "bullets": [
                        '<span class="kb">Ports & Muxing:</span> Well-Known (0-1023), Registered (1024-49151), Ephemeral (49152-65535); TCP uses 4-Tuple sockets.',
                        '<span class="kt">UDP vs TCP vs SCTP:</span> UDP (8B + 12B Pseudoheader checksum); TCP (20B, SYN/FIN use 1 seq, Half-Close); SCTP (Multi-streaming + Multi-homing).',
                    ],
                    "diagram": svg("cn_m6_udp_sctp"),
                },
                {
                    "badge": "Congestion & QoS",
                    "title": "rwnd Flow, Slow Start/AIMD cwnd, BDP & Efficiency Tuning",
                    "formula": "Window = min(rwnd, cwnd)  |  UDP Len = IP_Len - IP_Hdr  |  65535B/40ms = 13.11 Mbps",
                    "bullets": [
                        '<span class="kb">Congestion Curves:</span> Slow Start doubles cwnd until ssthresh then AIMD adds +1 MSS/RTT. Timeout resets cwnd=1; 3x Dup-ACK halves cwnd.',
                        '<span class="kg">Tuning & QoS:</span> Nagle/Clark cure Silly Window 1-byte segments; Open-Loop reservations vs Closed-Loop Backpressure/Choke/ECN.',
                    ],
                    "diagram": svg("cn_m6_tcp_cong"),
                },
            ],
            "quiz": [
                ("IP packet total length is 100B with 20B IP header. What are UDP Length & Data payload bytes?", "UDP Length = 100 - 20 = 80B; UDP Data Payload = 80 - 8 = 72B."),
                ("In 5000B TCP transfer starting at byte 10001 across 5x1000B chunks, what are Seq #s & final ACK?", "Seq = 10001, 11001, 12001, 13001, 14001; Receiver returns ACK = 15001."),
                ("What are SCTP's two unique advantages over standard TCP?", "Multi-Streaming (eliminates head-of-line blocking) and Multi-Homing (multi-IP NIC failover)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-06 - Transport Layer Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 7: APPLICATION LAYER (Expanded ~20 Slides — 06 Hrs | 15%)
# Covers ALL 59 Module_7.pptx slides: Paradigms, Socket Programming, DNS Trees/
# Country-Generic-Inverse/Recursive-Iterative/TTL, WWW/Browser/URL/WebDocs,
# HTTP 1.0/1.1/Methods/Cookies, DHCP, FTP, SMTP/MIME/POP3/IMAP & Matrix
# ==============================================================================
def build_mod7():
    d = CNDeck(
        "Module 7",
        os.path.join(LEC_SLIDES, "MOD-07 - Application Layer - Slides.pptx"),
        20,
    )
    # 1
    d.add_cover(
        "MODULE 7  •  INTERNET APPS  •  06 HRS | 15%",
        "Application Layer: DNS, HTTP, DHCP, FTP & Mail",
        [("Client-Server, P2P & Sockets, ", "teal"), ("DNS Trees & HTTP 1.0/1.1, ", "blue"), ("DHCP, FTP & SMTP/IMAP", "amber")],
        [
            ("PARADIGMS & SOCKETS", "Client-Server vs P2P, Mixed Model & TCP/UDP Socket APIs"),
            ("DNS & WWW / HTTP", "Generic/Country/Inverse DNS, Recursive/Iterative, URL & Web Docs"),
            ("DHCP, FTP & EMAIL", "DORA Auto-IP, FTP Dual Port 21/20, SMTP+MIME, POP3 & IMAP"),
        ],
        "Complete uncompressed coverage of SECE2240 Module 7: all 59 source slides plus DHCP and modern HTTPS/IMAP.",
    )
    # 2
    d.add_roadmap(
        "Module 7 Learning Roadmap (Complete Coverage)", "MODULE 7 OUTLINE",
        [
            ("1. Paradigms & Socket APIs", "Client-Server, P2P, Mixed & TCP/UDP Sockets.", "M7_PAR"),
            ("2. DNS Hierarchy & Domains", "Generic, Country (.in), Inverse & 13 Root Servers.", "M7_DNS"),
            ("3. DNS Records & Resolution", "Recursive vs Iterative flows, A/MX/CNAME & TTL.", "M7_RES"),
            ("4. WWW, Browser, URL & Docs", "Browser 3 parts, ppsu.ac.in URL, Static/Dyn/Active.", "M7_WWW"),
            ("5. HTTP 1.0/1.1, Methods & TLS", "Non-Persistent vs Persistent, GET/POST & Cookies.", "M7_HTTP"),
            ("6. DHCP, FTP, Email & Matrix", "DORA, FTP 21/20, SMTP+MIME, POP3/IMAP & Ports.", "M7_NET"),
        ],
        "Navigate across Paradigms, DNS, Web/HTTP, DHCP, FTP & Email protocols cleanly.",
    )
    # 3
    d.add_story_hero_slide(
        "Opening www.ppsu.ac.in (Four Protocols in 80 ms!)", "INTUITION FIRST",
        "One Browser Click Silently Triggers DHCP, DNS, HTTP & Email Services!",
        [
            "As soon as you connect to campus Wi-Fi, ", ("DHCP (Hotel Front Desk)", "amber"),
            " leases your IP, Gateway & DNS server! Next, ", ("DNS (Global Phonebook)", "teal"),
            " translates ", ("www.ppsu.ac.in", "blue"), " -> IP! Then ", ("HTTP/HTTPS (Waiter)", "green"),
            " fetches HTML & campus photos, while your mail client exchanges notifications via ",
            ("SMTP / POP3 / IMAP (Digital Post Office)!", "red"),
        ],
        [
            ("1. Logical Top-Layer Pipe", [["App on Laptop talks directly to App on Cloud Server cleanly."]]),
            ("2. Distributed Naming", [["13 Root clusters + TLD + Authoritative DNS scale to billions of hosts."]]),
            ("3. Push vs Pull Services", [["SMTP pushes outbound email; POP3/IMAP & HTTP pull content!"]]),
        ],
        notes="Connects Module 7 seamlessly across DHCP -> DNS -> HTTP -> Email.",
        mark="M7_PAR",
    )
    # 4
    d.add_split(
        "Application Paradigms & Socket Programming Concepts", "PARADIGMS & SOCKETS",
        "Client-Server, P2P & Mixed Paradigms (S5–S7)",
        [
            [("Client-Server:", "blue"), " Always-on Server (static IP, Cloud data center) serves passive on-demand clients (Web, Email)."],
            [("Peer-to-Peer (P2P):", "green"), " Zero central bottleneck! Every peer both uploads & downloads (self-scaling BitTorrent)."],
            [("Mixed Paradigm:", "teal"), " Combines central login/directory server with direct P2P media/file transfer!"],
        ],
        "Client-Server Socket APIs (TCP vs UDP S8–S9)",
        [
            ["Socket = communication endpoint tying user App down into OS ", ("Transport Layer (L4)", "blue"), "!"],
            [("TCP Socket:", "green"), " Reliable byte stream, ordered delivery -> HTTP, FTP, SMTP."],
            [("UDP Socket:", "amber"), " Low-latency independent datagrams -> DNS, VoIP, DHCP!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Covers Module_7.pptx Slides 2–9 including Mixed Paradigm and Socket Protocols cleanly.",
    )
    # 5
    d.add_split(
        "Purpose of DNS & Domain Namespace Categories (S12–S21)", "DNS DOMAINS",
        "Human Names -> IPs & Label Tree Structure",
        [
            ["Humans remember ", ("ppsu.ac.in", "blue"), " effortlessly while routers only route numeric ", ("32/128-bit IPs", "teal"), "."],
            ["Tree labels read Right-to-Left (Root -> Top-Level Domain -> Subdomain -> Host; max 63 chars/label!)."],
            ["Examples: ppsu.ac.in -> eng.ppsu.ac.in -> sci.ppsu.ac.in."],
        ],
        "Three DNS Top-Level Namespace Types (S15–S19)",
        [
            [("1. Generic Domains (3+ letters):", "blue"), " Function based — .com, .org, .edu, .gov, .net, .mil."],
            [("2. Country Domains (2 letters):", "green"), " Geographic codes — ", (".in (India)", "green"), ", .us, .uk, .jp (ac.in = Academic India!)."],
            [("3. Inverse Domain (in-addr.arpa):", "red"), " Reverse DNS lookup converting known ", ("IP Address -> Hostname!", "red")],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Do not skip Inverse Domain (S19) — frequently asked in short DNS notes!",
        mark="M7_DNS",
    )
    # 6
    d.add_diagram_slide(
        "WWW HTTP Flow & Hierarchical DNS Server Resolution", "HTTP & DNS FLOW",
        svg("cn_m7_http_dns"),
        [("Resolution Path: ", "navy"), ("Stub Client -> ", "charcoal"), ("Local Recursive Resolver (ISP / 8.8.8.8)", "teal"), (" -> Root Server (.) -> TLD (.in / .com) -> ", "charcoal"), ("Authoritative Name Server", "green"), (" -> Returns IP + TTL!", "charcoal")],
        notes="Covers Root 13 clusters, Recursive vs Iterative flows, and HTTP GET/200 OK.",
        mark="M7_RES",
    )
    # 7
    d.add_split(
        "Distributed DNS Database, Caching (TTL) & Resolution", "DNS INTERACTIVE LAB",
        "Distributed DNS Records & Caching (S22–S24)",
        [
            ["13 Global Root server clusters delegate downward — NO single server stores the whole planet!"],
            [("Key DNS Record Types:", "blue"), " ", ("A", "blue"), " (IPv4), ", ("AAAA", "teal"), " (IPv6), ", ("MX", "amber"), " (Mail exchange), ", ("CNAME", "green"), " (Alias), ", ("NS", "red"), " (Name Server)."],
            [("TTL (Time-to-Live):", "amber"), " Seconds a resolver caches answers locally -> cuts global DNS traffic 90%!"],
        ],
        "Recursive vs Iterative & Transport Protocol (S25–S28)",
        [
            [("Recursive Resolution:", "teal"), " Local resolver fetches complete answer for client (client waits once!)."],
            [("Iterative Resolution:", "blue"), " Server returns referral hint ('Ask .com server next!') so resolver walks tree step by step."],
            ["Notes (S28): DNS uses ", ("UDP Port 53", "green"), " (non-persistent, connectionless) for queries; switches to TCP/53 if reply > 512B!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Covers Module_7.pptx Slides 22–28 completely.",
    )
    # 8
    d.add_split(
        "WWW Architecture: Browser Parts, Web Server & URL", "WWW & BROWSERS",
        "Hypertext, Browser 3 Parts & Web Servers (S29–S32)",
        [
            [("World Wide Web:", "blue"), " Distributed Hypertext repository linking documents globally via clickable hyperlinks."],
            [("Browser Architecture (S31):", "teal"), " 1. Controller (input handler), 2. Client Protocols (HTTP/FTP), 3. Interpreters (HTML, CSS, JavaScript V8 engine!)."],
            [("Web Server:", "green"), " Apache / Nginx process listening on :80/:443 caching & serving pages."],
        ],
        "Four Parts of a URL + Worked Example (S33–S35)",
        [
            ["Syntax:  ", ("protocol://host[:port]/path", "blue")],
            [("Worked Example (S35):", "amber"), " http://www.ppsu.ac.in/soe/ce/"],
            ["• Protocol = http | Host = ", ("www.ppsu.ac.in", "green"), " | Default Port = :80 | Path = ", ("/soe/ce/", "teal"), " (CE Dept folder!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Includes exact Browser 3 components and exact www.ppsu.ac.in URL breakdown from Module_7.pptx S31–S35!",
        mark="M7_WWW",
    )
    # 9
    d.add_three_col_slide(
        "Three Web Document Types (Static, Dynamic, Active S36)", "WEB DOCUMENTS",
        [
            ("1. Static Documents", [
                ["Fixed pre-written ", ("HTML / CSS / Image", "blue"), " files stored permanently on disk."],
                ["Every visitor sees identical text cleanly; fastest CDN caching!"],
            ]),
            ("2. Dynamic Documents", [
                ["Generated ", ("ON-THE-FLY on Web Server", "teal"), " per request!"],
                ["Server runs Python/Node/PHP querying DB -> returns live custom HTML (e.g., PPSU Exam Result!)."],
            ]),
            ("3. Active Documents", [
                ["Programs sent to run directly ", ("inside Client Browser!", "green")],
                ["Updates page animations, maps & form checks live (JavaScript / React / WebAssembly)."],
            ]),
        ],
        notes="Exact Static vs Dynamic vs Active separation from Module_7.pptx Slides 36–39.",
    )
    # 10
    d.add_diagram_slide(
        "URL Anatomy & HTTP 1.0 Non-Persistent vs HTTP 1.1", "HTTP EVOLUTION",
        svg("cn_m7_http_persist"),
        [("Latency Comparison: ", "navy"), ("HTTP 1.0 opens a ", "charcoal"), ("fresh 3-Way TCP socket per file", "red"), (" (2x RTT overhead each!); ", "charcoal"), ("HTTP 1.1 Persistent", "green"), (" reuses ONE socket cleanly across 10+ assets!", "charcoal")],
        notes="Highlight exact URL 4-part diagram on top + HTTP 1.0 vs 1.1 latency math below.",
        mark="M7_HTTP",
    )
    # 11
    d.add_split(
        "HTTP Methods, Status Codes, Cookies & HTTPS TLS", "HTTP DETAILS",
        "Core HTTP Request Methods & Status Codes (S45–S46)",
        [
            [("GET:", "blue"), " Fetch page/image | ", ("POST:", "green"), " Submit login/form payload | ", ("PUT / DELETE:", "amber"), " Update/Remove resource | ", ("HEAD:", "teal"), " Headers only."],
            [("Status Codes:", "red"), " 200 OK | 301/302 Redirect | 404 Not Found | 500 Server Error."],
            ["Protocol facts: HTTP runs over ", ("TCP Port 80", "blue"), " (Stateless!)."],
        ],
        "Stateful Cookies & Encrypted HTTPS (Port 443)",
        [
            [("Cookies:", "amber"), " Short Server-issued ID stored inside browser (Set-Cookie header) preserving shopping carts & logins across stateless GETs!"],
            [("HTTPS = HTTP + TLS:", "green"), " Encrypts headers, URLs & passwords over ", ("TCP 443", "green"), " against Wireshark sniffers!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Explain why stateless HTTP needs Cookies and why unencrypted Port 80 exposes passwords.",
    )
    # 12
    d.add_diagram_slide(
        "DHCP (DORA Cycle), FTP Dual Ports & Email Stack", "DHCP, FTP & EMAIL",
        svg("cn_m7_dhcp_ftp_mail"),
        [("Three Service Pillars: ", "navy"), ("DHCP auto-configures LAN IPs via ", "charcoal"), ("DORA (UDP 67/68)", "amber"), ("; FTP splits ", "charcoal"), ("21 Control + 20 Data", "blue"), ("; Email pairs ", "charcoal"), ("SMTP Push + POP3/IMAP Pull!", "green")],
        notes="Walk cleanly across all three pillars before zooming into Email & FTP protocol specifics.",
        mark="M7_NET",
    )
    # 13
    d.add_split(
        "FTP Architecture & Email Push/Pull Deep Dive (S47–S56)", "FTP & EMAIL",
        "FTP Dual Connections (TCP Ports 21 & 20)",
        [
            [("Out-of-Band Control (Port 21):", "blue"), " Stays open whole session handling USER, PASS, LIST, RETR."],
            [("Non-Persistent Data (Port 20 / PASV):", "teal"), " Opens fresh connection per uploaded/downloaded file cleanly."],
            ["Cannot deliver offline messages (both sides must be online!) -> Use ", ("SFTP (SSH :22)", "green"), " for encryption!"],
        ],
        "SMTP (Push), MIME, POP3 vs IMAP (Pull)",
        [
            [("SMTP (TCP 25 / 587):", "red"), " Pure 7-bit ASCII Push agent pushing mail Sender -> Mail Server!"],
            [("MIME:", "amber"), " Encodes PDF attachments, audio, photos & Unicode cleanly inside ASCII SMTP mail bodies!"],
            [("POP3 (:110) vs IMAP (:143):", "green"), " POP3 downloads to 1 PC & deletes server copy; IMAP keeps folders synced across Phone + Laptop + Web!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Covers Module_7.pptx Slides 47–57 completely including MIME and offline mail delivery vs FTP!",
    )
    # 14
    d.add_table_slide(
        "Application Layer Master Protocol & Port Matrix", "MASTER PORTS",
        [
            ["Protocol", "Transport / Port", "Persistent?", "Core Role & Real Use"],
            ["DNS", "UDP / 53 (TCP AXFR)", "Non-Persistent", "Translates Domain Names <-> IP Addresses (A/MX/NS)"],
            ["DHCP", "UDP / 67 & 68", "Stateless DORA", "Leases Dynamic IP, Subnet Mask, Gateway & DNS"],
            ["HTTP / HTTPS", "TCP / 80 & 443", "Persistent (1.1)", "Transfers Static/Dynamic Web Pages (TLS encrypted 443)"],
            ["FTP / SFTP", "TCP / 21+20 (or 22)", "Ctrl Yes; Data No", "Out-of-Band File Upload/Download across hosts"],
            ["SMTP (+MIME)", "TCP / 25 & 587", "Persistent Push", "Pushes Email User -> Server -> Destination Mail Server"],
            ["POP3 / IMAP", "TCP / 110 & 143", "Persistent Pull", "Retrieves Inbox (Local delete vs Multi-device Folder Sync!)"],
        ],
        [1.90, 2.35, 2.15, 5.83],
        [("Final Exam Gold: ", "teal"), ("Memorizing this 6-row Port, Transport & Persistence table answers ", "charcoal"), ("both Theory (Mod 7) and Practical Viva (Prac 11–13)!", "green")],
        notes="Complete Module_7.pptx Slide 58 summary table.",
        font_size=12.8,
    )
    # 15
    d.add_split(
        "Module 7 Complete Recap & Exam Viva Questions", "RECAP & EXAM PREP",
        "Must-Remember Application Layer Checklist",
        [
            [("Paradigms:", "blue"), " Client-Server, Self-Scaling P2P & Hybrid Mixed."],
            [("DNS:", "teal"), " Generic/Country/Inverse; Recursive vs Iterative; TTL cache."],
            [("WWW / HTTP:", "green"), " Static/Dynamic/Active docs; Non-Persistent 1.0 vs Persistent 1.1."],
            [("Net Apps:", "amber"), " DHCP DORA, FTP 21+20, SMTP Push + MIME, POP3/IMAP Pull."],
        ],
        "Top University Exam Questions",
        [
            ["1. Differentiate ", ("Recursive vs Iterative DNS", "blue"), " resolution with clean tree."],
            ["2. Compare ", ("HTTP 1.0 Non-Persistent vs HTTP 1.1 Persistent", "green"), " & URL parts."],
            ["3. Distinguish ", ("Static, Dynamic & Active", "teal"), " Web Documents cleanly."],
            ["4. Explain ", ("SMTP + MIME vs POP3 vs IMAP", "red"), " and FTP Dual-Port Transfer!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Congratulations! All 7 SECE2240 Computer Network Modules are now completely covered without skipping any slide or concept!",
    )
    # 16
    d.add_thank_you("SECE2240 CN COMPLETE", "All 7 Modules & 13 Practicals Full Comprehensive Series — By Mr. Rajkumar Sharma")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 7",
            "title": "Application Layer (DNS, WWW/HTTP, DHCP, FTP & Email)",
            "subtitle": "SECE2240 CN — Paradigms, Sockets, DNS Hierarchy, URL, Web Docs, HTTP 1.0/1.1, DHCP, FTP & Mail",
            "weightage": "06 Hrs | 15%",
            "sections": [
                {
                    "badge": "Paradigms, DNS & WWW",
                    "title": "Client-Server/P2P, DNS Tree Resolution & Web Architectures",
                    "bullets": [
                        '<span class="kb">DNS Hierarchy & Modes:</span> Generic (.com/.edu), Country (.in), Inverse (in-addr.arpa); Recursive (full resolver reply) vs Iterative referrals; UDP/53 + TTL.',
                        '<span class="kt">WWW & Web Docs:</span> Browser = Controller + Protocols + Interpreters; URL = proto://host:port/path; Static (HTML), Dynamic (Server PHP/Node), Active (Client JS).',
                    ],
                    "diagram": svg("cn_m7_http_persist"),
                },
                {
                    "badge": "HTTP, DHCP, FTP & Mail",
                    "title": "Persistent HTTP, DHCP DORA, FTP Dual Ports & Email Agents",
                    "bullets": [
                        '<span class="kb">HTTP & DHCP:</span> HTTP 1.1 Persistent keeps 1 TCP socket (+ Cookies/HTTPS 443); DHCP DORA (UDP 67/68) auto-leases LAN IPs.',
                        '<span class="kg">FTP & Email:</span> FTP uses TCP 21 Control + TCP 20 Data; SMTP (TCP 25/587 + MIME) pushes mail while POP3 (110) / IMAP (143) pull.',
                    ],
                    "diagram": svg("cn_m7_dhcp_ftp_mail"),
                },
            ],
            "quiz": [
                ("Compare Recursive vs Iterative DNS resolution.", "In Recursive, local resolver handles the whole lookup chain; in Iterative, each queried server returns a hint naming the next authoritative tier."),
                ("Why did SMTP need MIME extension?", "Original SMTP carried 7-bit ASCII text only; MIME encodes non-ASCII text, images, PDFs, and audio safely inside email."),
                ("How do Static, Dynamic, and Active web documents differ?", "Static = pre-stored fixed server file; Dynamic = server program generates HTML live per request; Active = program downloads to execute inside client browser."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-07 - Application Layer Notes.pdf"),
        TEMP_DIR,
    )


if __name__ == "__main__":
    build_mod5()
    build_mod6()
    build_mod7()
    print("Expanded CN Modules 5-7 generated cleanly!")
