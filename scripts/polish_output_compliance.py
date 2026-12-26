"""
Surgical compliance polish strictly scoped to files inside output/:
1. Tighten wrapped single-line card/TOC subheadings to fit cleanly on 1 line
   WITHOUT changing font style (Cambria) or font size, preserving run colors.
2. Replace non-Cambria fallback symbols (✓ -> [OK], ∈ -> in) in AI & NNDL decks.
3. Generate 12 custom 3D SVG topic cover cards for AI MOD-03..08 and NNDL MOD-03..08
   so every single presentation in output/ has crisp 3D cover visuals.
Prints modified PPTX paths (one per line) and saves a list to temp/modified_ppts.txt.
"""
from __future__ import annotations

import glob
import os
import sys
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "output")
TEMP = os.path.join(ROOT, "temp")
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

from ds_svg_diagrams import render_svg_batch


# Exact single-line replacements preserving meaning while fitting comfortably at 18-20.5pt Cambria
SUBHEAD_FIXES: dict[str, str] = {
    # Computer Network (46)
    "LAN: Isolated Shared Hub (Past) vs Switched (Today)": "LAN: Shared Hub (Past) vs Switched (Today)",
    "Packet-Switched Network (Modern Internet Core)": "Packet-Switched Network (Internet Core)",
    "Peer Entities, Interfaces & Layer Communication": "Peer Entities, Interfaces & Communication",
    "Five Standard Service Primitives + Relationship Rule": "Five Standard Service Primitives & Rule",
    "Intermediate Routers Only Process Bottom 3 Layers!": "Intermediate Routers Process Bottom 3 Layers!",
    "Exercise 3: Private Network Encryption Placement (S64)": "Ex 3: Private Network Encryption (S64)",
    "Bandwidth Definition & Worked Numerical (S27)": "Bandwidth Definition & Numerical (S27)",
    "Bit Rate, HDTV & Bit Length Examples (S31–S33)": "Bit Rate, HDTV & Bit Length (S31–S33)",
    "Solved Exercise: 4 MHz & 4 kHz Channels (S117–S118)": "Exercise: 4 MHz & 4 kHz Channels (S117–S118)",
    "Carrier Modulation (Digital -> Analog Radio/Coax)": "Carrier Modulation (Digital -> Analog)",
    "FDM (Frequency-Division) + 3 Examples (S59–S63)": "FDM (Frequency-Division) + Examples (S59–S63)",
    "WDM (Wavelength-Division Multiplexing — Fiber)": "WDM (Wavelength-Division in Fiber)",
    "Solved Speed-of-Light Distance Numerical (S115)": "Speed-of-Light Distance Numerical (S115)",
    "Unacknowledged vs Acknowledged Connectionless": "Unack vs Acknowledged Connectionless",
    "Even-Parity ASCII 'world' Verification (S21–S23)": "Even-Parity ASCII 'world' Check (S21–S23)",
    "Solved Exercise: Encode Word 'HOLE' (Even Parity S24)": "Exercise: Encode 'HOLE' (Even Parity S24)",
    "How CRC Works via Modulo-2 Division (S31–S36)": "How CRC Uses Modulo-2 Division (S31–S36)",
    "Step 1: Find r & Encode Data = 1010 (Even Parity)": "Step 1: Find r & Encode 1010 (Even Parity)",
    "Why Wait? Timer, Seq 0/1 & Half-Duplex Link Math": "Why Wait? Timer, Seq 0/1 & Link Math",
    "Selective Repeat (SR): Smart Receiver (Wr = Ws)": "Selective Repeat (SR): Smart Receiver",
    "Vulnerable Time & Collision-Free Requirement (S13–S15)": "Vulnerable Time & Collision-Free (S13–S15)",
    "Listen-While-Talking & Jamming Signal (S27–S30)": "Listen-While-Talking & Jamming (S27–S30)",
    "Three CSMA/CD Worked Exercises (S31, S41, S42)": "CSMA/CD Worked Exercises (S31, S41, S42)",
    "Why Wi-Fi Avoids Rather Than Detects Collisions": "Why Wi-Fi Avoids vs Detects Collisions",
    "Solved Propagation & Frame Timing Exercise (S40)": "Propagation & Frame Timing Exercise (S40)",
    "FDMA (Frequency-Division Multiple Access S52–S53)": "FDMA (Frequency Multiple Access S52–S53)",
    "Solving for N=90 Stations + Multi-Sender Sum (S59, S62)": "N=90 Stations + Multi-Sender Sum (S59, S62)",
    "Transparent Bridges, Learning Switches & STP (802.1D)": "Bridges, Learning Switches & STP (802.1D)",
    "Forwarding vs Routing & Datagram vs Virtual Circuit": "Forwarding vs Routing & Datagram vs VC",
    "32-Bit Address Space & Two-Level Hierarchy (S8–S13)": "32-Bit Space & Two-Level Hierarchy (S8–S13)",
    "CIDR Notation & Why It Replaced Classes (S23–S28)": "CIDR Notation & Classless Design (S23–S28)",
    "Worked CIDR Range Formulas (S29–S35: /28 Example)": "CIDR Range Formulas (S29–S35: /28 Case)",
    "Ex 1: Split 14.24.74.0/24 Equal Subnets (S41–S46)": "Ex 1: Split 14.24.74.0/24 Subnets (S41–S46)",
    "Three IANA / ICANN Port Ranges (0..65535, P5–P10)": "Three IANA Port Ranges (0–65535, P5–P10)",
    "Why End-to-End Controls Are Needed Above L2/L3": "Why End-to-End Controls Sit Above L2/L3",
    "When Engineers Pick UDP vs TCP (P36–P37 Cases)": "When Engineers Pick UDP vs TCP (P36–P37)",
    "Six Mandatory TCP Flags + Urgent Pointer (P54–P56)": "Six TCP Flags + Urgent Pointer (P54–P56)",
    "4-Way Teardown & Half-Close Concept (P64–P68)": "4-Way Teardown & Half-Close (P64–P68)",
    "SCTP: Multi-Streaming & Multi-Homing (P69–P75)": "SCTP: Multi-Stream & Multi-Home (P69–P75)",
    "Open-Loop vs Closed-Loop Congestion (P78–P83)": "Open vs Closed-Loop Congestion (P78–P83)",
    "Three DNS Top-Level Namespace Types (S15–S19)": "Three DNS Namespace Types (S15–S19)",
    "Recursive vs Iterative & Transport Protocol (S25–S28)": "Recursive vs Iterative Resolution (S25–S28)",
    "Hypertext, Browser 3 Parts & Web Servers (S29–S32)": "Hypertext, Browser Parts & Servers (S29–S32)",
    "Four Parts of a URL + Worked Example (S33–S35)": "Four Parts of a URL + Example (S33–S35)",
    "Core HTTP Request Methods & Status Codes (S45–S46)": "HTTP Request Methods & Status (S45–S46)",
    "Why Wires Are Twisted & Which Pins Carry Data": "Why Wires Twist & Which Pins Carry Data",
    # DBMS (8)
    "Pattern Wildcards & Subquery Operators (IN / EXISTS)": "Wildcards & Subquery Operators (IN/EXISTS)",
    "Open-Source vs Commercial DBMS Engines (P210)": "Open-Source vs Commercial DBMS (P210)",
    "Find Maximum CPI Using Cross Product & Rename (P203)": "Max CPI via Cross Product & Rename (P203)",
    "Grouping & Aggregate Operator G / γ (P207–P208)": "Grouping & Aggregate G / γ (P207–P208)",
    "Solved Canonical Cover & Candidate Key (P322, P365)": "Canonical Cover & Candidate Key (P322/365)",
    "3NF vs BCNF Worked Table: (RNO, Subject, Faculty)": "3NF vs BCNF: (RNO, Subject, Faculty)",
    "Checkpoint Replay Exercise (T1, T4, T5, T6 P428)": "Checkpoint Replay (T1, T4–T6 P428)",
    "Deadlock Timestamps: Wait-Die vs Wound-Wait (P452)": "Timestamps: Wait-Die vs Wound-Wait (P452)",
    # Operating System (19)
    "Hardware, OS & Storage Virtualization (S34–S35)": "Hardware, OS & Storage Virtual (S34–S35)",
    "Four Process RAM Sections (Must-Know Diagram S7–S8)": "Four Process RAM Sections (Diagram S7–S8)",
    "Long-Term vs Medium-Term vs Short-Term Schedulers": "Long-, Medium- & Short-Term Schedulers",
    "5 Core CPU Scheduling Optimization Criteria (S45–S49)": "5 CPU Scheduling Criteria (S45–S49)",
    "Preemptive vs Non-Preemptive Decisions (S43–S44)": "Preemptive vs Non-Preemptive (S43–S44)",
    "SRTF (Shortest Remaining Time First — Preemptive)": "SRTF (Shortest Remaining Time First)",
    "Multilevel Feedback Queue (MLFQ — Modern OS!)": "Multilevel Feedback Queue (MLFQ)",
    "Lightweight Process (Thread) Resources (S100–S107)": "Lightweight Thread Resources (S100–S107)",
    "Shared Memory vs Message Passing (Pipes / Sockets)": "Shared Memory vs Message Passing (IPC)",
    "Integer Semaphore Operations (Blocking, No Spin!)": "Integer Semaphore Ops (Blocking, No Spin!)",
    "Semaphore Pitfalls: Deadlock, Priority Inversion & Bugs": "Semaphore Pitfalls: Deadlock & Priority Bugs",
    "Two Design Choices When P Executes x.signal() (S48–S50)": "Design Choices on x.signal() (S48–S50)",
    "All FOUR Necessary Conditions (Must Hold Together!)": "FOUR Necessary Conditions (All Must Hold!)",
    "Four Ways to Design Systems Deadlock-Free (S10–S13)": "Four Ways to Handle Deadlocks (S10–S13)",
    "Three Address Binding Stages (Compile, Load, Execution)": "Address Binding: Compile, Load & Execution",
    "Storing Page Tables: Dedicated Registers vs PTBR RAM": "Storing Page Tables: Registers vs PTBR RAM",
    "Demand Paging & Optimal Replacement (S106–S108)": "Demand Paging & Optimal Policy (S106–S108)",
    "Solved 4-Frame Replacement Exercise (S121–S123)": "4-Frame Replacement Exercise (S121–S123)",
    "Elevator Algorithms: SCAN, C-SCAN & C-LOOK (S17–S22)": "Elevator Disks: SCAN, C-SCAN & C-LOOK",
    # DS (1)
    "Big-Omega Ω(g(n)): Lower Bound": "Big-Omega Ω(n): Lower Bound",
    # AI
    "Part C: Uninformed Search Techniques   (Slides 17 – 25)": "Part C: Uninformed Search (Slides 17–25)",
    "Part D: Informed & Heuristic Search   (Slides 26 – 32)": "Part D: Heuristic Search (Slides 26–32)",
    "Revision: Summary, Formulas & Practice   (Slides 41 – 44)": "Revision: Summary & Practice (Slides 41–44)",
    "Record Task: 3 Failure Examples + Turing Analysis": "Record Task: 3 Failures + Turing Analysis",
    "Option 2: Water Jug (Main Lab)": "Option 2: Water Jug Lab",
    "Option 3: Maze / Route Search": "Option 3: Maze Search",
    "Option 1 (8-Puzzle) Adaptation:": "Option 1: 8-Puzzle Setup:",
    "Why DFS Does NOT Guarantee Shortest Path?": "Why DFS Misses Shortest Path?",
    "Weighted Directed Graph (S → G) & Node Heuristics h(n)": "Weighted Graph (S → G) & Heuristics h(n)",
    # NNDL
    "Part C: Perceptron & XOR Limit   (Slides 27 – 36)": "Part C: Perceptron & XOR (Slides 27–36)",
    "Revision: Glossary & Numericals   (Slides 54 – 58)": "Revision: Glossary & Math (Slides 54–58)",
    "Revision: Glossary & Numericals   (Slides 48 – 53)": "Revision: Glossary & Math (Slides 48–53)",
    "Lectures 5–6: Fit & Regularization   (Slides 35 – 47)": "Lectures 5–6: Regularization (Slides 35–47)",
    "Real-Life Story: Walking Down a Hill in Thick Fog!": "Story: Walking Down a Hill in Thick Fog!",
    "Practice Questions + Answer Key": "Practice Questions + Key",
    "Final Board Exam (No Peeking!)": "Board Exam (No Peeking!)",
    "PyTorch, Matrices & Contrast (Slides 10–12)": "PyTorch, Matrices & Contrast (S10–S12)",
}


