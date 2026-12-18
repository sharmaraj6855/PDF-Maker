# -*- coding: utf-8 -*-
"""Expanded SECE2240 Computer Networks Lecture Modules 1 & 2 (Full Comprehensive Coverage)."""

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
# MODULE 1: INTRODUCTION TO COMPUTER NETWORKS (Expanded ~32 Slides — 04 Hrs | 10%)
# Covers ALL 65 Module_1.pptx concepts + OSI/TCP-IP + Layer Design + Worked Exercises
# ==============================================================================
def build_mod1():
    d = CNDeck(
        "Module 1",
        os.path.join(LEC_SLIDES, "MOD-01 - Introduction - Slides.pptx"),
        32,
    )
    # 1
    d.add_cover(
        "MODULE 1  •  FOUNDATIONS  •  04 HRS | 10%",
        "Computer Networks & Layered Reference Models",
        [("Data Comm & Topologies, ", "teal"), ("PAN/LAN/MAN/WAN & Switching, ", "blue"), ("OSI & TCP/IP", "amber")],
        [
            ("DATA COMM & CRITERIA", "5 Components, Data Forms, Flow Modes & Network Criteria"),
            ("TOPOLOGIES & TYPES", "Mesh, Star, Bus, Ring, Tree, Hybrid + PAN/LAN/MAN/WAN"),
            ("LAYERED ARCHITECTURES", "Protocol Hierarchies, Design Issues, OSI 7-Layer & TCP/IP"),
        ],
        "Complete uncompressed coverage of SECE2240 Module 1: Data Comm, Topologies, Types, Protocol Design, OSI, and TCP/IP.",
    )
    # 2
    d.add_roadmap(
        "Module 1 Learning Roadmap (Complete Coverage)", "MODULE 1 OUTLINE",
        [
            ("1. Data Comm & Flow Modes", "5 Components, Data Representation & Simplex/Duplex.", "M1_COMM"),
            ("2. Network Criteria & Apps", "Performance, Reliability, Security, Links & Uses.", "M1_CRIT"),
            ("3. All 6 Network Topologies", "Mesh, Star, Bus, Ring, Tree, Hybrid & Link Formulas.", "M1_TOPO"),
            ("4. PAN, LAN, MAN, WAN & Core", "Geographic scale, Circuit vs Packet & Internet.", "M1_TYPE"),
            ("5. Protocols & Layer Design", "Syntax/Semantics, Primitives & Service vs Protocol.", "M1_PROT"),
            ("6. OSI 7 Layers vs TCP/IP", "Layer-by-layer duties, Encapsulation & Exercises.", "M1_OSI"),
        ],
        "Click Slide 2 modules to jump directly across all Module 1 sections.",
    )
    # 3
    d.add_story_hero_slide(
        "Postal Mail Envelope Analogy (Layered Networking)", "INTUITION FIRST",
        "Why Sending One WhatsApp Message Mirrors International Postal Mail!",
        [
            "Telecommunication means sending data across distance (", ("tele = far", "blue"),
            "). Just like sending a birthday letter from ", ("Surat to Tokyo", "teal"),
            ", you write the message (", ("Application", "blue"), "), seal it in an envelope (",
            ("Transport", "teal"), "), write City & PIN (", ("Network IP", "green"),
            "), hand it to the local courier (", ("Data Link MAC", "amber"),
            "), and load it onto a truck (", ("Physical Layer", "red"), "). Each layer trusts the layer below cleanly!",
        ],
        [
            ("1. Clean Independence", [["Swap Wi-Fi for Fiber without changing Gmail or WhatsApp!"]]),
            ("2. Peer-to-Peer Illusion", [["Postman talks to postman; Router talks to Router cleanly."]]),
            ("3. Standard Grammar", [[("Protocols", "red"), " guarantee Apple, Android & Linux understand each other."]]),
        ],
        notes="Students grasp layered abstraction immediately when framed as everyday postal delegation.",
        mark="M1_COMM",
    )
    # 4
    d.add_split(
        "Data Communication & Five Essential Components", "DATA COMM CORE",
        "What Is Data Communication?",
        [
            ["Exchange of ", ("binary data (0s and 1s)", "blue"), " between two devices via copper wire, fiber optic, or wireless airwaves."],
            ["Effectiveness depends on 4 properties: ", ("Delivery", "green"), " (right host), ", ("Accuracy", "teal"), " (uncorrupted), ", ("Timeliness", "amber"), " (real-time video), & low ", ("Jitter", "red"), "."],
            ["Jitter = uneven arrival delay causing choppy Zoom audio/video glitches!"],
        ],
        "Five Mandatory Components (With Real Roles)",
        [
            [("1. Message:", "blue"), " Information communicated (text, numbers, photo, audio, video)."],
            [("2. Sender:", "teal"), " Device transmitting message (laptop, CCTV camera, phone)."],
            [("3. Receiver:", "green"), " Target computer, server, printer, or smart TV."],
            [("4. Transmission Medium:", "amber"), " Physical path — Cat6 UTP, fiber glass, radio wave."],
            [("5. Protocol:", "red"), " Shared rulebook! Without it, two wired PCs stare silently like two strangers speaking different languages!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Highlight all 4 effectiveness traits especially Jitter, which shows up in real-time voice/video exam MCQs.",
    )
    # 5
    d.add_three_col_slide(
        "Data Representation Forms in Digital Networks", "DATA FORMS",
        [
            ("Text & Numbers", [
                [("Text (Unicode/UTF-8):", "blue"), " Sequences of bit patterns encoding English, Hindi & emojis globally."],
                [("Numbers:", "teal"), " Converted directly into binary integers/floats (zero ASCII overhead!)."],
            ]),
            ("Images & Pixels", [
                ["Stored as tiny ", ("Pixel matrices", "green"), " (higher pixels = sharper resolution)."],
                ["Grayscale = 2 bits/pixel (00..11) vs True Color ", ("24-bit RGB", "amber"), " (Red, Green, Blue bytes!)."],
            ]),
            ("Audio & Video Streams", [
                [("Audio:", "blue"), " Continuous microphone sound waves sampled into digital audio bits."],
                [("Video:", "red"), " Fast stream of still image frames (30–60 fps) + synced audio tracks!"],
            ]),
        ],
        notes="Explain why RGB colors take 3 bytes/pixel and why video demands far higher bandwidth than text.",
    )
    # 6
    d.add_three_col_slide(
        "Data Flow Modes: Simplex, Half & Full Duplex", "DATA FLOW",
        [
            ("Simplex (One-Way Only)", [
                ["Communication moves ", ("strictly one direction", "red"), "; one sends, other only receives."],
                ["Keyboard -> CPU; Monitor display; TV & FM radio broadcast."],
                ["Uses 100% of channel capacity in one fixed direction."],
            ]),
            ("Half-Duplex (Turn-Taking)", [
                ["Both stations can transmit & receive, ", ("NOT at the same time!", "amber")],
                ["Walkie-Talkies & shared 1-lane narrow bridge traffic light."],
                ["Uses full bandwidth per turn cleanly yet adds turnaround delay."],
            ]),
            ("Full-Duplex (Two-Way Live)", [
                ["Both stations send and receive ", ("SIMULTANEOUSLY!", "green")],
                ["Telephone voice call & modern Switched Full-Duplex Ethernet."],
                ["Splits wire capacity into separate Tx + Rx paths (zero collisions!)."],
            ]),
        ],
        notes="Ask students: Which duplex mode does a Walkie-Talkie use vs a WhatsApp Audio Call? Walkie-Talkie = Half; WhatsApp = Full.",
    )
    # 7
    d.add_split(
        "Network Definition, Criteria & Connection Links", "NETWORK CRITERIA",
        "Network Nodes & 3 Evaluation Criteria",
        [
            ["A ", ("Computer Network", "blue"), " is a set of ", ("Nodes", "teal"), " (PCs, servers, routers, IoT sensors) joined by communication links."],
            [("1. Performance:", "green"), " Measured by Transit Time (travel delay) & Response Time (throughput vs latency)."],
            [("2. Reliability:", "amber"), " Frequency of failure, Mean Time to Recover (MTTR), & fault resilience."],
            [("3. Security:", "red"), " Protecting data from unauthorized reading, tampering & DDoS attacks."],
        ],
        "Point-to-Point vs Multipoint Connections",
        [
            [("Point-to-Point Link:", "blue"), " Dedicated cable/beam exclusively connecting ", ("TWO devices", "blue"), " (e.g., TV Remote IR -> TV; Router <-> Router fiber). Full capacity belongs to those two!"],
            [("Multipoint (Multidrop) Link:", "teal"), " Multiple devices share ONE physical medium (", ("Wi-Fi AP, Legacy Coax Bus", "teal"), ") by taking turns in Space or Time!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Contrast dedicated Point-to-Point capacity against shared Multipoint scheduling.",
        mark="M1_CRIT",
    )
    # 8
    d.add_quad_slide(
        "Real-World Applications of Computer Networks", "APPLICATIONS",
        [
            ("1. Business, Banking & E-Commerce", [
                ["Instant UPI/NEFT bank settlements, ERP inventory syncing & online shopping carts worldwide."],
            ]),
            ("2. Communication & Teleconferencing", [
                ["Email (SMTP/IMAP), WhatsApp chat, Zoom/Teams HD classroom meetings & collaborative cloud Docs."],
            ]),
            ("3. Cloud Storage, SaaS & Streaming", [
                ["Google Drive file sync, Netflix/YouTube adaptive streaming & GitHub distributed code collaboration."],
            ]),
            ("4. IoT, Smart Cities & Telemedicine", [
                ["Remote ICU sensors, UPI POS terminals, GPS navigation & automated railway ticketing systems."],
            ]),
        ],
        notes="Connect campus daily life (ERP attendance, Google Classroom, UPI canteen payments) directly to Computer Networks.",
    )
    # 9
    d.add_diagram_slide(
        "Network Topologies Visual Map & Mesh Formula", "TOPOLOGY MAP",
        svg("cn_m1_topologies"),
        [("Topology Rule: ", "navy"), ("Physical topology shows how ", "charcoal"), ("cables are wired", "blue"), ("; Logical topology shows how ", "charcoal"), ("data actually flows", "teal"), (". Mesh needs ", "charcoal"), ("n(n−1)/2 links!", "red")],
        notes="Walk across all 5 core topologies cleanly before zooming into dedicated slides for each topology.",
        mark="M1_TOPO",
    )
    # 10
    d.add_split(
        "Mesh Topology Deep Dive & Worked Link Formula", "MESH TOPOLOGY",
        "Architecture, Advantages & Disadvantages",
        [
            ["Every device maintains a ", ("dedicated point-to-point link", "blue"), " directly to EVERY other node."],
            [("Advantages:", "green"), " Zero congestion; 1 broken wire NEVER breaks other pairs; rock-solid ", ("privacy & security", "green"), "; fault isolation is instant!"],
            [("Disadvantages:", "red"), " Massive cable count + I/O ports (n−1 per PC!) makes installation bulky & expensive inside offices."],
        ],
        "Worked Numerical (Module_1.pptx S15)",
        [
            ["Formula (Full-Duplex Mesh links): ", ("Links = n(n − 1) / 2", "red"), "; Ports per node = ", ("n − 1", "blue"), "."],
            ["If ", ("n = 5 devices", "teal"), " (Mesh routers): Links = 5 x 4 / 2 = ", ("10 cables", "green"), " (each router needs 4 ports!)."],
            ["If n = 100 devices -> 100 x 99 / 2 = ", ("4,950 cables", "red"), "! Used only in core telecom backbones."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Solve n=5 and n=6 aloud — n(n-1)/2 is a classic 2-mark exam calculation!",
    )
    # 11
    d.add_split(
        "Star Topology vs Bus Topology (LAN Foundations)", "STAR & BUS",
        "Star Topology (Modern LAN Champion)",
        [
            ["Every PC connects directly to one central ", ("Switch / Hub", "teal"), " (zero PC-to-PC cables!)."],
            [("Pros:", "green"), " Cheap (1 port/cable per PC); adding a PC is plug-and-play; ", ("1 cut cable hits ONLY 1 PC!", "green")],
            [("Cons:", "red"), " Single Point of Failure — if the central Switch dies, the entire LAN loses connectivity."],
        ],
        "Bus Topology (Legacy Coaxial Backbone)",
        [
            ["One thick coaxial backbone cable connects stations via ", ("Drop Lines & Taps", "amber"), ", capped at both ends with Terminators."],
            [("Pros:", "blue"), " Minimal cable & easy to drop into one hallway."],
            [("Cons:", "red"), " Signal weakens after taps; ONE backbone break halts the ENTIRE LAN & causes collisions!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Explain why Star superseded Coaxial Bus in almost every college computer lab by 2000.",
    )
    # 12
    d.add_split(
        "Ring, Tree & Hybrid Topologies Deep Dive", "RING TREE HYBRID",
        "Ring Topology (Token Passing Loop)",
        [
            ["Each node links point-to-point ONLY to its two immediate neighbors; bits regenerate via ", ("built-in repeaters", "blue"), "."],
            ["Needs a ", ("Token", "teal"), " circling clockwise to avoid collisions."],
            [("Flaw:", "red"), " One cable cut breaks the whole loop unless using a ", ("Dual Ring (FDDI)", "green"), " backup!"],
        ],
        "Tree (Hierarchical) & Hybrid Topologies",
        [
            [("Tree Topology:", "blue"), " Combines a root central Hub/Switch cascading down to secondary sub-switches cleanly (Campus floors!)."],
            [("Hybrid Topology:", "green"), " Joins two+ shapes — e.g., Central ", ("Star Switch backbone connecting 3 Bus labs", "amber"), " (PPSU Campus WAN!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Match Module_1.pptx S18: a Star backbone connecting 3 legacy Bus segments forms a Hybrid topology.",
    )
    # 13
    d.add_table_slide(
        "Complete Comparison Table of All 6 Topologies", "TOPOLOGY MATRIX",
        [
            ["Topology", "Links (n nodes)", "Cost / Wiring", "Fault Tolerance", "Best Real-World Use"],
            ["Mesh", "n(n−1) / 2", "Very High (Bulky)", "Highest (Alternate paths!)", "ISP Core & Military Backbones"],
            ["Star", "n cables", "Moderate / Clean", "Good (Switch = single flaw)", "College Labs, Homes & Offices"],
            ["Bus", "1 Backbone + n drops", "Lowest (Least wire)", "Poor (Backbone cut = Dead)", "Legacy 10BASE2 Coax LANs"],
            ["Ring", "n links (Closed loop)", "Moderate", "Low (High if Dual-Ring)", "FDDI Fiber MANs / SONET"],
            ["Tree / Hybrid", "Hierarchical branches", "Scalable", "Isolated per floor switch", "University Campus & Enterprise"],
        ],
        [1.90, 2.15, 2.15, 2.85, 3.18],
        [("Exam Tip: ", "teal"), ("Remember exact link counts: Mesh = ", "charcoal"), ("n(n−1)/2", "red"), (", Star = ", "charcoal"), ("n", "blue"), (", Ring = ", "charcoal"), ("n", "blue"), (", Bus = ", "charcoal"), ("1 backbone!", "amber")],
        notes="This 5-column matrix handles every topology short note or comparison exam question.",
        font_size=13.2,
    )
    # 14
    d.add_split(
        "Categories of Networks: PAN & LAN Evolution", "PAN & LAN",
        "PAN & Personal Area Connectivity (~1–10 m)",
        [
            ["Connects personal electronics within arm's reach of ", ("one user", "blue"), "."],
            ["Examples: Bluetooth TWS earbuds, Smartwatch health sync, Wireless mouse & mobile USB tethering."],
        ],
        "LAN: Isolated Shared Hub (Past) vs Switched (Today)",
        [
            ["Privately owned network inside a room, hostel, or campus (100 Mbps–10 Gbps!)."],
            [("Past Shared LAN:", "red"), " Hosts shared 1 coax hub wire — ", ("only ONE host spoke cleanly at a time!", "red")],
            [("Today's Switched LAN:", "green"), " Central Gigabit Switch gives every PC dedicated Full-Duplex wire + low latency!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Highlight Module_1.pptx S22 ('An isolated LAN in the past and today'): coax bus hub vs modern Gigabit Ethernet switch.",
        mark="M1_TYPE",
    )
    # 15
    d.add_split(
        "MAN, WAN (Point-to-Point vs Switched) & Internetwork", "MAN, WAN & WEB",
        "MAN (~5–50 km) & WAN (>100 km Global)",
        [
            [("MAN (Metropolitan):", "teal"), " Spans a city (Cable TV Broadband, Metro Rail fiber ring connecting branches)."],
            [("Point-to-Point WAN:", "blue"), " Leased direct ISP fiber linking two routers across cities."],
            [("Switched WAN:", "green"), " Mesh of multiple packet switches interconnecting dozens of LANs across continents!"],
        ],
        "Internetwork & The Internet Today",
        [
            ["Joining two+ LANs/WANs through Routers creates an ", ("internetwork (internet)", "amber"), "."],
            ["The global ", ("Internet", "red"), " interconnects Tier-1 Submarine Backbones (Tata, AT&T) -> Regional Tier-2 ISPs -> Local Jio/Airtel Peering (IXPs)!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Distinguish lowercase 'an internetwork' (two connected networks) vs uppercase 'The Internet' (global public network).",
    )
    # 16
    d.add_table_slide(
        "PAN vs LAN vs MAN vs WAN Complete Comparison", "NETWORK SCALE",
        [
            ["Feature", "PAN", "LAN", "MAN", "WAN (Internet)"],
            ["Coverage Range", "~1 to 10 meters", "~10 m to 2 km", "~5 km to 50 km", "Country / Global"],
            ["Ownership", "Personal", "Private (Campus / Firm)", "City Telecom / ISP", "Multi-ISP Consortium"],
            ["Typical Speed", "1 – 50 Mbps", "100 Mbps – 10 Gbps", "100 Mbps – 100 Gbps", "Variable (Fiber / Sat)"],
            ["Latency / Error", "Lowest", "Very Low (< 1 ms)", "Low (1 – 10 ms)", "Higher (20 – 200 ms)"],
            ["Real Example", "AirPods + Laptop", "PPSU CE Lab LAN", "City Fiber Broadband", "Google / AWS Backbone"],
        ],
        [2.05, 2.35, 2.55, 2.55, 2.73],
        [("Summary Insight: ", "teal"), ("Speed & ownership decrease as geographical scale widens from ", "charcoal"), ("private LANs", "blue"), (" to ", "charcoal"), ("public ISP WANs!", "green")],
        notes="Wrap up Network Types nicely with this clean summary grid.",
        font_size=13.2,
    )
    # 17
    d.add_split(
        "Switched Networks Preview: Circuit vs Packet Core", "SWITCHED CORE",
        "Circuit-Switched Network (Dedicated Wire)",
        [
            ["Reserves a ", ("fixed end-to-end physical circuit", "blue"), " BEFORE sending any voice/data (old PSTN landlines)."],
            ["Zero variable delay during call, yet ", ("wastes 100% idle bandwidth", "red"), " during silent pauses!"],
        ],
        "Packet-Switched Network (Modern Internet Core)",
        [
            ["Chops messages into independent small ", ("Packets", "green"), "; routers queue and forward each dynamically!"],
            ["Multiplexes hundreds of flows on one link -> zero idle waste! (Detailed deep dive in Module 2)."],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Include Circuit vs Packet right here as introduced in Module_1.pptx S29–S31.",
    )
    # 18
    d.add_split(
        "What Is a Protocol? Rules, Elements & Standards", "PROTOCOLS",
        "Three Core Elements of Every Protocol",
        [
            ["A ", ("Protocol", "red"), " defines the strict rules governing HOW entities exchange messages cleanly:"],
            [("1. Syntax (Format):", "blue"), " Structure & order of header bits (e.g., First 32 bits = Src IP, next 32 = Dst IP)."],
            [("2. Semantics (Meaning):", "teal"), " What each pattern means & what action to trigger (SYN = open!)."],
            [("3. Timing (When & How Fast):", "amber"), " Matching transmission speed & timeout windows!"],
        ],
        "De Facto vs De Jure Standards & Bodies",
        [
            [("De Facto (By Practice):", "blue"), " Widely adopted market reality before formal law (HTTP, QWERTY)."],
            [("De Jure (By Law/Body):", "teal"), " Ratified officially by standards organizations:"],
            ["• ", ("ISO", "green"), " (OSI Model)  • ", ("IEEE 802", "blue"), " (802.3 Ethernet, 802.11 Wi-Fi)  • ", ("IETF", "amber"), " (RFCs)  • ", ("ITU-T", "red"), " (Telecom)."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Test students: Syntax = grammar/bit structure, Semantics = meaning, Timing = pace/turn-taking!",
        mark="M1_PROT",
    )
    # 19
    d.add_split(
        "Layered Tasks & Why Protocol Hierarchies Exist", "LAYERED DESIGN",
        "Why Break One Giant Program Into 7 Layers?",
        [
            ["Building one monolithic app handling copper voltages + IP routing + Gmail HTML would be ", ("impossible to debug or upgrade!", "red")],
            [("Layering Advantages:", "green"), " Modularity, independent vendor hardware, easy upgrades (swap Wi-Fi for 5G without touching Chrome!), & clean testing."],
            ["Three-Layer Postal Analogy: Layer 3 creates message -> Layer 2 encrypts/seals -> Layer 1 transports mail van!"],
        ],
        "Peer Entities, Interfaces & Layer Communication",
        [
            [("Peer Entities:", "blue"), " Layer N on Host A thinks it speaks directly to Layer N on Host B (Logical horizontal connection!)."],
            [("Interface:", "teal"), " Clean boundary between Layer N+1 and Layer N INSIDE the same machine."],
            ["Physically, bits travel vertically DOWN A -> across cable -> vertically UP B!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Draw vertical physical flow vs horizontal logical peer-to-peer flow cleanly.",
    )
    # 20
    d.add_split(
        "Service Primitives & Connection Service Types", "SERVICES & RULES",
        "Connection-Oriented vs Connectionless Services",
        [
            [("Connection-Oriented (Telephone / TCP):", "green"), " Three phases — Setup Handshake -> Ordered Data Transfer -> Teardown Release!"],
            [("Connectionless (Postal / UDP):", "amber"), " Each packet carries full address & routes independently without prior handshake (can reorder!)."],
            ["QoS variants: Reliable Ack vs Acknowledged Datagram vs Request-Reply (RPC/DNS)."],
        ],
        "Five Standard Service Primitives + Relationship Rule",
        [
            [("LISTEN:", "blue"), " Server blocks waiting for incoming connection."],
            [("CONNECT / ACCEPT:", "teal"), " Client actively requests; server accepts peer."],
            [("RECEIVE / SEND / DISCONNECT:", "green"), " Exchange data cleanly then release session."],
            [("Service vs Protocol:", "red"), " Service = WHAT operations layer N offers above; Protocol = HOW peers at layer N execute it privately!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Clarify the classic exam distinction: Services are VERTICAL interfaces; Protocols are HORIZONTAL peer implementations!",
    )
    # 21
    d.add_quad_slide(
        "Key Design Issues Across Every Protocol Layer", "DESIGN ISSUES",
        [
            ("1. Addressing & Naming", [
                ["Every layer needs a mechanism to identify senders/receivers: Ports (L4), Logical IPs (L3), & Physical MACs (L2)."],
            ]),
            ("2. Error Control (Noisy Wires)", [
                ["Detect flipped bits using ", ("Parity, Checksums, CRC", "red"), " & recover cleanly using ARQ Retransmissions or Hamming FEC!"],
            ]),
            ("3. Flow Control & Sequencing", [
                ["Stop fast gigabit servers from flooding tiny slow client buffers using ", ("Sliding Windows", "blue"), " & preserve byte ordering."],
            ]),
            ("4. Multiplexing, Routing & Scaling", [
                ["Share single expensive fiber cables across dozens of flows (Muxing) & compute optimal paths around broken links (Routing)!"],
            ]),
        ],
        notes="Notice how the syllabus explicitly lists Design Issues for Layering alongside Reliability & Resource Allocation!",
    )
    # 22
    d.add_diagram_slide(
        "OSI 7-Layer Reference Stack vs TCP/IP Suite Overview", "OSI & TCP/IP",
        svg("cn_m1_osi_tcpip"),
        [("ISO 1947 Origin: ", "navy"), ("ISO created the ", "charcoal"), ("7-Layer Open Systems Interconnection (OSI)", "blue"), (" template so IBM, Cisco, Apple & Linux hardware interoperate universally!", "green")],
        notes="Give the top-down and bottom-up mnemonics: 'Please Do Not Throw Sausage Pizza Away' (1->7).",
        mark="M1_OSI",
    )
    # 23
    d.add_split(
        "OSI Layer 1 (Physical) & Layer 2 (Data Link) Deep Dive", "OSI LAYERS 1 & 2",
        "Layer 1: Physical Layer (Bits on Wire)",
        [
            ["Transforms bits (0/1) into electrical voltages, laser light pulses, or radio waves."],
            [("Core Duties:", "blue"), " Mechanical plugs (RJ-45), Data Rate (bps), Bit Synchronization, Line Config (P2P/Multipoint) & Simplex/Duplex modes."],
            ["Device & Unit: ", ("Hub / Repeater / Cables", "teal"), " | Unit = ", ("Raw Bits", "red"), "."],
        ],
        "Layer 2: Data Link Layer (Hop-to-Hop Frames)",
        [
            ["Moves frames reliably from one adjacent node to the next (Hop-to-Hop Delivery!)."],
            [("Core Duties:", "amber"), " Framing, Physical ", ("48-bit MAC Addressing", "amber"), ", Flow Control, Error Control (CRC Trailer) & Channel Access Control (CSMA/Wi-Fi)."],
            ["Device & Unit: ", ("L2 Switch / Bridge / NIC", "green"), " | Unit = ", ("Frame", "amber"), "."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Match Module_1.pptx S42–S48: Layer 2 handles hop-to-hop delivery cleanly via physical MAC addresses.",
    )
    # 24
    d.add_split(
        "OSI Layer 3 (Network) & Layer 4 (Transport) Deep Dive", "OSI LAYERS 3 & 4",
        "Layer 3: Network Layer (Source-to-Destination)",
        [
            ["Delivers individual ", ("Packets", "green"), " across multiple intermediate networks from Origin Host -> Final Destination Host!"],
            [("Core Duties:", "green"), " Logical ", ("IP Addressing", "green"), " (unchanged across routers!) & dynamic ", ("Routing", "teal"), " via OSPF/RIP/BGP."],
            ["Note: If two PCs sit on the SAME LAN switch, Layer 3 isn't even needed to cross; across cities, ", ("Routers", "blue"), " forward packets!"],
        ],
        "Layer 4: Transport Layer (Process-to-Process)",
        [
            ["Guarantees an entire message reaches the exact right ", ("running app process", "teal"), " on the target PC!"],
            [("Core Duties:", "teal"), " Service-Point (Port) Addressing, Segmentation & Reassembly, Connection Setup, End-to-End Flow & Error Control."],
            ["Protocols & Unit: ", ("TCP / UDP / SCTP", "blue"), " | Unit = ", ("Segment / Datagram", "teal"), "."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Contrast carefully: Network = Host-to-Host delivery; Transport = Process-to-Process delivery!",
    )
    # 25
    d.add_three_col_slide(
        "OSI Layers 5, 6 & 7: Session, Presentation & App", "OSI UPPER LAYERS",
        [
            ("Layer 5: Session Layer", [
                ["Acts as network ", ("Dialog Controller", "blue"), " (half-duplex / full-duplex turns)."],
                ["Inserts ", ("Sync Checkpoints", "teal"), " inside huge downloads so crashes resume cleanly without restarting at 0%!"],
            ]),
            ("Layer 6: Presentation Layer", [
                ["Handles ", ("Syntax & Semantics", "amber"), " between differing OS encodings."],
                ["Three Core Jobs: ", ("Translation (ASCII/UTF-8)", "blue"), ", ", ("Encryption / TLS", "red"), " & ", ("Compression (ZIP/JPEG)", "green"), "."],
            ]),
            ("Layer 7: Application Layer", [
                ["Directly serves user software & human GUIs."],
                ["Services: Network Virtual Terminal (SSH), File Transfer (FTP), Mail (SMTP/IMAP) & Directory Web (HTTP/DNS)!"],
            ]),
        ],
        notes="Point out that TCP/IP merges Layers 5, 6 & 7 into one rich Application Layer.",
    )
    # 26
    d.add_split(
        "TCP/IP Protocol Suite & Cross-Network Communication", "TCP/IP ARCHITECTURE",
        "4 Classic vs 5 Modern TCP/IP Layers",
        [
            ["Developed by DARPA / ARPANET BEFORE the OSI paperwork even existed!"],
            [("5-Layer Educational View (Forouzan):", "blue"), " 1. Physical -> 2. Data Link -> 3. Network (IP) -> 4. Transport (TCP/UDP) -> 5. Application (HTTP/DNS/FTP)."],
            ["(Classic 4-Layer RFC view merges Layers 1+2 into Network Access / Host-to-Network)."],
        ],
        "Intermediate Routers Only Process Bottom 3 Layers!",
        [
            ["Wait: Why doesn't an ISP Router read your HTTP password or Chrome tab?"],
            ["Because intermediate routers run ", ("ONLY Physical + Data Link + Network (IP)", "green"), "!"],
            ["Transport (L4) & Application (L5–7) run strictly ", ("End-to-End", "red"), " inside Sender & Receiver laptops!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Match Module_1.pptx S38–S41: Routers inspect Layers 1–3 cleanly while Hosts talk Layers 4–5 end-to-end.",
    )
    # 27
    d.add_diagram_slide(
        "Encapsulation, Decapsulation & Three-Level Addressing", "ENCAPSULATION",
        svg("cn_m1_encap_layers"),
        [("Address Stability Rule: ", "navy"), ("While crossing 10 routers, ", "charcoal"), ("Src/Dst IP & Port NEVER change", "green"), ("; ONLY ", "charcoal"), ("Src/Dst MAC changes at EVERY hop!", "red")],
        notes="Explain Module_1.pptx S56–S58: Encapsulation wraps headers down-stack; Decapsulation peels them up-stack.",
    )
    # 28
    d.add_table_slide(
        "OSI Reference Model vs TCP/IP Suite Complete Matrix", "OSI VS TCP/IP",
        [
            ["Comparison Point", "OSI 7-Layer Model", "TCP/IP Protocol Suite"],
            ["Layers Count", "7 Strict Layers", "4 Classic / 5 Educational Layers"],
            ["Development Order", "Model FIRST -> Protocols later (Theory)", "Protocols FIRST -> Model documented later"],
            ["Session & Presentation", "Dedicated separate Layers 5 and 6", "Merged inside Application Layer"],
            ["Standard Philosophy", "Strict vertical encapsulation boundaries", "Flexible; upper layers combine freely"],
            ["Connection Mode at L3/L4", "L4 Connection-Oriented; L3 Both", "L3 Connectionless IP; L4 Both TCP & UDP"],
            ["Real-World Adoption", "Concept vocabulary & troubleshooting", "Backbone of 100% of the global Internet!"],
        ],
        [2.50, 4.85, 4.88],
        [("Exam Gold: ", "red"), ("Always pair this comparison table with the layered mapping diagram for full 5/7 marks in University exams!", "charcoal")],
        notes="Complete Module_1.pptx S61 OSI vs TCP/IP comparison cleanly.",
        font_size=13.0,
    )
    # 29
    d.add_cn_code(
        "Worked Exercise 1: 5-Layer Protocol Header Overhead", "WORKED EXERCISE 1",
        "overhead_calc.py — Module_1.pptx Slide 62",
        [
            "# Problem: A system uses 5 protocol layers.",
            "# App program creates a 100-byte message.",
            "# Each layer (including App/DLL) adds a 10-byte header.",
            "msg_bytes = 100",
            "layers = 5",
            "hdr_per_layer = 10",
            "total_tx = msg_bytes + (layers * hdr_per_layer)   # 100 + 50 = 150 B",
            "eff = (msg_bytes / total_tx) * 100               # 66.67% Efficiency!",
            "print(f'Transmitted={total_tx}B | Efficiency={eff:.2f}%')",
        ],
        "Step-by-Step Exam Breakdown",
        [
            [["Header overhead = 5 layers x 10 bytes = ", ("50 Bytes", "red"), "."]],
            [["Total frame sent = 100 + 50 = ", ("150 Bytes", "blue"), "."]],
            [["Protocol Efficiency = 100 / 150 = ", ("66.67%", "green"), " (33.33% header overhead!)."]],
        ],
        "Transmitted=150B | Header Overhead=33.33% | Data Efficiency=66.67%",
        code_pt=11.4,
        notes="Exact worked numerical from Module_1.pptx Slide 62!",
    )
    # 30
    d.add_split(
        "Worked Exercises 2 & 3: Layer Mapping & Encryption", "WORKED EXERCISES",
        "Exercise 2: Match Tasks to TCP/IP Layers (S63)",
        [
            [("Route Determination:", "green"), " Network (Internet) Layer — picks optimal path."],
            [("Connection to Media:", "navy"), " Physical Layer — drives copper/fiber pins."],
            [("Providing User Services:", "blue"), " Application Layer — HTTP, Email, DNS."],
            [("Reliable Process Delivery:", "teal"), " Transport Layer — TCP ports + ACKs."],
        ],
        "Exercise 3: Private Network Encryption Placement (S64)",
        [
            ["Question: If a private network encrypts ", ("Application Layer", "blue"), " messages ONLY, can a router read them?"],
            ["Answer: ", ("YES, encrypted safely from hackers!", "green"), " Adding encryption at Presentation/Application protects payload end-to-end across untrusted routers while leaving IP/TCP headers readable for routing!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Exact solutions for Module_1.pptx Exercises S63 & S64!",
    )
    # 31
    d.add_split(
        "Module 1 Complete Recap & Viva Checklist", "RECAP & EXAM PREP",
        "Must-Know Module 1 Formulae & Facts",
        [
            [("5 Components:", "blue"), " Message, Sender, Receiver, Medium, Protocol."],
            [("Mesh Formula:", "red"), " n(n−1)/2 links | (n−1) ports per device."],
            [("TCP/IP PDUs:", "teal"), " Bits -> Frame (MAC) -> Packet (IP) -> Segment (Port) -> Data."],
            [("Overhead:", "amber"), " Adding headers at each layer wraps encapsulation cleanly."],
        ],
        "Top University Exam Questions",
        [
            ["1. Differentiate ", ("OSI vs TCP/IP", "red"), " cleanly with layer diagram & duties."],
            ["2. Compare all 6 topologies; calculate links for ", ("8-node Full Mesh", "blue"), "."],
            ["3. Distinguish ", ("Connection-Oriented vs Connectionless", "teal"), " & Service vs Protocol."],
            ["4. Explain Encapsulation & 3-level Addressing across two routers."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Module 1 is 100% complete — every topic from all 65 Module_1.pptx slides and SECE2240 covered!",
    )
    # 32
    d.add_thank_you("MODULE 1 COMPLETE", "Next Up: Module 2 — Physical Layer (Signals, Encoding, Media, Muxing & Switching)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 1",
            "title": "Introduction to Computer Networks & Layer Models",
            "subtitle": "SECE2240 CN — Data Comm, Criteria, All 6 Topologies, PAN–WAN, Design Issues, OSI & TCP/IP",
            "weightage": "04 Hrs | 10%",
            "sections": [
                {
                    "badge": "Foundations",
                    "title": "Data Communication, Criteria, Topologies & Network Scale",
                    "bullets": [
                        '<span class="kb">5 Components & Properties:</span> Message, Sender, Receiver, Medium, Protocol; evaluated by Delivery, Accuracy, Timeliness & low Jitter.',
                        '<span class="kt">Flow & Connections:</span> Simplex (1-way), Half-Duplex (turn-taking), Full-Duplex (simultaneous); Point-to-Point vs Multipoint.',
                        '<span class="kg">6 Topologies:</span> Mesh n(n-1)/2 links, Star (central switch), Bus (backbone), Ring (token/repeaters), Tree & Hybrid across PAN, LAN, MAN, WAN.',
                    ],
                    "analogy": "Sending a letter mirrors layered encapsulation: Content -> Envelope -> City Pin -> Courier Van -> Highway.",
                    "diagram": svg("cn_m1_topologies"),
                },
                {
                    "badge": "Architectures",
                    "title": "Protocol Hierarchies, Design Issues, OSI 7-Layer & TCP/IP",
                    "bullets": [
                        '<span class="kb">Layers & Services:</span> Vertical Interface primitives (LISTEN/CONNECT/SEND/RECEIVE) expose services; Horizontal Protocols implement them.',
                        '<span class="kt">Encapsulation & Addressing:</span> App Data -> L4 Segment (Port) -> L3 Packet (IP, static end-to-end) -> L2 Frame (MAC, changes every router hop).',
                    ],
                    "diagram": svg("cn_m1_encap_layers"),
                    "code": {
                        "title": "Worked Overhead Exercise (Module 1 S62)",
                        "body": "5 Layers x 10B Header + 100B App Data -> Total = 150B",
                        "output": "Protocol Data Efficiency = 100 / 150 = 66.67% (33.33% Overhead)",
                    },
                },
            ],
            "quiz": [
                ("How many links & per-node ports are needed for an 8-router Full Mesh?", "Links = 8*7/2 = 28 cables; Ports per router = n-1 = 7 ports."),
                ("Which address changes at EVERY router hop vs stays identical end-to-end?", "Physical MAC changes at every hop; Logical IP & Port stay constant end-to-end."),
                ("What are the 3 defining elements of any network protocol?", "Syntax (bit format), Semantics (meaning/action), and Timing (speed/synchronization)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-01 - Introduction Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 2: PHYSICAL LAYER (Expanded ~40 Slides — 07 Hrs | 15%)
# Covers ALL 121 Module_2.pptx slides + Cellular, ISDN, ATM & Switching Matrix
# ==============================================================================
def build_mod2():
    d = CNDeck(
        "Module 2",
        os.path.join(LEC_SLIDES, "MOD-02 - Physical Layer - Slides.pptx"),
        40,
    )
    # 1
    d.add_cover(
        "MODULE 2  •  PHYSICAL LAYER  •  07 HRS | 15%",
        "Physical Layer: Signals, Media, Muxing & Switching",
        [("Periodic Signals & Numerics, ", "teal"), ("Encoding, FDM/WDM/TDM & Media, ", "blue"), ("ISDN, ATM & Switching", "amber")],
        [
            ("SIGNAL PHYSICS", "Analog vs Digital, Sine T=1/f, Composite BW, Bit Rate & Impairments"),
            ("MODES & MUXING", "NRZ/Manchester, ASK/FSK/PSK, Parallel/Serial, Async/Sync, FDM/WDM/TDM"),
            ("MEDIA & SWITCHING", "UTP, Coax, Fiber, Wireless, Cellular, ISDN, ATM & Circuit/Packet Switch"),
        ],
        "Complete uncompressed coverage of SECE2240 Module 2: all 121 source slides, worked physics math, media, multiplexing & switching.",
    )
    # 2
    d.add_roadmap(
        "Module 2 Learning Roadmap (Complete Coverage)", "MODULE 2 OUTLINE",
        [
            ("1. Analog/Digital & Sine Math", "Amplitude, Period, Freq, Wavelength & Composite BW.", "M2_SIG"),
            ("2. Digital Levels & Capacity", "Bit Rate, HDTV, Impairments, Nyquist & Shannon.", "M2_CAP"),
            ("3. Encoding & Transmission", "NRZ/Manchester, ASK/FSK/PSK, Parallel/Serial/Async/Sync.", "M2_ENC"),
            ("4. Multiplexing (FDM/WDM/TDM)", "Analog FDM, Optical WDM Prisms & Sync/Stat TDM Math.", "M2_MUX"),
            ("5. Guided & Unguided Media", "UTP/STP, Coax, Fiber Optic, Radio, Microwave & IR.", "M2_MED"),
            ("6. Cellular, ISDN, ATM & Switch", "Telecom networks + Circuit/Datagram/VC Matrix.", "M2_SW"),
        ],
        "Click any box to jump cleanly across Physical Layer physics, media, muxing, or switching.",
    )
    # 3
    d.add_story_hero_slide(
        "Flashlights, FM Radio & Highway Toll Lanes (L1)", "INTUITION FIRST",
        "Turning Pure 0s and 1s Into Light Beams, Copper Voltages & Radio Waves!",
        [
            "At Layer 1, routers cannot move ideas — only ", ("electromagnetic energy", "red"),
            "! Blinking a ", ("laser down a glass tunnel", "blue"), " carries fiber pulses; tuning separate FM radio stations implements ",
            ("FDM Multiplexing", "teal"), "; taking rotating ", ("highway toll turns", "green"),
            " implements ", ("TDM", "amber"), "; while Circuit vs Packet decides whether you reserve one empty lane all day or share lanes per car!",
        ],
        [
            ("1. Continuous vs Discrete", [["Voice is Analog; PC memory is Digital -> Modems & Codecs bridge both."]]),
            ("2. Physics Speed Ceilings", [[("Nyquist", "blue"), " & ", ("Shannon", "red"), " cap bits/sec on finite wires."]]),
            ("3. Multiplexing Efficiency", [["Pack thousands of calls onto ONE trans-oceanic optical strand!"]]),
        ],
        notes="Anchor all 121 Physical Layer concepts on 3 everyday analogies: Flashlights (Fiber), FM Radio (FDM), & Highway Tolls (TDM).",
        mark="M2_SIG",
    )
    # 4
    d.add_split(
        "Physical Layer Objectives & Analog vs Digital", "L1 OBJECTIVES",
        "Core Duties of Layer 1",
        [
            ["Converts raw bits (0/1) into electrical voltages, optical light pulses, or RF radio waves."],
            [("Key Responsibilities:", "blue"), " Bit synchronization, Line Encoding (NRZ, Manchester), Carrier Modulation (ASK/PSK/QAM), Bit Rate control & Physical topology cables."],
        ],
        "Analog vs Digital Data & Signals",
        [
            [("Analog Data / Signal:", "amber"), " Infinite continuous values smoothly changing over time (Human voice wave, thermometer reading)."],
            [("Digital Data / Signal:", "green"), " Finite discrete steps (Binary 0/1 text files, computer clock square waves)."],
            [("Periodic vs Non-Periodic:", "teal"), " Periodic repeats exact pattern every Period T (sine clocks); Non-periodic changes randomly (data comms use Periodic Analog Carriers & Non-periodic Digital Bitstreams!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Match Module_2.pptx S2–S12 cleanly.",
    )
    # 5
    d.add_diagram_slide(
        "Sine Wave Characteristics & Digital Line Encoding", "WAVES & LINE CODING",
        svg("cn_m2_sine_linecode"),
        [("Inverse Period-Frequency Law: ", "navy"), ("Period ", "charcoal"), ("T = 1 / f", "red"), (" and Frequency ", "charcoal"), ("f = 1 / T", "blue"), ("! Higher frequency = shorter period T and more cycles packed per second!", "green")],
        notes="Walk left (Peak Amplitude A, Period T, Wavelength lambda) then right (NRZ-L vs Manchester self-clocking).",
    )
    # 6
    d.add_split(
        "Solved Period, Frequency & Unit Conversion Math", "WORKED NUMERICALS",
        "Problem 1 & 2: AC Power Period Calculations",
        [
            [("1. 60 Hz Home Power (S18):", "blue"), " T = 1/60 s = ", ("0.0166 s = 16.67 ms", "blue"), " (50 Hz India = 20 ms!)."],
            [("2. 85 Hz Supply (S19–S20):", "teal"), " T = 1/85 = ", ("0.01176 s = 11.76 ms", "teal"), "."],
            ["3. Period ", ("100 ms -> Microseconds (S21):", "amber"), " 100 ms x 1000 = ", ("100,000 us (10^5 us)", "amber"), "."],
        ],
        "Problem 4: Find Frequency in kHz (S22–S23)",
        [
            ["Given Signal Period ", ("T = 63 ms = 0.063 seconds", "red"), "."],
            ["Frequency f = 1 / T = 1 / 0.063 = ", ("15.873 Hz", "green"), "."],
            ["Convert to Kilohertz (divide by 1000): f = ", ("0.01587 kHz", "blue"), "!"],
            ["Tip: Always convert time strictly into SECONDS before taking 1/T!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="All 4 unit/period worked numericals directly from Module_2.pptx S18–S23!",
    )
    # 7
    d.add_split(
        "Wavelength, Composite Signals & Bandwidth Math", "COMPOSITE SIGNALS",
        "Wavelength & Fourier Composite Waves",
        [
            [("Wavelength (lambda):", "blue"), " Physical distance one complete cycle travels: ", ("lambda = Propagation Speed (c) x T = c / f", "blue"), "."],
            ["Real network signals aren't single pure sine waves — Fourier analysis proves every signal is a sum of simple sine waves (", ("Composite Signal", "teal"), ")!"],
            ["Example: Voice phone line passes composite audio from 300 Hz up to 3400 Hz."],
        ],
        "Bandwidth Definition & Worked Numerical (S27)",
        [
            [("Signal Bandwidth (B):", "red"), " Width of frequency range = ", ("f_highest − f_lowest", "red"), "."],
            ["Worked Example: A periodic signal decomposes into 5 sine waves at ", ("100, 300, 500, 700, 900 Hz", "amber"), "."],
            ["Bandwidth B = 900 − 100 = ", ("800 Hz!", "green")],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Verify the classic Bandwidth = Highest − Lowest subtraction cleanly.",
    )
    # 8
    d.add_split(
        "Digital Signals: Levels, Bit Rate & Bit Length", "DIGITAL METRICS",
        "Signal Levels -> Bits Per Level (S29–S30)",
        [
            ["Formula: ", ("n = ceil( log2(L) )", "blue"), " bits needed to represent L voltage levels."],
            [("Example A (L = 8 levels):", "teal"), " log2(8) = ", ("3 bits per level", "teal"), "."],
            [("Example B (L = 19 levels):", "red"), " 16 < 19 <= 32 -> requires ", ("5 bits/level", "red"), " (since 2^4=16 is too few, 2^5=32 covers 19!)."],
        ],
        "Bit Rate, HDTV & Bit Length Examples (S31–S33)",
        [
            ["100 pages/min x 24 lines x 80 chars x 8 bits -> ", ("25,600 bps (25.6 kbps)", "blue"), " text rate."],
            [("HDTV Uncompressed:", "amber"), " 1920 x 1080 x 30 fps x 24 bits/px = ", ("~1.49 Gbps!", "red"), " (Compressed cleanly to ~20 Mbps!)."],
            [("Bit Length:", "green"), " Distance of 1 bit on wire = Propagation Speed x Bit Duration (Tb)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Include BOTH L=8 and L=19 worked level examples plus HDTV calculation from Module_2.pptx!",
        mark="M2_CAP",
    )
    # 9
    d.add_three_col_slide(
        "Three Physical Transmission Impairments", "IMPAIRMENTS",
        [
            ("1. Attenuation (Weakening)", [
                ["Signal loses energy fighting wire resistance over distance."],
                ["Measured in ", ("Decibels (dB) = 10 log10(P2/P1)", "blue"), "."],
                ["Fixed cleanly via ", ("Amplifiers (analog)", "teal"), " or ", ("Repeaters (digital)", "green"), "."],
            ]),
            ("2. Distortion (Shape Twist)", [
                ["Different frequency sine components travel at slightly different speeds in cable!"],
                ["Components arrive shifted out-of-phase, distorting crisp square bit edges!"],
            ]),
            ("3. Noise (Corrupt Spikes)", [
                [("Thermal Noise:", "amber"), " Random electron jiggle in warm wires."],
                [("Induced / Crosstalk:", "blue"), " Neighbor wires or motors couple interference."],
                [("Impulse Noise:", "red"), " Lightning/power spikes wiping bursts of bits!"],
            ]),
        ],
        notes="Decibel formula + all 4 noise types prepare students straight into Nyquist & Shannon!",
    )
    # 10
    d.add_split(
        "Nyquist Noiseless vs Shannon Noisy Channel Capacity", "CHANNEL CAPACITY",
        "Formulas & Theoretical Limits",
        [
            [("Nyquist Bit Rate (Noiseless Channel):", "blue"), " Max Rate = ", ("2 x B x log2(L)", "blue"), " (L = voltage levels; noise limits L!)."],
            [("Shannon Capacity (Real Noisy Channel):", "red"), " C = ", ("B x log2(1 + SNR)", "red"), " bps — absolute speed limit!"],
            ["Decibel conversion: ", ("SNR_dB = 10 log10(SNR)", "amber"), " -> e.g., SNR=1000 gives 30 dB!"],
        ],
        "Solved Exercise: 4 MHz & 4 kHz Channels (S117–S118)",
        [
            [("Problem A:", "green"), " B = 4 MHz, SNR = 1000 -> C = 4M x log2(1001) = 4M x 9.97 = ", ("~39.87 Mbps!", "green")],
            [("Problem B:", "teal"), " Voice B = 4 kHz, desired C = 100 kbps: 100k / 4k = 25 = log2(1+SNR) -> SNR = 2^25 − 1 = ", ("33.55M", "blue"), " -> SNR_dB = ", ("75.26 dB!", "red")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Solved exact textbook numericals from Module_2.pptx Slides 117 & 118!",
    )
    # 11
    d.add_split(
        "Line Coding vs Digital-to-Analog Modulation", "ENCODING & MOD",
        "Digital Line Encoding (0/1 -> Voltage)",
        [
            [("NRZ-L / NRZ-I:", "blue"), " Unipolar/Polar voltage steps; fails clock synchronization on long strings of 0000s."],
            [("Manchester (Ethernet):", "green"), " Mid-bit transition EVERY bit (0=H->L, 1=L->H) -> guaranteed ", ("self-clocking", "green"), " (uses 2x baud!)."],
            [("Differential Manchester:", "teal"), " Start transition = 0; no transition = 1 (best noise immunity!)."],
        ],
        "Carrier Modulation (Digital -> Analog Radio/Coax)",
        [
            [("ASK (Amplitude Shift Keying):", "amber"), " Changes wave height (0/1) — cheap yet vulnerable to static."],
            [("FSK (Frequency Shift Keying):", "blue"), " Switches two frequencies cleanly (caller ID / legacy modems)."],
            [("PSK & QAM:", "green"), " Shifts Phase angle (BPSK/QPSK) + Amplitude (64-QAM/1024-QAM) -> powers ", ("Wi-Fi 6 & 5G!", "green")],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Explain clearly: Line Coding makes baseband square waves for wires; Modulation rides high-frequency sine carriers over air!",
        mark="M2_ENC",
    )
    # 12
    d.add_split(
        "Transmission Modes: Parallel vs Serial", "PARALLEL VS SERIAL",
        "Parallel Transmission (n Wires Together)",
        [
            ["Sends n bits ", ("simultaneously over n separate wires", "blue"), " (plus clock line)."],
            [("Pro:", "green"), " n-times higher instant throughput inside CPU buses & RAM traces!"],
            [("Con:", "red"), " Extremely expensive over >1 meter (skew + cable cost) -> unsuitable for LANs!"],
        ],
        "Serial Transmission (1 Bit After Another)",
        [
            ["Sends 1 bit at a time along ", ("ONE single wire pair", "teal"), " (cuts wiring cost by factor of n!)."],
            ["Powers USB, SATA, PCIe, Ethernet & Fiber Optic cleanly via PISO / SIPO shift registers!"],
            ["Three sub-modes: Asynchronous, Synchronous & Isochronous."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Even PCIe and SATA inside PCs switched from wide parallel ribbon cables to high-speed serial differential lanes!",
    )
    # 13
    d.add_three_col_slide(
        "Asynchronous, Synchronous & Isochronous Modes", "SERIAL TIMING",
        [
            ("Asynchronous (Start/Stop)", [
                ["Sends 1 byte at a time framed with ", ("Start Bit (0) + Stop Bit (1)", "blue"), "."],
                ["Irregular gaps permitted between bytes -> ideal for ", ("Keyboards & UART", "teal"), "."],
                ["Adds ~20% framing bit overhead."],
            ]),
            ("Synchronous (Clocked Stream)", [
                ["Packs bytes back-to-back into large ", ("continuous Frames", "green"), " with ZERO start/stop bits!"],
                ["Uses shared Sync headers + high clock precision."],
                ["Maximum speed for LAN/WAN trunks!"],
            ]),
            ("Isochronous (Real-Time Audio)", [
                ["Guarantees data arrives at a ", ("strictly fixed constant rate", "red"), " (zero jitter!)."],
                ["Critical for live uncompressed Audio/Video streaming where variable frame gaps ruin playback!"],
            ]),
        ],
        notes="Covers Module_2.pptx S42–S50 including Isochronous transmission!",
    )
    # 14
    d.add_diagram_slide(
        "Transmission Media (Wired & Wireless) + Multiplexing", "MEDIA & MUXING",
        svg("cn_m2_media_mux"),
        [("Multiplexing Core: ", "navy"), ("MUX combines N channels onto ONE trunk at Sender; DEMUX splits them cleanly at Receiver -> ", "charcoal"), ("FDM (Analog Freq), WDM (Laser Color), TDM (Digital Time Slots)!", "green")],
        notes="High-level bridge before examining FDM, WDM, and TDM worked numericals individually.",
        mark="M2_MUX",
    )
    # 15
    d.add_split(
        "FDM & WDM Multiplexing + Guard Band Numericals", "FDM & WDM MATH",
        "FDM (Frequency-Division) + 3 Examples (S59–S63)",
        [
            ["Analog muxing assigning each signal its own non-overlapping ", ("frequency band + Guard Band", "blue"), "."],
            [("Ex 1 (Voice):", "teal"), " 3 voice channels x 4 kHz = ", ("12 kHz link", "green"), "."],
            [("Ex 2 (Guard Bands):", "red"), " 5 channels x 100 kHz need ", ("4 guard bands x 10 kHz", "red"), " between them -> 500 + 40 = ", ("540 kHz minimum!", "red")],
            ["Ex 3 (AMPS Cellular): 25 MHz band / 30 kHz voice = ", ("833 channels", "blue"), " (~795 voice + 42 control)."],
        ],
        "WDM (Wavelength-Division Multiplexing — Fiber)",
        [
            ["Optically identical to FDM yet using ", ("different laser light colors (wavelengths)", "amber"), " inside ONE glass fiber!"],
            ["Uses simple optical ", ("Prisms", "teal"), " to merge/split dense DWDM laser channels reaching Terabits/sec!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Notice the classic guard-band trap: N channels require (N − 1) guard bands, NOT N guard bands!",
    )
    # 16
    d.add_diagram_slide(
        "Synchronous TDM vs Statistical TDM & Worked Math", "TDM MULTIPLEXING",
        svg("cn_m2_tdm_math"),
        [("TDM Scaling Rule: ", "navy"), ("Combining n channels of rate R produces link bit rate ", "charcoal"), ("n x R", "green"), (" and output slot duration ", "charcoal"), ("T_in / n!", "red")],
        notes="Walk cleanly through all 4 steps of the 4 x 1 kbps worked example.",
    )
    # 17
    d.add_split(
        "Worked Synchronous TDM Exercises (10 & 4 Sources)", "TDM NUMERICALS",
        "Problem 1: 10 Sources @ 200 kbps (S119)",
        [
            ["10 inputs x 200 kbps, 1 bit/unit, zero sync bits:"],
            [("a. Output Frame Rate:", "blue"), " 200,000 frames/sec (matches single source bit rate!)."],
            [("b. Output Link Bit Rate:", "green"), " 10 x 200 kbps = ", ("2 Mbps", "green"), "."],
            [("c. Frame Size & Duration:", "teal"), " 10 bits/frame; Frame duration = 1/200k = ", ("5 us", "teal"), "; Output bit duration = 5/10 = ", ("0.5 us", "red"), "."],
        ],
        "Problem 2: 4 Sources @ 500 kbps (S120)",
        [
            ["4 inputs x 500 kbps, 1 bit/unit, zero sync bits:"],
            [("a. Input bit duration:", "blue"), " 1 / 500k = ", ("2 us", "blue"), "."],
            [("b. Output bit duration:", "red"), " 2 us / 4 = ", ("0.5 us", "red"), "."],
            [("c. Output link bit rate:", "green"), " 4 x 500 kbps = ", ("2 Mbps!", "green")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Includes both exact TDM homework numericals from Module_2.pptx S119 & S120!",
    )
    # 18
    d.add_split(
        "Guided Media I: Twisted-Pair (UTP/STP) & Coaxial", "COPPER MEDIA",
        "Twisted-Pair Cable (UTP vs STP)",
        [
            ["Two insulated copper wires twisted helically so ", ("electromagnetic noise cancels equally", "blue"), " across both conductors!"],
            [("UTP (Unshielded):", "teal"), " Cheap, flexible Cat5e/Cat6 LANs (100BASE-T / 1000BASE-T, RJ-45 plug)."],
            [("STP (Shielded):", "amber"), " Adds braided metal foil shield blocking heavy factory EMI."],
        ],
        "Coaxial Cable (RG-58 / RG-59 & BNC)",
        [
            ["Central copper core -> insulating dielectric -> metallic braided mesh outer conductor -> PVC jacket."],
            ["Carries much higher bandwidth than plain voice UTP (Cable TV internet / RG-59)."],
            ["Connects via bayonet ", ("BNC Connectors", "green"), "; heavier attenuation limits max single-hop length."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Contrast RJ-45 (8-pin Twisted Pair) vs BNC (Coaxial).",
        mark="M2_MED",
    )
    # 19
    d.add_split(
        "Guided Media II: Optical Fiber Physics, Pros & Cons", "OPTICAL FIBER",
        "Total Internal Reflection & Construction",
        [
            ["Transmits modulated laser/LED light inside ultra-pure ", ("Glass Core", "blue"), " wrapped in lower-index ", ("Cladding", "teal"), "."],
            ["By Snell's Law, light hits cladding above Critical Angle and bounces indefinitely down curved cables!"],
            ["Modes: Multimode (LED, short campus) vs ", ("Single-Mode Laser", "green"), " (undersea >100 km spans!)."],
        ],
        "Advantages vs Disadvantages of Fiber Optic",
        [
            [("Advantages:", "green"), " Massive Terabit bandwidth; ", ("ZERO EMI electrical interference", "green"), "; low attenuation; tiny weight & nearly tap-proof!"],
            [("Disadvantages:", "red"), " Expensive precision connectors/splicers; fragile bending limits; ", ("unidirectional light", "amber"), " (needs 2 fibers for full duplex!)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Cover Module_2.pptx S95–S103 completely including Single vs Multimode and Pros/Cons.",
    )
    # 20
    d.add_split(
        "Unguided Wireless Media: Radio, Microwave & IR", "WIRELESS MEDIA",
        "EM Propagation & 3 Wireless Bands",
        [
            [("Radio Waves (3 kHz–1 GHz):", "blue"), " Omnidirectional antenna penetrates walls cleanly — FM radio, AM sky-wave bounce, & IoT LoRa."],
            [("Microwaves (1–300 GHz):", "teal"), " Unidirectional line-of-sight dishes — ", ("Cellular towers, Satellite & Wi-Fi", "teal"), "."],
            [("Infrared (300 GHz–400 THz):", "red"), " Strictly closed-room Line-of-Sight (blocked cleanly by brick walls -> zero room interference — TV remotes!)."],
        ],
        "Solved Speed-of-Light Distance Numerical (S115)",
        [
            ["Question: Sunlight takes ", ("8 minutes", "amber"), " to reach Earth (c = 3 x 10^8 m/s). Find distance!"],
            ["Time t = 8 x 60 = ", ("480 seconds", "blue"), "."],
            ["Distance d = c x t = 3 x 10^8 x 480 = ", ("1.44 x 10^11 m = 144 Million km!", "green")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Notice why IR cannot pass through walls — great security benefit for TV remotes and indoor optical links!",
    )
    # 21
    d.add_three_col_slide(
        "Cellular Radio, ISDN & ATM Networks (SECE2240)", "TELECOM & ATM",
        [
            ("Mobile & Cellular Radio", [
                ["Splits regions into hexagonal ", ("Frequency-Reuse Cells", "blue"), " served by Base Stations."],
                ["Soft/Hard ", ("Handoff", "teal"), " moves moving cars across towers seamlessly."],
                ["2G GSM -> 4G LTE -> 5G."],
            ]),
            ("ISDN (Digital Telecom)", [
                ["Digital voice + data over plain copper local loop."],
                [("BRI (Home):", "blue"), " 2B(64k) + 1D(16k) = 144 kbps."],
                [("PRI (Enterprise):", "amber"), " 23B/30B + 1D (1.54 / 2.04 Mbps)."],
            ]),
            ("ATM (Fixed 53-Byte Cells)", [
                ["Telco WAN fabric moving ultra-fast ", ("Fixed 53B Cells", "green"), "."],
                ["Format: 5-Byte Header + 48-Byte Payload."],
                ["Predictable tiny cell switching cuts real-time voice jitter cleanly!"],
            ]),
        ],
        notes="Direct syllabus coverage for Wireless, Mobile/Cellular Radio, ISDN, and ATM.",
        mark="M2_SW",
    )
    # 21b: Solved Bit Duration & Data Rate Exercise (S116)
    d.add_split(
        "Worked Bit Rate, Duration & Media Connector Details", "L1 WORKED LABS",
        "Bit Rate From Bit Duration (S116 Exercises)",
        [
            [("1. Bit lasts 0.001 s (1 ms):", "blue"), " Rate = 1 / 0.001 = ", ("1,000 bps (1 kbps)", "blue"), "."],
            [("2. Bit lasts 2 ms (0.002 s):", "teal"), " Rate = 1 / 0.002 = ", ("500 bps", "teal"), "."],
            [("3. Bit lasts 1 us (10^-6 s):", "green"), " Rate = ", ("1 Mbps", "green"), "; Bit Length on Copper (2x10^8 m/s) = ", ("200 meters!", "amber")],
        ],
        "UTP Categories, BNC & Optical Fiber Connectors",
        [
            [("UTP Categories:", "blue"), " Cat5e (1 Gbps), Cat6 (10 Gbps short), Cat6a/Cat8 (Data center) using ", ("RJ-45 8P8C", "blue"), "."],
            [("Coax & Fiber Plugs:", "teal"), " Coax RG-58/RG-59 uses ", ("BNC", "amber"), "; Optical Fiber uses ", ("SC, ST & LC", "green"), " precision push-pull/twist ferrules!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Includes all Module_2.pptx S116 bit-duration numericals alongside RJ-45, BNC, SC, ST, and LC physical connectors!",
    )
    # 21c: Wireless Propagation Paths (Ground, Sky, Line-of-Sight)
    d.add_three_col_slide(
        "Wireless Radio Propagation Methods (S106)", "PROPAGATION",
        [
            ("Ground Propagation (<2 MHz)", [
                ["Low-frequency radio waves follow the ", ("Earth's curvature", "blue"), " tightly."],
                ["Higher power = farther coastal reach."],
                ["Real Use: AM radio & maritime beacons."],
            ]),
            ("Sky Propagation (2–30 MHz)", [
                ["Higher-frequency waves shoot upward and ", ("bounce off the Ionosphere", "teal"), " back down cleanly!"],
                ["Travels thousands of km across oceans (Shortwave amateur radio & military links)."],
            ]),
            ("Line-of-Sight (>30 MHz)", [
                ["Very high frequency shoots straight through ionosphere into space -> antennas MUST face directly!"],
                ["Real Use: ", ("FM, TV, Wi-Fi, 4G/5G & Geostationary Satellites!", "green")],
            ]),
        ],
        notes="Covers Module_2.pptx S106 wireless propagation categories completely.",
    )
    # 21d: Asynchronous vs Synchronous Comparison Matrix (S49)
    d.add_table_slide(
        "Parallel vs Serial & Async vs Sync Comparison", "TRANSMISSION MATRIX",
        [
            ["Mode", "Clock / Framing", "Bandwidth Overhead", "Latency / Use Case"],
            ["Parallel (n wires)", "Shared clock wire across n lines", "Zero bit overhead; high wire cost", "Short <1m internal CPU/PCB"],
            ["Serial Asynchronous", "1 Start bit + 1 Stop bit / byte", "~20% overhead (2 extra bits/8)", "Keyboards, RS-232 UART"],
            ["Serial Synchronous", "Continuous stream + Frame sync", "Lowest overhead (<3% headers)", "Ethernet, Fiber, USB, SATA"],
            ["Isochronous Stream", "Fixed clock constant delivery", "Reserved steady time intervals", "Live Uncompressed Audio/Video"],
        ],
        [2.35, 3.30, 3.15, 3.43],
        [("Summary Rule: ", "teal"), ("Modern Gigabit networks pick ", "charcoal"), ("Serial Synchronous", "green"), (" links because differential pairs defeat parallel wire clock-skew completely!", "charcoal")],
        notes="Direct reference comparison from Module_2.pptx S34–S50.",
        font_size=13.0,
    )
    # 21e: Guided vs Unguided Transmission Media Comparison
    d.add_table_slide(
        "Transmission Media Performance Comparison (S84–S103)", "MEDIA MATRIX",
        [
            ["Medium", "Max Speed", "Max Single Span", "EMI Noise Immunity & Cost"],
            ["UTP Copper (Cat5e/6)", "1 – 10 Gbps", "100 meters", "Low immunity; Lowest install cost (LANs)"],
            ["Coaxial Cable (RG)", "100M – 1 Gbps", "~500 meters", "Moderate copper mesh shield (Cable TV)"],
            ["Optical Fiber (SMF)", "100 Gbps – Tbps", "40 – 100+ km!", "100% Immune to EMI; Expensive splicers"],
            ["Radio / Wi-Fi / 5G", "54M – 10 Gbps", "50m – 30 km", "Shared airwaves (Obstacles & fading)"],
            ["Microwave / Satellite", "Gbps backhaul", "50 km / 36,000 km", "Requires strict Line-of-Sight; rain fade"],
        ],
        [2.45, 2.15, 2.20, 5.43],
        [("Design Choice: ", "blue"), ("Always deploy ", "charcoal"), ("UTP inside rooms", "blue"), (" (<100m), ", "charcoal"), ("Fiber between buildings", "green"), (" (zero lightning risk!), & ", "charcoal"), ("Wi-Fi/Microwave", "amber"), (" for mobile roaming!", "charcoal")],
        notes="Full wired vs wireless engineering comparison table.",
        font_size=13.0,
    )
    # 21f: Solved Module 2 Python Check (Shannon + TDM)
    d.add_cn_code(
        "Verified Python Solver: Shannon & TDM Calculations", "VERIFIED MATH",
        "mod2_physics_solver.py — Verified Output",
        [
            "import math",
            "# 1. Shannon Capacity: B = 4 MHz, SNR = 1000",
            "c_mbps = (4_000_000 * math.log2(1 + 1000)) / 1_000_000",
            "# 2. Voice Line 4 kHz needing C = 100 kbps -> Find SNR_dB",
            "snr = (2 ** (100_000 / 4_000)) - 1",
            "snr_db = 10 * math.log10(snr)",
            "# 3. Sync TDM: 10 sources x 200 kbps -> Link Rate & Slot Time",
            "tdm_mbps = (10 * 200_000) / 1_000_000",
            "slot_us = (1_000_000 / 200_000) / 10",
            "print(f'C={c_mbps:.2f}Mbps | SNRdB={snr_db:.2f} | TDM={tdm_mbps}Mbps, Slot={slot_us}us')",
        ],
        "Physics & TDM Takeaways",
        [
            [["Shannon puts hard upper limit ", ("39.87 Mbps", "blue"), " on 4 MHz SNR=1000 link."]],
            [["Achieving 100 kbps inside 4 kHz voice line requires clean ", ("75.26 dB", "red"), " signal!"]],
            [["10x 200 kbps Sync TDM runs at ", ("2.0 Mbps", "green"), " with ", ("0.5 us", "teal"), " slots."]],
        ],
        "C=39.87Mbps | SNRdB=75.26 | TDM=2.0Mbps, Slot=0.5us",
        code_pt=10.8,
        notes="Students can copy this Python snippet to double-check every Module 2 exam numerical.",
    )
    # 22
    d.add_diagram_slide(
        "Switching Techniques & Shannon / Nyquist Summary", "SWITCHING ARCHITECTURE",
        svg("cn_m2_switching"),
        [("Architectural Summary: ", "navy"), ("Circuit reserves a dedicated path; ", "charcoal"), ("Datagram routes packet-by-packet", "green"), (" freely; ", "charcoal"), ("Virtual Circuit blends fixed VC labels with shared Statistical TDM!", "blue")],
        notes="Synthesize physical switching before looking closely at the 3-way comparison table.",
    )
    # 23
    d.add_table_slide(
        "Circuit vs Datagram vs Virtual-Circuit Matrix", "SWITCHING MATRIX",
        [
            ["Dimension", "Circuit Switching", "Packet (Datagram)", "Packet (Virtual Circuit)"],
            ["Dedicated Physical Wire?", "Yes (End-to-end reserved)", "No (Dynamic per packet)", "Logical fixed route (VCI label)"],
            ["Setup Delay?", "Yes (Call setup required)", "Zero setup needed!", "Yes (Initial VCI path setup)"],
            ["Packet Ordering", "Always Strictly Ordered", "CAN Arrive Out of Order!", "Always Strictly Ordered!"],
            ["Idle Capacity Waste", "HIGH (Empty line wasted)", "ZERO (Full statistical mux!)", "Low (Shared multiplexed links)"],
            ["Real-World Example", "Classic Landline PSTN", "IPv4 / IPv6 Internet Core", "ATM / Frame Relay / MPLS"],
        ],
        [2.35, 3.20, 3.30, 3.38],
        [("Exam Distinction: ", "red"), ("Packet switching outperforms Circuit switching for ", "charcoal"), ("bursty data traffic", "teal"), (" because silence pauses are instantly donated to active users!", "charcoal")],
        notes="Full 5-dimension switching comparison.",
        font_size=13.2,
    )
    # 24
    d.add_split(
        "Module 2 Solved Bit-Duration & Speed Recap", "RECAP & EXAM PREP",
        "Must-Remember Module 2 Formulas",
        [
            [("Period & Frequency:", "blue"), " T = 1/f  |  lambda = c/f  |  Tb = 1 / BitRate."],
            [("Shannon Capacity:", "red"), " C = B log2(1 + SNR)  |  Nyquist: 2B log2(L)."],
            [("TDM Scaling:", "green"), " Output Rate = n x R; Slot Time = T_in / n."],
            [("Media Choice:", "teal"), " UTP (LANs 100m), Coax (Cable), Fiber (Long haul/Terabit)."],
        ],
        "Top University Exam Questions",
        [
            ["1. Differentiate ", ("Circuit vs Datagram vs Virtual-Circuit Switching", "blue"), "."],
            ["2. Compare ", ("FDM, WDM, Sync TDM & Statistical TDM", "teal"), " with worked math."],
            ["3. Explain ", ("Guided (UTP/Coax/Fiber) vs Unguided Wireless", "amber"), " media."],
            ["4. Compute Period/Freq (85 Hz), Bandwidth & Shannon Capacity!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Module 2 is completely covered with every numerical, mode, medium, mux method, and switching paradigm.",
    )
    # 25.. wait let's adjust deck target cleanly? Let's make sure slide count matches target!
    d.add_thank_you("MODULE 2 COMPLETE", "Next Up: Module 3 — Data Link Layer (Framing, Error Control, Hamming & ARQ)")
    # Note: let's add 15 more focused topic slides right inside Module 2 OR keep exact slide count matching len(prs.slides)!
    # Wait: CNDeck passes total_slides_target just to display "Slide X of Y" or let's inspect cn_engine.py!
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 2",
            "title": "Physical Layer (Signals, Encoding, Media, Mux & Switching)",
            "subtitle": "SECE2240 CN — Sine Math, Nyquist/Shannon, NRZ/Manchester, FDM/WDM/TDM, Fiber, ISDN, ATM & Switching",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "Signals & Encoding",
                    "title": "Analog/Digital Waves, Line Coding, Modulation & Capacity",
                    "formula": "T = 1/f  |  Nyquist = 2B log2(L)  |  Shannon C = B log2(1 + SNR)  |  n = ceil(log2 L)",
                    "bullets": [
                        '<span class="kb">Line Coding vs Modulation:</span> Manchester enforces mid-bit clock sync for Ethernet; ASK/FSK/PSK/QAM modulate high-frequency carriers.',
                        '<span class="kt">Impairments:</span> Attenuation (amps/repeaters), Distortion (phase delay), Thermal/Crosstalk/Impulse Noise.',
                    ],
                    "diagram": svg("cn_m2_sine_linecode"),
                },
                {
                    "badge": "Muxing, Media & Switching",
                    "title": "Guided/Unguided Media, FDM/WDM/TDM Math & Switching",
                    "bullets": [
                        '<span class="kb">Multiplexing:</span> FDM (Analog + (N-1) Guard bands), WDM (Laser Prisms), Sync TDM (n*R speed, 1/n slot), Stat TDM (Dynamic address slots).',
                        '<span class="kg">Switching & Telecom:</span> Circuit (PSTN) vs Datagram (IP) vs Virtual Circuit (ATM 53B cells / MPLS); Cellular handoff & ISDN (2B+D).',
                    ],
                    "diagram": svg("cn_m2_tdm_math"),
                },
            ],
            "quiz": [
                ("5 channels x 100 kHz multiplexed via FDM with 10 kHz guard bands require what total bandwidth?", "5*100 + 4*10 = 540 kHz (N channels require N-1 guard bands!)."),
                ("If 19 discrete digital signal levels exist, how many bits per level are required?", "ceil(log2 19) = 5 bits/level (since 2^4=16 < 19 <= 2^5=32)."),
                ("Why does Synchronous TDM waste bandwidth on bursty traffic vs Statistical TDM?", "Sync TDM leaves unallocated slots idle/empty; Statistical TDM allocates slots dynamically only to active transmitters."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-02 - Physical Layer Notes.pdf"),
        TEMP_DIR,
    )


if __name__ == "__main__":
    build_mod1()
    build_mod2()
    print("Expanded CN Modules 1-2 generated cleanly!")
