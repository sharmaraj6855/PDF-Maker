# -*- coding: utf-8 -*-
"""Build all 13 SECE2240 Computer Networks Practical PPTX Decks (PRAC-01 .. PRAC-13)."""

import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))

from pptx.dml.color import RGBColor
from cn_engine import CNDeck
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

AMBER = RGBColor(180, 83, 9)
RED = RGBColor(196, 20, 20)

SVG_DIR = os.path.join(ROOT, "temp", "cn_svgs")
PRAC_SLIDES = os.path.join(ROOT, "output", "Computer_Network", "Practical", "Slides")
os.makedirs(PRAC_SLIDES, exist_ok=True)

with open(os.path.join(ROOT, "temp", "cn_verified_outputs.json"), "r", encoding="utf-8") as f:
    VOUT = json.load(f)


def svg(name: str) -> str:
    p = os.path.join(SVG_DIR, f"{name}.png")
    if not os.path.exists(p):
        raise FileNotFoundError(p)
    return p


def build_prac1():
    d = CNDeck("Practical 1", os.path.join(PRAC_SLIDES, "PRAC-01 - LAN Cables & Crimping - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 1  •  HARDWARE LAB  •  02 HRS",
        "LAN Cables & RJ-45 Crimping Tool Lab",
        [("T568A & T568B Pinouts, ", "teal"), ("Straight, Crossover & Rollover, ", "blue"), ("Testing & Safety", "amber")],
        [
            ("LAB OBJECTIVE", "Prepare Straight-Through, Crossover & Rollover LAN Cables"),
            ("TOOLS & MATERIALS", "Cat5e/Cat6 UTP Cable, RJ-45 Connectors, Crimper & Cable Tester"),
            ("KEY STANDARDS", "TIA/EIA-568A and TIA/EIA-568B 8-Wire Color Sequences"),
        ],
        "Practical 1 teaches hands-on Ethernet cabling, RJ-45 termination, and LAN continuity testing.",
    )
    d.add_roadmap(
        "Practical 1 Lab Roadmap", "PRACTICAL 1 OUTLINE",
        [
            ("1. Aim & Hardware Toolkit", "Wire stripper, RJ-45 plugs, Crimping tool & LED tester.", "P1_AIM"),
            ("2. T568A vs T568B Pinouts", "Exact 8-wire color chart & Tx/Rx pair mapping.", "P1_DIAG"),
            ("3. Three Cable Types", "Straight-Through, Crossover & Cisco Rollover uses.", "P1_TYPES"),
            ("4. Step-by-Step Crimping", "Strip, untwist, flatten, trim 1.5 cm, insert & crimp.", "P1_STEP"),
            ("5. LED Tester & Viva Prep", "1-to-8 continuity test & exam troubleshooting.", "P1_VIVA"),
        ],
        "Jump directly to pinout diagrams, crimping procedure, or Viva Q&A.",
    )
    d.add_split(
        "Aim, Apparatus & Copper Wire Roles", "AIM & TOOLKIT",
        "Apparatus Needed in Hardware Lab",
        [
            [("Cat5e / Cat6 UTP Cable:", "blue"), " 4 twisted pairs (8 insulated copper conductors) reducing ", ("crosstalk EMI", "red"), "."],
            [("RJ-45 Connectors (8P8C):", "teal"), " Clear plastic modular plugs with 8 gold-plated pins."],
            [("Crimping Tool & Stripper:", "amber"), " Strips outer jacket cleanly & presses gold pins into wires."],
            [("LAN LED Cable Tester:", "green"), " Main + Remote boxes blinking LEDs 1 through 8 in order!"],
        ],
        "Why Wires Are Twisted & Which Pins Carry Data",
        [
            [("Pins 1 & 2 (Tx+ / Tx-):", "amber"), " Transmit differential signals (10/100BASE-TX)."],
            [("Pins 3 & 6 (Rx+ / Rx-):", "green"), " Receive differential signals on Ethernet NICs."],
            [("Pins 4,5 & 7,8:", "blue"), " Spare/PoE in 100M; Gigabit uses ", ("ALL 4 pairs bidirectional!", "teal")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Explain twist cancellation: tight twists prevent electromagnetic interference between Orange and Green pairs.",
        mark="P1_AIM",
    )
    d.add_diagram_slide(
        "RJ-45 Pinout Standards & Three LAN Cable Types", "PINOUT DIAGRAM",
        svg("cn_p1_rj45_cables"),
        [("Pinout Golden Rule: ", "navy"), ("T568B starts ", "charcoal"), ("White-Orange, Orange", "amber"), ("; T568A swaps ONLY Green & Orange pairs on pins ", "charcoal"), ("1,2 <-> 3,6!", "green")],
        notes="Walk slowly through both left RJ-45 tables and the 3 cable boxes on the right.",
        mark="P1_DIAG",
    )
    d.add_table_slide(
        "Straight-Through vs Crossover vs Rollover Matrix", "CABLE SELECTION",
        [
            ["Cable Type", "End 1 Standard", "End 2 Standard", "Used to Connect"],
            ["Straight-Through", "T568B (or T568A)", "Same (T568B / T568A)", "UNLIKE Devices: PC <-> Switch, Switch <-> Router"],
            ["Crossover", "T568A", "T568B", "LIKE Devices: PC <-> PC, Switch <-> Switch, Router <-> Router"],
            ["Rollover (Console)", "Pins 1..8", "Reversed 8..1", "Laptop Serial/USB <-> Router/Switch Console Port"],
        ],
        [2.30, 2.25, 2.65, 5.03],
        [("Auto-MDIX Tip: ", "teal"), ("Modern Gigabit NICs auto-sense & swap Tx/Rx pairs electronically, yet ", "charcoal"), ("old switches & exams", "red"), (" strictly test T568A/B Crossover rules!", "charcoal")],
        notes="Remember: Like devices -> Cross; Different devices -> Straight!",
        mark="P1_TYPES",
        font_size=13.5,
    )
    d.add_split(
        "Step-by-Step Crimping Procedure & Verification", "LAB EXECUTION",
        "6 Steps to Crimp an RJ-45 Plug Cleanly",
        [
            ["1. Strip ~2.5 cm of outer PVC jacket cleanly without nicking inner copper."],
            ["2. Untwist pairs and arrange flat strictly left-to-right (Clip facing DOWN!)."],
            ["3. Trim wire ends straight so ~1.2 cm enters plug (", ("outer jacket MUST sit inside strain latch!", "red"), ")."],
            ["4. Push firmly until copper touches front edge, then squeeze ", ("Crimping Tool firmly", "green"), "."],
        ],
        "LED Cable Tester Verification Check",
        [
            [("Straight-Through Test:", "green"), " Master & Remote LEDs light 1->1, 2->2 ... 8->8 identically!"],
            [("Crossover Test:", "blue"), " Master 1,2,3,6 light Remote 3,6,1,2 cleanly (4,5,7,8 stay straight!)."],
            [("Failure Sign:", "red"), " Skipped LED = Loose crimp or broken core -> Re-crimp!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Always check wire colors THROUGH the clear tip of the RJ-45 plug BEFORE squeezing the crimper!",
        mark="P1_STEP",
    )
    d.add_split(
        "Practical 1 Observations & Viva Questions", "CONCLUSION & VIVA",
        "Lab Result Summary",
        [
            ["Successfully crimped & verified both ", ("Straight-Through (T568B–T568B)", "blue"), " and ", ("Crossover (T568A–T568B)", "green"), " Cat6 patch cords."],
            ["All 8 LED continuity lights passed on Master & Remote tester units cleanly."],
        ],
        "Top Practical 1 Viva Questions",
        [
            ["1. Why do Crossover cables swap pins 1,2 with 3,6? (Connects Tx+ to Rx+!)."],
            ["2. Which color sits at ", ("Pin 1 vs Pin 3", "amber"), " in T568B? (White-Orange vs White-Green)."],
            ["3. Why is ", ("Rollover Cable", "teal"), " NOT used for Ethernet LAN data transfer? (Used ONLY for Cisco CLI Console!)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 1 and preview Practical 2 Hardware Devices.",
        mark="P1_VIVA",
    )
    d.add_thank_you("PRACTICAL 1 COMPLETE", "Next Lab: Practical 2 — Network Hardware Devices by OSI Layer")
    d.save()


def build_prac2():
    d = CNDeck("Practical 2", os.path.join(PRAC_SLIDES, "PRAC-02 - Network Devices - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 2  •  OSI HARDWARE  •  02 HRS",
        "Network Hardware Devices & OSI Layer Usage",
        [("Repeater, Hub & NIC, ", "teal"), ("Bridge, Switch & Router, ", "blue"), ("Modem, Gateway & AP", "amber")],
        [
            ("LAYER 1 DEVICES", "Repeater, Passive/Active Hub & Transceiver Basics"),
            ("LAYER 2 DEVICES", "NIC, Bridge & Managed Switch (MAC Learning Table)"),
            ("LAYER 3–7 DEVICES", "Router, Firewall, Gateway & Wireless Access Point"),
        ],
        "Practical 2 maps real networking hardware to OSI layers and collision/broadcast domains.",
    )
    d.add_roadmap(
        "Practical 2 Lab Roadmap", "PRACTICAL 2 OUTLINE",
        [
            ("1. L1 Devices: Repeater & Hub", "Signal regeneration & single shared Collision Domain.", "P2_L1"),
            ("2. L2 Devices: NIC, Bridge, Switch", "48-bit MAC learning & dedicated Switch ports.", "P2_L2"),
            ("3. L3–L7 Router, Gateway, Modem", "IP Routing, Protocol translation & Modulation.", "P2_L3"),
            ("4. Device OSI & Domain Chart", "Visual OSI placement + Switch vs Router preview.", "P2_DIAG"),
            ("5. Domain Comparison & Viva", "Collision vs Broadcast domains + exam viva Q&A.", "P2_VIVA"),
        ],
        "Navigate across OSI device tiers cleanly.",
    )
    d.add_split(
        "Layer 1 & Layer 2 Hardware Devices Explained", "LAYERS 1 & 2",
        "Layer 1 (Physical): Repeater & Hub",
        [
            [("Repeater:", "amber"), " 2-port signal booster extending copper Ethernet past 100 meters by regenerating clean square pulses."],
            [("Hub (Multiport Repeater):", "red"), " Broadcasts incoming frame out ALL other ports blindly! Entire Hub = ", ("1 Collision Domain", "red"), " (Half-Duplex)."],
        ],
        "Layer 2 (Data Link): NIC, Bridge & Switch",
        [
            [("NIC Card:", "blue"), " Burns permanent ", ("48-bit MAC address", "blue"), " into hardware ROM."],
            [("Bridge / Switch:", "green"), " Inspects MAC addresses, builds ", ("CAM / MAC Table", "green"), ", gives every port a private collision domain (Full-Duplex!)."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Contrast Hub (dumb electrical splitter) against Switch (intelligent MAC table forwarder).",
        mark="P2_L1",
    )
    d.add_split(
        "Layer 3–7 Devices: Router, Modem, AP & Gateway", "LAYERS 3 TO 7",
        "Router (L3) & Wireless Access Point (L2)",
        [
            [("Router (Layer 3):", "green"), " Inspects ", ("IP Packets", "green"), ", runs OSPF/RIP/BGP, connects separate subnets & ", ("BLOCKS LAN Broadcasts!", "red")],
            [("Access Point (AP):", "teal"), " Bridges Wi-Fi wireless frames (802.11) onto wired Ethernet Switch cleanly."],
        ],
        "Modem & Application Gateway (L4–L7)",
        [
            [("Modem (Modulator–Demodulator):", "blue"), " Converts digital bits <-> analog ISP Fiber/DSL/Cable waves."],
            [("Gateway / Proxy (L7):", "amber"), " Translates incompatible protocols cleanly (e.g., Enterprise IPv6 <-> Legacy IPv4 or VoIP SIP)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Remind students: home Wi-Fi 'routers' are actually 4-in-1 combos (Modem + Router + Switch + Access Point)!",
        mark="P2_L3",
    )
    d.add_diagram_slide(
        "OSI Hardware Placement & Domain Isolation Visual", "DEVICE ARCHITECTURE",
        svg("cn_p2_devices_cli"),
        [("Domain Isolation Law: ", "navy"), ("Hub = ", "charcoal"), ("1 Collision, 1 Broadcast", "red"), ("  |  Switch = ", "charcoal"), ("N Collision, 1 Broadcast", "teal"), ("  |  Router = ", "charcoal"), ("N Collision & N Broadcast Domains!", "green")],
        notes="Memorizing those 3 lines answers almost every GATE/University MCQ on hardware devices!",
        mark="P2_DIAG",
    )
    d.add_table_slide(
        "Complete Network Devices Comparison Table", "EXAM MATRIX",
        [
            ["Device", "OSI Layer", "Address Used", "Key Function & Broadcast Behavior"],
            ["Hub / Repeater", "Layer 1 (Physical)", "None (Raw Bits)", "Broadcasts out ALL ports; high collisions"],
            ["Bridge", "Layer 2 (Data Link)", "48-bit MAC", "Connects 2 LAN segments; software MAC filtering"],
            ["L2 Switch", "Layer 2 (Data Link)", "48-bit MAC (CAM)", "ASIC hardware forwarding; Still passes Broadcasts!"],
            ["Router", "Layer 3 (Network)", "32/128-bit IP", "Routes across WAN/LANs; STOPS L2 Broadcasts!"],
            ["Gateway", "Layers 4–7", "IP + Protocol", "Full protocol & format translator across stacks"],
        ],
        [2.05, 2.25, 2.35, 5.58],
        [("Lab Check: ", "blue"), ("Always inspect ", "charcoal"), ("NIC MAC via ipconfig /all", "teal"), (" and Router ", "charcoal"), ("Default Gateway via tracert", "green"), (" in lab!", "charcoal")],
        notes="Walk across Address Used -> Broadcast Behavior cleanly.",
        mark="P2_L2",
        font_size=13.3,
    )
    d.add_split(
        "Practical 2 Conclusion & Viva Questions", "SUMMARY & VIVA",
        "Hardware Audit Observations",
        [
            ["Inspected College Lab Rack hardware: Cat6 patch panels, 24-port Cisco L2 Switches & Dual-Interface Edge Routers."],
            ["Confirmed Switch isolates per-port collisions while Router isolates entire IP Subnets cleanly."],
        ],
        "Top Practical 2 Viva Questions",
        [
            ["1. Which device creates MORE broadcast domains — Switch or Router? (", ("Router!", "green"), ")."],
            ["2. Why can Hubs NOT run in Full-Duplex mode? (Shared electrical wire causes collisions!)."],
            ["3. What table does a Switch consult vs a Router? (", ("MAC CAM Table vs IP Routing Table", "blue"), ")."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 2 and preview Practical 3 CLI configuration of Switch & Router.",
        mark="P2_VIVA",
    )
    d.add_thank_you("PRACTICAL 2 COMPLETE", "Next Lab: Practical 3 — Configure Switch & Router & Compare")
    d.save()


def build_prac3():
    d = CNDeck("Practical 3", os.path.join(PRAC_SLIDES, "PRAC-03 - Switch & Router Config - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 3  •  CISCO IOS CLI  •  02 HRS",
        "Configure Switch & Router in a Small Network",
        [("Cisco IOS Privilege Modes, ", "teal"), ("Router Interface IPs & VLAN, ", "blue"), ("Switch vs Router Diffs", "amber")],
        [
            ("TOPOLOGY SETUP", "2 Subnets (.10.0/24 & .20.0/24) Linked via Router0 & Switches"),
            ("CISCO CLI CONFIG", "hostname, enable secret, interface IP, no shutdown, save config"),
            ("CORE COMPARISON", "CAM Forwarding vs IP Routing + Broadcast Domain Separation"),
        ],
        "Practical 3 configures real Switch and Router interfaces via Cisco IOS CLI and compares their operations.",
    )
    d.add_roadmap(
        "Practical 3 Lab Roadmap", "PRACTICAL 3 OUTLINE",
        [
            ("1. Small Network Topology", "Router0 bridging Switch0 (.10.x) & Switch1 (.20.x).", "P3_TOPO"),
            ("2. Cisco IOS Privilege Modes", "User >, Privileged #, Global (config)# & Interface.", "P3_MODE"),
            ("3. Switch vs Router CLI Script", "Complete IOS configuration commands for lab.", "P3_CLI"),
            ("4. Verification & Ping Check", "show mac address-table, show ip route & ping.", "P3_VER"),
            ("5. Switch vs Router Matrix", "7 Key architectural differences + Viva Q&A.", "P3_DIFF"),
        ],
        "Click to jump straight to Cisco IOS commands or verification steps.",
    )
    d.add_diagram_slide(
        "Small Network Lab Topology (Switch + Router Link)", "LAB TOPOLOGY",
        svg("cn_p5_packet_tracer_topo"),
        [("Gateway Concept: ", "navy"), ("PC0 (.10.10) sets Default Gateway = ", "charcoal"), ("Router0 G0/0 (.10.1)", "blue"), (" so packets can cross into ", "charcoal"), ("Server (.20.20)", "green"), (" cleanly!", "charcoal")],
        notes="Show how Switch0 serves intra-LAN traffic inside LAN A while Router0 connects LAN A <-> LAN B.",
        mark="P3_TOPO",
    )
    d.add_split(
        "Cisco IOS Command Modes & Basic Switch Setup", "IOS MODES",
        "4 Core Cisco IOS Hierarchy Levels",
        [
            [("User EXEC (>):", "blue"), " Switch> — Read-only basic ping/status check."],
            [("Privileged EXEC (#):", "teal"), " Switch# (type ", ("enable", "teal"), ") — Run show/debug/save."],
            [("Global Config (config)#:", "amber"), " Type ", ("configure terminal", "amber"), " — System-wide setup."],
            [("Interface (config-if)#:", "green"), " Configure ports (int g0/0, ip address, no shutdown)."],
        ],
        "Essential L2 Switch Commands (Switch0)",
        [
            ["Switch> enable -> configure terminal -> ", ("hostname SW_LAB", "blue")],
            ["SW_LAB(config)# interface vlan 1 -> ip address 192.168.10.2 255.255.255.0"],
            ["SW_LAB(config-if)# ", ("no shutdown", "green"), " (Activates remote management SVI!)"],
            ["Note: L2 Switch ports forward frames immediately without IPs!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Always clarify why L2 switches only need an IP on interface vlan 1 for management, not for switching PCs!",
        mark="P3_MODE",
    )
    d.add_cn_code(
        "Complete Cisco IOS Router0 Setup & Verification Script", "IOS CONFIGURATION",
        "router0_basic_config.ios — Cisco Packet Tracer",
        [
            "Router> enable",
            "Router# configure terminal",
            "Router(config)# hostname R1_PPSU",
            "R1_PPSU(config)# enable secret cisco123",
            "R1_PPSU(config)# interface gigabitEthernet 0/0",
            "R1_PPSU(config-if)# ip address 192.168.10.1 255.255.255.0",
            "R1_PPSU(config-if)# no shutdown",
            "R1_PPSU(config-if)# interface gigabitEthernet 0/1",
            "R1_PPSU(config-if)# ip address 192.168.20.1 255.255.255.0",
            "R1_PPSU(config-if)# no shutdown",
            "R1_PPSU(config-if)# end",
            "R1_PPSU# copy running-config startup-config",
        ],
        "Crucial Verification Commands",
        [
            [["Check Switch CAM: ", ("show mac address-table", "blue")]],
            [["Check Router Routes: ", ("show ip route", "green"), " (lists Connected 'C' .10.0 & .20.0!)."]],
            [["Check Interfaces Up: ", ("show ip interface brief", "teal"), " (must read up/up!)."]],
        ],
        "R1_PPSU# show ip route\nC  192.168.10.0/24 is directly connected, GigabitEthernet0/0\nC  192.168.20.0/24 is directly connected, GigabitEthernet0/1\nPC0> ping 192.168.20.20 -> Sent=4, Received=4, Lost=0 (0% loss)!",
        code_pt=10.8,
        notes="The #1 student mistake in Packet Tracer is forgetting 'no shutdown' on Router interfaces (red triangles stay down!).",
        mark="P3_CLI",
    )
    d.add_table_slide(
        "Switch vs Router — Core Functional Differences", "KEY DIFFERENCES",
        [
            ["Dimension", "Network Switch (Layer 2)", "Network Router (Layer 3)"],
            ["Primary Purpose", "Connects devices inside SAME LAN", "Connects MULTIPLE distinct Networks/LANs"],
            ["Decision Table", "MAC Address Table (48-bit Hex)", "IP Routing Table (32/128-bit Prefix)"],
            ["Interface Default State", "All ports UP out-of-the-box", "All ports SHUTDOWN by default (need IP + no shut!)"],
            ["Broadcast Handling", "Floods Broadcasts out all VLAN ports", "BLOCKS Layer 2 Broadcasts cleanly!"],
            ["Switching Speed", "Wire-speed ASIC hardware switching", "Software/TCAM Longest-Prefix Match + TTL check"],
        ],
        [2.35, 4.90, 4.98],
        [("Viva Gold: ", "red"), ("Router ports default to ", "charcoal"), ("shutdown", "red"), (" for security, whereas Switch ports come ", "charcoal"), ("UP plug-and-play!", "green")],
        notes="Ensure every student records all 5 comparison points cleanly in their journal.",
        mark="P3_DIFF",
        font_size=13.5,
    )
    d.add_split(
        "Practical 3 Observations & Viva Questions", "SUMMARY & VIVA",
        "Lab Verification Checklist",
        [
            ["1. Configured ", ("G0/0 (.10.1)", "blue"), " & ", ("G0/1 (.20.1)", "green"), " on Router0 and enabled both via no shutdown."],
            ["2. Confirmed green link triangles & 4/4 ICMP ping replies from PC0 (.10.10) to Server (.20.20)."],
        ],
        "Top Practical 3 Viva Questions",
        [
            ["1. What happens to the FIRST ping packet across a fresh Router? (Drops cleanly while ARP resolves!)."],
            ["2. What does ", ("copy running-config startup-config", "teal"), " prevent? (Losing config in RAM after reboot!)."],
            ["3. Why did PC0 need a Default Gateway IP configured? (To reach subnets outside .10.0/24!)."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 3 and preview Practical 4 IP Addressing & Subnetting.",
        mark="P3_VER",
    )
    d.add_thank_you("PRACTICAL 3 COMPLETE", "Next Lab: Practical 4 — IPv4 Subnetting & IPv6 Addressing")
    d.save()


def build_prac4():
    d = CNDeck("Practical 4", os.path.join(PRAC_SLIDES, "PRAC-04 - IPv4 & IPv6 Addressing - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 4  •  ADDRESSING LAB  •  02 HRS",
        "IPv4 CIDR Subnetting & IPv6 Addressing",
        [("Classful A–C & Private IPs, ", "teal"), ("/26 Subnet Allocation, ", "blue"), ("IPv6 Compression & CLI", "amber")],
        [
            ("IPV4 EXERCISES", "Network ID, Broadcast ID, Usable Range & Classless /26 Split"),
            ("IPV6 EXERCISES", "128-Bit Hex Notation, RFC 5952 Zero Compression & Link-Local"),
            ("VERIFIED PYTHON", "Automated Python ipaddress verification matching Packet Tracer"),
        ],
        "Practical 4 builds fluency in IPv4 subnet planning and IPv6 hex compression for lab & exam problems.",
    )
    d.add_roadmap(
        "Practical 4 Lab Roadmap", "PRACTICAL 4 OUTLINE",
        [
            ("1. IPv4 Classes & Private IPs", "Class A, B, C ranges, RFC 1918 & loopback 127.x.", "P4_CLS"),
            ("2. CIDR /26 Subnetting Diagram", "Splitting 192.168.10.0/24 into 4 clean /26 labs.", "P4_SUB"),
            ("3. Verified Python Subnet Lab", "Live script output checking Net, Hosts & Broadcast.", "P4_PY4"),
            ("4. IPv6 128-Bit Compression", "Rule 1 leading-zero drop + Rule 2 single '::' rule.", "P4_IP6"),
            ("5. Packet Tracer Config & Viva", "Dual-stack interface commands + Viva Q&A.", "P4_VIVA"),
        ],
        "Navigate cleanly between IPv4 CIDR calculations and IPv6 formatting.",
    )
    d.add_diagram_slide(
        "IPv4 Structure, Private Ranges & /26 Subnet Math", "IPV4 CIDR DESIGN",
        svg("cn_m5_ipv4_cidr"),
        [("Subnet Sizing Law: ", "navy"), ("2^h − 2 >= Hosts needed -> For 50 PCs/lab, h=6 (", "charcoal"), ("2^6 − 2 = 62 hosts", "green"), (") -> Mask = /32 − 6 = ", "charcoal"), ("/26 (255.255.255.192)!", "red")],
        notes="Show step-by-step why you subtract 2 (Network ID + Broadcast ID cannot be assigned to host PCs).",
        mark="P4_SUB",
    )
    d.add_cn_code(
        "Verified Python /26 CIDR Lab & Usable Host Ranges", "VERIFIED IPV4 LAB",
        "prac4_cidr_subnetter.py — Executed & Verified",
        [
            "import ipaddress",
            "base = ipaddress.ip_network('192.168.10.0/24')",
            "# Need 4 Dept LANs (CS, IT, Admin, Library) -> Borrow 2 bits (/26):",
            "for i, s in enumerate(base.subnets(new_prefix=26), 1):",
            "    h = list(s.hosts())",
            "    print(f'Sub{i}: Net={s.network_address} Range={h[0]}..{h[-1]} Bcast={s.broadcast_address}')",
        ],
        "Step-by-Step Manual Check",
        [
            [["Block Size = 256 − 192 = ", ("64 IPs per subnet", "blue"), "!"]],
            [["Net IDs increment by 64: ", (".0, .64, .128, .192", "teal"), "."]],
            [["Usable IPs run from ", ("Net+1 to Broadcast−1", "green"), " cleanly."]],
        ],
        VOUT["subnet"],
        code_pt=11.4,
        notes="Every student should compute the 4 subnets on paper first, then match against this Python output!",
        mark="P4_PY4",
    )
    d.add_diagram_slide(
        "IPv6 Format, RFC 5952 Compression & Link-Local", "IPV6 ARCHITECTURE",
        svg("cn_m5_ipv6_arp"),
        [("IPv6 Key Facts: ", "navy"), ("128 bits = ", "charcoal"), ("8 Hex blocks x 4 chars", "blue"), ("; Global Unicast starts ", "charcoal"), ("2001:", "teal"), ("; Link-Local auto-configures as ", "charcoal"), ("FE80::/10!", "green")],
        notes="Explain why IPv6 eliminates NAT — 3.4 x 10^38 unique addresses give every device global IPs!",
        mark="P4_IP6",
    )
    d.add_cn_code(
        "Verified IPv6 RFC 5952 Compression & Cisco Dual-Stack", "VERIFIED IPV6 LAB",
        "prac4_ipv6_dualstack.py + Cisco IOS",
        [
            "import ipaddress",
            "raw = '2001:0db8:0000:0000:0000:ff00:0042:8329'",
            "print(ipaddress.IPv6Address(raw).compressed)",
            "",
            "# Cisco Router Dual-Stack Interface Commands:",
            "# Router(config)# ipv6 unicast-routing",
            "# Router(config-if)# ip address 192.168.10.1 255.255.255.192",
            "# Router(config-if)# ipv6 address 2001:db8:10::1/64",
        ],
        "Mandatory Exam Rules",
        [
            [["Double-colon ", ("::", "red"), " allowed ONLY ONCE per IPv6 address!"]],
            [["Global ", ("ipv6 unicast-routing", "blue"), " must be turned on before routing IPv6."]],
            [["Test reachability via ", ("ping 2001:db8:10::2", "green"), " on PC CLI."]],
        ],
        VOUT["ipv6"],
        code_pt=11.4,
        notes="Remind students NEVER to write :: twice in one IPv6 address.",
        mark="P4_CLS",
    )
    d.add_split(
        "Practical 4 Observations & Viva Questions", "SUMMARY & VIVA",
        "Lab Result Summary",
        [
            ["Partitioned ", ("192.168.10.0/24", "blue"), " into 4 subnets (/26, 62 usable hosts each) with zero overlap."],
            ["Applied RFC 5952 compression rules cleanly & configured dual-stack Router interfaces."],
        ],
        "Top Practical 4 Viva Questions",
        [
            ["1. Which IPv4 addresses are reserved Private RFC 1918? (10.x, 172.16–31.x, 192.168.x)."],
            ["2. What does ", ("127.0.0.1", "amber"), " test? (Local host Loopback NIC stack health!)."],
            ["3. Why did we subtract 2 from 2^6 in subnetting? (Network ID & Broadcast ID reserved!)."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 4 and preview Practical 5 Packet Tracer Topologies.",
        mark="P4_VIVA",
    )
    d.add_thank_you("PRACTICAL 4 COMPLETE", "Next Lab: Practical 5 — Topologies in Cisco Packet Tracer")
    d.save()


def build_prac5():
    d = CNDeck("Practical 5", os.path.join(PRAC_SLIDES, "PRAC-05 - Topologies in Packet Tracer - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 5  •  SIMULATION LAB  •  04 HRS",
        "Network Topologies in Cisco Packet Tracer",
        [("Bus, Star, Ring & Mesh, ", "teal"), ("Dual-LAN Star + Router, ", "blue"), ("Simulation Packet Trace", "amber")],
        [
            ("PACKET TRACER LAB", "Build & Simulate Star, Bus, Ring, Mesh & Hybrid LAN Topologies"),
            ("CABLE SELECTION", "Straight-Through (PC-Switch) vs Crossover (Switch-Switch)"),
            ("LIVE VALIDATION", "Realtime Ping & Simulation-Mode ICMP Envelope Animation"),
        ],
        "Practical 5 builds and animates classic physical/logical topologies inside Cisco Packet Tracer.",
    )
    d.add_roadmap(
        "Practical 5 Lab Roadmap", "PRACTICAL 5 OUTLINE",
        [
            ("1. Physical Topology Designs", "Bus, Star, Ring & Full Mesh trade-offs & formulas.", "P5_THEO"),
            ("2. Dual-LAN Star Lab Setup", "Building Dual-LAN Star + Router0 in Packet Tracer.", "P5_TOPO"),
            ("3. Device Placement & Cabling", "Picking 2960 Switches, 2911 Routers & copper links.", "P5_BLD"),
            ("4. Real-Time vs Simulation Ping", "Inspecting green ICMP PDU packet hops visually.", "P5_SIM"),
            ("5. Failure Testing & Viva Q&A", "Cutting 1 cable in Star vs Mesh + Viva checklist.", "P5_VIVA"),
        ],
        "Jump directly to Packet Tracer build steps or Simulation analysis.",
    )
    d.add_diagram_slide(
        "Topology Blueprints: Bus, Star, Ring & Full Mesh", "TOPOLOGY THEORY",
        svg("cn_m1_topologies"),
        [("Packet Tracer Choice: ", "navy"), ("Star topology via a ", "charcoal"), ("2960-24TT Switch", "teal"), (" is easiest to maintain; ", "charcoal"), ("Full Mesh of 4 Routers", "blue"), (" requires ", "charcoal"), ("4x3/2 = 6 serial/fiber links!", "red")],
        notes="Show students how Mesh scales quadratically while Star stays linear (n cables for n PCs).",
        mark="P5_THEO",
    )
    d.add_diagram_slide(
        "Packet Tracer Practical 5 Topology (Dual-LAN Hybrid)", "SIMULATION LAYOUT",
        svg("cn_p5_packet_tracer_topo"),
        [("Link Color Guide: ", "navy"), ("Red triangle = port shutdown; ", "charcoal"), ("Amber circle = STP listening/learning (~30s); ", "amber"), ("Green triangle = Link Active & Forwarding!", "green")],
        notes="Point out the amber STP dot students always see for 30 seconds after plugging a PC into a Cisco switch.",
        mark="P5_TOPO",
    )
    d.add_split(
        "Packet Tracer Step-by-Step Build Instructions", "PACKET TRACER STEPS",
        "Part A: Star & Mesh Construction",
        [
            ["1. Drop ", ("Switch0 (2960)", "teal"), " + PC0, PC1 -> link with Copper ", ("Straight-Through", "blue"), " cables."],
            ["2. Assign Static IPs inside ", ("Desktop -> IP Config", "green"), " (e.g., 192.168.10.10 /24)."],
            ["3. Repeat for ", ("LAN B (Switch1 + PC2 + Server)", "amber"), " on 192.168.20.0/24; interconnect via Router0."],
        ],
        "Part B: Simulation Mode Packet Trace",
        [
            ["1. Switch bottom-right bar from ", ("Realtime -> Simulation Mode", "blue"), "."],
            ["2. Click ", ("Simple PDU (Closed Envelope)", "amber"), " -> click PC0 then Server0."],
            ["3. Press ", ("Capture / Forward", "green"), " repeatedly to watch ARP + ICMP hop step-by-step!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Using Simulation Mode visually reveals ARP running BEFORE ICMP on the very first ping!",
        mark="P5_BLD",
    )
    d.add_table_slide(
        "Fault-Tolerance Test Results Across Topologies", "TOPOLOGY AUDIT",
        [
            ["Topology Simulated", "Link Failure Impact", "Scalability", "Lab Verdict"],
            ["Bus (Repeater Chain)", "Backbone break kills ENTIRE LAN!", "Poor (Collisions)", "Obsolete; used only in legacy coax"],
            ["Star (Switch0)", "1 cable cut hits ONLY 1 PC; Switch cut = LAN down", "Excellent!", "Modern standard in PPSU Labs"],
            ["Ring (4 Switches + STP)", "Break stops ring unless Dual-Ring backup active", "Moderate", "Needs FDDI / STP redundancy"],
            ["Full Mesh (4 Routers)", "Up to 3 broken links survive via alternate path!", "Expensive O(n^2)", "Used ONLY in Core ISP Backbones"],
        ],
        [2.60, 4.30, 2.15, 3.18],
        [("Failure Test Tip: ", "teal"), ("Use Packet Tracer's ", "charcoal"), ("Delete (X) tool", "red"), (" on 1 cable during lab to prove Mesh reroutes live!", "charcoal")],
        notes="Deleting one link in simulation proves fault tolerance better than any slide alone.",
        mark="P5_SIM",
        font_size=13.3,
    )
    d.add_split(
        "Practical 5 Conclusion & Viva Questions", "SUMMARY & VIVA",
        "Practical Verification Summary",
        [
            ["Simulated Star, Ring, Mesh & Dual-LAN Hybrid topologies with 100% ICMP ping success."],
            ["Observed ARP + ICMP PDU headers across OSI Layers 1–3 cleanly inside Packet Tracer PDU Inspector."],
        ],
        "Top Practical 5 Viva Questions",
        [
            ["1. What is the difference between ", ("Physical vs Logical Topology", "blue"), "? (Cabling vs Packet flow path!)."],
            ["2. Why does a Cisco Switch port stay ", ("Orange/Amber", "amber"), " for 30s? (Spanning Tree Protocol loop check!)."],
            ["3. How many links in a 5-Router Full Mesh? (", ("10 cables", "green"), ")."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 5 and transition into live Packet Capture with Practical 6 Wireshark.",
        mark="P5_VIVA",
    )
    d.add_thank_you("PRACTICAL 5 COMPLETE", "Next Lab: Practical 6 — Monitor Network Traffic with Wireshark")
    d.save()


def build_prac6():
    d = CNDeck("Practical 6", os.path.join(PRAC_SLIDES, "PRAC-06 - Wireshark Traffic Monitor - Slides.pptx"), 7)
    d.add_cover(
        "PRACTICAL 6  •  PACKET CAPTURE  •  02 HRS",
        "Monitor Network Traffic Using Wireshark",
        [("3-Pane Analyzer View, ", "teal"), ("Display vs Capture Filters, ", "blue"), ("OSI Packet Dissection", "amber")],
        [
            ("LIVE CAPTURE LAB", "Sniff Real Wi-Fi / Ethernet NIC Frames Using Npcap / Wireshark"),
            ("FILTER SYNTAX", "ip.addr, icmp, arp, dns, tcp.port == 80 & tcp.flags.syn == 1"),
            ("DEEP INSPECTION", "Decode Ethernet II -> IPv4 -> TCP -> HTTP Plaintext Stream"),
        ],
        "Practical 6 uses Wireshark to inspect real live packets crossing OSI Layers 1 to 7.",
    )
    d.add_roadmap(
        "Practical 6 Lab Roadmap", "PRACTICAL 6 OUTLINE",
        [
            ("1. Packet Sniffing Concepts", "Promiscuous Mode + Npcap driver packet capture.", "P6_CON"),
            ("2. Wireshark 3-Pane Architecture", "Packet List, Packet Details & Raw Hex Bytes panes.", "P6_DIAG"),
            ("3. Essential Display Filters", "Must-know boolean expressions (&&, ||, ==).", "P6_FILT"),
            ("4. Capture Ping & HTTP Lab", "Tracing ICMP Echo & Follow -> TCP Stream!", "P6_CAP"),
            ("5. Security Insights & Viva Q&A", "Why cleartext HTTP/FTP leaks vs TLS HTTPS + Viva.", "P6_VIVA"),
        ],
        "Jump directly to Display Filters or Lab Capture workflow.",
    )
    d.add_split(
        "What Is Wireshark & Capture vs Display Filters", "SNIFFING BASICS",
        "How Wireshark Captures Live Frames",
        [
            [("Promiscuous Mode:", "blue"), " NIC captures ALL Ethernet frames reaching your adapter cleanly (via Npcap/libpcap)."],
            [("Zero Packet Alteration:", "green"), " Passive observer — listens without changing live network speed or routing."],
            ["Color Rules: Green = TCP/HTTP, Light Blue = UDP/DNS, Black/Red = Lost or RST Errors!"],
        ],
        "Capture Filter vs Display Filter (Crucial!)",
        [
            [("Capture Filter (BPF Syntax):", "amber"), " Set BEFORE start (e.g., host 192.168.1.10) — discards unmatched packets permanently."],
            [("Display Filter (Post-Capture):", "teal"), " Applied dynamically on ", ("Green Bar", "green"), " (e.g., tcp.port == 80 && ip.src == 10.0.0.5) — keeps full trace safely!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Students always confuse BPF Capture filters ('port 80') with Display filters ('tcp.port == 80')!",
        mark="P6_CON",
    )
    d.add_diagram_slide(
        "Wireshark 3-Pane Architecture & OSI Decoding", "ANALYZER ARCHITECTURE",
        svg("cn_p6_wireshark_trace"),
        [("Pane Flow: ", "navy"), ("Select a row in ", "charcoal"), ("Pane 1 (Packet List)", "blue"), (" -> expand Frame/Eth/IP/TCP in ", "charcoal"), ("Pane 2 (Details)", "green"), (" -> inspect exact Hex payload in ", "charcoal"), ("Pane 3 (Bytes)!", "amber")],
        notes="Notice how Pane 2 directly matches OSI Bottom-Up: Frame (L1) -> Ethernet II (L2) -> IPv4 (L3) -> TCP (L4) -> HTTP (L7)!",
        mark="P6_DIAG",
    )
    d.add_table_slide(
        "Essential Wireshark Display Filters Reference", "FILTER CHEATSHEET",
        [
            ["Display Filter Expression", "What It Isolates Instantly", "Lab Scenario"],
            ["ip.addr == 192.168.1.10", "All traffic TO or FROM that IP", "Isolate your own laptop or test Server"],
            ["icmp || arp", "Only Ping Echo & ARP broadcasts", "Practical 3 & Practical 7 verification"],
            ["tcp.flags.syn == 1 && tcp.flags.ack == 0", "Initial TCP SYN connection opens", "Count new connections / Detect SYN floods!"],
            ["http.request.method == \"GET\"", "All HTTP page download requests", "Extract visited URLs in plaintext HTTP"],
            ["dns || tls.handshake", "Domain lookups & HTTPS TLS ClientHello", "Observe SNI hostname before encryption!"],
        ],
        [4.15, 4.10, 3.98],
        [("Green vs Red Bar Rule: ", "teal"), ("A ", "charcoal"), ("Green filter bar", "green"), (" means valid syntax; a ", "charcoal"), ("Pink/Red bar", "red"), (" means syntax error (e.g., = instead of ==)!", "charcoal")],
        notes="Point out == (double equals) and && (double ampersand)!",
        mark="P6_FILT",
        font_size=13.3,
    )
    d.add_cn_code(
        "Live Capture Workflow: Follow TCP Stream & Statistics", "LAB WALKTHROUGH",
        "Wireshark Lab Steps — Capture -> Filter -> Decode",
        [
            "# Step 1: Double-click active 'Wi-Fi' or 'Ethernet' sparkline interface",
            "# Step 2: Run 'ping 8.8.8.8' AND browse an HTTP test site (http://example.com)",
            "# Step 3: Click Red Square Stop button -> Apply filter: icmp || http",
            "# Step 4: Expand Ethernet II -> IPv4 -> ICMP -> Note Echo (8) / Reply (0)",
            "# Step 5: Right-click any HTTP packet -> Follow -> TCP Stream!",
            "# Step 6: Open Statistics -> Protocol Hierarchy & Conversations for summary!",
        ],
        "Verified Capture Findings",
        [
            [["ICMP Type 8 = Request; Type 0 = Reply with matching ID."]],
            [["Plaintext ", ("GET / HTTP/1.1", "green"), " visible via Follow TCP Stream!"]],
            [["Encrypted ", ("HTTPS (TLS)", "red"), " scrambles payload into unreadable ciphertext!"]],
        ],
        "Frame 42: 74 bytes | Eth Src=aa:11 -> IPv4 Src=192.168.1.10 Dst=93.184.216.34 | HTTP GET / -> 200 OK!",
        code_pt=11.0,
        notes="Have students test Follow -> TCP Stream on HTTP vs HTTPS to witness encryption live!",
        mark="P6_CAP",
    )
    d.add_split(
        "Practical 6 Conclusion & Viva Questions", "SUMMARY & VIVA",
        "Practical Audit Observations",
        [
            ["Captured live campus Ethernet/Wi-Fi traffic cleanly and filtered ICMP, DNS, ARP & HTTP flows."],
            ["Demonstrated plaintext HTTP visibility vs HTTPS TLS payload protection."],
        ],
        "Top Practical 6 Viva Questions",
        [
            ["1. What is ", ("Promiscuous Mode", "blue"), "? (Allows NIC to pass non-matching MAC frames up to Wireshark!)."],
            ["2. Difference between Capture Filter & Display Filter? (Pre-capture BPF vs Post-capture display!)."],
            ["3. How do you reconstruct a full webpage conversation? (", ("Right-click -> Follow -> TCP Stream", "green"), ")."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 6 and move to Practical 7 ARP MAC Resolution.",
        mark="P6_VIVA",
    )
    d.add_thank_you("PRACTICAL 6 COMPLETE", "Next Lab: Practical 7 — Find MAC Physical Address Using ARP")
    d.save()


def build_prac7():
    d = CNDeck("Practical 7", os.path.join(PRAC_SLIDES, "PRAC-07 - ARP & MAC Resolution - Slides.pptx"), 6)
    d.add_cover(
        "PRACTICAL 7  •  L2–L3 BRIDGE  •  02 HRS",
        "Find Physical MAC Address Using ARP",
        [("Broadcast Request vs Unicast Reply, ", "teal"), ("CLI arp -a Cache Table, ", "blue"), ("Wireshark & Security", "amber")],
        [
            ("CORE PROBLEM", "Router Knows Neighbor IP (L3) Yet Needs 48-Bit MAC (L2) to Frame"),
            ("ARP PROTOCOL", "Who Has 192.168.1.20? Broadcast FF:FF:FF:FF:FF:FF -> Unicast Reply"),
            ("CLI & WIRESHARK", "Windows/Linux 'arp -a', 'arp -d' Flush & Live ARP Frame Analysis"),
        ],
        "Practical 7 resolves IP addresses into hardware MAC addresses via OS CLI and Wireshark.",
    )
    d.add_roadmap(
        "Practical 7 Lab Roadmap", "PRACTICAL 7 OUTLINE",
        [
            ("1. Why IP Needs MAC (Analogy)", "Why a Switch cannot deliver using IP alone.", "P7_WHY"),
            ("2. ARP Request/Reply Diagram", "Broadcast FF:FF..FF Request & Unicast Reply flow.", "P7_DIAG"),
            ("3. CLI Lab: ping + arp -a", "Populating, reading & clearing ARP cache tables.", "P7_CLI"),
            ("4. Dynamic vs Static + Security", "Cache aging, RARP & ARP Spoofing risks + Viva.", "P7_VIVA"),
        ],
        "Jump straight to ARP packet trace or CLI commands.",
    )
    d.add_split(
        "Why Ethernet Needs ARP (Bridging L3 IP to L2 MAC)", "CONCEPT & ANALOGY",
        "The Layer 2 / Layer 3 Addressing Gap",
        [
            ["Apps & Routers talk via ", ("Logical 32-bit IPv4 (192.168.1.20)", "blue"), "."],
            ["Ethernet Switch forwarders ONLY read ", ("48-bit Physical MAC (BB:22...)", "amber"), "."],
            [("ARP Solution:", "green"), " Shouts a local LAN Broadcast asking 'Who owns IP .1.20?' and caches the MAC answer!"],
        ],
        "Packet Header Fields Inside One ARP Message",
        [
            [("Opcode = 1 (Request):", "red"), " Dst Ethernet MAC = ", ("FF:FF:FF:FF:FF:FF (All Hosts!)", "red"), "."],
            [("Opcode = 2 (Reply):", "green"), " Direct ", ("Unicast", "green"), " frame back ONLY to requester MAC!"],
            ["Note: ARP stays strictly inside ", ("1 Subnet", "teal"), " (Routers block Broadcasts!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Explain why remote Google.com pings resolve the Router Gateway's MAC via ARP, NOT Google's MAC!",
        mark="P7_WHY",
    )
    d.add_diagram_slide(
        "ARP Request / Reply Sequence & Verified arp -a Table", "ARP FLOW & CACHE",
        svg("cn_p7_arp_flow"),
        [("Lab Pro Tip: ", "navy"), ("Run ", "charcoal"), ("ping 192.168.1.20", "blue"), (" FIRST so the OS broadcasts an ARP Request, then immediately run ", "charcoal"), ("arp -a", "green"), (" (or filter ", "charcoal"), ("arp", "amber"), (" in Wireshark) to view the live MAC!", "charcoal")],
        notes="Walk across Host A -> Broadcast -> Host B Unicast Reply -> Dynamic vs Static rows on right.",
        mark="P7_DIAG",
    )
    d.add_cn_code(
        "CLI Commands to Populate, View & Clear ARP Cache", "CLI EXECUTION",
        "Windows / Linux Terminal Commands",
        [
            "# 1. Flush existing ARP cache (Run CMD as Admin on Windows):",
            "arp -d *",
            "",
            "# 2. Trigger fresh ARP resolution by pinging gateway / neighbor:",
            "ping 192.168.1.20 -n 2",
            "",
            "# 3. Display resolved IP -> Physical MAC mappings:",
            "arp -a",
            "",
            "# 4. Inspect own PC local NIC Physical Address:",
            "ipconfig /all   # Linux alternative: ip link show | ip neigh show",
        ],
        "ARP Types & Variants",
        [
            [["Dynamic Entry: Learned automatically via ARP; ", ("expires ~2–20 min", "blue"), "."]],
            [["Static Entry: Locked manually via ", ("arp -s", "teal"), " (e.g., 255.255.255.255)."]],
            [["RARP / DHCP: Reverse lookup (MAC -> IP at boot!)."]],
        ],
        "Interface: 192.168.1.10 --- 0x6\n  192.168.1.1       aa-bb-cc-00-01-00     dynamic\n  192.168.1.20      bb-bb-bb-22-22-22     dynamic",
        code_pt=11.0,
        notes="Students can run arp -a right on their own college lab desktop during practical hours.",
        mark="P7_CLI",
    )
    d.add_split(
        "ARP Spoofing Warning, Proxy ARP & Viva Prep", "SECURITY & VIVA",
        "Proxy ARP, Gratuitous ARP & Security",
        [
            [("Gratuitous ARP:", "teal"), " Host announces its own IP at boot to detect IP Conflicts immediately."],
            [("ARP Poisoning (MITM):", "red"), " Attacker sends fake ARP Replies claiming to own Gateway IP — defended via ", ("Dynamic ARP Inspection (DAI)", "green"), "!"],
        ],
        "Top Practical 7 Viva Questions",
        [
            ["1. What MAC address does an ARP Request send to? (", ("FF:FF:FF:FF:FF:FF Broadcast", "red"), ")."],
            ["2. Is an ARP Reply Broadcast or Unicast? (", ("Unicast directly to Sender", "green"), ")."],
            ["3. What replaces ARP in ", ("IPv6 networks", "blue"), "? (", ("Neighbor Discovery Protocol - NDP via ICMPv6", "blue"), ")."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Bonus security link: DHCP Snooping + DAI stops ARP spoofing on enterprise switches.",
        mark="P7_VIVA",
    )
    d.add_thank_you("PRACTICAL 7 COMPLETE", "Next Lab: Practical 8 — Configure RIP v2 Dynamic Routing")
    d.save()


def build_prac8():
    d = CNDeck("Practical 8", os.path.join(PRAC_SLIDES, "PRAC-08 - RIP v2 Dynamic Routing - Slides.pptx"), 6)
    d.add_cover(
        "PRACTICAL 8  •  DYNAMIC ROUTING  •  04 HRS",
        "Configure Routing Information Protocol (RIP v2)",
        [("Distance Vector Bellman-Ford, ", "teal"), ("RIP v1 vs v2 & Loop Guards, ", "blue"), ("Cisco CLI Multi-Router", "amber")],
        [
            ("PROTOCOL PROFILE", "UDP Port 520, Metric = Hop Count (Max 15), AD = 120"),
            ("PACKET TRACER LAB", "3-Router Chain (R1–R2–R3) Connecting 10.0.0.0 to 40.0.0.0"),
            ("LOOP PREVENTION", "Split Horizon, Route Poisoning & Holddown Timers"),
        ],
        "Practical 8 configures classless RIP v2 dynamic routing across three interconnected routers.",
    )
    d.add_roadmap(
        "Practical 8 Lab Roadmap", "PRACTICAL 8 OUTLINE",
        [
            ("1. RIP Protocol Essentials", "Distance Vector, Hop metric <= 15, 30s updates, AD=120.", "P8_ESS"),
            ("2. 3-Router RIP v2 Topology", "R1–R2–R3 serial/ethernet layout & subnet plan.", "P8_DIAG"),
            ("3. Full Cisco IOS RIP v2 Config", "version 2, no auto-summary, network statements.", "P8_CLI"),
            ("4. RIP v1 vs v2 & Viva Prep", "Broadcast vs 224.0.0.9 Multicast + Exam Viva Q&A.", "P8_VIVA"),
        ],
        "Navigate cleanly to the 3-router diagram or CLI configuration.",
    )
    d.add_split(
        "How RIP Works (Distance Vector, Timers & Limits)", "RIP THEORY",
        "Key RIP Protocol Characteristics",
        [
            [("Metric = Hop Count:", "blue"), " Picks path with fewest routers (Max ", ("15 hops", "red"), "; 16 = Infinity / Unreachable!)."],
            [("Administrative Distance:", "amber"), " AD = ", ("120", "amber"), " (less trusted than Static=1 or OSPF=110)."],
            [("Timers:", "teal"), " Periodic broadcast every ", ("30s", "teal"), " (Invalid 180s, Holddown 180s, Flush 240s)."],
        ],
        "Solving Distance Vector Routing Loops",
        [
            [("Split Horizon:", "green"), " Never advertise a route back out the exact interface it was learned from!"],
            [("Route Poisoning:", "red"), " Immediately advertises dead link at Hop = 16 so neighbors drop bad routes fast!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Explain why Hop Count ignores link bandwidth — RIP picks a slow 1-hop link over a fast 2-hop Gigabit path!",
        mark="P8_ESS",
    )
    d.add_diagram_slide(
        "Practical 8 Topology & RIP v2 Loop Prevention", "3-ROUTER TOPOLOGY",
        svg("cn_p8_rip_topo"),
        [("Why ", "navy"), ("no auto-summary", "red"), ("? It stops RIP v2 from merging ", "charcoal"), ("10.1.1.0/24", "blue"), (" back into Class A ", "charcoal"), ("10.0.0.0/8", "teal"), (" across router boundaries!", "charcoal")],
        notes="Always teach version 2 + no auto-summary together as mandatory best practice.",
        mark="P8_DIAG",
    )
    d.add_cn_code(
        "Cisco IOS RIP v2 Configuration (R1, R2 & R3)", "CISCO IOS CLI",
        "ripv2_lab_config.ios — Run on Each Router",
        [
            "# --- On Router R1 ---",
            "R1(config)# router rip",
            "R1(config-router)# version 2",
            "R1(config-router)# no auto-summary",
            "R1(config-router)# network 10.0.0.0",
            "R1(config-router)# network 20.0.0.0",
            "",
            "# --- On Router R2 (Middle) & Router R3 ---",
            "R2(config-router)# version 2 ; no auto-summary ; network 20.0.0.0 ; network 30.0.0.0",
            "R3(config-router)# version 2 ; no auto-summary ; network 30.0.0.0 ; network 40.0.0.0",
        ],
        "Verification Outputs",
        [
            [["Check learned routes: ", ("show ip route", "green"), " -> shows 'R' code!"]],
            [["Trace multicast/timers: ", ("show ip protocols", "blue"), " & debug ip rip."]],
            [["End-to-end test: PC in LAN1 pings LAN3 across 2 hops cleanly."]],
        ],
        "R1# show ip route\nR    30.0.0.0/8 [120/1] via 20.0.0.2, Serial0/0/0\nR    40.0.0.0/8 [120/2] via 20.0.0.2, Serial0/0/0  <-- [AD=120 / Metric=2 Hops!]",
        code_pt=10.8,
        notes="Show students how to read [120/2]: 120 = Administrative Distance, 2 = Hop Count!",
        mark="P8_CLI",
    )
    d.add_split(
        "RIP v1 vs RIP v2 Comparison & Viva Prep", "DIFFS & VIVA",
        "RIP v1 vs RIP v2 Key Differences",
        [
            [("Classless CIDR/VLSM:", "green"), " v1 Classful ONLY (no mask sent) vs v2 sends ", ("Subnet Mask", "green"), "!"],
            [("Destination IP:", "blue"), " v1 Broadcast 255.255.255.255 vs v2 ", ("Multicast 224.0.0.9", "teal"), "."],
            [("Authentication:", "amber"), " v1 None vs v2 Plaintext / MD5 support!"],
        ],
        "Top Practical 8 Viva Questions",
        [
            ["1. What is RIP's maximum hop count? (", ("15 valid hops; 16 = unreachable", "red"), ")."],
            ["2. Which UDP port & Multicast IP does RIP v2 use? (", ("UDP 520 & 224.0.0.9", "blue"), ")."],
            ["3. What does '[120/2]' inside 'show ip route' mean? (AD 120, 2 Hops away!)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 8 and contrast directly against OSPF in Practical 9!",
        mark="P8_VIVA",
    )
    d.add_thank_you("PRACTICAL 8 COMPLETE", "Next Lab: Practical 9 — Configure OSPF Link-State Routing")
    d.save()


def build_prac9():
    d = CNDeck("Practical 9", os.path.join(PRAC_SLIDES, "PRAC-09 - OSPF Link State Routing - Slides.pptx"), 6)
    d.add_cover(
        "PRACTICAL 9  •  LINK STATE ROUTING  •  02 HRS",
        "Configure OSPF Link-State Routing Protocol",
        [("Dijkstra SPF Algorithm, ", "teal"), ("Area 0 & Wildcard Masks, ", "blue"), ("Verified Path Cost = 6", "amber")],
        [
            ("PROTOCOL PROFILE", "IP Protocol 89, AD = 110, Metric = Cost (100 Mbps / Bandwidth)"),
            ("PACKET TRACER LAB", "4-Router Mesh R1–R4 in Area 0 Backbone Running Dijkstra SPF"),
            ("VERIFIED SOLVER", "Python Dijkstra Check Matches Cisco IOS 'show ip route ospf'"),
        ],
        "Practical 9 configures single-area OSPF (Area 0) and verifies shortest-cost path computation.",
    )
    d.add_roadmap(
        "Practical 9 Lab Roadmap", "PRACTICAL 9 OUTLINE",
        [
            ("1. OSPF Mechanics & Cost Math", "Hello/LSA flooding, Area 0, Cost & Wildcard masks.", "P9_CON"),
            ("2. 4-Router OSPF Area 0 Graph", "Visual Dijkstra path R1 -> R2 -> R3 -> R4 (Cost=6).", "P9_DIAG"),
            ("3. Cisco IOS + Verified Python", "Router ospf 1 commands + Python SPF verification.", "P9_CLI"),
            ("4. RIP vs OSPF & Viva Q&A", "Neighbor states (FULL) & exam troubleshooting.", "P9_VIVA"),
        ],
        "Jump cleanly to OSPF Cost formulas, Wildcard masks, or IOS CLI.",
    )
    d.add_split(
        "How OSPF Works (LSA Flooding, Wildcards & Cost)", "OSPF MECHANICS",
        "Why Enterprises Choose OSPF Over RIP",
        [
            [("Metric = Bandwidth Cost:", "green"), " Cost = Reference BW (100 Mbps) / Interface BW -> Fast Fiber (Cost 1) beats slow links!"],
            [("Unlimited Scale & Fast Fix:", "teal"), " Zero 15-hop limit; floods ONLY tiny LSAs on link failure (sub-second convergence!)."],
            [("Administrative Distance:", "blue"), " AD = ", ("110", "blue"), " (beats RIP=120!). Runs inside ", ("Area 0 Backbone", "amber"), "."],
        ],
        "Wildcard Mask Formula (Mandatory for IOS)",
        [
            ["Wildcard = ", ("255.255.255.255 − Subnet Mask", "red"), " (0 = exact match, 255 = ignore)."],
            ["/24 Mask (255.255.255.0) -> Wildcard ", ("0.0.0.255", "blue"), "."],
            ["/30 P2P Link (255.255.255.252) -> Wildcard ", ("0.0.0.3", "green"), "."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Show the Wildcard subtraction shortcut aloud so no student misconfigures network statements.",
        mark="P9_CON",
    )
    d.add_diagram_slide(
        "Practical 9 OSPF Area 0 Graph & Wildcard Reference", "OSPF TOPOLOGY",
        svg("cn_p9_ospf_topo"),
        [("Path Insight: ", "navy"), ("Direct link R1–R4 has no direct wire, while R1–R2–R4 costs 2+7=", "charcoal"), ("9", "red"), (" — so Dijkstra routes ", "charcoal"), ("R1 -> R2 -> R3 -> R4", "green"), (" for Cost 2+1+3=", "charcoal"), ("6!", "green")],
        notes="Point out why 3 hops (R1-R2-R3-R4) beats 2 hops (R1-R2-R4): OSPF optimizes TOTAL COST, not hop count!",
        mark="P9_DIAG",
    )
    d.add_cn_code(
        "Cisco IOS OSPF Config & Verified Dijkstra Output", "VERIFIED OSPF",
        "ospf_area0_config.ios + Python Check",
        [
            "# Cisco IOS (Repeat per router with its connected networks):",
            "R1(config)# router ospf 1",
            "R1(config-router)# router-id 1.1.1.1",
            "R1(config-router)# network 192.168.10.0 0.0.0.255 area 0",
            "R1(config-router)# network 10.0.12.0 0.0.0.3 area 0",
            "",
            "# Lab Verification Commands:",
            "# R1# show ip ospf neighbor   -> Must reach 'FULL/DR' or 'FULL/-'",
            "# R1# show ip route ospf      -> Displays 'O 192.168.40.0/24 [110/6]'",
        ],
        "Dijkstra Shortest Path Trace",
        [
            [["Step 1: R1 picks lowest cost edge R1->R2 (", ("2", "blue"), ")."]],
            [["Step 2: R2 reaches R3 via Cost 1 (", ("total = 3", "teal"), "), beating R1->R3 (5)."]],
            [["Step 3: R3 reaches R4 via Cost 3 (", ("total = 6", "green"), "), beating 2+7=9!"]],
        ],
        VOUT["ospf"],
        code_pt=10.9,
        notes="Exact mathematical match between Python heapq Dijkstra solver and OSPF Area 0 LSA SPF calculation.",
        mark="P9_CLI",
    )
    d.add_split(
        "RIP vs OSPF Summary & Practical 9 Viva Questions", "EXAM & VIVA",
        "Practical 8 (RIP) vs Practical 9 (OSPF)",
        [
            [("Metric & Hop Limit:", "blue"), " RIP = Hop Count (Max 15) vs OSPF = Bandwidth Cost (No limit!)."],
            [("Updates:", "teal"), " RIP dumps entire table every 30s vs OSPF triggers instant ", ("LSA floods", "green"), "."],
            [("Admin Distance:", "amber"), " RIP AD=120 vs OSPF AD=110 (Multicast 224.0.0.5 / .6)."],
        ],
        "Top Practical 9 Viva Questions",
        [
            ["1. What is the Wildcard Mask for /26 (255.255.255.192)? (", ("0.0.0.63", "blue"), ")."],
            ["2. Why must ", ("Area 0", "red"), " exist in multi-area OSPF? (Mandatory central backbone preventing loops!)."],
            ["3. What state proves two OSPF neighbors finished syncing LSDBs? (", ("FULL state", "green"), ")."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Conclude Practical 9 and move outside the Autonomous System to BGP in Practical 10!",
        mark="P9_VIVA",
    )
    d.add_thank_you("PRACTICAL 9 COMPLETE", "Next Lab: Practical 10 — Configure eBGP Inter-AS Routing")
    d.save()


def build_prac10():
    d = CNDeck("Practical 10", os.path.join(PRAC_SLIDES, "PRAC-10 - BGP Inter-AS Routing - Slides.pptx"), 6)
    d.add_cover(
        "PRACTICAL 10  •  INTERNET BACKBONE  •  02 HRS",
        "Configure Border Gateway Protocol (eBGP)",
        [("Autonomous Systems (AS 100 & 200), ", "teal"), ("Path-Vector Policy Routing, ", "blue"), ("Cisco eBGP Lab", "amber")],
        [
            ("PROTOCOL PROFILE", "TCP Port 179, eBGP AD = 20, Path-Vector Loop Avoidance (AS_PATH)"),
            ("PACKET TRACER LAB", "Peer Enterprise AS 100 (R1) <-> Tier-1 ISP AS 200 (R2)"),
            ("VERIFICATION", "show ip bgp summary (Established!) & show ip route bgp ('B')"),
        ],
        "Practical 10 configures external BGP peering between independent Autonomous Systems.",
    )
    d.add_roadmap(
        "Practical 10 Lab Roadmap", "PRACTICAL 10 OUTLINE",
        [
            ("1. IGP vs EGP & BGP Path-Vector", "Why OSPF stops at ISP border & BGP uses TCP/179.", "P10_CON"),
            ("2. eBGP Topology (AS 100 <-> 200)", "Visual Autonomous System peering diagram.", "P10_DIAG"),
            ("3. Cisco IOS eBGP Configuration", "router bgp, neighbor remote-as & exact mask rule!", "P10_CLI"),
            ("4. Verification & Viva Prep", "Diagnosing Established vs Active + Exam Viva Q&A.", "P10_VIVA"),
        ],
        "Jump straight to eBGP commands or AS_PATH rules.",
    )
    d.add_split(
        "Why BGP Runs the Internet (IGP vs EGP + AS_PATH)", "BGP FUNDAMENTALS",
        "Intra-AS (IGP) vs Inter-AS (BGP)",
        [
            [("IGPs (RIP / OSPF):", "blue"), " Optimize lowest hop/cost inside ONE company or campus (", ("1 AS", "blue"), ")."],
            [("EGP (BGP-4):", "green"), " Connects ", ("65,000+ independent Autonomous Systems", "green"), " across the global Internet!"],
            [("Policy First:", "amber"), " Chooses routes by business agreements & AS_PATH length, NOT just speed!"],
        ],
        "Transport, Admin Distance & Loop Prevention",
        [
            [("Transport:", "teal"), " Runs reliably over ", ("TCP Port 179", "teal"), " (manual neighbor command!)."],
            [("AS_PATH Loop Guard:", "red"), " If Router AS 100 sees its OWN '100' inside an incoming AS_PATH -> ", ("Rejects immediately!", "red")],
            [("eBGP vs iBGP AD:", "blue"), " eBGP = ", ("20", "green"), " (Highest dynamic trust!); iBGP = 200."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Contrast RIP (UDP 520), OSPF (IP 89), and BGP (TCP 179).",
        mark="P10_CON",
    )
    d.add_diagram_slide(
        "Practical 10 Inter-Domain Peering (AS 100 <-> AS 200)", "EBGP TOPOLOGY",
        svg("cn_p10_bgp_as"),
        [("Critical BGP Catch: ", "red"), ("Unlike OSPF, BGP ", "charcoal"), ("network", "blue"), (" does NOT turn interfaces on — it ONLY advertises a prefix if that EXACT subnet + mask already exists in ", "charcoal"), ("show ip route!", "green")],
        notes="Students often wonder why BGP fails to advertise 192.168.1.0 without an exact 'mask 255.255.255.0' matching the routing table.",
        mark="P10_DIAG",
    )
    d.add_cn_code(
        "Cisco IOS eBGP Configuration (R1 AS 100 <-> R2 AS 200)", "CISCO IOS CLI",
        "ebgp_peering.ios — Packet Tracer / GNS3",
        [
            "# --- Enterprise Border Router R1 (AS 100) ---",
            "R1(config)# router bgp 100",
            "R1(config-router)# neighbor 200.1.1.2 remote-as 200",
            "R1(config-router)# network 192.168.1.0 mask 255.255.255.0",
            "",
            "# --- ISP Border Router R2 (AS 200) ---",
            "R2(config)# router bgp 200",
            "R2(config-router)# neighbor 200.1.1.1 remote-as 100",
            "R2(config-router)# network 172.16.0.0 mask 255.255.0.0",
        ],
        "Verification Commands",
        [
            [["Check session: ", ("show ip bgp summary", "green"), " -> State/PfxRcd shows integer >= 1 (Established!)."]],
            [["Check BGP table: ", ("show ip bgp", "blue"), " -> '*>' means Best Valid Path."]],
            [["Check Routing: ", ("show ip route bgp", "teal"), " -> displays 'B 172.16.0.0 [20/0]'!"]],
        ],
        "R1# show ip bgp summary\nNeighbor    V    AS    MsgRcvd  MsgSent  State/PfxRcd\n200.1.1.2   4   200       12       12         1  <-- (Numeric count = Established!)\nR1# show ip route -> B 172.16.0.0/16 [20/0] via 200.1.1.2",
        code_pt=10.8,
        notes="Notice in show ip bgp summary: seeing 'Active' or 'Idle' is BAD (means TCP 179 never connected); seeing a NUMBER like '1' means Established!",
        mark="P10_CLI",
    )
    d.add_split(
        "eBGP vs iBGP Summary & Practical 10 Viva Questions", "SUMMARY & VIVA",
        "eBGP vs iBGP Quick Distinction",
        [
            [("eBGP (External):", "red"), " Peers across DIFFERENT AS numbers; default ", ("TTL = 1", "red"), " (directly connected); AD = 20."],
            [("iBGP (Internal):", "blue"), " Peers inside the SAME AS; AD = 200; prevents loops via split-horizon rule."],
        ],
        "Top Practical 10 Viva Questions",
        [
            ["1. Which Transport protocol & port does BGP use? (", ("TCP Port 179", "teal"), ")."],
            ["2. In 'show ip bgp summary', does 'Active' mean working? (", ("NO! Idle/Active = NOT connected; a number >= 0 means Established!", "red"), ")."],
            ["3. How does BGP prevent global AS routing loops? (Rejects any update containing its own AS in ", ("AS_PATH", "green"), ")."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Completes all 3 Dynamic Routing Labs (RIP v2 -> OSPF -> BGP)! Next come Application & Transport Wireshark Labs (11–13).",
        mark="P10_VIVA",
    )
    d.add_thank_you("PRACTICAL 10 COMPLETE", "Next Lab: Practical 11 — DHCP & DNS in Packet Tracer & Wireshark")
    d.save()


def build_prac11():
    d = CNDeck("Practical 11", os.path.join(PRAC_SLIDES, "PRAC-11 - DHCP & DNS Lab - Slides.pptx"), 6)
    d.add_cover(
        "PRACTICAL 11  •  NETWORK SERVICES  •  02 HRS",
        "DHCP & DNS in Packet Tracer & Wireshark",
        [("DHCP 4-Step DORA Cycle, ", "teal"), ("DNS A / CNAME / NS Lookup, ", "blue"), ("Wireshark Capture Lab", "amber")],
        [
            ("DHCP AUTO-IP LAB", "Configure Server Pool & Inspect UDP 67/68 DORA Handshake"),
            ("DNS NAMING LAB", "Configure A Record (ppsu.ac.in -> IP) & Inspect UDP 53"),
            ("VALIDATION", "Windows 'ipconfig /renew' & 'nslookup' + Wireshark Filters"),
        ],
        "Practical 11 configures automated IP leasing (DHCP) and domain resolution (DNS) and verifies both in Wireshark.",
    )
    d.add_roadmap(
        "Practical 11 Lab Roadmap", "PRACTICAL 11 OUTLINE",
        [
            ("1. DHCP DORA & DNS Resolution", "How a brand-new laptop gets IP + resolves domain names.", "P11_DIAG"),
            ("2. Cisco Router / PT DHCP Config", "ip dhcp pool, excluded-address & Server Pool GUI.", "P11_DHCP"),
            ("3. DNS Setup & nslookup Trace", "Creating Resource Records & reading Wireshark frames.", "P11_DNS"),
            ("4. Observations & Viva Q&A", "Exam questions on UDP 67/68 & UDP/TCP 53.", "P11_VIVA"),
        ],
        "Jump straight to DHCP DORA traces or DNS lookup analysis.",
    )
    d.add_diagram_slide(
        "Wireshark DHCP (UDP 67/68) & DNS (UDP 53) Traces", "PROTOCOL TRACES",
        svg("cn_p11_dhcp_ftp_trace"),
        [("Look Left Two Panes: ", "navy"), ("DHCP uses ", "charcoal"), ("Discover -> Offer -> Request -> ACK", "amber"), (" over UDP 67/68; DNS uses ", "charcoal"), ("UDP/53 Query + Response", "blue"), (" containing Resource Record (A/MX) & TTL!", "charcoal")],
        notes="Connect Left 2 panels of cn_p11_dhcp_ftp_trace directly to Practical 11, saving HTTP & FTP on the right for Practical 13!",
        mark="P11_DIAG",
    )
    d.add_cn_code(
        "Cisco IOS DHCP Server Pool & PT DNS Record Lab", "LAB CONFIGURATION",
        "dhcp_dns_lab.ios + CLI Commands",
        [
            "# 1. Reserve Router/Printer IPs BEFORE starting DHCP pool:",
            "R1(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.10",
            "R1(config)# ip dhcp pool PPSU_LAB",
            "R1(dhcp-config)# network 192.168.10.0 255.255.255.0",
            "R1(dhcp-config)# default-router 192.168.10.1",
            "R1(dhcp-config)# dns-server 192.168.10.20",
            "",
            "# 2. On Client PC Command Prompt:",
            "# ipconfig /release  ->  ipconfig /renew   (Watch 'dhcp' filter in Wireshark!)",
            "# nslookup www.ppsu.ac.in                  (Watch 'dns' filter in Wireshark!)",
        ],
        "Packet Tracer Server Setup",
        [
            [["Enable ", ("Services -> DHCP", "amber"), " (Pool start .11, Gateway .1, DNS .20)."]],
            [["Enable ", ("Services -> DNS", "blue"), ": Add 'A' Record ", ("www.ppsu.ac.in -> 192.168.10.20", "green"), "."]],
            [["Verify DHCP bindings via ", ("show ip dhcp binding", "teal"), " on Router!"]],
        ],
        "C:\\> ipconfig -> IPv4: 192.168.10.11 | Mask: 255.255.255.0 | DNS: 192.168.10.20\nC:\\> nslookup www.ppsu.ac.in -> Address: 192.168.10.20 (Query/Resp Verified!)",
        code_pt=10.8,
        notes="Don't forget ip dhcp excluded-address — otherwise DHCP might accidentally lease the Gateway's .1 IP to a student laptop!",
        mark="P11_DHCP",
    )
    d.add_diagram_slide(
        "DNS Hierarchy (Root -> TLD -> Auth) & Record Types", "DNS RESOLUTION",
        svg("cn_m7_http_dns"),
        [("Wireshark DNS Detail: ", "navy"), ("Recursive client sends ", "charcoal"), ("RD=1 flag", "blue"), (" to ISP Resolver; inspect Answer Section for ", "charcoal"), ("Type A (IPv4), AAAA (IPv6), MX (Mail), CNAME (Alias)", "teal"), (" & TTL seconds!", "charcoal")],
        notes="Point out that DNS primarily uses UDP/53 for tiny speed queries, switching to TCP/53 when replies exceed 512B or for zone transfers.",
        mark="P11_DNS",
    )
    d.add_split(
        "Practical 11 Observations & Viva Questions", "SUMMARY & VIVA",
        "Lab Result Verification",
        [
            ["Observed complete 4-frame ", ("DORA Broadcast/Lease", "amber"), " cycle using Wireshark display filter 'dhcp'."],
            ["Resolved local Packet Tracer & live domains via ", ("nslookup", "blue"), " & inspected UDP/53 Query/Answer IDs cleanly."],
        ],
        "Top Practical 11 Viva Questions",
        [
            ["1. Expand DORA & give DHCP UDP ports. (", ("Discover, Offer, Request, ACK | UDP 67 & 68", "amber"), ")."],
            ["2. Why does ", ("DHCP Discover", "red"), " use Src 0.0.0.0 & Dst 255.255.255.255? (Client has NO IP yet!)."],
            ["3. When does DNS switch from UDP/53 to ", ("TCP/53", "green"), "? (Zone transfers AXFR & replies > 512B!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 11 and preview Practical 12 Transport Layer TCP vs UDP analysis.",
        mark="P11_VIVA",
    )
    d.add_thank_you("PRACTICAL 11 COMPLETE", "Next Lab: Practical 12 — Analyze TCP & UDP in Wireshark")
    d.save()


def build_prac12():
    d = CNDeck("Practical 12", os.path.join(PRAC_SLIDES, "PRAC-12 - TCP & UDP Analysis - Slides.pptx"), 6)
    d.add_cover(
        "PRACTICAL 12  •  TRANSPORT TRACE  •  02 HRS",
        "Analyze TCP & UDP via Wireshark & Packet Tracer",
        [("8B UDP vs 20B TCP Headers, ", "teal"), ("Live 3-Way SYN Handshake, ", "blue"), ("FIN Teardown & cwnd", "amber")],
        [
            ("TCP CAPTURE LAB", "Inspect SYN, SYN-ACK, ACK, Seq/ACK Relative Numbers & Window Size"),
            ("UDP CAPTURE LAB", "Inspect Zero-Handshake 8-Byte DNS/TFTP Datagrams in Wireshark"),
            ("CONGESTION GRAPH", "Wireshark Statistics -> TCP Stream Graphs -> Time-Sequence (Stevens)"),
        ],
        "Practical 12 dissects live TCP 3-Way Handshakes, byte-stream Seq/ACK tracking, and stateless UDP datagrams.",
    )
    d.add_roadmap(
        "Practical 12 Lab Roadmap", "PRACTICAL 12 OUTLINE",
        [
            ("1. UDP (8B) vs TCP (20B) Diagram", "Header layout + 3-Way Handshake & 4-Way Close.", "P12_DIAG"),
            ("2. Wireshark TCP vs UDP Capture", "Capturing real SYN/ACK & UDP flows side by side.", "P12_LAB"),
            ("3. Congestion Curve & BDP Math", "Slow Start / AIMD + 65535B Window calculation.", "P12_CONG"),
            ("4. Lab Findings & Viva Q&A", "Relative Seq numbers, Window Scaling & Viva prep.", "P12_VIVA"),
        ],
        "Jump straight to Wireshark TCP Stream graphs or header layouts.",
    )
    d.add_diagram_slide(
        "UDP 8-Byte Header vs TCP 20-Byte 3-Way Handshake", "L4 ARCHITECTURE",
        svg("cn_m6_tcp_udp"),
        [("Wireshark Observation: ", "navy"), ("In Wireshark TCP, ", "charcoal"), ("Relative Sequence Numbers", "blue"), (" display SYN=0 -> Data Seq=1 -> ACK=next byte so students read byte counts effortlessly!", "green")],
        notes="Show students the TCP Flags tree inside Wireshark (SYN=1, ACK=0 -> SYN=1, ACK=1 -> ACK=1).",
        mark="P12_DIAG",
    )
    d.add_cn_code(
        "Wireshark TCP vs UDP Lab & Throughput Check", "WIRESHARK LAB",
        "Wireshark Inspection + BDP Python Check",
        [
            "# 1. Capture TCP 3-Way Handshake -> Apply filter: tcp.port == 80 || tcp.port == 443",
            "#    Observe Packet 1 [SYN], Packet 2 [SYN, ACK], Packet 3 [ACK] (Len=0!)",
            "# 2. Open: Statistics -> TCP Stream Graphs -> Time Sequence (Stevens) / Window Scaling",
            "# 3. Capture UDP Datagram -> Apply filter: udp.port == 53 (DNS)",
            "#    Expand User Datagram Protocol -> Observe EXACTLY 8 Bytes header (Zero SYN/ACK!)",
            "",
            "# Max Throughput at 65535B rwnd, 40ms RTT (Verified):",
            "print(f'Max Mbps = {(65535 * 8) / (0.040 * 1_000_000):.2f} Mbps')",
        ],
        "What to Record in Journal",
        [
            [["Source Port (Ephemeral >49152) vs Dest Port (", ("80 / 443 / 53", "blue"), ")."]],
            [["Calculated Window Size (", ("rwnd", "teal"), ") & Window Scale factor!"]],
            [["4-Way Teardown ", ("[FIN, ACK]", "amber"), " frames closing connection."]],
        ],
        VOUT["aloha_tcp"],
        code_pt=10.8,
        notes="Wireshark's Time-Sequence Graph visually plots TCP congestion ramp-up from a real download!",
        mark="P12_LAB",
    )
    d.add_diagram_slide(
        "TCP Congestion Window (cwnd) Behavior & Loss Recovery", "CONGESTION TRACE",
        svg("cn_m6_tcp_cong"),
        [("Trace Clues: ", "navy"), ("Look for ", "charcoal"), ("[TCP Dup ACK]", "amber"), (" tags in Wireshark -> ", "charcoal"), ("3 Dup ACKs trigger Fast Retransmit", "teal"), (" (halves cwnd), avoiding a harsh Timeout reset to 1 MSS!", "red")],
        notes="Show students how to filter 'tcp.analysis.retransmission || tcp.analysis.duplicate_ack' inside Wireshark.",
        mark="P12_CONG",
    )
    d.add_split(
        "Practical 12 Conclusions & Viva Questions", "SUMMARY & VIVA",
        "Lab Comparison Verdict",
        [
            ["Observed zero-handshake 8B UDP datagrams alongside reliable 20B+ TCP streams with explicit Seq/ACK byte tracking."],
            ["Verified rwnd sliding window scaling & teardown RST/FIN behavior in Wireshark & Packet Tracer."],
        ],
        "Top Practical 12 Viva Questions",
        [
            ["1. What is the Length of TCP [SYN] payload? (", ("0 Bytes", "blue"), ", yet consumes 1 logical sequence number!)."],
            ["2. Why does UDP ONLY have an 8-byte header? (No Seq, ACK, Window, or Flags needed!)."],
            ["3. What causes Wireshark's ", ("[TCP Retransmission]", "red"), " warning? (Unacknowledged segment timeout!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Practical 12 and finish with Practical 13 HTTP & FTP Protocol Analysis!",
        mark="P12_VIVA",
    )
    d.add_thank_you("PRACTICAL 12 COMPLETE", "Final Lab: Practical 13 — Analyze HTTP & FTP in Wireshark")
    d.save()


def build_prac13():
    d = CNDeck("Practical 13", os.path.join(PRAC_SLIDES, "PRAC-13 - HTTP & FTP Analysis - Slides.pptx"), 6)
    d.add_cover(
        "PRACTICAL 13  •  APP CAPTURE LAB  •  02 HRS",
        "Analyze HTTP & FTP via Wireshark & Packet Tracer",
        [("HTTP GET/POST & Status Codes, ", "teal"), ("FTP Dual Ports 21 & 20, ", "blue"), ("Follow TCP Stream Security", "amber")],
        [
            ("HTTP ANALYSIS", "Request Headers, Persistent 1.1 Keep-Alive, Cookies & 200/404 Codes"),
            ("FTP ANALYSIS", "Out-of-Band Control (Port 21) vs File Data Transfer (Port 20/PASV)"),
            ("SECURITY DEMO", "Reading Cleartext Credentials via Wireshark vs HTTPS TLS & SFTP"),
        ],
        "Practical 13 completes the lab manual by capturing and dissecting live HTTP and FTP sessions.",
    )
    d.add_roadmap(
        "Practical 13 Lab Roadmap", "PRACTICAL 13 OUTLINE",
        [
            ("1. HTTP & FTP Wireshark Panes", "Side-by-side HTTP GET/200 & FTP Port 21/20 trace.", "P13_DIAG"),
            ("2. HTTP Web & FTP Dual-Port Lab", "Packet Tracer Browser + FTP client + Wireshark steps.", "P13_LAB"),
            ("3. HTTP vs HTTPS & FTP vs SFTP", "Why plaintext protocols leak passwords + Status codes.", "P13_SEC"),
            ("4. Conclusions & Exam Viva Q&A", "Complete practical synthesis & top Viva answers.", "P13_VIVA"),
        ],
        "Jump straight to HTTP/FTP Wireshark filters or security comparison.",
    )
    d.add_diagram_slide(
        "Wireshark Capture Summary: HTTP (80) & FTP (21 / 20)", "CAPTURE OVERVIEW",
        svg("cn_p11_dhcp_ftp_trace"),
        [("Right Two Panes Focus: ", "navy"), ("HTTP uses ONE socket (", "charcoal"), ("TCP/80", "green"), (") for commands + HTML; FTP splits ", "charcoal"), ("Port 21 Control", "teal"), (" & ", "charcoal"), ("Port 20 / PASV Data!", "blue")],
        notes="Focus student attention on the two right-hand panels (HTTP Trace & FTP Trace) for Practical 13.",
        mark="P13_DIAG",
    )
    d.add_cn_code(
        "Packet Tracer & Wireshark Lab: HTTP GET + FTP Transfer", "LAB WALKTHROUGH",
        "http_ftp_capture_steps.sh — Lab Checklist",
        [
            "# PART A: HTTP Web Analysis (TCP Port 80)",
            "# 1. On PT Server -> Enable HTTP -> Edit index.html -> Open PC Web Browser",
            "# 2. Filter in Wireshark: http",
            "# 3. Inspect Request: 'GET /index.html HTTP/1.1' (Host, User-Agent, Cookie)",
            "# 4. Inspect Reply: 'HTTP/1.1 200 OK' (Content-Type: text/html) -> HTML Body!",
            "",
            "# PART B: FTP Dual-Port Analysis (TCP Ports 21 & 20)",
            "# 1. On PT PC Command Prompt: ftp 192.168.10.20  (login: cisco / cisco)",
            "# 2. Run: 'dir'  then  'get sample.txt'  then  'quit'",
            "# 3. Filter: 'ftp || ftp-data' -> Observe Port 21 (USER/PASS) vs Port 20 (File!)",
        ],
        "Active vs Passive FTP (PASV)",
        [
            [["Active FTP: Server initiates data FROM ", ("Port 20 -> Client", "blue"), " (blocked by NAT firewalls!)."]],
            [["Passive (PASV): Client initiates BOTH Control 21 & Data to Server (", ("Firewall-friendly!", "green"), ")."]],
            [["Right-click FTP Control -> Follow TCP Stream exposes ", ("plain USER/PASS!", "red")]],
        ],
        "FTP Control (21): 220 Service Ready -> USER cisco -> PASS cisco -> 230 Logged in\nFTP Data (20): RETR notes.txt -> Transfers 4096 bytes -> 226 Transfer complete!",
        code_pt=10.8,
        notes="Seeing plain 'PASS cisco' inside Wireshark leaves a lasting security impression on 4th/6th-sem students!",
        mark="P13_LAB",
    )
    d.add_table_slide(
        "HTTP Status Codes & Plaintext vs Encrypted Protocols", "PROTOCOL SECURITY",
        [
            ["Protocol / Code", "TCP Port", "Payload Security", "Key Purpose in Lab"],
            ["HTTP (1.1 Persistent)", "Port 80", "Plaintext (Readable in Wireshark!)", "Fetches web HTML/JSON cleanly; keeps 1 socket open"],
            ["HTTPS (HTTP + TLS)", "Port 443", "AES/TLS Encrypted!", "Protects banking, logins & integrity natively"],
            ["FTP (Out-of-Band)", "21 (Ctrl) + 20", "Cleartext PASS & Files!", "Fast legacy LAN file upload/download (Active/PASV)"],
            ["SFTP (SSH File) / FTPS", "22 / 990", "Fully Encrypted!", "Mandatory secure replacement for public transfers"],
            ["HTTP Codes: 200/301/404/500", "Inside L7 Header", "Status Line of Response", "200 OK | 301 Moved | 404 Not Found | 500 Server Err"],
        ],
        [2.75, 1.85, 3.25, 4.38],
        [("Out-of-Band Meaning: ", "teal"), ("HTTP sends control + HTML ", "charcoal"), ("in-band", "blue"), (" on port 80; FTP sends commands ", "charcoal"), ("out-of-band", "red"), (" on port 21 separately from data!", "charcoal")],
        notes="Contrast in-band HTTP cleanly against out-of-band FTP!",
        mark="P13_SEC",
        font_size=13.2,
    )
    d.add_split(
        "Practical 13 Conclusions & Final Lab Viva Questions", "SUMMARY & VIVA",
        "All 13 Practicals Complete!",
        [
            ["Inspected HTTP Request/Response headers, Persistent Keep-Alive, & FTP dual Control/Data flows cleanly."],
            ["Completed all 13 SECE2240 Practicals spanning Hardware Cabling -> Cisco Routing -> Wireshark App Traces!"],
        ],
        "Top Practical 13 Viva Questions",
        [
            ["1. Why does FTP use TWO TCP ports (21 & 20)? (Dedicated out-of-band Control vs Data file socket!)."],
            ["2. Difference between HTTP ", ("404 vs 500", "red"), "? (404 = Client URL missing; 500 = Server crash!)."],
            ["3. Which secure protocols replace HTTP & FTP? (", ("HTTPS Port 443 & SFTP Port 22", "green"), ")."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Congratulations on completing all 13 Computer Networks Practicals for SECE2240!",
        mark="P13_VIVA",
    )
    d.add_thank_you("ALL 13 PRACTICALS COMPLETE", "SECE2240 – Computer Networks Hardware, Cisco IOS & Wireshark Series")
    d.save()


def main():
    builders = [
        build_prac1, build_prac2, build_prac3, build_prac4, build_prac5,
        build_prac6, build_prac7, build_prac8, build_prac9, build_prac10,
        build_prac11, build_prac12, build_prac13,
    ]
    for fn in builders:
        fn()
    print(f"All {len(builders)} SECE2240 Practical PPTX Decks generated cleanly!")


if __name__ == "__main__":
    main()
