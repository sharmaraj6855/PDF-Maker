# -*- coding: utf-8 -*-
"""Additional Cambria SVG Diagrams for Expanded SECE2240 Computer Networks Modules 1 to 7."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "temp", "cn_svgs")
TMP_DIR = os.path.join(ROOT, "temp")


def get_cn_ext_svgs():
    svgs = []

    # 1. MOD-01 EXT: Encapsulation / Decapsulation & 3-Level Addressing Flow
    svgs.append(("cn_m1_encap_layers", 1080, 355, """
  <rect x="20" y="14" width="600" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="320" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Encapsulation (Sender Down) &amp; Decapsulation (Receiver Up)</text>
  <g font-size="12" font-weight="bold" text-anchor="middle">
    <rect x="44" y="64" width="170" height="40" rx="6" fill="#0369a1"/><text x="129" y="89" fill="#fff">App Data [100 B]</text>
    <rect x="44" y="114" width="210" height="40" rx="6" fill="#0d7377"/><text x="149" y="139" fill="#fff">[H4 | Data] Segment</text>
    <rect x="44" y="164" width="250" height="40" rx="6" fill="#15803d"/><text x="169" y="189" fill="#fff">[H3 | H4 | Data] Packet</text>
    <rect x="44" y="214" width="295" height="40" rx="6" fill="#b45309"/><text x="191" y="239" fill="#fff">[H2 | H3 | H4 | Data | T2] Frame</text>
    <rect x="44" y="264" width="295" height="40" rx="6" fill="#0f294a"/><text x="191" y="289" fill="#5eead4">01011001101... (Raw Bits)</text>
  </g>
  <line x1="340" y1="284" x2="392" y2="284" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <text x="366" y="268" text-anchor="middle" font-size="11" font-weight="bold" fill="#c41414">Wire</text>
  <g font-size="12" font-weight="bold" text-anchor="middle">
    <rect x="404" y="214" width="194" height="40" rx="6" fill="#fef3c7" stroke="#b45309"/><text x="501" y="239" fill="#b45309">Strip H2/T2 (Check CRC)</text>
    <rect x="404" y="164" width="194" height="40" rx="6" fill="#dcfce7" stroke="#15803d"/><text x="501" y="189" fill="#15803d">Strip H3 (Verify IP)</text>
    <rect x="404" y="114" width="194" height="40" rx="6" fill="#ccfbf1" stroke="#0d7377"/><text x="501" y="139" fill="#0d7377">Strip H4 (Deliver Port)</text>
    <rect x="404" y="64" width="194" height="40" rx="6" fill="#e0f2fe" stroke="#0369a1"/><text x="501" y="89" fill="#0369a1">Clean Msg to Browser!</text>
  </g>

  <rect x="640" y="14" width="420" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="850" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Three-Level TCP/IP Addressing</text>
  <rect x="664" y="68" width="372" height="72" rx="8" fill="#16325c" stroke="#fde68a"/><text x="850" y="96" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">1. Port Address (Transport — 16-bit)</text><text x="850" y="122" text-anchor="middle" font-size="12" fill="#fff">Selects Process (:80 HTTP, :53 DNS, :51422 Client)</text>
  <rect x="664" y="152" width="372" height="72" rx="8" fill="#16325c" stroke="#6ee7b7"/><text x="850" y="180" text-anchor="middle" font-size="14" font-weight="bold" fill="#6ee7b7">2. Logical IP (Network — 32/128-bit)</text><text x="850" y="206" text-anchor="middle" font-size="12" fill="#fff">End-to-End delivery across Routers (unchanged per hop!)</text>
  <rect x="664" y="236" width="372" height="84" rx="8" fill="#134e4a" stroke="#5eead4"/><text x="850" y="264" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">3. Physical MAC (Data Link — 48-bit)</text><text x="850" y="290" text-anchor="middle" font-size="12" fill="#fff">Hop-to-hop NIC hardware ID — changes at EVERY router!</text>
