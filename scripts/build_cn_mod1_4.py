"""Build SECE2240 Computer Networks Lecture PPTXs + A4 Notes PDFs for Modules 1 to 4."""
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
    return os.path.join(SVG_DIR, f"{name}.png")


# ==============================================================================
# MODULE 1: INTRODUCTION TO COMPUTER NETWORKS (04 Hrs | 10%)
# ==============================================================================
def build_mod1():
    d = CNDeck(
        "Module 1",
        os.path.join(LEC_SLIDES, "MOD-01 - Introduction - Slides.pptx"),
        14,
    )
    d.add_cover(
        "MODULE 1  •  FOUNDATIONS  •  04 HRS | 10%",
        "Computer Networks & Layered Reference Models",
        [("Topologies & Types, ", "teal"), ("OSI 7-Layer & TCP/IP Suite, ", "blue"), ("Protocols & Standards", "amber")],
        [
            ("COURSE & SYLLABUS", "SECE2240 – Computer Networks (Module 1 | 04 Hrs)"),
            ("REFERENCE STACKS", "ISO OSI 7-Layer Model & Internet TCP/IP Protocol Suite"),
            ("DESIGN CONCEPTS", "Interfaces, Services, Topologies & Network Standards"),
        ],
        "Welcome to Module 1 of SECE2240 Computer Networks covering data communication, topologies, and layered architectures.",
    )
    d.add_roadmap(
        "Module 1 Learning Roadmap", "MODULE 1 OUTLINE",
        [
            ("1. Data Comm & Flow Modes", "5 Components + Simplex, Half & Full Duplex.", "C1_COMM"),
            ("2. Network Types (PAN–WAN)", "Geographical reach, ownership & Internet backbone.", "C1_TYPES"),
            ("3. Network Topologies", "Bus, Star, Ring, Mesh & Hybrid link formulas.", "C1_TOPO"),
            ("4. Protocol Layers & Design", "Interfaces, primitives, reliability & scaling.", "C1_HIER"),
            ("5. OSI 7-Layer vs TCP/IP", "Encapsulation PDUs, addressing & comparison.", "C1_OSI"),
            ("6. Standards & Viva Recap", "IEEE, IETF, ISO, ITU-T & university exam prep.", "C1_STD"),
        ],
        "Click Slide 2 modules to jump smoothly across Module 1 topics.",
    )
    d.add_story_hero_slide(
        "Postal Mail Envelope Analogy (Layered Networking)", "INTUITION FIRST",
        "Why Sending One WhatsApp Message Mirrors International Postal Mail!",
        [
            "When you mail a birthday letter from ", ("Surat to Tokyo", "blue"),
            ", you never fly to Japan yourself! You write the text (", ("Application", "teal"),
            "), seal it in an envelope (", ("Transport", "blue"),
            "), write City/PIN (", ("Network IP", "green"),
            "), hand it to the local courier (", ("Data Link", "amber"),
            "), who loads the truck (", ("Physical Layer", "red"), "). Each layer trusts the layer below cleanly!",
        ],
        [
            ("1. Separation of Duties", [[("Change Wi-Fi to Fiber", "teal"), " without rewriting Chrome or Gmail!"]]),
            ("2. Protocol = Grammar", [[("Syntax, Semantics & Timing", "blue"), " rules keep global hardware compatible."]]),
            ("3. Performance Triad", [[("Bandwidth, Low Latency & Security", "green"), " define network quality."]]),
        ],
        notes="Students understand OSI/TCP-IP modularity instantly when framed as postal delegation!",
        mark="C1_COMM",
    )
    d.add_split(
        "Data Communication Components & Direction Modes", "DATA COMM",
        "5 Core Components of Data Communication",
        [
            [("1. Message:", "blue"), " Actual text, image, video or voice payload."],
            [("2. Sender & Receiver:", "teal"), " PC, smartphone, router or smart sensor."],
            [("3. Transmission Medium:", "amber"), " Copper UTP, optical fiber or Wi-Fi waves."],
            [("4. Protocol:", "red"), " Agreed communication rulebook (TCP, HTTP, 802.11)."],
        ],
        "Three Data Flow Modes (Real Examples)",
        [
            [("Simplex (One-Way Only):", "blue"), " Keyboard -> CPU; TV/Radio broadcast."],
            [("Half-Duplex (Turn-Taking):", "amber"), " Walkie-Talkie — both can send, ", ("NOT at same time", "red"), "!"],
            [("Full-Duplex (Simultaneous):", "green"), " Telephone call & Switched Ethernet (Tx + Rx together!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Give Walkie-Talkie vs Telephone so Half-Duplex vs Full-Duplex never gets confused.",
    )
    d.add_quad_slide(
        "Types of Computer Networks by Size (PAN to WAN)", "NETWORK TYPES",
        [
            ("1. PAN (Personal Area | ~10 m)", [
                ["Connects gadgets around one person cleanly."],
                ["Examples: ", ("Bluetooth earbuds, Smartwatch, USB hotspot", "blue"), "."],
            ]),
            ("2. LAN (Local Area | Room / Campus)", [
                ["Privately owned high-speed network (100 Mbps–10 Gbps)."],
                ["Examples: ", ("PPSU Computer Lab, Office Wi-Fi", "teal"), "."],
            ]),
            ("3. MAN (Metropolitan | ~5–50 km)", [
                ["Spans across an entire city linking campus branches."],
                ["Examples: ", ("City Cable TV broadband, Metro Fiber rings", "amber"), "."],
            ]),
            ("4. WAN & Internet (Global Reach)", [
                ["Connects cities & countries via ISP leased routers & submarine fiber."],
                ["Internet = massive ", ("Network of interconnected Networks", "green"), "!"],
            ]),
        ],
        notes="Contrast private single-building LANs against ISP-routed WANs.",
        mark="C1_TYPES",
    )
    d.add_diagram_slide(
        "Physical Network Topologies & Reliability Tradeoffs", "TOPOLOGIES",
        svg("cn_m1_topologies"),
        [("Reliability Rule: ", "navy"), ("Mesh needs ", "charcoal"), ("n(n−1)/2 cables", "red"), (" (expensive yet indestructible); ", "charcoal"), ("Star topology", "teal"), (" dominates modern LANs for easy troubleshooting!", "charcoal")],
        notes="Point out that Mesh link calculation n(n-1)/2 is a classic 2-mark exam numerical (e.g., 5 devices = 10 links).",
        mark="C1_TOPO",
    )
    d.add_split(
        "Protocol Hierarchies, Interfaces & Service Primitives", "LAYER DESIGN",
        "Layers, Interfaces & Service Types",
        [
            [("Interface:", "blue"), " Clean boundary passing data between Layer N+1 and Layer N on the SAME PC."],
            [("Connection-Oriented:", "green"), " Setup -> Data -> Release (reliable like Phone call / TCP)."],
            [("Connectionless:", "amber"), " Independent packets sent without handshake (fast like Postcard / UDP)."],
            ["Key Primitives: LISTEN, CONNECT, SEND, RECEIVE, DISCONNECT."],
        ],
        "Top 5 Layer Design Issues",
        [
            [("Addressing:", "blue"), " Identify process ports (80), logical hosts (IP) & hardware NICs (MAC)."],
            [("Error Control:", "red"), " Parity/CRC/Hamming fixes noisy links."],
            [("Flow Control:", "teal"), " Stop fast sender from drowning slow receiver buffer."],
            [("Muxing & Routing:", "green"), " Share links cleanly & choose shortest hop paths!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Highlight why every layer implements reliability, flow control, or addressing independently.",
        mark="C1_HIER",
    )
    d.add_diagram_slide(
        "Reference Models: OSI 7 Layers vs TCP/IP Suite", "REFERENCE MODELS",
        svg("cn_m1_osi_tcpip"),
        [("Encapsulation Flow: ", "navy"), ("App Data -> ", "charcoal"), ("Transport Segment (Port)", "teal"), (" -> ", "charcoal"), ("Network Packet (IP)", "green"), (" -> ", "charcoal"), ("DLL Frame (MAC)", "amber"), (" -> Physical Bits!", "red")],
        notes="Mnemonic for OSI 1->7 bottom-up: Please Do Not Throw Sausage Pizza Away.",
        mark="C1_OSI",
    )
    d.add_three_col_slide(
        "Inside the Seven OSI Layers (Bottom to Top)", "OSI DEEP DIVE",
        [
            ("Layers 1 & 2 (Hardware Link)", [
                [("L1 Physical:", "navy"), " Voltages, bits, fiber cables, bit rate & Hubs."],
                [("L2 Data Link:", "amber"), " Hop-to-hop Framing, ", ("MAC addressing", "amber"), ", CRC error check & Switches."],
            ]),
            ("Layers 3 & 4 (End-to-End)", [
                [("L3 Network:", "green"), " Logical ", ("IP addressing", "green"), ", subnetting & multi-hop Packet routing (Routers)."],
                [("L4 Transport:", "teal"), " Process-to-process ", ("Port delivery", "teal"), ", TCP reliability & congestion control."],
            ]),
            ("Layers 5, 6 & 7 (User Software)", [
                [("L5 Session:", "blue"), " Dialog sync checkpoints & session tokens."],
                [("L6 Presentation:", "red"), " Compression, JSON syntax & TLS encryption."],
                [("L7 Application:", "blue"), " Browser HTTP, Email SMTP & DNS apps!"],
            ]),
        ],
        notes="Connect each layer to an actual device or protocol students already know.",
    )
    d.add_table_slide(
        "OSI Reference Model vs TCP/IP Suite Comparison", "EXAM COMPARISON",
        [
            ["Dimension", "OSI 7-Layer Model", "TCP/IP Protocol Suite"],
            ["Layer Count", "7 Strict Layers", "4 Classic Layers (5 in Forouzan update)"],
            ["Origin & Timing", "Model defined FIRST, protocols later (Theoretical)", "Protocols built FIRST, model documented after (Practical)"],
            ["Session & Presentation", "Separate explicit Layers 5 and 6", "Merged cleanly inside Application Layer"],
            ["Transport Reliability", "Connection-oriented at L4; both at L3", "Supports BOTH TCP (reliable) & UDP (fast) cleanly"],
            ["Industry Usage", "Conceptual teaching & troubleshooting vocabulary", "Powers 100% of the global Internet!"],
        ],
        [2.35, 4.95, 4.93],
        [("Exam Gold: ", "teal"), ("Engineers still say '", "charcoal"), ("Layer 2 Switch", "blue"), ("' and '", "charcoal"), ("Layer 3 Router", "green"), ("' using OSI numbers even though the Internet runs TCP/IP!", "charcoal")],
        notes="This 5-point table is a staple 4-mark question in Computer Networks.",
        font_size=13.5,
    )
    d.add_split(
        "Standards Bodies & Module 1 Viva Checklist", "STANDARDS & SUMMARY",
        "Major Global Networking Standards",
        [
            [("ISO:", "blue"), " Published the 7-Layer OSI reference architecture."],
            [("IEEE (802):", "teal"), " Standardized Ethernet (802.3) & Wi-Fi (802.11)."],
            [("IETF:", "green"), " Maintains open Internet RFC specs (HTTP, TCP, IPv6)."],
            [("ITU-T & ICANN:", "amber"), " Telecom/ISDN standards & IP/Domain coordination."],
        ],
        "Top University Exam Questions",
        [
            ["1. Differentiate ", ("OSI vs TCP/IP", "red"), " with neat layered diagram."],
            ["2. Compare ", ("Bus, Star, Ring & Mesh", "blue"), " topologies (n=6 mesh links?)."],
            ["3. Distinguish ", ("Simplex, Half-Duplex & Full-Duplex", "teal"), " modes."],
            ["4. List 5 Network Layer vs DLL design issues."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Summarize standards organizations before starting Module 2 Physical Layer.",
        mark="C1_STD",
    )
    d.add_thank_you("MODULE 1 COMPLETE", "Next Up: Module 2 — Physical Layer (Signals, Media, Muxing & Switching)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 1",
            "title": "Introduction to Computer Networks & Models",
            "subtitle": "SECE2240 CN — Data Comm, PAN/LAN/MAN/WAN, Topologies, OSI 7-Layer & TCP/IP Suite",
            "weightage": "04 Hrs | 10%",
            "sections": [
                {
                    "badge": "Foundations",
                    "title": "Data Communication, Network Types & Topologies",
                    "bullets": [
                        '<span class="kb">5 Comm Components:</span> Message, Sender, Receiver, Medium, Protocol (Syntax + Semantics + Timing).',
                        '<span class="kt">Flow Modes:</span> Simplex (1-way), Half-Duplex (walkie-talkie turn-taking), Full-Duplex (simultaneous phone/switch).',
                        '<span class="kg">Topologies:</span> Bus (backbone), Star (central switch), Ring (token), Full Mesh needing n*(n-1)/2 cables.',
                    ],
                    "analogy": "Writing and posting a letter mirrors layered networks: Writer -> Envelope -> City Pin -> Courier Van -> Highway.",
                    "diagram": svg("cn_m1_topologies"),
                },
                {
                    "badge": "Reference Stacks",
                    "title": "OSI 7-Layer vs TCP/IP Suite, Addressing & Standards",
                    "bullets": [
                        '<span class="kb">PDUs Bottom-Up:</span> Physical (Bits) -> Data Link (Frame + MAC) -> Network (Packet + IP) -> Transport (Segment + Port) -> Application (Data).',
                        '<span class="kt">Standards:</span> IEEE 802.3 Ethernet / 802.11 Wi-Fi; IETF (RFCs); ISO (OSI); ITU-T (Telecom).',
                    ],
                    "diagram": svg("cn_m1_osi_tcpip"),
                },
            ],
            "quiz": [
                ("How many links are needed for a full Mesh topology connecting 6 routers?", "n*(n-1)/2 = 6*5/2 = 15 dedicated point-to-point cables."),
                ("Which TCP/IP layer combines OSI Session and Presentation responsibilities?", "The Application Layer (Layer 5 / top layer of TCP/IP)."),
                ("Which device operates primarily at Layer 2 vs Layer 3?", "Switch works at Layer 2 (MAC Frames); Router works at Layer 3 (IP Packets)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-01 - Introduction Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 2: PHYSICAL LAYER (07 Hrs | 15%)
# ==============================================================================
def build_mod2():
    d = CNDeck(
        "Module 2",
        os.path.join(LEC_SLIDES, "MOD-02 - Physical Layer - Slides.pptx"),
        15,
    )
    d.add_cover(
        "MODULE 2  •  SIGNALS & MEDIA  •  07 HRS | 15%",
        "Physical Layer: Signals, Media & Switching",
        [("Guided/Unguided Media, ", "teal"), ("FDM, TDM & WDM Muxing, ", "blue"), ("ISDN, ATM & Switching", "amber")],
        [
            ("SIGNALING CORE", "Analog vs Digital, Bandwidth, Nyquist/Shannon & Manchester"),
            ("MEDIA & MUXING", "Twisted Pair, Coax, Optical Fiber, FDM, TDM, WDM & CDM"),
            ("SWITCHING MODES", "Circuit vs Datagram vs Virtual Circuit, Async/Sync, ISDN & ATM"),
        ],
        "Module 2 covers Physical Layer transmission physics, line coding, multiplexing, cellular radio, ISDN/ATM, and switching.",
    )
    d.add_roadmap(
        "Module 2 Learning Roadmap", "MODULE 2 OUTLINE",
        [
            ("1. Analog vs Digital & Impair", "Frequency, Bit Rate, Attenuation & Shannon Limit.", "C2_SIG"),
            ("2. Encoding & Modulation", "NRZ, Manchester, Diff Manchester, ASK, FSK & PSK.", "C2_MOD"),
            ("3. Transmission Media", "UTP/STP, Coax, Fiber Optic, Radio & Microwave.", "C2_MED"),
            ("4. Multiplexing (FDM/TDM/WDM)", "Sharing 1 physical highway across N streams.", "C2_MUX"),
            ("5. Async/Sync, Cellular, ISDN", "Start/stop bits, cells, ISDN B+D & 53B ATM.", "C2_NET"),
            ("6. Switching Techniques", "Circuit vs Datagram Packet vs Virtual Circuit.", "C2_SW"),
        ],
        "Click Slide 2 tiles to jump straight to Media, Multiplexing, or Switching topics.",
    )
    d.add_story_hero_slide(
        "Highway Toll Lanes & Flashlights (Physical Layer)", "INTUITION FIRST",
        "Turning Abstract Bits (0110) Into Light Pulses, Voltage Waves & Wi-Fi!",
        [
            "At the bottom of the network stack, routers cannot send concepts — only ", ("physical energy", "red"),
            "! Picture flashing a ", ("flashlight down a dark tunnel", "blue"), " (Optical Fiber), tuning distinct FM radio stations (",
            ("FDM Multiplexing", "teal"), "), or sharing one highway cleanly via ", ("timed toll slots (TDM)", "green"), "!",
        ],
        [
            ("1. Bit Rate vs Baud Rate", [["Bits/sec vs Signal elements/sec (", ("N vs S = N/r", "blue"), ")."]]),
            ("2. Noise Ceiling", [[("Shannon's Law", "red"), " sets absolute physics speed limit on noisy wires."]]),
            ("3. Switching Choices", [["Reserve a dedicated lane (Circuit) vs zip shared envelopes (Packet)!"]]),
        ],
        notes="Connect flashlights cleanly to fiber pulses and FM stations to FDM.",
        mark="C2_SIG",
    )
    d.add_split(
        "Signals, Data Types & Transmission Impairments", "SIGNAL FUNDAMENTALS",
        "Analog vs Digital Signals & Metrics",
        [
            [("Analog Signal:", "blue"), " Continuous wave (T = 1/f; e.g., 85 Hz AC power has T = 1/85 = 11.76 ms)."],
            [("Digital Signal:", "teal"), " Discrete voltage steps representing binary 0 and 1."],
            [("Bandwidth:", "green"), " Frequency range (Hz) or channel max capacity (bps)."],
            [("Bit Rate vs Baud:", "amber"), " Baud = BitRate / BitsPerSignalElement (QAM packs >1 bit/symbol!)."],
        ],
        "3 Signal Impairments & Nyquist / Shannon Laws",
        [
            [("Attenuation:", "red"), " Signal loses strength over distance (measured in dB; fixed by Amplifiers/Repeaters)."],
            [("Distortion & Noise:", "amber"), " Thermal, Crosstalk & Impulse spikes corrupt bits."],
            [("Nyquist (Noiseless):", "blue"), " BitRate = 2 * B * log2(L)."],
            [("Shannon (Noisy):", "green"), " Capacity C = B * log2(1 + SNR) (absolute upper limit!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Show the 85 Hz period worked numerical directly from Module_2.pptx!",
    )
    d.add_split(
        "Line Encoding & Digital-to-Analog Modulation", "ENCODING & MOD",
        "Digital Line Encoding (0/1 to Voltage)",
        [
            [("NRZ-L / NRZ-I:", "blue"), " High/low levels (simple yet loses clock sync on long 0000 runs!)."],
            [("Manchester (Ethernet):", "green"), " Always transitions mid-bit (0 = High->Low, 1 = Low->High) -> ", ("Built-in self-clocking!", "green")],
            [("Diff Manchester:", "teal"), " Transition at start = 0; no transition = 1 (noise immune!)."],
        ],
        "Modulation Techniques (Bits onto Carrier Waves)",
        [
            [("ASK (Amplitude):", "amber"), " Changes wave height (0 vs 1) — sensitive to noise."],
            [("FSK (Frequency):", "blue"), " Shifts frequency pitch for 0 vs 1."],
            [("PSK & QAM:", "teal"), " Shifts Phase angle (BPSK/QPSK) + Amplitude -> powers ", ("4G/5G & Wi-Fi 6!", "green")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Contrast Manchester self-synchronization against plain NRZ clock drift.",
        mark="C2_MOD",
    )
    d.add_diagram_slide(
        "Transmission Media (UTP, Fiber, Radio) & Multiplexing", "MEDIA & MUXING",
        svg("cn_m2_media_mux"),
        [("Multiplexing Summary: ", "navy"), ("FDM assigns private ", "charcoal"), ("Frequency lanes", "blue"), ("; TDM assigns rotating ", "charcoal"), ("Time slots", "green"), ("; ", "charcoal"), ("WDM combines laser colors", "amber"), (" inside 1 optical glass strand!", "charcoal")],
        notes="Walk left (Guided/Unguided Media) then right (FDM, TDM, WDM, CDM).",
        mark="C2_MED",
    )
    d.add_split(
        "Asynchronous vs Synchronous Serial Communication", "ASYNC VS SYNC",
        "Asynchronous Transmission (Start / Stop Bits)",
        [
            ["Sends 1 byte (8 bits) at a time wrapped with ", ("Start Bit 0 + Stop Bit 1", "blue"), "."],
            ["Irregular gaps allowed between bytes (e.g., Keyboard -> PC / UART)."],
            [("Tradeoff:", "red"), " Wastes ~20% bandwidth (2 framing bits per 8 data bits!)."],
        ],
        "Synchronous Transmission (Continuous Blocks)",
        [
            ["Sends uninterrupted multi-byte bit streams locked to a ", ("shared clock", "green"), "."],
            ["No start/stop bits per byte! Uses Frame Sync headers instead."],
            [("Advantage:", "teal"), " Very high efficiency & speed for Ethernet, USB & high-speed WAN trunks."],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Explain why keyboards love Async while Gigabit links require Synchronous framing.",
        mark="C2_MUX",
    )
    d.add_three_col_slide(
        "Wireless, Cellular Radio, ISDN & ATM Networks", "TELECOM & ATM",
        [
            ("Wireless & Cellular Radio", [
                ["Divides cities into hexagonal ", ("Frequency-Reuse Cells", "blue"), " with Base Stations."],
                ["Handoff shifts calls smoothly across cell towers as cars drive."],
                ["Evolution: 2G (GSM) -> 4G LTE -> ", ("5G mmWave", "teal"), "."],
            ]),
            ("ISDN (Digital Phone Network)", [
                ["Replaces analog voice trunks with ", ("end-to-end digital channels", "teal"), "."],
                [("BRI (Home):", "blue"), " 2B (64 kbps) + 1D (16 kbps) = 144 kbps."],
                [("PRI (Office):", "amber"), " 23B/30B + 1D (~1.54 / 2 Mbps)."],
            ]),
            ("ATM (Asynchronous Transfer)", [
                ["High-speed Telecom WAN technology."],
                ["Uses tiny ", ("Fixed 53-Byte Cells (5B Header + 48B Data)", "green"), "!"],
                ["Hardware switches cells with deterministic low jitter!"],
            ]),
        ],
        notes="Highlight why ATM picked tiny fixed 53-byte cells (voice latency compromise between US 64B and EU 32B!).",
        mark="C2_NET",
    )
    d.add_diagram_slide(
        "Switching Techniques & Nyquist / Shannon Laws", "SWITCHING & CAPACITY",
        svg("cn_m2_switching"),
        [("Internet Architecture: ", "navy"), ("Voice PSTN used ", "charcoal"), ("Circuit Switching", "blue"), ("; the modern Internet thrives on ", "charcoal"), ("Datagram Packet Switching", "green"), (" for resilient best-effort link sharing!", "charcoal")],
        notes="Reinforce Circuit vs Datagram vs Virtual Circuit Packet Switching side by side.",
        mark="C2_SW",
    )
    d.add_table_slide(
        "Circuit Switching vs Datagram & Virtual Circuit", "SWITCHING MATRIX",
        [
            ["Dimension", "Circuit Switching", "Packet (Datagram)", "Packet (Virtual Circuit)"],
            ["Dedicated Path?", "Yes (Reserved end-to-end)", "No (Each packet routed live)", "Logical Path (Fixed VC ID)"],
            ["Setup Delay?", "Yes (Connection setup first)", "Zero setup needed!", "Yes (Call setup sets VCI)"],
            ["Packet Ordering", "Always in strict sequence", "Can arrive OUT OF ORDER!", "Always in strict sequence!"],
            ["Idle Link Waste?", "HIGH (silent time wasted)", "ZERO (dynamic sharing!)", "Low (shared multiplexing)"],
            ["Real Example", "Old Landline PSTN calls", "IPv4 / IPv6 Internet", "ATM / MPLS Core Backbones"],
        ],
        [2.25, 3.25, 3.35, 3.38],
        [("Exam Distinction: ", "red"), ("Packet Switching outperforms Circuit Switching for ", "charcoal"), ("bursty computer traffic", "teal"), (" because idle pauses are instantly reused by other flows!", "charcoal")],
        notes="Compare all three switching paradigms clearly for 5-mark theory answers.",
        font_size=13.3,
    )
    d.add_split(
        "Module 2 Solved Bit-Duration Numerical & Viva Check", "NUMERICAL & RECAP",
        "Solved Physical Layer Numericals",
        [
            [("1. Bit Duration (1 Mbps):", "blue"), " Tb = 1 / 10^6 s = ", ("1 microsecond (us)", "blue"), "."],
            [("2. Nyquist (B=3 kHz, L=8):", "teal"), " 2 * 3000 * log2(8) = 18,000 bps."],
            [("3. Shannon (B=3 kHz, SNR=1023):", "green"), " 3000 * log2(1024) = 30,000 bps."],
        ],
        "Top University Exam Questions",
        [
            ["1. Compare ", ("UTP, Coaxial & Optical Fiber", "blue"), " media (why fiber wins!)."],
            ["2. Explain ", ("FDM, TDM & WDM Multiplexing", "teal"), " with neat diagrams."],
            ["3. Distinguish ", ("Circuit Switching vs Packet Switching", "red"), " cleanly."],
            ["4. Explain Manchester encoding, ISDN (2B+D) & ATM 53-byte cells."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Module 2 cleanly before moving up to Layer 2: Data Link Layer!",
    )
    d.add_thank_you("MODULE 2 COMPLETE", "Next Up: Module 3 — Data Link Layer (CRC, Hamming & Sliding Window)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 2",
            "title": "Physical Layer (Signals, Media, Muxing & Switching)",
            "subtitle": "SECE2240 CN — Encoding, Fiber/UTP, FDM/TDM/WDM, ISDN, ATM & Switching",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "Signals & Media",
                    "title": "Signals, Line Encoding, Guided/Unguided Media & Multiplexing",
                    "formula": "Nyquist = 2*B*log2(L)   |   Shannon C = B*log2(1 + SNR)   |   T = 1/f",
                    "bullets": [
                        '<span class="kb">Encoding & Mod:</span> Manchester always transitions mid-bit for self-clocking; ASK/FSK/PSK/QAM map bits onto carrier waves.',
                        '<span class="kt">Optical Fiber:</span> Total internal reflection delivers Tbps bandwidth and 100% EMI immunity.',
                        '<span class="kg">Multiplexing:</span> FDM splits frequency bands; TDM rotates time slots; WDM sends multiple laser wavelengths over 1 fiber.',
                    ],
                    "diagram": svg("cn_m2_media_mux"),
                },
                {
                    "badge": "Switching & Telecom",
                    "title": "Async vs Sync, Cellular, ISDN, ATM & Switching Techniques",
                    "bullets": [
                        '<span class="kb">Async vs Sync:</span> Async wraps every byte with start/stop bits (keyboards); Sync streams unbroken bit blocks cleanly.',
                        '<span class="kt">ISDN & ATM:</span> ISDN BRI uses 2B+D (144 kbps); ATM switches fixed 53-byte cells (5B header + 48B payload).',
                        '<span class="kw">Circuit vs Packet Switching:</span> Circuit reserves dedicated paths (PSTN); Datagram routes packets dynamically (Internet IP).',
                    ],
                    "diagram": svg("cn_m2_switching"),
                },
            ],
            "quiz": [
                ("Calculate Shannon Capacity for B = 4 kHz and SNR = 15.", "C = 4000 * log2(1 + 15) = 4000 * 4 = 16,000 bps (16 kbps)."),
                ("Why does Optical Fiber resist lightning and electromagnetic interference?", "Because it carries photonic light pulses inside glass/plastic rather than electrical electrons on copper."),
                ("What are the exact sizes of ATM Cell Header vs Payload?", "5-Byte Header + 48-Byte Payload = 53-Byte fixed ATM Cell."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-02 - Physical Layer Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 3: DATA LINK LAYER (07 Hrs | 15%)
# ==============================================================================
def build_mod3():
    d = CNDeck(
        "Module 3",
        os.path.join(LEC_SLIDES, "MOD-03 - Data Link Layer - Slides.pptx"),
        15,
    )
    d.add_cover(
        "MODULE 3  •  HOP-TO-HOP  •  07 HRS | 15%",
        "Data Link Layer: Framing, CRC, Hamming & ARQ",
        [("Byte & Bit Stuffing, ", "teal"), ("CRC & Hamming(7,4), ", "blue"), ("Stop-and-Wait, Go-Back-N & Selective Repeat", "amber")],
        [
            ("DLL CORE", "Services to Network Layer, Framing & Flow/Error Design"),
            ("ERROR CONTROL", "Parity, Checksum, CRC Generator Division & Hamming Code"),
            ("SLIDING WINDOW", "Utopia, Stop-and-Wait ARQ, Go-Back-N & Selective Repeat"),
        ],
        "Module 3 turns noisy raw physical bits into error-checked frames across each hop via Framing, CRC, Hamming, and ARQ.",
    )
    d.add_roadmap(
        "Module 3 Learning Roadmap", "MODULE 3 OUTLINE",
        [
            ("1. DLL Design & Services", "3 Network Layer services + reliable hop framing.", "C3_DES"),
            ("2. Framing Methods", "Char Count, Byte Stuffing & Bit Stuffing (01111110).", "C3_FRM"),
            ("3. Error Detection & CRC", "Single/Burst errors, Parity, Checksum & Live CRC.", "C3_CRC"),
            ("4. Hamming Distance & Code", "Minimum distance rules + Verified Hamming(7,4).", "C3_HAM"),
            ("5. Elementary DLL Protocols", "Utopia, Simplex Stop-and-Wait & Noise ARQ.", "C3_SIMP"),
            ("6. Sliding Window ARQ", "Go-Back-N vs Selective Repeat window bounds.", "C3_ARQ"),
        ],
        "Navigate across Framing, CRC/Hamming numericals, and Sliding Window ARQ protocols.",
    )
    d.add_story_hero_slide(
        "Registered Parcel Envelope Analogy (Data Link Layer)", "INTUITION FIRST",
        "Taking Raw Alphabet Streams and Packing Trackable, Tamper-Proof Boxes!",
        [
            "Physical Layer hands you an endless tape of 0101101110... with zero boundaries and occasional lightning flips! ",
            ("Data Link Layer", "teal"), " slices bits into labeled ", ("Frames (Framing)", "blue"),
            ", stamps a tamper-proof ", ("CRC Seal (Error Check)", "red"),
            ", and uses numbered delivery slips (", ("ARQ Sliding Windows", "green"), ") so a fast sender never floods a slow receiver!",
        ],
        [
            ("1. Framing Marks Borders", [["Start/End ", ("Flags 01111110", "blue"), " separate frames cleanly."]]),
            ("2. Detection vs Correction", [[("CRC detects", "amber"), " bad frames; ", ("Hamming fixes", "green"), " bits automatically!"]]),
            ("3. ARQ Recovers Drops", [["Timers + ACKs re-send lost frames automatically."]]),
        ],
        notes="Distinguish error Detection (FEC/CRC + resend) from Forward Error Correction (Hamming) upfront.",
        mark="C3_DES",
    )
    d.add_split(
        "DLL Design Issues & Services Provided to Network Layer", "DLL SERVICES",
        "3 DLL Services Provided to Layer 3",
        [
            [("1. Unacknowledged Connectionless:", "blue"), " Send frames with zero ACKs (Fast Ethernet LANs where errors are rare!)."],
            [("2. Acknowledged Connectionless:", "teal"), " Ack every frame without pre-connection (Wi-Fi 802.11 wireless!)."],
            [("3. Acknowledged Connection-Oriented:", "green"), " Setup link -> numbered ordered delivery -> teardown cleanly."],
        ],
        "4 Core Functions of Data Link Layer",
        [
            [("Framing:", "blue"), " Wraps Layer 3 Packets inside MAC Header + Payload + CRC Trailer."],
            [("Physical Addressing:", "amber"), " Stamps 48-bit hop-to-hop Source/Dest MAC."],
            [("Flow Control:", "teal"), " Paces sender (Sliding Window) to match receiver buffer."],
            [("Error & Access Control:", "red"), " Drops/fixes corrupted frames + coordinates shared links."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Match Unacknowledged -> Wired Ethernet; Acknowledged -> Wireless 802.11!",
    )
    d.add_diagram_slide(
        "Framing Techniques & Worked CRC-4 Generator Division", "FRAMING & CRC",
        svg("cn_m3_framing_err"),
        [("Stuffing Trick: ", "teal"), ("Bit stuffing inserts 0 after ", "charcoal"), ("five 1s (11111 -> 111110)", "blue"), (" so payload data never fakes a 01111110 frame boundary!", "charcoal")],
        notes="Walk left (3 Framing Methods) then right (CRC division of 1101011011 by 10011 giving remainder 1110).",
        mark="C3_FRM",
    )
    d.add_split(
        "Error Detection Methods: Parity, Checksum & CRC Power", "ERROR DETECTION",
        "Single-Bit vs Burst Errors & Simple Checks",
        [
            [("Single-Bit vs Burst Error:", "red"), " 1 bit flipped vs 2+ scattered bits across a burst span."],
            [("Simple Parity Bit:", "blue"), " Catches ALL odd numbers of bit errors (fails on 2-bit swaps!)."],
            [("2D Parity Matrix:", "teal"), " Catches 1/2/3-bit errors via row + column parity."],
            [("Internet Checksum:", "amber"), " 1's complement addition of 16-bit words (fast software check in IP/TCP/UDP!)."],
        ],
        "Why CRC Dominates Ethernet & Storage Hardware",
        [
            ["Models frame bits as polynomial division over GF(2) XOR math."],
            [("Guarantees:", "green"), " Standard CRC-32 catches ALL single, double, odd errors AND ", ("every burst <= 32 bits cleanly!", "green")],
            ["Computed at line-rate Gbps using tiny shift-register hardware gates!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Clarify why IPv4/TCP/UDP use lightweight Checksum while Ethernet uses strong hardware CRC-32.",
        mark="C3_CRC",
    )
    d.add_cn_code(
        "Live Verified CRC Generator & Verifier Script (Python)", "VERIFIED CRC CODE",
        "crc_modulo2.py — Executed & Verified",
        [
            "data, poly = '1101011011', '10011'   # Generator x^4 + x + 1",
            "padded = [int(b) for b in data + '0'*(len(poly)-1)]",
            "div = [int(b) for b in poly]",
            "for i in range(len(data)):",
            "    if padded[i] == 1:",
            "        for j in range(len(div)):",
            "            padded[i + j] ^= div[j]   # Modulo-2 XOR step!",
            "rem = ''.join(map(str, padded[len(data):]))",
            "print(f'CRC={rem} | Codeword={data}{rem}')",
        ],
        "CRC Rules Remembered",
        [
            [["Poly 10011 (len 5) appends ", ("4 zeros", "blue"), " (len-1)."]],
            [["Uses ", ("XOR (^)", "teal"), " — zero borrow or carry needed!"]],
            [["Receiver dividing data+rem gets ", ("0000", "green"), " if error-free."]],
        ],
        VOUT["crc"],
        code_pt=11.6,
        notes="Verify the exact remainder 1110 matches Forouzan & CN slides step by step.",
    )
    d.add_diagram_slide(
        "Hamming(7,4) Correction & ARQ Sliding Windows", "HAMMING & ARQ",
        svg("cn_m3_hamming_arq"),
        [("Hamming Distance Rule: ", "navy"), ("To ", "charcoal"), ("DETECT s errors: d_min >= s + 1", "blue"), ("  |  To ", "charcoal"), ("CORRECT t errors: d_min >= 2t + 1", "red"), (" (so Hamming d_min=3 fixes 1 bit!).", "charcoal")],
        notes="Drill the 2t + 1 Hamming distance formula — almost always appears in objective & 2-mark exam questions!",
        mark="C3_HAM",
    )
    d.add_cn_code(
        "Live Verified Hamming(7,4) Encoder & Error Corrector", "VERIFIED HAMMING",
        "hamming_7_4.py — Executed & Verified",
        [
            "# Data bits placed at non-power-of-2 slots (3, 5, 6, 7):",
            "d3, d5, d6, d7 = 1, 0, 1, 1",
            "p1 = d3 ^ d5 ^ d7   # Parity covers 1,3,5,7",
            "p2 = d3 ^ d6 ^ d7   # Parity covers 2,3,6,7",
            "p4 = d5 ^ d6 ^ d7   # Parity covers 4,5,6,7",
            "code = [p1, p2, d3, p4, d5, d6, d7]   # -> 0110011",
            "",
            "# Simulate noise flipping position 6 -> computes syndrome 110 = 6!",
            "rx = list(code); rx[5] ^= 1",
            "err = ((rx[3]^rx[4]^rx[5]^rx[6])*4 + (rx[1]^rx[2]^rx[5]^rx[6])*2 + (rx[0]^rx[2]^rx[4]^rx[6]))",
        ],
        "Placement & Decoding Rule",
        [
            [["Check equation ", ("2^r >= d + r + 1", "blue"), " -> 2^3 >= 4+3+1."]],
            [["Parity sits at powers of 2: ", ("1, 2, 4, 8...", "red")]],
            [["Syndrome c4c2c1 = 110 pinpoints exact corrupted bit ", ("Pos 6!", "green")]],
        ],
        VOUT["hamming"],
        code_pt=11.2,
        notes="Students can verify bit-by-bit parity XORs manually right beside this clean code.",
    )
    d.add_split(
        "Elementary Protocols: Utopia & Stop-and-Wait ARQ", "DLL PROTOCOLS",
        "Idealized Protocols (No Errors)",
        [
            [("1. Unrestricted Simplex (Utopia):", "blue"), " Infinite speed & error-free channel — never waits! (Theoretical baseline only)."],
            [("2. Simplex Stop-and-Wait:", "teal"), " Adds Flow Control — sender sends 1 frame and waits for dummy ACK so receiver buffer never overflows!"],
        ],
        "3. Stop-and-Wait ARQ (For Noisy Links)",
        [
            ["Adds ", ("1-bit Sequence Numbers (0, 1)", "red"), ", ", ("Retransmission Timer", "amber"), " & ", ("CRC Check", "green"), "."],
            ["Lost Data Frame OR Lost ACK -> timer expires -> sender resends same seq!"],
            [("Duplicate Guard:", "blue"), " Receiver checks sequence bit (0/1) and discards duplicate resend cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Show why Stop-and-Wait ARQ needs 1-bit alternating sequence numbers (0 vs 1) when an ACK gets lost.",
        mark="C3_SIMP",
    )
    d.add_table_slide(
        "Sliding Window Protocols: Stop-Wait, GBN & SR", "ARQ MATRIX",
        [
            ["Parameter", "Stop-and-Wait ARQ", "Go-Back-N ARQ (GBN)", "Selective Repeat ARQ (SR)"],
            ["Sender Window (Ws)", "1 Frame", "2^m − 1 Frames (m = seq bits)", "2^(m−1) Frames (Half range!)"],
            ["Receiver Window (Wr)", "1 Frame", "1 Frame (Strictly In-Order!)", "2^(m−1) Frames (Buffers!)"],
            ["Out-of-Order Packets?", "N/A", "DISCARDED silently!", "BUFFERED safely at receiver!"],
            ["Bandwidth Efficiency", "Low (1/(1+2a))", "High on clean links; drops on error", "HIGHEST! Resends ONLY lost NACK!"],
            ["Link / CPU Complexity", "Minimal", "Simple receiver, 1 timer", "Needs receiver sorting buffer & N timers"],
        ],
        [2.35, 2.55, 3.65, 3.68],
        [("Critical Exam Formula: ", "red"), ("For 3-bit seq (m=3): GBN max window = ", "charcoal"), ("2^3 − 1 = 7", "blue"), ("; Selective Repeat max window = ", "charcoal"), ("2^(3−1) = 4!", "green")],
        notes="Emphasize Piggybacking too: attaching outgoing ACKs onto reverse data frames saves header overhead cleanly!",
        mark="C3_ARQ",
        font_size=13.3,
    )
    d.add_split(
        "Module 3 Key Takeaways & Viva Check", "SUMMARY",
        "Must-Remember DLL Facts",
        [
            [("Framing:", "blue"), " Bit stuffing adds 0 after 11111 cleanly."],
            [("Hamming Distance:", "red"), " 2t + 1 needed to correct t bit flips."],
            [("CRC Check:", "teal"), " 0 remainder on modulo-2 division accepts frame."],
            [("ARQ Windows:", "green"), " GBN Ws = 2^m−1, Wr=1; SR Ws = Wr = 2^(m−1)."],
        ],
        "Top University Exam Questions",
        [
            ["1. Compute ", ("CRC Codeword", "blue"), " for 110010101 with divisor 10101."],
            ["2. Encode/Decode 4-bit data using ", ("Hamming(7,4)", "red"), " single-bit fix."],
            ["3. Compare ", ("Stop-and-Wait, Go-Back-N & Selective Repeat", "teal"), " ARQ."],
            ["4. Explain Byte Stuffing vs Bit Stuffing with 01111110 flags."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Module 3 before diving into Module 4: Medium Access Sublayer (ALOHA, CSMA & Ethernet)!",
    )
    d.add_thank_you("MODULE 3 COMPLETE", "Next Up: Module 4 — Medium Access Sublayer (ALOHA, CSMA/CD & IEEE 802)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 3",
            "title": "Data Link Layer (Framing, Error Control & ARQ)",
            "subtitle": "SECE2240 CN — Framing, Parity, CRC, Hamming(7,4), Stop-and-Wait, GBN & Selective Repeat",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "Framing & CRC",
                    "title": "DLL Services, Stuffing & Cyclic Redundancy Check (CRC)",
                    "bullets": [
                        '<span class="kb">Services:</span> Unacknowledged Connectionless (Ethernet), Acknowledged Connectionless (Wi-Fi 802.11), Connection-Oriented.',
                        '<span class="kt">Framing:</span> Byte stuffing escapes internal FLAG bytes; Bit stuffing inserts 0 after five consecutive 1s.',
                        '<span class="kw">CRC Modulo-2:</span> Append r zeroes (degree of divisor), XOR divide, replace trailing r zeroes with remainder.',
                    ],
                    "diagram": svg("cn_m3_framing_err"),
                    "code": {
                        "title": "Verified CRC-4 Calculation",
                        "body": "Data = 1101011011 | Generator = 10011 (x^4 + x + 1)",
                        "output": VOUT["crc"].replace("\n", "  |  "),
                    },
                },
                {
                    "badge": "Hamming & ARQ",
                    "title": "Hamming(7,4) Correction & Sliding Window Protocols",
                    "formula": "Hamming: 2^r >= d + r + 1   |   Go-Back-N Ws = 2^m - 1, Wr = 1   |   Selective Repeat Ws = Wr = 2^(m-1)",
                    "bullets": [
                        '<span class="kb">Hamming Distance:</span> d_min >= s+1 detects s errors; d_min >= 2t+1 corrects t errors.',
                        '<span class="kt">GBN vs Selective Repeat:</span> GBN drops all out-of-order frames forcing bulk resend; SR buffers cleanly and NACKs only the lost frame.',
                    ],
                    "diagram": svg("cn_m3_hamming_arq"),
                },
            ],
            "quiz": [
                ("Why can Selective Repeat window size NEVER exceed 2^(m-1)?", "If Ws + Wr > 2^m, old sequence numbers wrap around and collide ambiguously with fresh incoming frames."),
                ("Bit stuff the payload 01111110111110.", "Every run of five 1s gains a stuffed 0: 0111110101111100."),
                ("What is Piggybacking?", "Attaching an outgoing ACK inside a reverse-direction data frame to reduce protocol overhead."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-03 - Data Link Layer Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 4: MEDIUM ACCESS SUB LAYER (05 Hrs | 10%)
# ==============================================================================
def build_mod4():
    d = CNDeck(
        "Module 4",
        os.path.join(LEC_SLIDES, "MOD-04 - Medium Access Sub Layer - Slides.pptx"),
        13,
    )
    d.add_cover(
        "MODULE 4  •  SHARED CHANNELS  •  05 HRS | 10%",
        "Medium Access Control (MAC) & IEEE 802 LANs",
        [("ALOHA & CSMA/CD/CA, ", "teal"), ("Bit-Map & Token Passing, ", "blue"), ("Ethernet 802.3, FDDI & Bridges", "amber")],
        [
            ("RANDOM ACCESS", "Pure/Slotted ALOHA, CSMA Persistence, CSMA/CD & CSMA/CA"),
            ("CONTROLLED & TREE", "Bit-Map, Token Passing, Binary Countdown & Tree Walk"),
            ("IEEE 802 LANs", "Ethernet Frame, Bus, Token Ring, DQDB, FDDI & Bridges"),
        ],
        "Module 4 covers how dozens of devices share 1 shared wired or wireless medium without colliding.",
    )
    d.add_roadmap(
        "Module 4 Learning Roadmap", "MODULE 4 OUTLINE",
        [
            ("1. Static vs Dynamic Allocation", "Why TDM wastes bursty LAN bandwidth vs MAC.", "C4_ALLOC"),
            ("2. Pure vs Slotted ALOHA", "18.4% vs 36.8% peak efficiencies & vulnerable time.", "C4_ALOHA"),
            ("3. CSMA, CSMA/CD & CSMA/CA", "Persistence modes, Backoff & Hidden Terminals.", "C4_CSMA"),
            ("4. Collision-Free & Limited", "Bit-Map, Token, Binary Countdown & Tree Walk.", "C4_FREE"),
            ("5. IEEE 802 & LAN Evolution", "802.3 Ethernet, 802.5 Token Ring, DQDB & FDDI.", "C4_IEEE"),
            ("6. Bridges, Switches & Recap", "Learning MAC tables, STP & exam questions.", "C4_BR"),
        ],
        "Jump straight to ALOHA efficiencies, CSMA/CD vs CA, or IEEE 802 LAN specs.",
    )
    d.add_story_hero_slide(
        "Classroom Discussion Rules (Channel Allocation)", "INTUITION FIRST",
        "If 30 Students Shout Into One Microphone Together, Zero Words Survive!",
        [
            "In a shared Wi-Fi classroom or old Ethernet coaxial cable, only ", ("ONE transmitter can speak at a time", "red"),
            ". Giving fixed slots (", ("Static TDM", "blue"), ") wastes 29 seats when only 1 student asks a doubt! So MAC protocols choose between ",
            ("Polite Listen-Before-Talk (CSMA/CD)", "teal"), " or passing a ", ("Talking Token (Token Ring)", "green"), "!",
        ],
        [
            ("1. Random Access", [[("ALOHA / CSMA:", "blue"), " Zero central boss; resolve rare collisions dynamically."]]),
            ("2. Controlled Access", [[("Token / Bit-Map:", "teal"), " Guaranteed zero collisions (deterministic latency)."]]),
            ("3. Switched Ethernet", [[("Modern L2 Switches", "green"), " give every port a private collision-free wire!"]]),
        ],
        notes="Contrast static channel partitioning (great for steady phone voice) against dynamic MAC (great for bursty web packets).",
        mark="C4_ALLOC",
    )
    d.add_diagram_slide(
        "ALOHA Throughput & CSMA/CD vs CSMA/CA Protocols", "RANDOM ACCESS",
        svg("cn_m4_aloha_csma"),
        [("Critical Difference: ", "navy"), ("Wired ", "charcoal"), ("CSMA/CD detects collisions while sending", "blue"), (" (voltage spike); Wireless ", "charcoal"), ("CSMA/CA avoids them beforehand", "amber"), (" using RTS/CTS because radios drown out listening!", "charcoal")],
        notes="Walk left (Pure vs Slotted ALOHA equations) then right (CSMA/CD backoff vs CSMA/CA).",
        mark="C4_ALOHA",
    )
    d.add_split(
        "CSMA Persistence Modes & Wi-Fi Hidden Terminal", "CSMA DETAILS",
        "Three CSMA Carrier-Sense Modes (When Busy/Idle)",
        [
            [("1-Persistent CSMA:", "red"), " Keeps sensing continuously; transmits with ", ("Probability 1.0", "red"), " immediately when idle (greedy -> collisions if 2 waited!)."],
            [("Non-Persistent CSMA:", "green"), " If busy, waits a ", ("random interval", "green"), " before sensing again (fewer collisions, slightly higher delay)."],
            [("p-Persistent (Slotted):", "teal"), " Sends with probability p, defers with 1−p next slot (best balance!)."],
        ],
        "Hidden vs Exposed Terminal Problem (Wireless)",
        [
            [("Hidden Terminal:", "red"), " A & C cannot hear each other over wall, yet BOTH transmit to B -> ", ("Collision at B!", "red"), " Fixed via ", ("RTS / CTS handshake", "green"), "."],
            [("Exposed Terminal:", "amber"), " B wants to send to A while C sends to D -> B hears C and wrongly stays silent even though A & D wouldn't collide!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Hidden Terminal + RTS/CTS is one of the highest-yield wireless MAC concepts.",
        mark="C4_CSMA",
    )
    d.add_cn_code(
        "Verified ALOHA Throughput & Binary Backoff Calc", "VERIFIED MATH",
        "aloha_efficiency.py — Executed & Verified",
        [
            "import math",
            "# Pure ALOHA: G=0.5 frames/T_fr -> S = G * exp(-2G)",
            "s_pure = 0.5 * math.exp(-2 * 0.5) * 100",
            "# Slotted ALOHA: G=1.0 frames/slot -> S = G * exp(-G)",
            "s_slot = 1.0 * math.exp(-1.0) * 100",
            "",
            "# CSMA/CD Minimum Frame Rule: T_fr >= 2 * T_prop",
            "# Distance=2.5km, v=2e8 m/s -> Tp=12.5us -> T_fr >= 25us!",
            "print(f'Pure={s_pure:.2f}% | Slotted={s_slot:.2f}%')",
        ],
        "Key Design Rules",
        [
            [["Pure ALOHA peaks at ", ("18.39%", "red"), "; Slotted hits ", ("36.79%", "green"), "."]],
            [[("Min Frame = 64 Bytes", "blue"), " on 10 Mbps Ethernet ensures collision detect reaches sender!"]],
            [["RTT propagation check ties physics directly into MAC framing."]],
        ],
        VOUT["aloha_tcp"],
        code_pt=11.4,
        notes="Show why IEEE 802.3 picked 64-byte minimum Ethernet frame size (2 * Propagation Delay rule!).",
    )
    d.add_three_col_slide(
        "Collision-Free & Limited-Contention Protocols", "DETERMINISTIC MAC",
        [
            ("Bit-Map & Binary Countdown", [
                [("Bit-Map:", "blue"), " N-bit contention slot reserves turn; zero collisions (high overhead if N huge)."],
                [("Binary Countdown:", "teal"), " Stations OR station IDs bit-by-bit; ", ("highest binary ID wins!", "green")],
            ]),
            ("Token Passing (802.4 / 802.5)", [
                ["Special 3-byte ", ("Token Frame", "amber"), " circulates logically."],
                ["Station captures token -> sends frames -> passes token next."],
                ["Guaranteed bounded wait time (zero collisions!)."],
            ]),
            ("Limited Contention (Tree Walk)", [
                ["Adaptive Tree Walk groups stations into ", ("binary tree leaves", "green"), "."],
                ["Low load = whole tree contends (fast); High load = walks branches cleanly!"],
            ]),
        ],
        notes="Contrast Random Contention (great at low load) vs Collision-Free (great at heavy load) -> Tree Walk bridges both!",
        mark="C4_FREE",
    )
    d.add_diagram_slide(
        "IEEE 802.3 Ethernet Frame & LAN Architectures", "IEEE 802 STANDARDS",
        svg("cn_m4_ieee_lan"),
        [("Frame & Switch Note: ", "navy"), ("Every modern wired LAN runs ", "charcoal"), ("IEEE 802.3 Ethernet", "blue"), (" (64B–1518B frame with ", "charcoal"), ("CRC-32", "red"), ("); L2 Switches learn MAC tables dynamically and run ", "charcoal"), ("STP", "green"), (" to cut loops!", "charcoal")],
        notes="Point out IEEE 802.2 (LLC) + 802.3 (Ethernet MAC) + 802.5 (Token Ring) + 802.11 (Wi-Fi).",
        mark="C4_IEEE",
    )
    d.add_split(
        "LAN Bridges, Switches, FDDI & Modern Wi-Fi", "BRIDGES & TODAY",
        "Transparent Bridges, Switches & STP",
        [
            [("Learning Bridge:", "blue"), " Inspects Source MAC to build forwarding table; floods unknown destinations ONLY once!"],
            [("Spanning Tree (STP 802.1D):", "red"), " Disables redundant physical bridge links into a loop-free tree (stops Broadcast Storms!)."],
            [("Switched Ethernet:", "green"), " Full-duplex star ports completely remove CSMA/CD collisions today!"],
        ],
        "Token Ring, DQDB, FDDI & Modern Speeds",
        [
            [("DQDB (802.6) & FDDI:", "teal"), " Dual-bus / Dual-ring optical fiber MANs (100 Mbps resilient counter-rotating rings!)."],
            [("Modern Ethernet:", "blue"), " Fast (100M) -> Gigabit (1 Gbps) -> 10G / 40G / 100G fiber data centers!"],
            [("Modern Wireless:", "amber"), " Wi-Fi 6/7 (OFDMA) + 5G networks."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Explain why STP (Spanning Tree Protocol) is mandatory whenever two switches have 2 parallel cables!",
        mark="C4_BR",
    )
    d.add_split(
        "Module 4 Key Takeaways & Viva Check", "SUMMARY",
        "Must-Remember MAC Facts",
        [
            [("ALOHA:", "red"), " Pure 18.39% (G=0.5); Slotted 36.79% (G=1.0)."],
            [("CSMA/CD vs CA:", "blue"), " Ethernet listens while sending; Wi-Fi avoids via RTS/CTS."],
            [("Ethernet 802.3:", "teal"), " 48-bit MAC, 46–1500B payload, 4B CRC-32 (Min 64B)."],
            [("Bridges + STP:", "green"), " Isolate Collision Domains + block Broadcast loops."],
        ],
        "Top University Exam Questions",
        [
            ["1. Derive / explain ", ("Pure ALOHA vs Slotted ALOHA", "red"), " peak throughputs."],
            ["2. Explain ", ("CSMA/CD Binary Exponential Backoff", "blue"), " & 64B rule."],
            ["3. Explain Hidden Terminal & CSMA/CA RTS/CTS in Wi-Fi."],
            ["4. Draw ", ("IEEE 802.3 Ethernet Frame", "teal"), " & compare Token Ring, FDDI, DQDB."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Section I cleanly before starting Section II Module 5: Network Layer (20% Weight!).",
    )
    d.add_thank_you("MODULE 4 COMPLETE", "Next Up: Module 5 — Network Layer (IPv4/IPv6, Subnetting, OSPF & BGP)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 4",
            "title": "Medium Access Sublayer (MAC) & IEEE 802 LANs",
            "subtitle": "SECE2240 CN — ALOHA, CSMA/CD, CSMA/CA, Collision-Free, Ethernet 802.3, FDDI & Bridges",
            "weightage": "05 Hrs | 10%",
            "sections": [
                {
                    "badge": "Random Access",
                    "title": "ALOHA, CSMA Persistence, CSMA/CD & CSMA/CA",
                    "formula": "Pure ALOHA Max = 18.39% (G=0.5)  |  Slotted ALOHA Max = 36.79% (G=1.0)  |  CSMA/CD T_fr >= 2*T_prop",
                    "bullets": [
                        '<span class="kb">Persistence:</span> 1-Persistent sends immediately (more collisions); Non-Persistent backs off randomly; p-Persistent balances.',
                        '<span class="kw">CSMA/CD vs CA:</span> Wired Ethernet detects collisions mid-send + Jam Signal; Wireless avoids via IFS + RTS/CTS (solves Hidden Terminal!).',
                    ],
                    "diagram": svg("cn_m4_aloha_csma"),
                },
                {
                    "badge": "IEEE 802 LANs",
                    "title": "Collision-Free MAC, Ethernet Frame, FDDI & Transparent Bridges",
                    "bullets": [
                        '<span class="kb">Collision-Free & Tree:</span> Bit-Map, Token Passing (802.5), Binary Countdown, and Adaptive Tree Walk.',
                        '<span class="kt">Ethernet 802.3 Frame:</span> 8B Preamble+SFD | 6B Dst MAC | 6B Src MAC | 2B Type | 46-1500B Data | 4B CRC-32.',
                        '<span class="kg">Bridges & STP:</span> Dynamically learn MACs into tables and disable redundant loop paths via IEEE 802.1D Spanning Tree.',
                    ],
                    "diagram": svg("cn_m4_ieee_lan"),
                },
            ],
            "quiz": [
                ("Why can wireless 802.11 stations NOT use CSMA/CD?", "Radio transceivers are drowned out by their own outgoing signal strength and Hidden Terminals prevent sensing remote senders."),
                ("Why is IEEE 802.3 Ethernet minimum payload 46 Bytes (64 Bytes total frame)?", "So transmission duration exceeds 2x maximum propagation delay, ensuring the sender stays active long enough to detect a worst-case collision."),
                ("What is the role of Spanning Tree Protocol (STP) in Bridged LANs?", "It eliminates physical switching loops cleanly so broadcast frames (ARP) do not circulate infinitely in a Broadcast Storm."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-04 - Medium Access Sub Layer Notes.pdf"),
        TEMP_DIR,
    )


if __name__ == "__main__":
    build_mod1()
    build_mod2()
    build_mod3()
    build_mod4()
    print("CN Lecture Modules 1-4 PPTXs & A4 Notes PDFs complete!")