def get_ref_cover_svgs() -> list[tuple[str, int, int, str]]:
    """12 crisp 3D SVG cover badges (450x162) for AI MOD-03..08 & NNDL MOD-03..08."""
    return [
        ("cover_ai_m3_kr", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0d7377" stroke-width="2.5"/>
  <line x1="115" y1="81" x2="225" y2="42" stroke="#0369a1" stroke-width="3.2"/>
  <line x1="115" y1="81" x2="225" y2="120" stroke="#0d7377" stroke-width="3.2"/>
  <line x1="225" y1="42" x2="345" y2="81" stroke="#15803d" stroke-width="3.2"/>
  <line x1="225" y1="120" x2="345" y2="81" stroke="#d97706" stroke-width="3.2"/>
  <circle cx="115" cy="81" r="24" fill="#0f294a"/><text x="115" y="86" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Fact</text>
  <circle cx="225" cy="42" r="22" fill="#0369a1"/><text x="225" y="47" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">FOPL</text>
  <circle cx="225" cy="120" r="22" fill="#0d7377"/><text x="225" y="125" text-anchor="middle" font-size="12" font-weight="bold" fill="#ffffff">Frame</text>
  <circle cx="345" cy="81" r="24" fill="#15803d"/><text x="345" y="86" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Infer</text>
"""),
        ("cover_ai_m4_prolog", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0369a1" stroke-width="2.5"/>
  <rect x="28" y="26" width="122" height="34" rx="8" fill="#0f294a"/><text x="89" y="48" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Facts :-</text>
  <rect x="28" y="68" width="122" height="34" rx="8" fill="#0d7377"/><text x="89" y="90" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Rules :-</text>
  <rect x="28" y="110" width="122" height="30" rx="8" fill="#d97706"/><text x="89" y="130" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">?- Goal</text>
  <line x1="154" y1="81" x2="225" y2="81" stroke="#0f294a" stroke-width="3.5" marker-end="url(#arr)"/>
  <circle cx="280" cy="48" r="22" fill="#0369a1"/><text x="280" y="53" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Unify</text>
  <line x1="298" y1="62" x2="368" y2="104" stroke="#15803d" stroke-width="3"/>
  <line x1="262" y1="62" x2="225" y2="104" stroke="#0369a1" stroke-width="3"/>
  <circle cx="225" cy="116" r="20" fill="#6d28d9"/><text x="225" y="121" text-anchor="middle" font-size="12" font-weight="bold" fill="#ffffff">Cut !</text>
  <circle cx="372" cy="116" r="22" fill="#15803d"/><text x="372" y="121" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">True</text>
"""),
        ("cover_ai_m5_uncertain", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#6d28d9" stroke-width="2.5"/>
  <line x1="115" y1="42" x2="225" y2="96" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="335" y1="42" x2="225" y2="96" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>
  <circle cx="115" cy="42" r="22" fill="#0369a1"/><text x="115" y="47" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">P(A)</text>
  <circle cx="335" cy="42" r="22" fill="#0d7377"/><text x="335" y="47" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">P(B)</text>
  <rect x="130" y="96" width="190" height="44" rx="10" fill="#0f294a"/><text x="225" y="123" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">P(H|E) Bayes Net</text>
"""),
        ("cover_ai_m6_game", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0d7377" stroke-width="2.5"/>
  <line x1="225" y1="42" x2="120" y2="112" stroke="#0f294a" stroke-width="3"/>
  <line x1="225" y1="42" x2="330" y2="112" stroke="#c41414" stroke-width="3" stroke-dasharray="5,4"/>
  <circle cx="225" cy="40" r="24" fill="#0f294a"/><text x="225" y="45" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">MAX</text>
  <circle cx="120" cy="116" r="22" fill="#15803d"/><text x="120" y="121" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">MIN 7</text>
  <circle cx="330" cy="116" r="22" fill="#c41414"/><text x="330" y="121" text-anchor="middle" font-size="12" font-weight="bold" fill="#ffffff">Prune</text>
  <rect x="28" y="22" width="105" height="28" rx="7" fill="#e0f2fe" stroke="#0369a1"/><text x="80" y="40" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">Alpha-Beta</text>
"""),
        ("cover_ai_m7_nlp", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0369a1" stroke-width="2.5"/>
  <rect x="24" y="54" width="84" height="52" rx="10" fill="#0369a1"/><text x="66" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Tokens</text>
  <line x1="112" y1="80" x2="132" y2="80" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="136" y="54" width="84" height="52" rx="10" fill="#0d7377"/><text x="178" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Parse</text>
  <line x1="224" y1="80" x2="244" y2="80" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="248" y="54" width="84" height="52" rx="10" fill="#6d28d9"/><text x="290" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Meaning</text>
  <line x1="336" y1="80" x2="356" y2="80" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="360" y="54" width="66" height="52" rx="10" fill="#15803d"/><text x="393" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">NLP</text>
"""),
        ("cover_ai_m8_conn", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0d7377" stroke-width="2.5"/>
  <line x1="95" y1="45" x2="225" y2="45" stroke="#0369a1" stroke-width="2.5"/>
  <line x1="95" y1="45" x2="225" y2="115" stroke="#0369a1" stroke-width="2.5"/>
  <line x1="95" y1="115" x2="225" y2="45" stroke="#0d7377" stroke-width="2.5"/>
  <line x1="95" y1="115" x2="225" y2="115" stroke="#0d7377" stroke-width="2.5"/>
  <line x1="225" y1="45" x2="355" y2="80" stroke="#15803d" stroke-width="3"/>
  <line x1="225" y1="115" x2="355" y2="80" stroke="#15803d" stroke-width="3"/>
  <circle cx="95" cy="45" r="18" fill="#0369a1"/><circle cx="95" cy="115" r="18" fill="#0369a1"/>
  <circle cx="225" cy="45" r="20" fill="#0d7377"/><circle cx="225" cy="115" r="20" fill="#0d7377"/>
  <circle cx="355" cy="80" r="22" fill="#15803d"/><text x="355" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Net</text>
"""),
        ("cover_nndl_m3_dl", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="75" y1="45" x2="175" y2="45" stroke="#0369a1" stroke-width="2"/>
  <line x1="75" y1="115" x2="175" y2="115" stroke="#0369a1" stroke-width="2"/>
  <line x1="75" y1="45" x2="175" y2="115" stroke="#0369a1" stroke-width="2"/>
  <line x1="175" y1="45" x2="275" y2="45" stroke="#0d7377" stroke-width="2"/>
  <line x1="175" y1="115" x2="275" y2="115" stroke="#0d7377" stroke-width="2"/>
  <line x1="275" y1="45" x2="375" y2="80" stroke="#15803d" stroke-width="2.5"/>
  <line x1="275" y1="115" x2="375" y2="80" stroke="#15803d" stroke-width="2.5"/>
  <circle cx="75" cy="45" r="16" fill="#0369a1"/><circle cx="75" cy="115" r="16" fill="#0369a1"/>
  <circle cx="175" cy="45" r="17" fill="#0d7377"/><circle cx="175" cy="115" r="17" fill="#0d7377"/>
  <circle cx="275" cy="45" r="17" fill="#6d28d9"/><circle cx="275" cy="115" r="17" fill="#6d28d9"/>
  <circle cx="375" cy="80" r="20" fill="#15803d"/><text x="375" y="85" text-anchor="middle" font-size="12" font-weight="bold" fill="#ffffff">Adam</text>
"""),
        ("cover_nndl_m4_cnn", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0369a1" stroke-width="2.5"/>
  <rect x="30" y="34" width="68" height="92" rx="8" fill="#0369a1"/><text x="64" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Image</text>
  <rect x="122" y="44" width="62" height="72" rx="8" fill="#0d7377"/><text x="153" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Conv</text>
  <rect x="208" y="54" width="56" height="52" rx="8" fill="#6d28d9"/><text x="236" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Pool</text>
  <rect x="288" y="36" width="56" height="88" rx="8" fill="#0f294a"/><text x="316" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">FC</text>
  <circle cx="395" cy="80" r="24" fill="#15803d"/><text x="395" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Class</text>
"""),
        ("cover_nndl_m5_rnn", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0d7377" stroke-width="2.5"/>
  <rect x="38" y="52" width="84" height="58" rx="10" fill="#0369a1"/><text x="80" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">h(t-1)</text>
  <line x1="124" y1="81" x2="174" y2="81" stroke="#0f294a" stroke-width="3.2" marker-end="url(#arr)"/>
  <rect x="180" y="48" width="90" height="66" rx="10" fill="#0d7377"/><text x="225" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">LSTM Cell</text>
  <line x1="274" y1="81" x2="324" y2="81" stroke="#0f294a" stroke-width="3.2" marker-end="url(#arr)"/>
  <rect x="330" y="52" width="84" height="58" rx="10" fill="#15803d"/><text x="372" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">h(t)</text>
"""),
        ("cover_nndl_m6_ae", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#6d28d9" stroke-width="2.5"/>
  <polygon points="38,26 172,56 172,106 38,136" fill="#0369a1"/>
  <rect x="188" y="54" width="74" height="54" rx="10" fill="#d97706"/>
  <polygon points="278,56 412,26 412,136 278,106" fill="#0d7377"/>
  <text x="100" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Encoder</text>
  <text x="225" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Latent z</text>
  <text x="348" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Decoder</text>
"""),
        ("cover_nndl_m7_gan", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#15803d" stroke-width="2.5"/>
  <circle cx="62" cy="81" r="24" fill="#6d28d9"/><text x="62" y="86" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Noise</text>
  <line x1="88" y1="81" x2="122" y2="81" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="128" y="52" width="110" height="58" rx="10" fill="#0369a1"/><text x="183" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Generator G</text>
  <line x1="242" y1="81" x2="276" y2="81" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="282" y="52" width="134" height="58" rx="10" fill="#0f294a"/><text x="349" y="86" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">Discriminator D</text>
"""),
        ("cover_nndl_m8_deploy", 450, 162, """
  <rect width="450" height="162" fill="#ffffff"/>
  <rect x="8" y="8" width="434" height="146" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="2.5"/>
  <rect x="28" y="50" width="108" height="62" rx="10" fill="#6d28d9"/><text x="82" y="86" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Attention</text>
  <line x1="140" y1="81" x2="168" y2="81" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="174" y="50" width="104" height="62" rx="10" fill="#0d7377"/><text x="226" y="86" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Quantize</text>
  <line x1="282" y1="81" x2="310" y2="81" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="316" y="50" width="106" height="62" rx="10" fill="#15803d"/><text x="369" y="86" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Edge API</text>
"""),
    ]


REF_COVER_MAP = {
    os.path.join("SECE4221_Artificial_Intelligence", "Lecture", "Slides", "MOD-03"): "cover_ai_m3_kr",
    os.path.join("SECE4221_Artificial_Intelligence", "Lecture", "Slides", "MOD-04"): "cover_ai_m4_prolog",
    os.path.join("SECE4221_Artificial_Intelligence", "Lecture", "Slides", "MOD-05"): "cover_ai_m5_uncertain",
    os.path.join("SECE4221_Artificial_Intelligence", "Lecture", "Slides", "MOD-06"): "cover_ai_m6_game",
    os.path.join("SECE4221_Artificial_Intelligence", "Lecture", "Slides", "MOD-07"): "cover_ai_m7_nlp",
    os.path.join("SECE4221_Artificial_Intelligence", "Lecture", "Slides", "MOD-08"): "cover_ai_m8_conn",
    os.path.join("SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides", "MOD-03"): "cover_nndl_m3_dl",
    os.path.join("SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides", "MOD-04"): "cover_nndl_m4_cnn",
    os.path.join("SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides", "MOD-05"): "cover_nndl_m5_rnn",
    os.path.join("SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides", "MOD-06"): "cover_nndl_m6_ae",
    os.path.join("SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides", "MOD-07"): "cover_nndl_m7_gan",
    os.path.join("SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides", "MOD-08"): "cover_nndl_m8_deploy",
}


def replace_paragraph_preserving_style(p, new_text: str) -> None:
    runs = p.runs
    if not runs:
        p.text = new_text
        return
    if len(runs) == 1:
        runs[0].text = new_text
        return
    # Keep run[0]'s font/size/bold/color cleanly on tightened heading
    runs[0].text = new_text
    for r in runs[1:]:
        r.text = ""


def _add_card_shadow(spPr):
    for old in list(spPr.findall(qn("a:effectLst"))):
        spPr.remove(old)
    el = parse_xml(
        f'<a:effectLst {nsdecls("a")}>'
        f'  <a:outerShdw blurRad="101600" dist="34000" dir="2700000" algn="tl" rotWithShape="0">'
        f'    <a:srgbClr val="0F294A"><a:alpha val="18000"/></a:srgbClr>'
        f'  </a:outerShdw>'
        f'</a:effectLst>'
    )
    order = ["xfrm", "custGeom", "prstGeom", "noFill", "solidFill", "gradFill",
             "blipFill", "pattFill", "grpFill", "ln", "effectLst", "effectDag",
             "scene3d", "sp3d", "extLst"]
    idx = len(spPr)
    for i, c in enumerate(list(spPr)):
        nm = c.tag.split("}", 1)[-1]
        if nm in order and order.index(nm) > order.index("effectLst"):
            idx = i
            break
    spPr.insert(idx, el)


def main():
    cov_dir = os.path.join(TEMP, "covers_ref")
    cov_paths = render_svg_batch(get_ref_cover_svgs(), cov_dir, TEMP)
    print(f"Rendered {len(cov_paths)} 3D cover SVGs in {cov_dir}")

    modified_files: list[str] = []
    sub_fixes_cnt = 0
    sym_fixes_cnt = 0
    cov_added_cnt = 0

    for fp in sorted(glob.glob(os.path.join(OUT, "**", "*.pptx"), recursive=True)):
        rel = os.path.relpath(fp, OUT)
        prs = Presentation(fp)
        changed = False

        # 1. Check if this is one of the 12 3-slide Reference Decks needing cover artwork
        for key_prefix, cov_name in REF_COVER_MAP.items():
            if rel.startswith(key_prefix):
                s0 = prs.slides[0]
                has_cov = any(
                    sh.shape_type == 13 and 7.4 <= sh.left / 914400 <= 8.5 and 2.5 <= sh.top / 914400 <= 3.1
                    for sh in s0.shapes
                )
                if not has_cov:
                    pic = s0.shapes.add_picture(cov_paths[cov_name], Inches(7.90), Inches(2.82), width=Inches(4.50))
                    _add_card_shadow(pic._element.spPr)
                    cov_added_cnt += 1
                    changed = True
                break

        # 2. Clean subheading wraps & unsupported symbols
        for si, sl in enumerate(prs.slides, 1):
            for sh in sl.shapes:
                if not sh.has_text_frame:
                    continue
                for p in sh.text_frame.paragraphs:
                    ptxt = p.text.strip()
                    if ptxt in SUBHEAD_FIXES:
                        replace_paragraph_preserving_style(p, SUBHEAD_FIXES[ptxt])
                        sub_fixes_cnt += 1
                        changed = True
                    for r in p.runs:
                        if "\u2713" in r.text or "\u2717" in r.text or "\u2208" in r.text:
                            t = r.text.replace("\u2713", "[OK]").replace("\u2717", "[X]").replace("\u2208", "in")
                            if t != r.text:
                                r.text = t
                                sym_fixes_cnt += 1
                                changed = True

        if changed:
            tmp = fp + ".ptmp"
            prs.save(tmp)
            os.replace(tmp, fp)
            modified_files.append(fp)
            print("  Updated:", rel)

    mod_list = os.path.join(TEMP, "modified_ppts.txt")
    with open(mod_list, "w", encoding="utf-8") as f:
        for fp in modified_files:
            f.write(fp + "\n")
    print(f"Summary: modified_decks={len(modified_files)}, subhead_fixes={sub_fixes_cnt}, sym_fixes={sym_fixes_cnt}, ref_covers={cov_added_cnt}")


if __name__ == "__main__":
    main()