"""))

    # 2. MOD-02 EXT: Sine Wave Parameters & Line Coding (NRZ vs Manchester)
    svgs.append(("cn_m2_sine_linecode", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Analog Sine Wave: Amplitude (A), Period (T), Freq (f)</text>
  <line x1="56" y1="154" x2="496" y2="154" stroke="#64748b" stroke-width="1.5"/>
  <path d="M 60 154 Q 110 54 160 154 T 260 154 T 360 154 T 460 154" fill="none" stroke="#0369a1" stroke-width="3.5"/>
  <line x1="110" y1="154" x2="110" y2="104" stroke="#c41414" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="122" y="132" font-size="12" font-weight="bold" fill="#c41414">Peak A</text>
  <line x1="60" y1="226" x2="260" y2="226" stroke="#15803d" stroke-width="2.5"/>
  <text x="160" y="246" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">1 Period (T = 1/f)</text>
  <rect x="44" y="264" width="462" height="58" rx="8" fill="#fff" stroke="#0369a1"/>
  <text x="275" y="288" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">85 Hz AC Power → T = 1/85 = 11.76 ms  |  63 ms → f = 15.87 Hz</text>
  <text x="275" y="308" text-anchor="middle" font-size="12" fill="#0d7377">Wavelength λ = Propagation Speed (c) × T = c / f</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Digital Line Coding for Bits:  1  0  0  1  1</text>
  <rect x="574" y="68" width="462" height="72" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="592" y="94" font-size="14" font-weight="bold" fill="#7dd3fc">NRZ-L (Non-Return to Zero Level)</text>
  <text x="592" y="120" font-size="12" fill="#fff">1 = +V, 0 = -V (Problem: long 0000 causes receiver clock drift!)</text>
  <rect x="574" y="152" width="462" height="76" rx="8" fill="#134e4a" stroke="#6ee7b7"/>
  <text x="592" y="178" font-size="14" font-weight="bold" fill="#6ee7b7">Manchester (IEEE 802.3 Ethernet)</text>
  <text x="592" y="204" font-size="12" fill="#fff">0 = High→Low mid-bit; 1 = Low→High mid-bit (Built-in Clock!)</text>
  <rect x="574" y="240" width="462" height="80" rx="8" fill="#16325c" stroke="#fde68a"/>
  <text x="592" y="268" font-size="14" font-weight="bold" fill="#fde68a">Differential Manchester (Token Ring 802.5)</text>
  <text x="592" y="294" font-size="12" fill="#e2e8f0">0 = Transition at START of bit; 1 = No start transition (Noise immune!)</text>
"""))

    # 3. MOD-02 EXT: Sync TDM Math & Stat TDM
    svgs.append(("cn_m2_tdm_math", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Synchronous TDM vs Statistical TDM (With Worked 4 x 1 kbps Example)</text>
  <rect x="44" y="64" width="510" height="252" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
  <text x="299" y="92" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Synchronous TDM (Fixed Time Slots)</text>
  <text x="64" y="122" font-size="13" fill="#0f294a">• 4 inputs x 1 kbps each, 1 bit/unit → Frame = 4 bits total!</text>
  <text x="64" y="148" font-size="13" fill="#0f294a">• Input bit duration = 1 / 1 kbps = 1 ms (1000 μs)</text>
  <text x="64" y="174" font-size="13" font-weight="bold" fill="#15803d">• Output Link Rate = 4 × 1 kbps = 4 kbps (4× faster!)</text>
  <text x="64" y="200" font-size="13" font-weight="bold" fill="#c41414">• Slot duration = 1 ms / 4 = 250 μs (1/n times shorter!)</text>
  <rect x="64" y="224" width="470" height="72" rx="6" fill="#0f294a"/>
  <text x="299" y="252" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">[Ch1 | Ch2 | EMPTY | Ch4] → Fixed slots waste idle bandwidth!</text>
  <text x="299" y="278" text-anchor="middle" font-size="12" fill="#5eead4">Frame Rate = 1000 frames/sec (matches input 1 kbps per slot)</text>

  <rect x="574" y="64" width="462" height="252" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
  <text x="805" y="92" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Statistical / Async TDM (Dynamic Slots!)</text>
  <text x="594" y="126" font-size="13" fill="#0f294a">• Allocates slots ONLY to active stations with data ready.</text>
  <text x="594" y="156" font-size="13" fill="#0f294a">• Zero empty wasted slots! Output speed &lt; sum of inputs.</text>
  <text x="594" y="186" font-size="13" font-weight="bold" fill="#0369a1">• Needs Station Address inside each slot + Input Buffer!</text>
  <rect x="594" y="224" width="422" height="72" rx="6" fill="#fff" stroke="#15803d"/>
  <text x="805" y="254" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">[Addr:1 Data | Addr:4 Data | Addr:1 Data]</text>
  <text x="805" y="278" text-anchor="middle" font-size="12" fill="#334155">Powers Packet Multiplexing, Broadband &amp; VoIP aggregation</text>
"""))

    # 4. MOD-03 EXT: VRC, LRC 2D Parity & Checksum Wrapping
    svgs.append(("cn_m3_vrc_lrc_crc", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">VRC (Row Parity) vs LRC (Column Block Parity)</text>
  <rect x="44" y="64" width="462" height="118" rx="8" fill="#fff" stroke="#0369a1"/>
  <text x="64" y="92" font-size="14" font-weight="bold" fill="#0369a1">VRC (Even Parity — 1 bit per byte)</text>
  <text x="64" y="118" font-size="13" fill="#0f294a">ASCII 'w' = 1110111 (six 1s → even) → append 0 → 11101110</text>
  <text x="64" y="144" font-size="13" fill="#c41414" font-weight="bold">Blind Spot: Fails if ANY EVEN number (2, 4, 6) of bits flip!</text>
  <rect x="44" y="196" width="462" height="126" rx="8" fill="#dcfce7" stroke="#15803d"/>
  <text x="64" y="224" font-size="14" font-weight="bold" fill="#15803d">LRC (Longitudinal Parity Byte Across Matrix)</text>
  <text x="64" y="250" font-size="13" fill="#0f294a">Organizes k bytes as rows; adds 1 bottom parity byte columnwise.</text>
  <text x="64" y="276" font-size="13" fill="#0f294a">Catches most burst errors up to n bits long!</text>
  <text x="64" y="300" font-size="12" font-weight="bold" fill="#b45309">2D VRC+LRC Trap: Rectangle of 4 corners corrupted hides even parity!</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">One's Complement Internet Checksum Steps</text>
  <rect x="574" y="68" width="462" height="62" rx="8" fill="#16325c" stroke="#38bdf8"/><text x="805" y="96" text-anchor="middle" font-size="14" font-weight="bold" fill="#7dd3fc">1. Sum 4-bit Words: 7 + 11 + 12 + 0 + 6 = 36 (100100_2)</text><text x="805" y="118" text-anchor="middle" font-size="12" fill="#fff">Carry out top bits (10)_2 = 2</text>
  <rect x="574" y="142" width="462" height="58" rx="8" fill="#16325c" stroke="#fde68a"/><text x="805" y="170" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">2. Wrap Carry: 0100 + 0010 = 0110 (6)</text><text x="805" y="190" text-anchor="middle" font-size="12" fill="#fff">Keep wrapping until result fits word width!</text>
  <rect x="574" y="212" width="462" height="106" rx="8" fill="#134e4a" stroke="#6ee7b7"/><text x="805" y="242" text-anchor="middle" font-size="14" font-weight="bold" fill="#6ee7b7">3. Complement Checksum = ~(0110) = 1001 (9)</text><text x="805" y="270" text-anchor="middle" font-size="13" fill="#fff">Receiver sums ALL words + Checksum: 0110 + 1001 = 1111</text><text x="805" y="294" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">Complement of 1111 == 0000 → ZERO Errors (Accept!)</text>
"""))

    # 5. MOD-03 EXT: Stop-and-Wait ARQ Flow Scenarios (Lost Frame / Lost ACK)
    svgs.append(("cn_m3_saw_arq_traces", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Stop-and-Wait ARQ: Lost Frame &amp; Lost ACK Traces</text>
  <line x1="90" y1="68" x2="90" y2="306" stroke="#0369a1" stroke-width="3"/><text x="90" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">Sender</text>
  <line x1="330" y1="68" x2="330" y2="306" stroke="#15803d" stroke-width="3"/><text x="330" y="60" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Receiver</text>
  <line x1="90" y1="90" x2="324" y2="115" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arr)"/><text x="210" y="92" text-anchor="middle" font-size="12" font-weight="bold" fill="#0369a1">Frame 0 (OK)</text>
  <line x1="330" y1="120" x2="96" y2="145" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/><text x="210" y="128" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">ACK 1</text>
  <line x1="90" y1="168" x2="215" y2="184" stroke="#c41414" stroke-width="2.5" stroke-dasharray="5,3"/><text x="210" y="166" text-anchor="middle" font-size="12" font-weight="bold" fill="#c41414">Frame 1 LOST (X)</text>
  <text x="415" y="198" text-anchor="middle" font-size="12" font-weight="bold" fill="#b45309">Timeout Expires!</text>
  <line x1="90" y1="226" x2="324" y2="250" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/><text x="210" y="226" text-anchor="middle" font-size="12" font-weight="bold" fill="#0d7377">Resend Frame 1</text>
  <line x1="330" y1="256" x2="96" y2="282" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/><text x="210" y="264" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">ACK 0 (Next Exp!)</text>
  <text x="275" y="324" text-anchor="middle" font-size="12" font-weight="bold" fill="#0f294a">If ACK 0 was lost instead → Receiver discards duplicate Frame 1 safely!</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Piggybacking &amp; Link Layer MAC Addressing</text>
  <rect x="574" y="68" width="462" height="114" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="594" y="96" font-size="15" font-weight="bold" fill="#7dd3fc">Piggybacking (Bidirectional Efficiency)</text>
  <text x="594" y="124" font-size="13" fill="#fff">Instead of sending empty ACK frames, Receiver attaches</text>
  <text x="594" y="148" font-size="13" fill="#6ee7b7">ACK # inside its OWN outgoing return data frame header!</text>
  <rect x="574" y="196" width="462" height="122" rx="8" fill="#134e4a" stroke="#fde68a"/>
  <text x="594" y="226" font-size="15" font-weight="bold" fill="#fde68a">48-Bit MAC Address &amp; Hop-to-Hop ARP</text>
  <text x="594" y="254" font-size="13" fill="#fff">• Unicast (LSB byte0=0), Multicast (=1), Bcast (FF:FF:FF...)</text>
  <text x="594" y="280" font-size="13" fill="#5eead4">• ARP resolves next-hop IP → 48-bit NIC MAC address!</text>
"""))

    # 6. MOD-04 EXT: CSMA Persistence Modes + Hidden/Exposed Terminals
    svgs.append(("cn_m4_csma_persist_cd", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">CSMA Persistence Strategies (Channel Busy → Idle)</text>
  <rect x="44" y="66" width="472" height="74" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="64" y="94" font-size="14" font-weight="bold" fill="#c41414">1-Persistent (Greedy): Sense continuously → Send Prob = 1.0!</text><text x="64" y="120" font-size="12" fill="#0f294a">High collision rate if 2+ waiting nodes send at exact instant channel frees.</text>
  <rect x="44" y="152" width="472" height="74" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="64" y="180" font-size="14" font-weight="bold" fill="#15803d">Non-Persistent (Polite): If busy → Backoff random time before check!</text><text x="64" y="206" font-size="12" fill="#0f294a">Lower collisions yet wastes idle channel time waiting randomly.</text>
  <rect x="44" y="238" width="472" height="82" rx="8" fill="#fff" stroke="#0d7377" stroke-width="1.8"/><text x="64" y="266" font-size="14" font-weight="bold" fill="#0d7377">p-Persistent (Slotted Balance): Send Prob = p; Defer (1−p) next slot</text><text x="64" y="292" font-size="12" fill="#0f294a">Combines low delay of 1-Persistent + low collision of Non-Persistent!</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="810" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">Wi-Fi Hidden vs Exposed Terminal Problems</text>
  <rect x="584" y="66" width="452" height="122" rx="8" fill="#fff" stroke="#c41414" stroke-width="1.8"/>
  <text x="602" y="94" font-size="14" font-weight="bold" fill="#c41414">1. Hidden Terminal (Collisions at AP / B)</text>
  <text x="602" y="120" font-size="13" fill="#0f294a">A (Left) &amp; C (Right) out of range of each other — both sense idle</text>
  <text x="602" y="144" font-size="13" fill="#0f294a">and transmit simultaneously to B → COLLISION at B!</text>
  <text x="602" y="170" font-size="12" font-weight="bold" fill="#15803d">Fix: RTS / CTS virtual carrier sensing reserves channel via NAV timer!</text>

  <rect x="584" y="200" width="452" height="118" rx="8" fill="#fff" stroke="#0369a1" stroke-width="1.8"/>
  <text x="602" y="228" font-size="14" font-weight="bold" fill="#0369a1">2. Exposed Terminal (False Silence Penalty)</text>
  <text x="602" y="254" font-size="13" fill="#0f294a">B sends to A; neighbor C wants to send to D (out of A range).</text>
  <text x="602" y="278" font-size="13" fill="#0f294a">C hears B and wrongly waits silent — wasting spatial reuse!</text>
  <text x="602" y="302" font-size="12" font-weight="bold" fill="#b45309">Both solved in 802.11 via NAV (Network Allocation Vector).</text>
"""))

    # 7. MOD-04 EXT: CDMA Orthogonal Walsh Codes + Worked Alice/Bob Recovery
    svgs.append(("cn_m4_cdma_walsh", 1080, 355, """
  <rect x="20" y="14" width="460" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="250" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">CDMA Orthogonal Walsh Matrices (N = 2^m)</text>
  <rect x="44" y="68" width="412" height="86" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="64" y="96" font-size="14" font-weight="bold" fill="#7dd3fc">W2 (2 Stations):</text>
  <text x="64" y="124" font-size="13" fill="#fff">C1 (Alice) = [+1, +1]    |    C2 (Bob) = [+1, −1]</text>
  <rect x="44" y="168" width="412" height="150" rx="8" fill="#134e4a" stroke="#6ee7b7"/>
  <text x="64" y="196" font-size="14" font-weight="bold" fill="#6ee7b7">W4 (4 Stations) &amp; Size Rule (N = 2^m):</text>
  <text x="64" y="222" font-size="12" fill="#fff">• c1 = [+1,+1,+1,+1]   • c2 = [+1,−1,+1,−1]</text>
  <text x="64" y="244" font-size="12" fill="#fff">• c3 = [+1,+1,−1,−1]   • c4 = [+1,−1,−1,+1]</text>
  <text x="64" y="274" font-size="12" font-weight="bold" fill="#fde68a">90 Stations Example: Must pick next power of 2 → N = 128!</text>
  <text x="64" y="298" font-size="12" fill="#ccfbf1">Orthogonal Dot Product: Ci · Cj = 0 (i != j),  Ci · Ci = N!</text>

  <rect x="500" y="14" width="560" height="326" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>
  <text x="780" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Worked CDMA Encoding &amp; Decoding (Alice &amp; Bob)</text>
  <rect x="524" y="66" width="512" height="82" rx="8" fill="#fff" stroke="#0369a1"/>
  <text x="544" y="94" font-size="14" font-weight="bold" fill="#0369a1">Step 1 — Encode Data Bits (1 → +1, 0 → −1, Silent → 0)</text>
  <text x="544" y="120" font-size="13" fill="#0f294a">Suppose Alice sends bit 1 (+1):  +1 × [+1, +1] = [+1, +1]</text>
  <text x="544" y="140" font-size="13" fill="#0f294a">Suppose Bob sends bit 0 (−1):    −1 × [+1, −1] = [−1, +1]</text>
  <rect x="524" y="160" width="512" height="62" rx="8" fill="#fef3c7" stroke="#b45309"/>
  <text x="780" y="188" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Step 2 — Shared Channel Linear Sum S = [+1,+1] + [−1,+1] = [0, +2]</text>
  <text x="780" y="210" text-anchor="middle" font-size="12" fill="#0f294a">Both chips travel on the EXACT same airwave frequency simultaneously!</text>
  <rect x="524" y="234" width="512" height="86" rx="8" fill="#dcfce7" stroke="#15803d"/>
  <text x="544" y="262" font-size="14" font-weight="bold" fill="#15803d">Step 3 — Receiver Recovers Each Signal Independently (÷ N):</text>
  <text x="544" y="286" font-size="13" fill="#0f294a">• Alice = ([0,+2] · [+1,+1]) / 2 = (0 + 2)/2 = +1 → Bit 1 Recovered!</text>
  <text x="544" y="308" font-size="13" fill="#0f294a">• Bob   = ([0,+2] · [+1,−1]) / 2 = (0 − 2)/2 = −1 → Bit 0 Recovered!</text>
"""))

    # 8. MOD-05 EXT: Router Forwarding Table Longest-Prefix Match & Dijkstra Steps
    svgs.append(("cn_m5_dijkstra_trace", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0369a1">Router Longest-Prefix Match Example (180.70.65.140)</text>
  <rect x="44" y="64" width="462" height="36" rx="6" fill="#0f294a"/>
  <text x="145" y="87" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">Network Prefix</text>
  <text x="315" y="87" text-anchor="middle" font-size="13" font-weight="bold" fill="#5eead4">PrefixLen</text>
  <text x="435" y="87" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Out Port</text>
  <rect x="44" y="102" width="462" height="38" fill="#fff" stroke="#cbd5e1"/><text x="145" y="126" text-anchor="middle" font-size="12">180.70.65.192/26</text><text x="315" y="126" text-anchor="middle" font-size="12">/26 (Miss .140)</text><text x="435" y="126" text-anchor="middle" font-size="12">m2</text>
  <rect x="44" y="140" width="462" height="38" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/><text x="145" y="164" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">180.70.65.128/25</text><text x="315" y="164" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">/25 (MATCHES!)</text><text x="435" y="164" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">m0</text>
  <rect x="44" y="178" width="462" height="38" fill="#f8fafc" stroke="#cbd5e1"/><text x="145" y="202" text-anchor="middle" font-size="12">180.70.0.0/16</text><text x="315" y="202" text-anchor="middle" font-size="12">/16 (Less specific)</text><text x="435" y="202" text-anchor="middle" font-size="12">m1</text>
  <rect x="44" y="216" width="462" height="38" fill="#fff" stroke="#cbd5e1"/><text x="145" y="240" text-anchor="middle" font-size="12">0.0.0.0/0 (Default)</text><text x="315" y="240" text-anchor="middle" font-size="12">/0 Fallback</text><text x="435" y="240" text-anchor="middle" font-size="12">m3</text>
  <text x="275" y="286" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">180.70.65.140 &amp; /25 = 180.70.65.128 → Wins over /16 → Exit m0!</text>
  <text x="275" y="310" text-anchor="middle" font-size="12" fill="#0d7377">Routers sort table longest mask (/32 down to /0) in hardware TCAM.</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Dijkstra Link-State SPF Steps (OSPF Core)</text>
  <rect x="574" y="68" width="462" height="60" rx="8" fill="#16325c" stroke="#38bdf8"/><text x="594" y="94" font-size="14" font-weight="bold" fill="#7dd3fc">1. Init: D[src]=0, all others=∞; Visited N' = {R1}</text><text x="594" y="116" font-size="12" fill="#fff">Direct edges from R1 → R2(2), R3(5)</text>
  <rect x="574" y="140" width="462" height="74" rx="8" fill="#16325c" stroke="#fde68a"/><text x="594" y="166" font-size="14" font-weight="bold" fill="#fde68a">2. Pop Min D[R2]=2 → Relax Neighbors</text><text x="594" y="190" font-size="12" fill="#6ee7b7">D[R3] drops min(5, 2+1) = 3!  D[R4] = 2+7 = 9</text>
  <rect x="574" y="226" width="462" height="92" rx="8" fill="#134e4a" stroke="#6ee7b7"/><text x="594" y="254" font-size="14" font-weight="bold" fill="#6ee7b7">3. Pop Min D[R3]=3 → Relax R4</text><text x="594" y="278" font-size="12" fill="#fff">D[R4] drops min(9, 3+3) = 6!  Shortest Path R1→R2→R3→R4</text><text x="594" y="300" font-size="12" fill="#fde68a">Complexity: O(E log V) with Min-Heap Priority Queue.</text>
"""))

    # 9. MOD-06 EXT: UDP 8B Pseudoheader + Byte-Stream TCP 10001..15000 + SCTP
    svgs.append(("cn_m6_udp_sctp", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">UDP 8-Byte Header + Pseudoheader Checksum</text>
  <rect x="44" y="64" width="231" height="44" rx="6" fill="#0369a1"/><text x="159" y="91" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Source Port (16 bits)</text>
  <rect x="279" y="64" width="227" height="44" rx="6" fill="#0369a1"/><text x="392" y="91" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Dest Port (16 bits)</text>
  <rect x="44" y="112" width="231" height="44" rx="6" fill="#0d7377"/><text x="159" y="139" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Total Length (8 + Data)</text>
  <rect x="279" y="112" width="227" height="44" rx="6" fill="#b45309"/><text x="392" y="139" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Checksum (Optional in v4)</text>
  <rect x="44" y="170" width="462" height="148" rx="8" fill="#fef3c7" stroke="#b45309"/>
  <text x="275" y="198" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Why UDP Uses a 12-Byte IP Pseudoheader</text>
  <text x="275" y="226" text-anchor="middle" font-size="13" fill="#0f294a">Includes Src IP + Dst IP + Zero + Protocol(17) + UDP Len</text>
  <text x="275" y="252" text-anchor="middle" font-size="13" fill="#0f294a">Prevents misrouted IP datagrams from silent delivery to wrong PC!</text>
  <text x="275" y="282" text-anchor="middle" font-size="12" font-weight="bold" fill="#c41414">Formula: UDP Data Bytes = Total IP Length − IP Hdr − 8 Bytes</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">TCP Byte-Stream Example (5000 B from Seq 10001) &amp; SCTP</text>
  <rect x="574" y="68" width="462" height="118" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="805" y="96" text-anchor="middle" font-size="14" font-weight="bold" fill="#7dd3fc">5 Segments × 1000 Bytes = Sequence Numbers:</text>
  <text x="805" y="122" text-anchor="middle" font-size="13" fill="#fff">Seg1: 10001..11000 (Seq=10001) | Seg2: 11001..12000 (Seq=11001)</text>
  <text x="805" y="146" text-anchor="middle" font-size="13" fill="#fff">Seg3: 12001 | Seg4: 13001 | Seg5: 14001..15000</text>
  <text x="805" y="170" text-anchor="middle" font-size="13" font-weight="bold" fill="#6ee7b7">Receiver sends ACK = 15001 (= Next Expected Byte!)</text>
  <rect x="574" y="200" width="462" height="118" rx="8" fill="#134e4a" stroke="#fde68a"/>
  <text x="805" y="228" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">SCTP (Stream Control Transmission Protocol)</text>
  <text x="805" y="256" text-anchor="middle" font-size="13" fill="#fff">• Message-Oriented + Multi-Streaming (No Head-of-Line block!)</text>
  <text x="805" y="282" text-anchor="middle" font-size="13" fill="#5eead4">• Multi-Homing: Failover across 2 NICs/ISPs seamlessly!</text>
"""))

    # 10. MOD-07 EXT: HTTP 1.0 vs 1.1 Persistent + URL Anatomy
    svgs.append(("cn_m7_http_persist", 1080, 355, """
  <rect x="20" y="14" width="1040" height="92" rx="10" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">URL Anatomy (4 Parts):   http://www.ppsu.ac.in:80/soe/ce/</text>
  <g text-anchor="middle" font-size="13" font-weight="bold">
    <rect x="52" y="56" width="180" height="36" rx="6" fill="#0369a1"/><text x="142" y="79" fill="#fff">Protocol: http</text>
    <rect x="252" y="56" width="320" height="36" rx="6" fill="#15803d"/><text x="412" y="79" fill="#fff">Host Server: www.ppsu.ac.in</text>
    <rect x="592" y="56" width="180" height="36" rx="6" fill="#b45309"/><text x="682" y="79" fill="#fff">Port: :80 (Default)</text>
    <rect x="792" y="56" width="236" height="36" rx="6" fill="#0d7377"/><text x="910" y="79" fill="#fff">Resource Path: /soe/ce/</text>
  </g>

  <rect x="20" y="122" width="510" height="218" rx="12" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="275" y="150" text-anchor="middle" font-size="17" font-weight="bold" fill="#c41414">HTTP 1.0 — Non-Persistent (1 Socket/File)</text>
  <text x="44" y="182" font-size="13" fill="#0f294a">• Opens NEW TCP 3-Way Handshake per HTML, CSS, Image!</text>
  <text x="44" y="210" font-size="13" fill="#0f294a">• Each tiny image costs 2 RTT (1 TCP + 1 HTTP GET) + OS RAM!</text>
  <text x="44" y="238" font-size="13" font-weight="bold" fill="#c41414">• 10 images = 10 TCP handshakes (~20+ RTT total delay!)</text>
  <rect x="44" y="258" width="462" height="62" rx="8" fill="#fff" stroke="#c41414"/><text x="275" y="294" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Closes connection immediately after every single file response!</text>

  <rect x="550" y="122" width="510" height="218" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="805" y="150" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">HTTP 1.1 — Persistent Keep-Alive (Default!)</text>
  <text x="574" y="182" font-size="13" fill="#0f294a">• Keeps ONE open TCP pipe for ALL webpage resources!</text>
  <text x="574" y="210" font-size="13" fill="#0f294a">• Pipelining sends back-to-back GET requests without waiting!</text>
  <text x="574" y="238" font-size="13" font-weight="bold" fill="#15803d">• Cuts latency &amp; server CPU overhead by over 50% cleanly!</text>
  <rect x="574" y="258" width="462" height="62" rx="8" fill="#0f294a"/><text x="805" y="294" text-anchor="middle" font-size="13" font-weight="bold" fill="#6ee7b7">HTTP/2 &amp; HTTP/3 (QUIC) multiplex parallel streams over 1 pipe!</text>
"""))

    return svgs


if __name__ == "__main__":
    p = render_svg_batch(get_cn_ext_svgs(), OUT_DIR, TMP_DIR)
    print(f"Rendered {len(p)} Extra CN Cambria SVG PNGs cleanly -> {OUT_DIR}")
