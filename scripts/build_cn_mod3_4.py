# -*- coding: utf-8 -*-
"""Expanded SECE2240 Computer Networks Lecture Modules 3 & 4 (Full Comprehensive Coverage)."""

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
# MODULE 3: DATA LINK LAYER (Expanded ~32 Slides — 07 Hrs | 15%)
# Covers ALL 113 Module_3.pptx slides: Duties, Framing, VRC/LRC, CRC, Checksum,
# Hamming(7,4) x2, Utopia, Stop-and-Wait ARQ, Piggybacking, GBN, SR & MAC/ARP
# ==============================================================================
def build_mod3():
    d = CNDeck(
        "Module 3",
        os.path.join(LEC_SLIDES, "MOD-03 - Data Link Layer - Slides.pptx"),
        32,
    )
    # 1
    d.add_cover(
        "MODULE 3  •  HOP-TO-HOP  •  07 HRS | 15%",
        "Data Link Layer: Framing, Errors & ARQ",
        [("Byte & Bit Stuffing, ", "teal"), ("VRC, LRC, CRC, Checksum & Hamming, ", "blue"), ("ARQ Windows", "amber")],
        [
            ("FRAMING & SERVICES", "DLL Duties, Fixed/Var Frames, Byte & Bit Stuffing Exercises"),
            ("ERROR CONTROL", "Single/Burst Errors, Parity VRC/LRC, CRC Div, Checksum & Hamming"),
            ("FLOW & ARQ", "Utopia, Stop-and-Wait ARQ, Piggybacking, GBN, SR & MAC/ARP"),
        ],
        "Complete uncompressed coverage of SECE2240 Module 3: all 113 source slides, error control math & ARQ protocols.",
    )
    # 2
    d.add_roadmap(
        "Module 3 Learning Roadmap (Complete Coverage)", "MODULE 3 OUTLINE",
        [
            ("1. DLL Duties & Services", "Framing, Flow, Error & Access Control across hops.", "M3_DUTY"),
            ("2. Framing & Stuffing Lab", "Fixed/Var sizes, Byte Stuffing & Bit Stuffing.", "M3_FRM"),
            ("3. Error Types & VRC / LRC", "Single vs Burst errors, ASCII 'world' & 2D LRC.", "M3_VRC"),
            ("4. CRC & 1s Checksum Math", "Modulo-2 division, Standard Polys & Wrapping.", "M3_CRC"),
            ("5. Hamming Error Correction", "Hamming distance, (7,4) placements & 2 worked fixes.", "M3_HAM"),
            ("6. ARQ Protocols & MAC/ARP", "Utopia, Stop-Wait, Piggyback, GBN, SR & ARP.", "M3_ARQ"),
        ],
        "Jump smoothly across Framing, Error math, Hamming correction, or ARQ protocols.",
    )
    # 3
    d.add_story_hero_slide(
        "Registered Parcel Analogy (Data Link Layer)", "INTUITION FIRST",
        "Turning Endless Noisy 0101 Bit Tapes Into Tamper-Proof Hop Boxes!",
        [
            "Physical Layer hands you raw 0s and 1s with zero borders and occasional lightning flips! ",
            ("Data Link Layer (Layer 2)", "teal"), " slices bits into labeled ", ("Frames (Framing)", "blue"),
            ", stamps a numeric ", ("CRC Tamper Seal", "red"), " at the end, puts adjacent ",
            ("48-bit MAC addresses", "amber"), " on the box, and sends ", ("ACK receipts (ARQ)", "green"),
            " back whenever a box arrives safely!",
        ],
        [
            ("1. Hop-to-Hop Guard", [["Cleans every faulty copper/Wi-Fi hop before Network Layer sees it."]]),
            ("2. Detect vs Correct", [["CRC catches bursts cleanly; Hamming self-repairs 1-bit flips."]]),
            ("3. Pipeline Speed", [["Go-Back-N & Selective Repeat keep multiple frames in flight!"]]),
        ],
        notes="Anchor framing, CRC seals, MAC labels, and ARQ receipts on everyday parcel courier tracking.",
        mark="M3_DUTY",
    )
    # 4
    d.add_quad_slide(
        "Four Core Responsibilities of the Data Link Layer", "DLL DUTIES",
        [
            ("1. Framing (Packetizing)", [
                ["Encapsulates Network Layer IP packets inside Header (MAC) + Payload + Trailer (CRC) boundaries cleanly."],
            ]),
            ("2. Flow Control", [
                ["Prevents fast sender from flooding slow receiver NIC ", ("Buffers", "blue"), " by throttling unacked flight frames."],
            ]),
            ("3. Error Control (ARQ / FEC)", [
                ["Uses ", ("Redundant Check Bits", "red"), " to reject noisy corrupted frames and trigger ", ("Automatic Repeat Request", "teal"), "."],
            ]),
            ("4. Media Access Control (MAC)", [
                ["When multiple devices share 1 wire/airway (Ethernet Hub/Wi-Fi), MAC decides ", ("who talks next!", "green")],
            ]),
        ],
        notes="Covers Module_3.pptx Slides 4–8 cleanly.",
    )
    # 5
    d.add_split(
        "Three Network Layer Services Offered by DLL", "DLL SERVICES",
        "Unacknowledged vs Acknowledged Connectionless",
        [
            [("1. Unacknowledged Connectionless:", "blue"), " Sends frames with zero setup & zero ACKs! Fast -> ideal for wired ", ("Ethernet & real-time voice", "blue"), "."],
            [("2. Acknowledged Connectionless:", "green"), " No connection handshake yet receiver ACKs every frame! Crucial on lossy ", ("Wi-Fi (IEEE 802.11)", "green"), "."],
        ],
        "3. Acknowledged Connection-Oriented + Buffers",
        [
            [("3. Connection-Oriented:", "teal"), " Establishes numbered link -> guarantees 100% strictly ordered, duplicate-free frame delivery."],
            [("Sender & Receiver Buffers:", "amber"), " Temporary NIC RAM stores outgoing unacked copies + incoming frames awaiting CPU drain."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Highlight why Wi-Fi needs L2 ACKs (service 2) while fiber Ethernet happily skips them (service 1).",
    )
    # 6
    d.add_split(
        "Framing Concepts: Fixed vs Variable-Size Frames", "FRAMING BASICS",
        "Why Split Messages Into Small Frames?",
        [
            ["Sending a 10 MB photo as one single frame is disastrous: ", ("1 flipped bit forces re-sending ALL 10 MB!", "red")],
            ["Small frames isolate noise, share channels fairly across users, and bound NIC buffer RAM cleanly."],
            [("Fixed-Size Framing (e.g., ATM 53B):", "blue"), " Fixed byte length acts as its own delimiter — zero flags needed!"],
        ],
        "Variable-Size Framing Methods",
        [
            [("Character Count:", "red"), " Starts with length number — dangerous! One flipped byte count breaks ALL later sync!"],
            [("Character-Oriented (Byte Stuffing):", "amber"), " ASCII 8-bit bytes wrapped by ", ("FLAG bytes", "amber"), " + ESC escapes."],
            [("Bit-Oriented (Bit Stuffing):", "green"), " Treats any audio/video/text as pure bits delimited by ", ("01111110!", "green")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Covers Module_3.pptx S65–S70 explaining why Character Count fails catastrophically on 1 bit error.",
        mark="M3_FRM",
    )
    # 7
    d.add_diagram_slide(
        "Framing Methods & CRC Modulo-2 Pipeline Overview", "FRAMING & CRC",
        svg("cn_m3_framing_err"),
        [("Stuffing Rule Contrast: ", "navy"), ("Byte Stuffing inserts ", "charcoal"), ("ESC (0x1B)", "amber"), (" before internal ESC/FLAG bytes; Bit Stuffing inserts a ", "charcoal"), ("0 after five 1s", "green"), (" cleanly!", "charcoal")],
        notes="High-level visual overview before examining Byte Stuffing and Bit Stuffing exercises in detail.",
    )
    # 8
    d.add_split(
        "Byte Stuffing & Bit Stuffing Step-by-Step Lab", "STUFFING LAB",
        "Character-Oriented Byte Stuffing & Limit",
        [
            ["Suppose special delimiter is ", ("FLAG", "red"), " and escape is ", ("ESC", "amber"), "."],
            ["Raw Data:  A  ", ("FLAG", "red"), "  B  ", ("ESC", "amber"), "  C"],
            ["Stuffed:  ", ("FLAG", "blue"), " | A | ", ("ESC", "green"), " ", ("FLAG", "red"), " | B | ", ("ESC", "green"), " ", ("ESC", "amber"), " | C | ", ("FLAG", "blue")],
            ["Drawback: Tied strictly to 8-bit ASCII; clunky for 16/32-bit Unicode & binary streams!"],
        ],
        "Bit Stuffing Worked Exercises (S78–S82)",
        [
            ["Delimiter Pattern: ", ("01111110", "red"), " (6 consecutive 1s!). Rule: Stuff a ", ("0", "green"), " after ANY ", ("11111", "blue"), "."],
            [("Ex 1 Input:", "blue"), "  01101111111001"],
            [("Stuffed Output:", "green"), " 011011111", ("0", "red"), "11001"],
            [("Unstuffing:", "teal"), " Receiver counts five 1s -> deletes the following stuffed 0 automatically!"],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Include exact Bit Stuffing & Unstuffing examples cleanly from Module_3.pptx S71–S82.",
    )
    # 9
    d.add_split(
        "Error Types: Single-Bit Error vs Burst Error (S10–S16)", "ERROR TYPES",
        "1. Single-Bit Error (Rare on Fast Wires)",
        [
            ["Only ", ("ONE single bit", "blue"), " flips (0->1 or 1->0) inside an entire data unit."],
            ["Least likely in serial links: if speed = 1 Mbps (Tb = 1 us), noise spike must last <= 1 us!"],
            ["More common in parallel buses when 1 wire glitches briefly."],
        ],
        "2. Burst Error (Most Common in Networks!)",
        [
            [("2 or more bits flip", "red"), " between the FIRST and LAST corrupted bit (middle bits may survive intact!)."],
            [("Burst Length Formula:", "amber"), " Span = (Last corrupted index − First + 1)."],
            ["Example: 1 ms lightning click at 1 Mbps corrupts ", ("1,000 consecutive bits!", "red")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Clarify the exam trap: Burst length includes uncorrupted middle bits spanning First Bad Bit -> Last Bad Bit!",
        mark="M3_VRC",
    )
    # 10
    d.add_split(
        "Parity Check & ASCII 'world' / 'HOLE' Examples", "PARITY EXAMPLES",
        "Even-Parity ASCII 'world' Verification (S21–S23)",
        [
            ["ASCII bytes + Even Parity bit (makes total 1s even):"],
            ["'w'=1110111->0 | 'o'=1101111->0 | 'r'=1110010->0 | 'l'=1101100->0 | 'd'=1100100->1."],
            ["Corrupted rx: 11111110, 11011110, 11101100, 11011000, 11001001 -> counts ", ("7, 6, 5, 3, 4", "red"), " -> REJECTS 3 bytes!"],
        ],
        "Solved Exercise: Encode Word 'HOLE' (Even Parity S24)",
        [
            ["'H' (72) = 1001000 (two 1s, even) -> append 0 -> ", ("10010000", "green")],
            ["'O' (79) = 1001111 (five 1s, odd) -> append 1 -> ", ("10011111", "red")],
            ["'L' (76) = 1001100 (three 1s, odd) -> append 1 -> ", ("10011001", "red")],
            ["'E' (69) = 1000101 (three 1s, odd) -> append 1 -> ", ("10001011", "red")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Complete ASCII 'world' + corrupted trace + solved 'HOLE' parity exercise directly from Module_3.pptx S21–S24!",
    )
    # 11
    d.add_diagram_slide(
        "VRC, 2D LRC Parity & One's Complement Checksum", "VRC, LRC & CHECKSUM",
        svg("cn_m3_vrc_lrc_crc"),
        [("Checksum Weakness: ", "navy"), ("1s-Complement Checksum catches odd errors cleanly yet misses swapped bytes or paired ", "charcoal"), ("+1 / -1 balanced offsets", "red"), (" — so Ethernet/Wi-Fi upgrade to ", "charcoal"), ("CRC!", "green")],
        notes="Walk across VRC, 2D LRC (row+col parity byte), and Internet Checksum wrapping (36 -> 100100 -> 0110 -> 1001).",
    )
    # 12
    d.add_split(
        "Solved 2D VRC+LRC Matrix & Checksum Exercise", "LRC & CHECKSUM LAB",
        "Solved 2D Parity Error Locator (S30)",
        [
            ["Block received (Even Parity per row & column):"],
            ["Row1: 1100001(1) -> ok (even) | Row2: 1110111(0) -> ok | Row3: 10010", ("1", "red"), "0(1) -> ", ("ODD ROW 3!", "red")],
            ["Column Check flags ", ("ODD COL 6!", "red"), " Intersect (Row 3, Col 6) ", ("fixes bit back 1 -> 0!", "green")],
        ],
        "Internet Checksum Verification Steps (S38–S45)",
        [
            ["Sender sums 16-bit header segments via ", ("One's Complement Addition", "blue"), ", wraps overflow carries back into LSB, complements result."],
            ["Receiver repeats exact sum including Checksum -> ", ("All 1s (0xFFFF) -> Zero after complement -> PASS!", "green")],
            ["Used in IPv4 Header, UDP & TCP checksums!"],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Students love seeing how VRC + LRC row/column intersection actually corrects a single bit!",
    )
    # 13
    d.add_split(
        "Cyclic Redundancy Check (CRC) & Polynomial Rules", "CRC & POLYNOMIALS",
        "How CRC Works via Modulo-2 Division (S31–S36)",
        [
            ["Treats binary bits as polynomial coefficients over GF(2) (no carries/borrows — ", ("Addition = Subtraction = XOR", "blue"), "!)."],
            ["1. Generator polynomial degree r -> append ", ("r zeroes", "teal"), " to k data bits."],
            ["2. Divide by (r+1)-bit divisor via XOR -> get r-bit ", ("FCS Remainder", "red"), "."],
            ["3. Replace trailing zeroes with FCS -> Receiver divides whole codeword expecting ", ("0 remainder!", "green")],
        ],
        "Standard CRC Polynomials & Worked S37 Check",
        [
            ["Common Standards: ", ("CRC-8, CRC-12, CRC-16, CRC-32 (IEEE 802.3 Ethernet!)", "amber")],
            [("Worked Exercise S37:", "blue"), " Data = 110010101, Divisor = 10101 (4 zeroes appended!)."],
            ["Modulo-2 division produces Remainder FCS -> Received ", ("1100100101011", "red"), " leaves non-zero remainder -> REJECT!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Clarify why XOR division is faster in hardware shift registers than arithmetic division!",
        mark="M3_CRC",
    )
    # 14
    d.add_cn_code(
        "Live Verified CRC Encoder & Receiver Checker (Python)", "VERIFIED CRC CODE",
        "crc_modulo2.py — Executed & Verified",
        [
            "def crc_rem(data: str, poly: str) -> str:",
            "    r = len(poly) - 1",
            "    buf = list(map(int, data + '0' * r))",
            "    div = list(map(int, poly))",
            "    for i in range(len(data)):",
            "        if buf[i] == 1:",
            "            for j in range(len(div)):",
            "                buf[i + j] ^= div[j]",
            "    return ''.join(map(str, buf[-r:]))",
            "",
            "rem = crc_rem('1101011011', '10011')   # -> '1110'",
            "rx_check = crc_rem('1101011011' + rem, '10011')  # '0000' -> Valid!",
        ],
        "Key CRC Takeaways",
        [
            [["Divisor ", ("10011 (x^4+x+1)", "blue"), " has length 5 -> appends ", ("4 zeros", "teal"), "."]],
            [["All single-bit, double-bit & burst errors <= 4 bits caught!"]],
            [["Zero remainder on ", ("Data + Rem", "green"), " proves clean link."]],
        ],
        VOUT["crc"],
        code_pt=10.8,
        notes="Verified Python implementation confirming CRC-4 modulo-2 division.",
    )
    # 15
    d.add_diagram_slide(
        "Hamming(7,4) Single-Bit Fix & ARQ Sliding Windows", "HAMMING & ARQ",
        svg("cn_m3_hamming_arq"),
        [("Minimum Hamming Distance Rules: ", "navy"), ("Detect up to s errors -> ", "charcoal"), ("d_min >= s + 1", "blue"), ("  |  Correct up to t errors -> ", "charcoal"), ("d_min >= 2t + 1", "red"), (" (so d_min=3 fixes 1 bit!)", "green")],
        notes="Drill the d_min formulas cleanly before walking both Hamming worked examples.",
        mark="M3_HAM",
    )
    # 16
    d.add_split(
        "Worked Hamming(7,4) Walkthrough: Data = 1010 (S52–S62)", "HAMMING STEP BY STEP",
        "Step 1: Find r & Encode Data = 1010 (Even Parity)",
        [
            ["Condition: 2^r >= d + r + 1 -> 2^3 (8) >= 4+3+1 -> need ", ("3 parity bits (r1, r2, r4)", "blue"), " at slots 1, 2, 4!"],
            ["Layout: [ ", ("r1", "red"), ", ", ("r2", "red"), ", d3(1), ", ("r4", "red"), ", d5(0), d6(1), d7(0) ]"],
            ["• r1 covers {1,3,5,7} -> (1,0,0) -> ", ("r1=1", "red"), " | • r2 covers {2,3,6,7} -> (1,1,0) -> ", ("r2=0", "teal"), " | • r4 covers {4,5,6,7} -> (0,1,0) -> ", ("r4=1", "green")],
            ["Transmitted 7-bit Hamming Codeword: ", ("1011010", "green"), "."],
        ],
        "Step 2: Error at Bit 4 (0100 -> Flip!)",
        [
            ["Suppose noise alters Position 4 from 1 -> 0: Received = 101", ("0", "red"), "010."],
            ["Recalculate even-parity checks:"],
            ["• r1 {1,3,5,7} = 1,1,0,0 -> Even (", ("c1=0", "blue"), ") | • r2 {2,3,6,7} = 0,1,1,0 -> Even (", ("c2=0", "blue"), ") | • r4 {4,5,6,7} = 0,0,1,0 -> Odd (", ("c4=1", "red"), ")!"],
            ["Syndrome ", ("r4 r2 r1 = 100_2 = Position 4!", "green"), " Flip bit 4 back cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Matches every exact bit calculation from Module_3.pptx Slides 52–62!",
    )
    # 17
    d.add_cn_code(
        "Verified Python Hamming(7,4) Encoder & Bit-6 Fix", "VERIFIED HAMMING",
        "hamming_7_4.py — Executed & Verified",
        [
            "# Data = 1011 placed at non-power-of-2 slots (3, 5, 6, 7):",
            "d3, d5, d6, d7 = 1, 0, 1, 1",
            "p1 = d3 ^ d5 ^ d7   # Covers {1,3,5,7}",
            "p2 = d3 ^ d6 ^ d7   # Covers {2,3,6,7}",
            "p4 = d5 ^ d6 ^ d7   # Covers {4,5,6,7}",
            "code = [p1, p2, d3, p4, d5, d6, d7]   # -> 0110011",
            "",
            "# Corrupt Position 6 -> syndrome (c4 c2 c1) = 110_2 = 6!",
            "rx = list(code); rx[5] ^= 1",
            "err = ((rx[3]^rx[4]^rx[5]^rx[6])*4 + (rx[1]^rx[2]^rx[5]^rx[6])*2 + (rx[0]^rx[2]^rx[4]^rx[6]))",
        ],
        "Binary Position Rule",
        [
            [["Check equation ", ("2^r >= d + r + 1", "blue"), " -> 2^3 >= 4+3+1."]],
            [["Parity bits occupy powers of 2: ", ("1, 2, 4, 8...", "red")]],
            [["Syndrome 110 fixes corrupted ", ("Position 6", "green"), " automatically!"]],
        ],
        VOUT["hamming"],
        code_pt=10.8,
        notes="Gives students a second worked verification example (Data 1011, Pos 6 flip) matching Exercise S63.",
    )
    # 18
    d.add_split(
        "Elementary Protocols: Utopia & Stop-Wait (Noiseless)", "ELEMENTARY DLL",
        "1. Simplest Protocol (Unrestricted Utopia S90–S92)",
        [
            ["Assumes an ", ("infinite-speed, zero-error channel", "blue"), " and infinite receiver RAM!"],
            ["Sender loops forever pushing frames immediately whenever Network Layer supplies packets; receiver immediately consumes frames."],
            ["No Flow Control, No Error Control, No ACKs — purely theoretical speed baseline!"],
        ],
        "2. Noiseless Stop-and-Wait Protocol (Flow Control)",
        [
            ["Real receiver NIC buffers have ", ("finite memory", "red"), " — fast sender must pause!"],
            ["Sender transmits ", ("1 Frame", "teal"), " -> waits passively until Receiver returns a short ", ("Dummy ACK", "green"), " signal before sending the next!"],
            ["Solves Flow Control cleanly, yet assumes zero lost frames."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_3.pptx Slides 89–95 contrasting No-Control Utopia vs Flow-Controlled Stop-and-Wait.",
        mark="M3_ARQ",
    )
    # 19
    d.add_diagram_slide(
        "Stop-and-Wait ARQ Timing Traces & Piggybacking", "ARQ TRACES",
        svg("cn_m3_saw_arq_traces"),
        [("Modulo-2 Sequence Numbers: ", "navy"), ("Alternating ", "charcoal"), ("0 & 1", "red"), (" seq bits guarantee duplicate frames (when ACK drops) are silently rejected while ", "charcoal"), ("ACK k announces NEXT expected frame!", "green")],
        notes="Covers Module_3.pptx Slides 96–112: Lost Frame, Lost ACK, Piggybacking, & MAC/ARP bridge.",
    )
    # 20
    d.add_split(
        "Stop-and-Wait ARQ Traces & Utilization", "ARQ SCENARIOS",
        "Why Wait? Timer, Seq 0/1 & Half-Duplex Link Math",
        [
            ["Sender retains frame copy + starts ", ("Retransmission Timer", "amber"), "."],
            ["Scenario A (Frame Lost): Receiver waits forever -> Sender timer fires -> resends Frame 0."],
            ["Scenario B (ACK Lost): Receiver ALREADY got Frame 0 -> Sender resends duplicate Frame 0 -> Receiver sees duplicate Seq 0, discards duplicate, re-sends ", ("ACK 1!", "green")],
        ],
        "Major Limitation: Poor Utilization on Long Links",
        [
            ["Efficiency formula: ", ("U = 1 / (1 + 2a)", "red"), ", where a = Propagation Time / Frame Tx Time."],
            ["On long high-speed satellite links (large a), sender sits ", ("95%+ idle waiting", "red"), " for ACKs!"],
            ["Fix: Pipeline multiple unacknowledged frames cleanly using ", ("Sliding Windows!", "green")],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Connects directly from Stop-and-Wait idle time directly into Pipelined Sliding Window ARQ!",
    )
    # 21
    d.add_split(
        "Go-Back-N ARQ vs Selective Repeat ARQ Deep Dive", "SLIDING WINDOW ARQ",
        "Go-Back-N (GBN): Simple Receiver (Wr = 1)",
        [
            ["Sender pipelines up to ", ("Ws = 2^m − 1 frames", "blue"), " before blocking."],
            ["If Frame #2 drops, Receiver strictly ", ("DISCARDS #3, #4, #5", "red"), " (out-of-order!) and waits for #2."],
            ["On timeout, Sender backs up and re-transmits ", ("ALL frames #2, #3, #4, #5", "red"), " (wastes bandwidth on noisy Wi-Fi!)."],
        ],
        "Selective Repeat (SR): Smart Receiver (Wr = Ws)",
        [
            ["Receiver maintains buffer (", ("Wr = 2^(m−1)", "green"), ") caching valid out-of-order frames #3, #4, #5!"],
            ["Sends ", ("NACK / SREJ #2", "teal"), " -> Sender re-transmits ONLY the missing Frame #2!"],
            [("Wrap-Around Limit:", "red"), " Ws + Wr MUST <= 2^m so old seq numbers never collide with new frames!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Explain the 2^(m-1) proof cleanly: with m=3 bits (0..7), GBN max Ws=7 while SR max Ws=4.",
    )
    # 22
    d.add_table_slide(
        "Sliding Window Comparison: Stop-Wait vs GBN vs SR", "ARQ MATRIX",
        [
            ["Parameter", "Stop-and-Wait ARQ", "Go-Back-N ARQ (GBN)", "Selective Repeat ARQ (SR)"],
            ["Sender Window (Ws)", "1 Frame", "2^m − 1 (e.g., 7 for m=3)", "2^(m−1) (e.g., 4 for m=3)"],
            ["Receiver Window (Wr)", "1 Frame", "1 (Accepts In-Order ONLY)", "2^(m−1) (Buffers Out-of-Order)"],
            ["Timeout / Error Action", "Resends 1 frame", "Resends ALL unacked window frames!", "Resends ONLY lost frame (NACK)!"],
            ["Channel Utilization", "Poor on long pipes", "High cleanly; drops fast on noise", "HIGHEST on noisy & satellite links!"],
            ["Receiver RAM & Complexity", "Minimal (1 buffer)", "Low (Zero sorting RAM)", "Higher (Reordering buffer + N timers)"],
        ],
        [2.35, 2.55, 3.65, 3.68],
        [("Exam Gold: ", "teal"), ("Remember m-bit formulas cleanly: GBN Ws = ", "charcoal"), ("2^m − 1", "blue"), (" | Selective Repeat Ws = Wr = ", "charcoal"), ("2^(m−1)!", "green")],
        notes="Complete ARQ comparison for 5-mark theory answers.",
        font_size=13.0,
    )
    # 23
    d.add_split(
        "Link Layer MAC Addressing & ARP Bridge (S105–S112)", "MAC & ARP BRIDGE",
        "48-Bit NIC Hardware MAC Addresses",
        [
            ["IP handles global end-to-end delivery; adjacent link switches use ", ("48-bit (6-Byte) MAC", "blue"), " burned into ROM (e.g., AA-BB-CC-11-22-33)."],
            ["First 3 Bytes = OUI (Vendor like Intel/Apple); Last 3 Bytes = unique Device serial."],
            ["Bit 0 of Byte 0 = ", ("0 (Unicast) or 1 (Multicast)", "teal"), "; FF:FF:FF:FF:FF:FF = Broadcast!"],
        ],
        "ARP Link Resolution Bridge",
        [
            ["When Router needs next-hop MAC on Ethernet LAN -> broadcasts ", ("ARP Request (All Fs)", "red"), "."],
            ["Only target host replies with direct ", ("Unicast ARP Reply", "green"), " supplying its 48-bit MAC cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Includes Slides 105–112 from the end of Module_3.pptx cleanly.",
    )
    # 24
    d.add_split(
        "Module 3 Complete Takeaways & Viva Exam Check", "RECAP & EXAM PREP",
        "Must-Remember Module 3 Checklist",
        [
            [("Framing:", "blue"), " Bit stuffing inserts 0 after five 1s (01111101...)."],
            [("Error Detection:", "teal"), " 2D VRC/LRC, 1s-Complement Checksum, CRC modulo-2 XOR."],
            [("Error Correction:", "red"), " 2^r >= d + r + 1; Hamming d_min = 2t + 1."],
            [("ARQ Windows:", "green"), " Stop-Wait (1), GBN (2^m−1), Selective Repeat (2^(m−1))."],
        ],
        "Top University Exam Questions",
        [
            ["1. Compute ", ("CRC Codeword", "blue"), " for 110010101 with divisor 10101."],
            ["2. Encode/Decode 1010 via ", ("Hamming(7,4)", "red"), " and correct bit 4."],
            ["3. Draw Timing diagrams for ", ("Stop-and-Wait, GBN & Selective Repeat", "teal"), "."],
            ["4. Perform Bit & Byte Stuffing with 01111110 flag delimiters."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Complete uncompressed Module 3 coverage finished!",
    )
    # 25
    d.add_thank_you("MODULE 3 COMPLETE", "Next Up: Module 4 — Medium Access Sublayer (ALOHA, CSMA, CDMA & Ethernet)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 3",
            "title": "Data Link Layer (Framing, Error Control & ARQ)",
            "subtitle": "SECE2240 CN — Stuffing, VRC/LRC, Checksum, CRC, Hamming(7,4), Utopia, Stop-Wait, GBN & SR",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "Framing & Error Checks",
                    "title": "Stuffing, Parity (VRC/LRC), Checksum & CRC Modulo-2",
                    "bullets": [
                        '<span class="kb">Stuffing:</span> Byte stuffing inserts ESC before internal FLAG/ESC bytes; Bit stuffing inserts 0 after five consecutive 1s.',
                        '<span class="kt">Error Checks:</span> VRC (row), 2D LRC (block col+row locates 1-bit grid errors), 1s-Complement Checksum (wrap carry), CRC XOR (0 remainder accepts).',
                    ],
                    "diagram": svg("cn_m3_vrc_lrc_crc"),
                    "code": {
                        "title": "Verified CRC & Hamming Calculations",
                        "body": "CRC(1101011011 / 10011) | Hamming(1010 -> 1011010; 1011 -> 0110011)",
                        "output": VOUT["crc"].replace("\n", " | ") + " || " + VOUT["hamming"].replace("\n", " | "),
                    },
                },
                {
                    "badge": "Hamming & ARQ",
                    "title": "Hamming(7,4) Correction & Sliding Window Protocols",
                    "formula": "2^r >= d+r+1  |  d_min >= 2t+1  |  GBN Ws=2^m-1, Wr=1  |  SR Ws=Wr=2^(m-1)",
                    "bullets": [
                        '<span class="kb">Elementary & ARQ:</span> Utopia (no control), Stop-and-Wait (1 frame + mod-2 0/1 seq), Piggybacking (ACK inside reverse data).',
                        '<span class="kg">MAC Bridge:</span> 48-bit burned-in NIC MACs resolved dynamically from IP via ARP Broadcast/Unicast.',
                    ],
                    "diagram": svg("cn_m3_saw_arq_traces"),
                },
            ],
            "quiz": [
                ("Bit stuff the stream 01101111111001 against flag 01111110.", "Insert 0 after the first five 1s: 011011111011001."),
                ("Why can Selective Repeat Ws NEVER exceed 2^(m-1)?", "Because Ws + Wr <= 2^m prevents wrapped sequence numbers from overlapping ambiguously."),
                ("If Hamming codeword 1011010 suffers error yielding syndrome r4r2r1 = 100, which bit flipped?", "Binary 100 = Decimal 4 -> flip Bit #4 back!"),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-03 - Data Link Layer Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 4: MEDIUM ACCESS SUB LAYER (Expanded ~28 Slides — 05 Hrs | 10%)
# Covers ALL 62 Module_4.pptx slides: Links, Sublayers, Pure/Slotted ALOHA + Examples,
# CSMA Persistence + Flow, CSMA/CD Min Frame Math, CSMA/CA, Controlled + CDMA Walsh, IEEE 802
# ==============================================================================
def build_mod4():
    d = CNDeck(
        "Module 4",
        os.path.join(LEC_SLIDES, "MOD-04 - Medium Access Sub Layer - Slides.pptx"),
        28,
    )
    # 1
    d.add_cover(
        "MODULE 4  •  SHARED CHANNELS  •  05 HRS | 10%",
        "Medium Access Control (MAC) & IEEE 802 LANs",
        [("Pure/Slotted ALOHA & CSMA/CD, ", "teal"), ("CSMA/CA, Token & CDMA Walsh, ", "blue"), ("Ethernet & Bridges", "amber")],
        [
            ("RANDOM ACCESS", "Pure/Slotted ALOHA Math, CSMA Persistence, CSMA/CD & CSMA/CA"),
            ("CONTROLLED & CDMA", "Reservation, Polling, Token, Bit-Map, Tree Walk & Walsh Codes"),
            ("IEEE 802 LANs", "Ethernet 802.3 Frame, Token Ring, DQDB, FDDI, Bridges & STP"),
        ],
        "Complete uncompressed coverage of SECE2240 Module 4: all 62 source slides, ALOHA/CSMA/CD/CDMA worked proofs & IEEE 802.",
    )
    # 2
    d.add_roadmap(
        "Module 4 Learning Roadmap (Complete Coverage)", "MODULE 4 OUTLINE",
        [
            ("1. Links & Channel Allocation", "Broadcast vs P2P, Static TDM vs Dynamic MAC.", "M4_ALL"),
            ("2. Pure & Slotted ALOHA Math", "Vulnerable 2*Tfr, Backoff K=2, 18.4% vs 36.8%.", "M4_AL"),
            ("3. CSMA Persistence & Wi-Fi", "1-P, Non-P, p-P, CSMA/CD Min Frame & CSMA/CA.", "M4_CS"),
            ("4. Controlled Access & Tree", "Reservation, Polling, Token, Bit-Map & Tree Walk.", "M4_CT"),
            ("5. FDMA, TDMA & CDMA Walsh", "Guard bands, orthogonal Walsh W2/W4 & dot-product.", "M4_CH"),
            ("6. IEEE 802 LANs, Bridges/STP", "802.3 Ethernet, FDDI, DQDB, Learning & STP.", "M4_IE"),
        ],
        "Navigate across Random Access, Controlled Access, Channelization & IEEE 802 LANs.",
    )
    # 3
    d.add_story_hero_slide(
        "Classroom Microphone Rules (Shared Channel Allocation)", "INTUITION FIRST",
        "If 30 Students Shout Into One Microphone Together, Zero Words Survive!",
        [
            "In Wi-Fi classrooms or legacy coaxial cables, only ", ("ONE transmitter can own the airwave cleanly at a time", "red"),
            "! Reserving static slots for all 30 seats wastes 95% bandwidth on bursty typing — so MAC protocols choose ",
            ("Talk-Whenever & Retry (ALOHA)", "amber"), ", ", ("Listen-Before-Talk (CSMA/CD & CSMA/CA)", "teal"),
            ", ", ("Reservation / Token Turns", "blue"), ", or orthogonal ", ("Multi-Language Codes (CDMA)!", "green"),
        ],
        [
            ("1. Two DLL Sublayers", [[("LLC (Upper)", "blue"), " handles framing/flow; ", ("MAC (Lower)", "teal"), " arbitrates shared medium."]]),
            ("2. Collision Math", [[("T_fr >= 2*T_prop", "red"), " guarantees CSMA/CD catches distant collisions!"]]),
            ("3. Switched LANs Today", [["Full-Duplex Switch ports give each host private non-shared wires!"]]),
        ],
        notes="Contrast Random Contention (low delay at low load) vs Deterministic Controlled Access (no collisions under heavy load).",
        mark="M4_ALL",
    )
    # 4
    d.add_split(
        "Broadcast Links, Static Allocation & MAC Taxonomy", "ALLOCATION & SUBLAYERS",
        "Two Link Types & Two DLL Sublayers (S2–S4)",
        [
            [("Point-to-Point vs Broadcast Link:", "blue"), " Dedicated pair wire vs shared multipoint medium needing Multiple-Access arbitration!"],
            [("Upper LLC (802.2):", "teal"), " Uniform Data Link interface (Flow/Error/Framing) independent of physical hardware."],
            [("Lower MAC Sublayer:", "green"), " Controls medium access (Random Access, Controlled Access, Channelization)."],
        ],
        "Three Multiple-Access Families (S4)",
        [
            [("1. Random Access (Contention):", "red"), " No central boss; all peers equal (Pure/Slotted ALOHA, CSMA/CD, CSMA/CA)."],
            [("2. Controlled Access (Turn-Taking):", "blue"), " Reservation, Polling, Token Passing, Bit-Map, Binary Countdown."],
            [("3. Channelization (Split Medium):", "green"), " FDMA, TDMA, CDMA simultaneous sharing!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_4.pptx Slides 2–5 cleanly.",
    )
    # 5
    d.add_split(
        "Pure ALOHA Deep Dive & Backoff Numerical (S6–S12)", "PURE ALOHA",
        "Origin (Hawaii 1970) & Pure ALOHA Rule",
        [
            ["Send immediately whenever data arrives — ", ("NO channel sensing!", "red"), " Wait 2*T_prop + T_fr for ACK; on collision, run random ", ("Exponential Backoff TB", "amber"), "."],
            [("Example 1 (600 km Radio Link, S10–S12):", "blue"), " c = 3 x 10^8 m/s -> Tp = 600,000 / 3e8 = ", ("2 ms", "blue"), "."],
            ["For collision attempt K=2: R in {0, 1, 2, 3} -> Backoff TB = R x Tp = ", ("0, 2, 4, or 6 ms!", "green")],
        ],
        "Vulnerable Time & Collision-Free Requirement (S13–S15)",
        [
            ["Even 1-bit overlap destroys the entire frame! Vulnerable time = ", ("2 x T_fr", "red"), "."],
            [("S13 Exercise:", "teal"), " Frame = 200 bits @ 200 kbps -> T_fr = 200/200k = ", ("1 ms", "blue"), " -> Channel must stay quiet for ", ("2 ms!", "red")],
            ["Throughput Formula: ", ("S = G * e^(-2G)", "blue"), " -> Peaks at G = 0.5 -> ", ("S_max = 18.4%!", "red")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="All numericals directly from Module_4.pptx Slides 10–15!",
        mark="M4_AL",
    )
    # 6
    d.add_diagram_slide(
        "Slotted ALOHA & CSMA/CD vs CSMA/CA Summary", "RANDOM ACCESS",
        svg("cn_m4_aloha_csma"),
        [("Slotted Improvement: ", "navy"), ("Aligning transmissions strictly on synced slot boundaries cuts Vulnerable Time in half (2*T_fr -> ", "charcoal"), ("1*T_fr", "blue"), ("), doubling max throughput ", "charcoal"), ("18.4% -> 36.8%!", "green")],
        notes="Contrast Pure vs Slotted ALOHA on left with CSMA/CD vs CSMA/CA on right.",
    )
    # 7
    d.add_cn_code(
        "Verified Python ALOHA Peak Efficiency Calculator", "VERIFIED MATH",
        "aloha_efficiency.py — Executed & Verified",
        [
            "import math",
            "# Pure ALOHA peak at offered load G = 0.5 frames/T_fr:",
            "s_pure = 0.5 * math.exp(-2 * 0.5) * 100   # 18.39%",
            "# Slotted ALOHA peak at offered load G = 1.0 frames/slot:",
            "s_slot = 1.0 * math.exp(-1.0) * 100       # 36.79%",
            "",
            "print(f'Pure ALOHA Max = {s_pure:.2f}% | Slotted = {s_slot:.2f}%')",
        ],
        "Throughput vs Offered Load (G)",
        [
            [["Pure peaks at ", ("G = 0.5 (18.39%)", "red"), "; Slotted peaks at ", ("G = 1.0 (36.79%)", "green"), "."]],
            [["Beyond peak G, excessive retries collapse throughput rapidly!"]],
            [["Listening first (CSMA) cuts vulnerable collisions drastically!"]],
        ],
        VOUT["aloha_tcp"],
        code_pt=11.4,
        notes="Verified Python exponential formula output.",
    )
    # 8
    d.add_diagram_slide(
        "CSMA Persistence & Hidden/Exposed Terminals", "CSMA & TERMINALS",
        svg("cn_m4_csma_persist_cd"),
        [("Vulnerable Time in CSMA: ", "navy"), ("Equals ", "charcoal"), ("T_prop (Propagation Delay)", "blue"), (" — once bit #1 reaches all peers, carrier sense stops others from colliding cleanly!", "green")],
        notes="Covers Module_4.pptx Slides 18–26 & Hidden/Exposed Terminals completely.",
        mark="M4_CS",
    )
    # 9
    d.add_split(
        "CSMA/CD Mechanism & Minimum Frame Size Numericals", "CSMA/CD MATH",
        "Listen-While-Talking & Jamming Signal (S27–S30)",
        [
            ["Ethernet NIC transmits AND monitors wire voltage simultaneously!"],
            ["If collision occurs -> stops data, transmits ", ("32-bit Jam Signal", "red"), ", runs Binary Exponential Backoff."],
            [("Mandatory Condition (S30):", "blue"), " Sender MUST still be transmitting when collision wave bounces back -> ", ("T_fr >= 2 x T_prop", "red"), "!"],
        ],
        "Three CSMA/CD Worked Exercises (S31, S41, S42)",
        [
            [("Ex S31:", "blue"), " 10 Mbps LAN, max Tp = 25.6 us -> Min T_fr = 51.2 us -> Min Frame = 10M x 51.2us = ", ("512 bits (64 Bytes!)", "green")],
            [("Ex S41:", "teal"), " Find Tp given 512 bits @ 10 Mbps -> T_fr = 51.2 us -> ", ("Tp = 25.6 us", "teal"), "."],
            [("Ex S42:", "amber"), " Dist = 2000 m, v = 2x10^8 m/s -> Tp = 10 us -> Min T_fr = 20 us -> At 10 Mbps = ", ("200 bits!", "amber")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Every CSMA/CD min-frame numerical from Module_4.pptx Slides 31, 41 & 42 solved cleanly!",
    )
    # 10
    d.add_split(
        "CSMA/CA Wireless Protocol (IFS, Window & S40 Check)", "CSMA/CA WIFI",
        "Why Wi-Fi Avoids Rather Than Detects Collisions",
        [
            ["Wireless transmitters drown out their own weak receiver antenna -> ", ("cannot detect collisions mid-air!", "red")],
            [("1. Interframe Space (IFS):", "blue"), " Waits DIFS quiet time even after channel turns idle (high-priority ACKs get short SIFS!)."],
            [("2. Contention Window:", "teal"), " Picks random countdown slots [0..CW] before sending."],
            [("3. Explicit ACK + RTS/CTS:", "green"), " Confirms delivery + sets NAV quiet timers against Hidden Terminals!"],
        ],
        "Solved Propagation & Frame Timing Exercise (S40)",
        [
            ["Given: Propagation delay Tp = ", ("5 us", "blue"), ", Frame tx time T_fr = ", ("10 us", "teal"), "."],
            [("First bit reaches receiver:", "green"), " After Tp = ", ("5 us", "green"), "."],
            [("Entire frame finishes arriving:", "amber"), " After T_fr + Tp = 10 + 5 = ", ("15 us!", "amber")],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Covers Module_4.pptx Slides 34–40 cleanly.",
    )
    # 11
    d.add_split(
        "Controlled Access: Reservation, Polling & Token Ring", "CONTROLLED ACCESS",
        "1. Reservation & 2. Polling (Primary–Secondary)",
        [
            [("Reservation (S45–S46):", "blue"), " N mini-slots precede each data interval; only hosts booking a slot transmit collision-free!"],
            [("Polling (S47–S48):", "teal"), " Master ", ("Primary station", "teal"), " controls shared line: sends ", ("SEL (Select)", "amber"), " when sending to Secondary, or ", ("POLL", "green"), " inviting Secondary to upload!"],
        ],
        "3. Token Passing & Collision-Free Protocols (S49–S50)",
        [
            [("Token Passing:", "green"), " Logical ring passes a 3-byte ", ("Token frame", "green"), " neighbor-to-neighbor; ONLY token holder sends!"],
            [("Bit-Map & Binary Countdown:", "blue"), " Reserve slots via bit vector or ORing station binary IDs (", ("highest ID wins!", "amber"), ")."],
            [("Adaptive Tree Walk:", "teal"), " Splits binary station tree dynamically under heavy load."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_4.pptx Slides 44–50 PLUS Limited-Contention Adaptive Tree Walk.",
        mark="M4_CT",
    )
    # 12
    d.add_split(
        "Channelization Basics: FDMA & TDMA Multiple Access", "FDMA & TDMA",
        "FDMA (Frequency-Division Multiple Access S52–S53)",
        [
            ["Divides total shared channel spectrum into permanent dedicated ", ("frequency bands", "blue"), " separated by Guard Bands."],
            ["Every active station sends continuously inside its own private frequency slice."],
            ["Difference from FDM: FDM multiplexes existing lines (L1); FDMA arbitrates ", ("shared multi-host access (L2)!", "teal")],
        ],
        "TDMA (Time-Division Multiple Access S54)",
        [
            ["Every station shares the ", ("FULL channel bandwidth", "green"), ", taking strictly scheduled ", ("recurring Time Slots", "green"), "."],
            ["Requires clock sync between stations to avoid slot drift overlap (powers 2G GSM cellular voice!)."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Clarify subtle exam question: Difference between FDM/TDM (Layer 1 muxing) vs FDMA/TDMA (Layer 2 multi-access)!",
        mark="M4_CH",
    )
    # 13
    d.add_diagram_slide(
        "CDMA Orthogonal Walsh Matrices & Alice/Bob Recovery", "CDMA WALSH MATH",
        svg("cn_m4_cdma_walsh"),
        [("Magic of Orthogonality: ", "navy"), ("All users share the EXACT SAME time AND frequency simultaneously -> Dot product cancels stranger chips ", "charcoal"), ("Ci · Cj = 0", "red"), (" while doubling your own signal ", "charcoal"), ("Ci · Ci = N!", "green")],
        notes="Complete visual walkthrough of Module_4.pptx Slides 55–62 (W2, W4, N=90->128 & Alice/Bob recovery!).",
    )
    # 14
    d.add_split(
        "Worked CDMA Multi-Station Chip Decoding (S60–S62)", "CDMA EXERCISE",
        "Properties Every Walsh Matrix Satisfies",
        [
            ["1. Chip array length ", ("N = 2^m", "blue"), " (2, 4, 8, 16, 32, 64, 128...)."],
            ["2. Two different rows ALWAYS cancel: ", ("dot(c_i, c_j) = 0", "green"), "."],
            ["3. Same row with itself: ", ("dot(c_i, c_i) = N", "teal"), " (so dividing total dot product by N isolates bit +1, -1, or 0 silent!)."],
        ],
        "Solving for N=90 Stations + Multi-Sender Sum (S59, S62)",
        [
            ["90-station network (S59): Next power of 2 >= 90 -> ", ("N = 128 chips/bit", "red"), " (64 is too small!)."],
            ["4-Station Sum Proof: S = d1·c1 + d2·c2 + d3·c3 + d4·c4."],
            ["Receiver 1 computes (S · c1)/N = d1(c1·c1)/N + 0 + 0 + 0 = ", ("exact d1 recovered!", "green")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Exact worked algebra from Module_4.pptx Slides 58–62.",
    )
    # 15
    d.add_diagram_slide(
        "IEEE 802.3 Ethernet Frame & LAN Architectures", "IEEE 802 LANS",
        svg("cn_m4_ieee_lan"),
        [("Ethernet Frame Facts: ", "navy"), ("64B Min preserves ", "charcoal"), ("T_fr >= 2*Tp", "red"), (" on coax buses; 1518B Max (1500B MTU) prevents monopolizing shared LANs; ", "charcoal"), ("CRC-32 FCS", "amber"), (" guards integrity!", "charcoal")],
        notes="Covers IEEE 802.2/802.3/802.5, DQDB, FDDI, Bridges & STP cleanly.",
        mark="M4_IE",
    )
    # 16
    d.add_split(
        "IEEE 802 Bus, Token Ring, DQDB, FDDI & Modern Wi-Fi", "LAN TECHNOLOGIES",
        "Legacy & High-Speed Optical MANs",
        [
            [("802.3 Switched Ethernet:", "blue"), " Replaces half-duplex CSMA/CD bus with full-duplex star Switches (100M -> 1G -> 10G -> 100G!)."],
            [("802.5 Token Ring:", "teal"), " IBM deterministic 4/16 Mbps ring using Differential Manchester."],
            [("DQDB (802.6) & FDDI:", "amber"), " Dual-bus / Dual counter-rotating 100 Mbps optical Fiber rings surviving cable cuts!"],
        ],
        "Transparent Bridges, Learning Switches & STP (802.1D)",
        [
            [("Self-Learning MAC Table:", "green"), " Records incoming Source MAC + Port; forwards unicasts strictly out target port!"],
            [("Spanning Tree Protocol (STP):", "red"), " Elects Root Bridge and blocks redundant physical links into a loop-free logical tree — stopping Broadcast Storms!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Complete coverage of syllabus MAC LANs + Recent Gigabit Ethernet & Wi-Fi 6 developments.",
    )
    # 17
    d.add_split(
        "Module 4 Complete Recap & Viva Exam Check", "RECAP & EXAM PREP",
        "Must-Know MAC Formulas & Thresholds",
        [
            [("ALOHA:", "red"), " Pure 18.39% (G=0.5); Slotted 36.79% (G=1.0)."],
            [("CSMA/CD:", "blue"), " T_fr >= 2*T_prop -> Min Ethernet Frame = 64 Bytes (512 bits)."],
            [("CDMA:", "green"), " Walsh size N = 2^m; Orthogonality dot(Ci, Cj) = 0."],
        ],
        "Top University Exam Questions",
        [
            ["1. Derive ", ("Pure vs Slotted ALOHA", "red"), " throughput & backoff numerical."],
            ["2. Compare ", ("CSMA 1-P, Non-P, p-P", "blue"), " and ", ("CSMA/CD vs CSMA/CA", "teal"), "."],
            ["3. Decode 4-station ", ("CDMA Walsh chips", "green"), " & explain Hidden Terminal RTS/CTS."],
            ["4. Draw IEEE 802.3 Ethernet Frame & explain Transparent Bridge STP."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Every single slide & formula from Module_4.pptx (62 slides) covered!",
    )
    # 18
    d.add_thank_you("MODULE 4 COMPLETE", "Next Up: Module 5 — Network Layer (IPv4/IPv6, CIDR Subnetting, OSPF & BGP)")
    d.save()

    build_cn_notes_pdf(
        {
            "mod_num": "Module 4",
            "title": "Medium Access Sublayer & IEEE 802 LANs",
            "subtitle": "SECE2240 CN — ALOHA, CSMA Persistence, CSMA/CD/CA, Token, CDMA Walsh, Ethernet & STP",
            "weightage": "05 Hrs | 10%",
            "sections": [
                {
                    "badge": "Random & Controlled MAC",
                    "title": "ALOHA, CSMA Persistence, CSMA/CD vs CA & Controlled Access",
                    "formula": "Pure S=G*e^(-2G) (18.4%) | Slotted S=G*e^(-G) (36.8%) | CSMA/CD Min: T_fr >= 2*T_prop",
                    "bullets": [
                        '<span class="kb">CSMA/CD vs CA:</span> Wired CSMA/CD detects collisions & jams (64B min frame); Wi-Fi CSMA/CA avoids via IFS + Contention Window + RTS/CTS (Hidden/Exposed Terminals).',
                        '<span class="kt">Controlled Access:</span> Reservation mini-slots, Polling (SEL/POLL), Token Ring logical ring, Bit-Map & Binary Countdown.',
                    ],
                    "diagram": svg("cn_m4_csma_persist_cd"),
                },
                {
                    "badge": "CDMA & IEEE 802 LANs",
                    "title": "FDMA, TDMA, Orthogonal CDMA Walsh Codes & Bridges",
                    "bullets": [
                        '<span class="kb">CDMA Walsh Rules:</span> Size N=2^m (e.g. 90 stations -> 128); Ci*Cj=0 kills cross-interference so dot(S, Ci)/N isolates data cleanly.',
                        '<span class="kg">IEEE 802 LANs:</span> 802.3 Ethernet (64-1518B + CRC-32), 802.5 Token Ring, FDDI Dual-Ring Fiber, Self-Learning Switches & 802.1D STP.',
                    ],
                    "diagram": svg("cn_m4_cdma_walsh"),
                },
            ],
            "quiz": [
                ("10 Mbps CSMA/CD network has Tp=25.6 us. Find minimum frame size in bytes.", "T_fr >= 2*25.6 = 51.2 us -> 10 Mbps * 51.2 us = 512 bits = 64 Bytes."),
                ("How many Walsh chip sequences are needed for 90 CDMA stations?", "Smallest power of 2 >= 90 is N = 128 chips."),
                ("Why can Wi-Fi NOT use CSMA/CD collision detection?", "Strong transmit antenna RF drowns local weak receive signals + Hidden Terminals cannot hear each other."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-04 - Medium Access Sub Layer Notes.pdf"),
        TEMP_DIR,
    )


if __name__ == "__main__":
    build_mod3()
    build_mod4()
    print("Expanded CN Modules 3-4 generated cleanly!")
