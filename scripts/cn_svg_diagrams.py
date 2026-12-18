"""Generate 24 crisp Cambria-font SVG diagrams & 4 vector covers for SECE2240 Computer Networks."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch


def get_cn_cover_svgs() -> list[tuple[str, int, int, str]]:
    """4 flat vector covers on #ffffff matching our Navy/Teal/Blue/Amber academic style."""
    covers = []
    # 1. Intro & Physical Layer Cover (Mesh Nodes + Digital Signal Waveform + Fiber)
    covers.append(("cover_cn_intro_phy", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Left Star/Mesh Topology -->
  <circle cx="176" cy="218" r="34" fill="#0f294a"/>
  <circle cx="176" cy="218" r="14" fill="#5eead4"/>
  <line x1="176" y1="218" x2="92" y2="112" stroke="#0369a1" stroke-width="3.5"/>
  <line x1="176" y1="218" x2="262" y2="112" stroke="#0d7377" stroke-width="3.5"/>
  <line x1="176" y1="218" x2="88" y2="318" stroke="#d97706" stroke-width="3.5"/>
  <line x1="176" y1="218" x2="266" y2="318" stroke="#15803d" stroke-width="3.5"/>
  <line x1="92" y1="112" x2="262" y2="112" stroke="#cbd5e1" stroke-width="2.2" stroke-dasharray="6,4"/>
  <circle cx="92" cy="112" r="24" fill="#0369a1"/>
  <circle cx="262" cy="112" r="24" fill="#0d7377"/>
  <circle cx="88" cy="318" r="24" fill="#d97706"/>
  <circle cx="266" cy="318" r="24" fill="#15803d"/>

  <!-- Right 7-Layer Protocol Stack + Waveform -->
  <rect x="346" y="76" width="246" height="176" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="3"/>
  <rect x="368" y="96" width="202" height="24" rx="5" fill="#0369a1"/>
  <rect x="368" y="128" width="202" height="24" rx="5" fill="#0d7377"/>
  <rect x="368" y="160" width="202" height="24" rx="5" fill="#d97706"/>
  <rect x="368" y="192" width="202" height="24" rx="5" fill="#0f294a"/>
  <rect x="368" y="224" width="202" height="16" rx="4" fill="#15803d"/>

  <!-- Digital Square Signal Card -->
  <rect x="346" y="274" width="246" height="96" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="3"/>
  <polyline points="366,342 396,342 396,300 434,300 434,342 472,342 472,300 508,300 508,342 542,342 542,300 572,300"
            fill="none" stroke="#5eead4" stroke-width="4" stroke-linejoin="round"/>
"""))

    # 2. DLL Framing/CRC & MAC Collision CSMA Cover
    covers.append(("cover_cn_dll_mac", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Top Encapsulated Frame Bar -->
  <rect x="52" y="78" width="536" height="82" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="3.2"/>
  <rect x="72" y="98" width="96" height="42" rx="6" fill="#0f294a"/>
  <rect x="176" y="98" width="286" height="42" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.5"/>
  <rect x="470" y="98" width="98" height="42" rx="6" fill="#d97706"/>

  <!-- Shared Bus Channel + Collision Spark -->
  <line x1="66" y1="264" x2="574" y2="264" stroke="#0f294a" stroke-width="7" stroke-linecap="round"/>
  <rect x="92" y="190" width="92" height="44" rx="8" fill="#0369a1"/>
  <line x1="138" y1="234" x2="138" y2="264" stroke="#0369a1" stroke-width="3.5"/>
  <rect x="274" y="190" width="92" height="44" rx="8" fill="#0d7377"/>
  <line x1="320" y1="234" x2="320" y2="264" stroke="#0d7377" stroke-width="3.5"/>
  <rect x="456" y="190" width="92" height="44" rx="8" fill="#15803d"/>
  <line x1="502" y1="234" x2="502" y2="264" stroke="#15803d" stroke-width="3.5"/>

  <!-- Sliding Window ACK Loop -->
  <rect x="116" y="302" width="408" height="72" rx="12" fill="#ccfbf1" stroke="#0d7377" stroke-width="3"/>
  <rect x="142" y="320" width="44" height="36" rx="5" fill="#15803d"/>
  <rect x="196" y="320" width="44" height="36" rx="5" fill="#15803d"/>
  <rect x="250" y="320" width="44" height="36" rx="5" fill="#0369a1"/>
  <rect x="304" y="320" width="44" height="36" rx="5" fill="#0369a1"/>
  <rect x="358" y="320" width="44" height="36" rx="5" fill="#ffffff" stroke="#0d7377" stroke-width="2"/>
  <rect x="412" y="320" width="44" height="36" rx="5" fill="#ffffff" stroke="#0d7377" stroke-width="2"/>
  <rect x="242" y="313" width="114" height="50" rx="7" fill="none" stroke="#c41414" stroke-width="3.2"/>
"""))

    # 3. Network Layer Routing Graph & Transport TCP Handshake Cover
    covers.append(("cover_cn_net_trans", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Left Shortest-Path Router Graph -->
  <rect x="46" y="72" width="290" height="300" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="3"/>
  <line x1="110" y1="140" x2="270" y2="140" stroke="#0d7377" stroke-width="4.5"/>
  <line x1="110" y1="140" x2="110" y2="296" stroke="#cbd5e1" stroke-width="3"/>
  <line x1="270" y1="140" x2="110" y2="296" stroke="#0d7377" stroke-width="4.5"/>
  <line x1="110" y1="296" x2="270" y2="296" stroke="#0d7377" stroke-width="4.5"/>
  <line x1="270" y1="140" x2="270" y2="296" stroke="#cbd5e1" stroke-width="3"/>
  <circle cx="110" cy="140" r="28" fill="#0f294a"/><circle cx="110" cy="140" r="10" fill="#5eead4"/>
  <circle cx="270" cy="140" r="28" fill="#0369a1"/><circle cx="270" cy="140" r="10" fill="#fde68a"/>
  <circle cx="110" cy="296" r="28" fill="#0d7377"/><circle cx="110" cy="296" r="10" fill="#ffffff"/>
  <circle cx="270" cy="296" r="28" fill="#15803d"/><circle cx="270" cy="296" r="10" fill="#6ee7b7"/>

  <!-- Right 3-Way Handshake / Congestion Sawtooth -->
  <rect x="364" y="72" width="230" height="146" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="3"/>
  <line x1="400" y1="100" x2="400" y2="196" stroke="#0f294a" stroke-width="4"/>
  <line x1="556" y1="100" x2="556" y2="196" stroke="#0d7377" stroke-width="4"/>
  <line x1="404" y1="110" x2="550" y2="132" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="552" y1="146" x2="406" y2="168" stroke="#d97706" stroke-width="3.2" marker-end="url(#arr)"/>
  <line x1="404" y1="180" x2="550" y2="194" stroke="#15803d" stroke-width="3.2" marker-end="url(#arrG)"/>

  <rect x="364" y="236" width="230" height="136" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="3"/>
  <polyline points="384,344 414,334 440,272 440,322 496,264 496,314 558,284"
            fill="none" stroke="#6ee7b7" stroke-width="4" stroke-linejoin="round"/>
"""))

    # 4. Application Layer Client-Server, DNS & Wireshark Cover
    covers.append(("cover_cn_app_labs", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Browser Client -->
  <rect x="46" y="124" width="166" height="186" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="3.2"/>
  <rect x="46" y="124" width="166" height="34" rx="10" fill="#0369a1"/>
  <circle cx="70" cy="141" r="5" fill="#fde68a"/><circle cx="88" cy="141" r="5" fill="#5eead4"/>
  <rect x="68" y="180" width="122" height="22" rx="4" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
  <rect x="68" y="218" width="122" height="66" rx="6" fill="#ffffff" stroke="#0d7377" stroke-width="2"/>

  <!-- Cloud DNS + HTTP Bidirectional Arrows -->
  <line x1="216" y1="184" x2="412" y2="122" stroke="#0369a1" stroke-width="3.5" marker-end="url(#arrB)"/>
  <line x1="412" y1="254" x2="216" y2="254" stroke="#0d7377" stroke-width="3.5" marker-end="url(#arrT)"/>
  <line x1="216" y1="288" x2="412" y2="334" stroke="#d97706" stroke-width="3.5" marker-end="url(#arr)"/>

  <!-- DNS / Web / Mail Server Stack -->
  <rect x="418" y="76" width="174" height="82" rx="10" fill="#0f294a"/>
  <circle cx="454" cy="117" r="14" fill="#5eead4"/>
  <rect x="484" y="106" width="84" height="20" rx="4" fill="#7dd3fc"/>

  <rect x="418" y="182" width="174" height="82" rx="10" fill="#0d7377"/>
  <circle cx="454" cy="223" r="14" fill="#fde68a"/>
  <rect x="484" y="212" width="84" height="20" rx="4" fill="#ffffff"/>

  <rect x="418" y="288" width="174" height="82" rx="10" fill="#15803d"/>
  <circle cx="454" cy="329" r="14" fill="#ffffff"/>
  <rect x="484" y="318" width="84" height="20" rx="4" fill="#bbf7d0"/>
"""))
    return covers


def get_cn_svg_specs() -> list[tuple[str, int, int, str]]:
    svgs = []

    # 1. Network Topologies & Types
    svgs.append(("cn_m1_topologies", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Physical Network Topologies &amp; Scale (PAN → LAN → MAN → WAN)</text>
  <g text-anchor="middle" font-weight="bold" font-size="13">
    <rect x="40" y="66" width="235" height="252" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
    <text x="157" y="94" font-size="16" fill="#0369a1">1. Bus Topology</text>
    <line x1="66" y1="168" x2="248" y2="168" stroke="#0f294a" stroke-width="4"/>
    <line x1="96" y1="130" x2="96" y2="168" stroke="#0369a1" stroke-width="2"/><circle cx="96" cy="122" r="12" fill="#0369a1"/>
    <line x1="157" y1="130" x2="157" y2="168" stroke="#0369a1" stroke-width="2"/><circle cx="157" cy="122" r="12" fill="#0369a1"/>
    <line x1="218" y1="130" x2="218" y2="168" stroke="#0369a1" stroke-width="2"/><circle cx="218" cy="122" r="12" fill="#0369a1"/>
    <text x="157" y="232" fill="#0f294a" font-weight="normal">Single shared backbone cable</text>
    <text x="157" y="264" fill="#c41414">1 break stops ENTIRE LAN!</text>

    <rect x="294" y="66" width="235" height="252" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="1.8"/>
    <text x="411" y="94" font-size="16" fill="#0d7377">2. Star (Modern LAN)</text>
    <rect x="389" y="152" width="44" height="32" rx="5" fill="#0f294a"/><text x="411" y="172" font-size="11" fill="#5eead4">Switch</text>
    <line x1="411" y1="152" x2="352" y2="118" stroke="#0d7377" stroke-width="2"/><circle cx="348" cy="116" r="11" fill="#0d7377"/>
    <line x1="411" y1="152" x2="470" y2="118" stroke="#0d7377" stroke-width="2"/><circle cx="474" cy="116" r="11" fill="#0d7377"/>
    <line x1="411" y1="184" x2="352" y2="212" stroke="#0d7377" stroke-width="2"/><circle cx="348" cy="214" r="11" fill="#0d7377"/>
    <line x1="411" y1="184" x2="470" y2="212" stroke="#0d7377" stroke-width="2"/><circle cx="474" cy="214" r="11" fill="#0d7377"/>
    <text x="411" y="256" fill="#15803d">Easy fault isolation!</text><text x="411" y="280" fill="#334155" font-weight="normal">Hub/Switch = single point</text>

    <rect x="548" y="66" width="235" height="252" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
    <text x="665" y="94" font-size="16" fill="#b45309">3. Ring Topology</text>
    <circle cx="665" cy="166" r="46" fill="none" stroke="#b45309" stroke-width="3"/>
    <circle cx="665" cy="120" r="12" fill="#b45309"/><circle cx="711" cy="166" r="12" fill="#b45309"/>
    <circle cx="665" cy="212" r="12" fill="#b45309"/><circle cx="619" cy="166" r="12" fill="#b45309"/>
    <text x="665" y="256" fill="#0f294a" font-weight="normal">Token passes unidirectionally</text>
    <text x="665" y="280" fill="#b45309">Dual ring (FDDI) adds backup</text>

    <rect x="802" y="66" width="238" height="252" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
    <text x="921" y="94" font-size="16" fill="#15803d">4. Mesh (n(n-1)/2 Links)</text>
    <line x1="874" y1="126" x2="968" y2="126" stroke="#15803d" stroke-width="2"/>
    <line x1="874" y1="126" x2="874" y2="206" stroke="#15803d" stroke-width="2"/>
    <line x1="874" y1="126" x2="968" y2="206" stroke="#15803d" stroke-width="2"/>
    <line x1="968" y1="126" x2="874" y2="206" stroke="#15803d" stroke-width="2"/>
    <line x1="968" y1="126" x2="968" y2="206" stroke="#15803d" stroke-width="2"/>
    <line x1="874" y1="206" x2="968" y2="206" stroke="#15803d" stroke-width="2"/>
    <circle cx="874" cy="126" r="12" fill="#15803d"/><circle cx="968" cy="126" r="12" fill="#15803d"/>
    <circle cx="874" cy="206" r="12" fill="#15803d"/><circle cx="968" cy="206" r="12" fill="#15803d"/>
    <text x="921" y="256" fill="#15803d">Highest fault tolerance!</text>
    <text x="921" y="280" fill="#c41414" font-weight="normal">Costly cabling (Backbone WAN)</text>
  </g>
"""))

    # 2. OSI 7-Layer vs TCP/IP Reference Model & Encapsulation
    svgs.append(("cn_m1_osi_tcpip", 1080, 355, """
  <rect x="20" y="14" width="660" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="350" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">OSI (7 Layers) vs TCP/IP Suite (4/5 Layers) &amp; PDU Names</text>
  <g font-size="13" font-weight="bold" text-anchor="middle">
    <rect x="44" y="60" width="210" height="32" rx="5" fill="#0369a1"/><text x="149" y="81" fill="#fff">7. Application (HTTP, DNS)</text>
    <rect x="44" y="96" width="210" height="32" rx="5" fill="#0369a1"/><text x="149" y="117" fill="#fff">6. Presentation (SSL, JPEG)</text>
    <rect x="44" y="132" width="210" height="32" rx="5" fill="#0369a1"/><text x="149" y="153" fill="#fff">5. Session (Sync/Dialog)</text>
    <rect x="44" y="168" width="210" height="32" rx="5" fill="#0d7377"/><text x="149" y="189" fill="#fff">4. Transport (TCP, UDP)</text>
    <rect x="44" y="204" width="210" height="32" rx="5" fill="#15803d"/><text x="149" y="225" fill="#fff">3. Network (IP, ICMP, OSPF)</text>
    <rect x="44" y="240" width="210" height="32" rx="5" fill="#b45309"/><text x="149" y="261" fill="#fff">2. Data Link (MAC, Ethernet)</text>
    <rect x="44" y="276" width="210" height="32" rx="5" fill="#0f294a"/><text x="149" y="297" fill="#5eead4">1. Physical (Bits, Cables)</text>

    <!-- TCP/IP mapping -->
    <rect x="280" y="60" width="180" height="104" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/><text x="370" y="118" fill="#0369a1">Application Layer</text>
    <rect x="280" y="168" width="180" height="32" rx="5" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/><text x="370" y="189" fill="#0d7377">Transport</text>
    <rect x="280" y="204" width="180" height="32" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="370" y="225" fill="#15803d">Internet Layer</text>
    <rect x="280" y="240" width="180" height="68" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="370" y="279" fill="#b45309">Network Access</text>

    <!-- PDUs & Addressing -->
    <rect x="480" y="60" width="180" height="104" rx="6" fill="#fff" stroke="#cbd5e1"/><text x="570" y="106" fill="#0f294a">PDU: Data Message</text><text x="570" y="132" font-size="12" fill="#475569">Domain Name / URL</text>
    <rect x="480" y="168" width="180" height="32" rx="5" fill="#fff" stroke="#cbd5e1"/><text x="570" y="189" fill="#0d7377">Segment (Port #)</text>
    <rect x="480" y="204" width="180" height="32" rx="5" fill="#fff" stroke="#cbd5e1"/><text x="570" y="225" fill="#15803d">Packet (IP Addr)</text>
    <rect x="480" y="240" width="180" height="32" rx="5" fill="#fff" stroke="#cbd5e1"/><text x="570" y="261" fill="#b45309">Frame (MAC Addr)</text>
    <rect x="480" y="276" width="180" height="32" rx="5" fill="#fff" stroke="#cbd5e1"/><text x="570" y="297" fill="#c41414">Raw Bits (0 / 1)</text>
  </g>

  <rect x="700" y="14" width="360" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="880" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#fde68a">Standards Bodies &amp; Design Rules</text>
  <text x="720" y="84" font-size="14" font-weight="bold" fill="#7dd3fc">• IEEE 802.3 (Ethernet) &amp; 802.11 (Wi-Fi)</text>
  <text x="720" y="114" font-size="14" font-weight="bold" fill="#5eead4">• IETF (RFCs: TCP, IP, HTTP, DNS)</text>
  <text x="720" y="144" font-size="14" font-weight="bold" fill="#6ee7b7">• ISO (7-Layer OSI Reference Model)</text>
  <text x="720" y="174" font-size="14" font-weight="bold" fill="#fde68a">• ITU-T (Telecom, ISDN, Fiber Stds)</text>
  <rect x="720" y="202" width="320" height="114" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="880" y="232" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Key Layering Design Issues:</text>
  <text x="880" y="258" text-anchor="middle" font-size="13" fill="#e2e8f0">Addressing, Error/Flow Control,</text>
  <text x="880" y="280" text-anchor="middle" font-size="13" fill="#e2e8f0">Muxing, Routing &amp; Encapsulation</text>
  <text x="880" y="302" text-anchor="middle" font-size="12" fill="#fda4af">(Peer Layer N ↔ Peer Layer N logic)</text>
"""))

    # 3. Physical Layer Media & Multiplexing (FDM, TDM, WDM)
    svgs.append(("cn_m2_media_mux", 1080, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="265" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Guided vs Unguided Transmission Media</text>
  <rect x="44" y="64" width="442" height="62" rx="8" fill="#fff" stroke="#0369a1"/><text x="62" y="90" font-size="14" font-weight="bold" fill="#0369a1">1. Twisted Pair (UTP/STP):</text><text x="245" y="90" font-size="13" fill="#0f294a">Cat5e/6 LAN (100m, RJ-45)</text><text x="62" y="112" font-size="12" fill="#475569">Twisting cancels electromagnetic crosstalk noise cheaply!</text>
  <rect x="44" y="136" width="442" height="58" rx="8" fill="#fff" stroke="#0d7377"/><text x="62" y="162" font-size="14" font-weight="bold" fill="#0d7377">2. Coaxial Cable:</text><text x="215" y="162" font-size="13" fill="#0f294a">Shielded copper (Cable TV / Broadband)</text><text x="62" y="182" font-size="12" fill="#475569">Higher shielding &amp; frequency span than unshielded twisted pair.</text>
  <rect x="44" y="204" width="442" height="62" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="62" y="230" font-size="14" font-weight="bold" fill="#15803d">3. Optical Fiber (Fastest!):</text><text x="245" y="230" font-size="13" fill="#0f294a">Total Internal Reflection of Light</text><text x="62" y="252" font-size="12" fill="#15803d">Tbps speeds, 100 km spans, 100% EMI noise immune!</text>
  <rect x="44" y="276" width="442" height="48" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="265" y="305" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">Unguided Wireless: Radio (Wi-Fi/5G) • Microwave (LOS) • Infrared</text>

  <rect x="530" y="14" width="530" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="795" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Multiplexing: Sharing 1 Link Across N Users</text>
  <rect x="556" y="66" width="478" height="76" rx="8" fill="#fff" stroke="#0369a1"/><text x="576" y="94" font-size="15" font-weight="bold" fill="#0369a1">FDM (Frequency-Division Mux — Analog)</text><text x="576" y="120" font-size="13" fill="#0f294a">Splits Bandwidth into separate Frequency Channels (FM Radio, TV)</text>
  <rect x="556" y="154" width="478" height="76" rx="8" fill="#fff" stroke="#15803d"/><text x="576" y="182" font-size="15" font-weight="bold" fill="#15803d">TDM (Time-Division Mux — Digital)</text><text x="576" y="208" font-size="13" fill="#0f294a">Gives each user rotating Time Slots (Sync TDM vs Statistical TDM)</text>
  <rect x="556" y="242" width="478" height="78" rx="8" fill="#0f294a"/><text x="576" y="270" font-size="15" font-weight="bold" fill="#fde68a">WDM (Fiber Colors) &amp; CDM (Spread Codes)</text><text x="576" y="296" font-size="13" fill="#5eead4">WDM combines distinct laser colors; CDM separates users via orthogonal codes!</text>
"""))

    # 4. Switching Techniques & Channel Capacity
    svgs.append(("cn_m2_switching", 1080, 355, """
  <rect x="20" y="14" width="600" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="320" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Network Switching: Circuit vs Datagram Packet vs Virtual Circuit</text>
  <rect x="44" y="64" width="552" height="78" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="64" y="92" font-size="15" font-weight="bold" fill="#0369a1">1. Circuit Switching (Classic PSTN Voice Call)</text><text x="64" y="118" font-size="13" fill="#0f294a">Reserves dedicated end-to-end physical path (Setup → Data → Teardown; wastes idle silent time!)</text>
  <rect x="44" y="156" width="552" height="82" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="64" y="184" font-size="15" font-weight="bold" fill="#15803d">2. Packet Switching — Datagram (Internet IP)</text><text x="64" y="208" font-size="13" fill="#0f294a">Splits data into independent packets; each routed dynamically (High link sharing, out-of-order risk)</text>
  <rect x="44" y="250" width="552" height="74" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="64" y="278" font-size="15" font-weight="bold" fill="#b45309">3. Virtual-Circuit Packet Switching (ATM / MPLS)</text><text x="64" y="304" font-size="13" fill="#0f294a">Pre-computes logical route with VCI label — delivers packets strictly IN-ORDER!</text>

  <rect x="640" y="14" width="420" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="850" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">Bandwidth &amp; Channel Capacity Laws</text>
  <rect x="664" y="68" width="372" height="88" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="850" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#7dd3fc">Nyquist Bit Rate (Noiseless Channel):</text>
  <text x="850" y="128" text-anchor="middle" font-size="18" font-weight="bold" fill="#fde68a">Max BitRate = 2 · B · log2(L)</text>
  <rect x="664" y="172" width="372" height="88" rx="8" fill="#16325c" stroke="#6ee7b7"/>
  <text x="850" y="200" text-anchor="middle" font-size="15" font-weight="bold" fill="#6ee7b7">Shannon Capacity (Noisy Channel):</text>
  <text x="850" y="232" text-anchor="middle" font-size="18" font-weight="bold" fill="#fde68a">C = B · log2(1 + SNR)</text>
  <text x="850" y="294" text-anchor="middle" font-size="13" font-weight="bold" fill="#fda4af">ISDN (B+D Digital Lines) &amp; ATM (Fixed 53-Byte Cells)</text>
"""))

    # 5. DLL Framing & CRC-4 Division (Verified)
    svgs.append(("cn_m3_framing_err", 1080, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="265" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Data Link Framing: Byte &amp; Bit Stuffing</text>
  <rect x="44" y="66" width="442" height="72" rx="8" fill="#fff" stroke="#0369a1"/><text x="62" y="94" font-size="14" font-weight="bold" fill="#0369a1">1. Character Count:</text><text x="205" y="94" font-size="13" fill="#c41414">Corrupt count byte ruins sync!</text><text x="62" y="118" font-size="12" fill="#334155">Rarely used alone today because 1 bit flip cascades to all frames.</text>
  <rect x="44" y="152" width="442" height="74" rx="8" fill="#fff" stroke="#0d7377"/><text x="62" y="180" font-size="14" font-weight="bold" fill="#0d7377">2. Byte Stuffing:</text><text x="195" y="180" font-size="13" fill="#0f294a">Insert ESC before data FLAG/ESC!</text><text x="62" y="204" font-size="12" fill="#334155">Data '[FLAG]' → stuffed as '[ESC][FLAG]' so receiver knows it's data.</text>
  <rect x="44" y="240" width="442" height="80" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="62" y="268" font-size="14" font-weight="bold" fill="#15803d">3. Bit Stuffing (Flag 01111110):</text><text x="62" y="294" font-size="13" fill="#0f294a">After FIVE consecutive 1s ('11111'), stuff '0' cleanly!</text>

  <rect x="530" y="14" width="530" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="795" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">CRC Error Detection (Verified Binary Division)</text>
  <rect x="556" y="68" width="478" height="78" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="795" y="96" text-anchor="middle" font-size="14" font-weight="bold" fill="#7dd3fc">Data = 1101011011   |   Generator Poly = 10011 (x^4 + x + 1)</text>
  <text x="795" y="124" text-anchor="middle" font-size="13" fill="#e2e8f0">1. Append (r = 4) Zeros → Dividend = 1101011011 0000</text>
  <rect x="556" y="160" width="478" height="78" rx="8" fill="#16325c" stroke="#fde68a"/>
  <text x="795" y="188" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">2. Modulo-2 (XOR) Divide by 10011 → Remainder = 1110</text>
  <text x="795" y="216" text-anchor="middle" font-size="13" fill="#6ee7b7">3. Transmitted Codeword = 1101011011 1110 (14 bits)</text>
  <rect x="556" y="252" width="478" height="66" rx="8" fill="#134e4a" stroke="#5eead4"/>
  <text x="795" y="280" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Receiver checks Codeword % 10011: Remainder == 0000 → ACCEPT!</text>
  <text x="795" y="304" text-anchor="middle" font-size="12" fill="#fda4af">Any single, double, or burst error &lt;= 4 bits produces Remainder != 0!</text>
"""))

    # 6. Hamming Code & ARQ Sliding Window Flow Control
    svgs.append(("cn_m3_hamming_arq", 1080, 355, """
  <rect x="20" y="14" width="480" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="260" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">Hamming(7,4) Single-Bit Error Correction</text>
  <text x="260" y="70" text-anchor="middle" font-size="13" fill="#0f294a">Parity bits sit at Powers of 2 (1, 2, 4, 8...): 2^r ≥ d + r + 1</text>
  <g text-anchor="middle" font-weight="bold" font-size="13">
    <rect x="44" y="90" width="54" height="52" rx="5" fill="#c41414"/><text x="71" y="114" fill="#fff">p1</text><text x="71" y="132" fill="#fde68a">0</text>
    <rect x="104" y="90" width="54" height="52" rx="5" fill="#c41414"/><text x="131" y="114" fill="#fff">p2</text><text x="131" y="132" fill="#fde68a">1</text>
    <rect x="164" y="90" width="54" height="52" rx="5" fill="#0369a1"/><text x="191" y="114" fill="#fff">d3</text><text x="191" y="132" fill="#fff">1</text>
    <rect x="224" y="90" width="54" height="52" rx="5" fill="#c41414"/><text x="251" y="114" fill="#fff">p4</text><text x="251" y="132" fill="#fde68a">0</text>
    <rect x="284" y="90" width="54" height="52" rx="5" fill="#0369a1"/><text x="311" y="114" fill="#fff">d5</text><text x="311" y="132" fill="#fff">0</text>
    <rect x="344" y="90" width="54" height="52" rx="5" fill="#0369a1"/><text x="371" y="114" fill="#fff">d6</text><text x="371" y="132" fill="#fff">1</text>
    <rect x="404" y="90" width="54" height="52" rx="5" fill="#0369a1"/><text x="431" y="114" fill="#fff">d7</text><text x="431" y="132" fill="#fff">1</text>
  </g>
  <rect x="44" y="164" width="432" height="150" rx="8" fill="#fff" stroke="#b45309"/>
  <text x="260" y="192" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Verified Example: Data = 1011 → Codeword = 0110011</text>
  <text x="260" y="220" text-anchor="middle" font-size="13" fill="#334155">• p1 covers {1,3,5,7} • p2 covers {2,3,6,7} • p4 covers {4,5,6,7}</text>
  <text x="260" y="248" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Suppose noise flips Pos 6! Syndrome (c4 c2 c1) = 110 (binary 6!)</text>
  <text x="260" y="280" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Receiver flips bit #6 back automatically — Zero retransmission needed!</text>

  <rect x="520" y="14" width="540" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="790" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">ARQ Error &amp; Flow Control Protocols</text>
  <rect x="544" y="64" width="492" height="72" rx="8" fill="#fff" stroke="#0369a1"/><text x="562" y="92" font-size="14" font-weight="bold" fill="#0369a1">1. Stop-and-Wait ARQ (Ws = 1, Wr = 1)</text><text x="562" y="118" font-size="13" fill="#0f294a">Send 1 frame, wait 1 RTT for ACK (slow on long links; 1-bit seq 0/1)</text>
  <rect x="544" y="148" width="492" height="78" rx="8" fill="#fff" stroke="#b45309"/><text x="562" y="176" font-size="14" font-weight="bold" fill="#b45309">2. Go-Back-N ARQ (Ws = 2^m − 1, Wr = 1)</text><text x="562" y="202" font-size="13" fill="#0f294a">Pipelined! Lost frame K forces re-sending K, K+1, K+2... (wastes BW!)</text>
  <rect x="544" y="238" width="492" height="82" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/><text x="562" y="266" font-size="14" font-weight="bold" fill="#15803d">3. Selective Repeat ARQ (Ws = Wr = 2^(m−1))</text><text x="562" y="292" font-size="13" fill="#0f294a">Receiver buffers out-of-order frames &amp; re-sends ONLY lost frame K via NACK!</text>
"""))

    # 7. MAC Random Access: ALOHA, CSMA/CD & CSMA/CA
    svgs.append(("cn_m4_aloha_csma", 1080, 355, """
  <rect x="20" y="14" width="470" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="255" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Pure ALOHA vs Slotted ALOHA Throughput</text>
  <rect x="44" y="66" width="422" height="104" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="255" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Pure ALOHA: Send Anytime (Vulnerable = 2 · T_fr)</text><text x="255" y="124" text-anchor="middle" font-size="14" fill="#0f294a">S = G · e^(−2G)  →  Max at G = 0.5  =  18.39%</text><text x="255" y="150" text-anchor="middle" font-size="12" fill="#334155">Over 81% bandwidth lost to overlapping partial collisions!</text>
  <rect x="44" y="186" width="422" height="104" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="255" y="216" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Slotted ALOHA: Sync Start of Time Slot (T_fr)</text><text x="255" y="244" text-anchor="middle" font-size="14" fill="#0f294a">S = G · e^(−G)  →  Max at G = 1.0  =  36.79%</text><text x="255" y="270" text-anchor="middle" font-size="12" fill="#15803d">DOUBLES efficiency by aligning transmissions strictly on slots!</text>
  <text x="255" y="318" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">Carrier Sense Multiple Access (CSMA): Listen Before Talk!</text>

  <rect x="510" y="14" width="550" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="785" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">CSMA/CD (Wired Ethernet) vs CSMA/CA (Wi-Fi 802.11)</text>
  <rect x="534" y="66" width="502" height="114" rx="8" fill="#fff" stroke="#0369a1" stroke-width="1.8"/>
  <text x="554" y="94" font-size="15" font-weight="bold" fill="#0369a1">CSMA/CD (Collision Detection — IEEE 802.3)</text>
  <text x="554" y="120" font-size="13" fill="#0f294a">• Listen while transmitting! Detects voltage spike → sends 32-bit Jam Signal</text>
  <text x="554" y="144" font-size="13" fill="#c41414" font-weight="bold">• Binary Exponential Backoff: pick random k in [0..2^n − 1] slots (min T_fr ≥ 2·Tp)</text>
  <text x="554" y="166" font-size="12" fill="#334155">Not needed on full-duplex Switched Ethernet today!</text>

  <rect x="534" y="194" width="502" height="126" rx="8" fill="#fff" stroke="#b45309" stroke-width="1.8"/>
  <text x="554" y="222" font-size="15" font-weight="bold" fill="#b45309">CSMA/CA (Collision Avoidance — Wi-Fi 802.11)</text>
  <text x="554" y="248" font-size="13" fill="#0f294a">• Wireless cannot listen while transmitting (Hidden Terminal problem!)</text>
  <text x="554" y="272" font-size="13" fill="#15803d" font-weight="bold">• Uses IFS gaps + Random Contention Timer + Optional RTS / CTS handshake!</text>
  <text x="554" y="298" font-size="12" fill="#334155">Receivers confirm every Wi-Fi frame with explicit ACK cleanly.</text>
"""))

    # 8. IEEE 802.3 Ethernet Frame & Controlled Access (Token / Bit-Map)
    svgs.append(("cn_m4_ieee_lan", 1080, 355, """
  <rect x="20" y="14" width="1040" height="156" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">IEEE 802.3 Standard Ethernet Frame Structure (Min 64 Bytes → Max 1518 Bytes)</text>
  <g text-anchor="middle" font-weight="bold" font-size="13">
    <rect x="44" y="64" width="128" height="62" rx="6" fill="#16325c" stroke="#38bdf8"/><text x="108" y="92" fill="#7dd3fc">Preamble + SFD</text><text x="108" y="114" fill="#fff">7 + 1 = 8 B</text>
    <rect x="178" y="64" width="144" height="62" rx="6" fill="#0369a1"/><text x="250" y="92" fill="#fff">Dest MAC</text><text x="250" y="114" fill="#fde68a">6 Bytes (48-bit)</text>
    <rect x="328" y="64" width="144" height="62" rx="6" fill="#0d7377"/><text x="400" y="92" fill="#fff">Source MAC</text><text x="400" y="114" fill="#fde68a">6 Bytes</text>
    <rect x="478" y="64" width="104" height="62" rx="6" fill="#b45309"/><text x="530" y="92" fill="#fff">Type / Len</text><text x="530" y="114" fill="#fff">2 Bytes</text>
    <rect x="588" y="64" width="318" height="62" rx="6" fill="#15803d"/><text x="747" y="92" fill="#fff">IP Payload Data + Pad</text><text x="747" y="114" fill="#dcfce7">46 to 1500 Bytes (MTU)</text>
    <rect x="912" y="64" width="124" height="62" rx="6" fill="#c41414"/><text x="974" y="92" fill="#fff">CRC-32</text><text x="974" y="114" fill="#fde68a">4 Bytes (FCS)</text>
  </g>
  <text x="540" y="152" text-anchor="middle" font-size="13" fill="#e2e8f0">Preamble '10101010' synchronizes clocks; SFD '10101011' marks frame start; 64B min guarantees CSMA/CD collision detect!</text>

  <g font-size="13">
    <rect x="20" y="190" width="332" height="150" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/><text x="186" y="218" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Collision-Free Protocols</text><text x="38" y="246" fill="#0f294a">• Bit-Map: 1-bit reservation slot per host</text><text x="38" y="272" fill="#0f294a">• Token Passing: Only token holder sends</text><text x="38" y="298" fill="#0f294a">• Binary Countdown: Highest station ID wins!</text>
    <rect x="374" y="190" width="332" height="150" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="540" y="218" text-anchor="middle" font-size="16" font-weight="bold" fill="#b45309">802.5 Token Ring, FDDI &amp; DQDB</text><text x="392" y="246" fill="#0f294a">• Token Ring: 4/16 Mbps deterministic wait</text><text x="392" y="272" fill="#0f294a">• FDDI: 100 Mbps dual-ring Optical Fiber MAN</text><text x="392" y="298" fill="#0f294a">• DQDB: Dual Bus MAN for voice + data</text>
    <rect x="728" y="190" width="332" height="150" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="894" y="218" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Bridges, Switches &amp; STP</text><text x="746" y="246" fill="#0f294a">• Learn Source MACs dynamically into tables</text><text x="746" y="272" fill="#0f294a">• Split Collision Domains per switch port!</text><text x="746" y="298" fill="#c41414" font-weight="bold">• STP (802.1D) blocks redundant bridge loops!</text>
  </g>
"""))

    # 9. IPv4 Classes, CIDR /26 Subnetting & NAT
    svgs.append(("cn_m5_ipv4_cidr", 1080, 355, """
  <rect x="20" y="14" width="470" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="255" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">IPv4 Address Classes (32-Bit Dotted Decimal)</text>
  <g font-size="12">
    <rect x="42" y="62" width="426" height="44" rx="6" fill="#fff" stroke="#0369a1"/><text x="54" y="89" font-weight="bold" fill="#0369a1">Class A (0...): 1–126</text><text x="220" y="89" fill="#0f294a">/8 Default | 16.7M Hosts (10.x Priv)</text>
    <rect x="42" y="114" width="426" height="44" rx="6" fill="#fff" stroke="#0d7377"/><text x="54" y="141" font-weight="bold" fill="#0d7377">Class B (10..): 128–191</text><text x="220" y="141" fill="#0f294a">/16 Default | 65K (172.16–31 Priv)</text>
    <rect x="42" y="166" width="426" height="44" rx="6" fill="#dcfce7" stroke="#15803d"/><text x="54" y="193" font-weight="bold" fill="#15803d">Class C (110.): 192–223</text><text x="220" y="193" fill="#0f294a">/24 Default | 254 (192.168.x Priv)</text>
    <rect x="42" y="218" width="426" height="44" rx="6" fill="#fef3c7" stroke="#b45309"/><text x="54" y="245" font-weight="bold" fill="#b45309">Class D (224–239): Multicast</text><text x="245" y="245" fill="#0f294a">Class E (240–255): Research</text>
    <rect x="42" y="272" width="426" height="48" rx="6" fill="#fee2e2" stroke="#c41414"/><text x="255" y="301" text-anchor="middle" font-weight="bold" fill="#c41414">127.0.0.1 = Loopback Self-Test  •  NAT: Private ↔ Public IP!</text>
  </g>

  <rect x="510" y="14" width="550" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="785" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Worked CIDR Subnetting: 192.168.10.0/24 → 4 Subnets (/26)</text>
  <text x="785" y="74" text-anchor="middle" font-size="14" fill="#fde68a">Borrow 2 Host Bits (2^2 = 4 Subnets) • Remaining 6 Bits = 2^6 − 2 = 62 Usable Hosts!</text>
  <rect x="536" y="92" width="498" height="38" rx="6" fill="#16325c" stroke="#38bdf8"/><text x="785" y="116" text-anchor="middle" font-size="14" font-weight="bold" fill="#7dd3fc">Subnet Mask = 255.255.255.192 (/26)  •  Block Jump = 256 − 192 = 64!</text>
  <g font-size="13" font-weight="bold">
    <rect x="536" y="144" width="498" height="36" rx="5" fill="#fff"/><text x="556" y="167" fill="#0369a1">Sub 1: 192.168.10.0/26</text><text x="760" y="167" fill="#0f294a">Hosts: .1 to .62   |   Bcast: .63</text>
    <rect x="536" y="186" width="498" height="36" rx="5" fill="#ccfbf1"/><text x="556" y="209" fill="#0d7377">Sub 2: 192.168.10.64/26</text><text x="760" y="209" fill="#0f294a">Hosts: .65 to .126  |   Bcast: .127</text>
    <rect x="536" y="228" width="498" height="36" rx="5" fill="#fff"/><text x="556" y="251" fill="#15803d">Sub 3: 192.168.10.128/26</text><text x="760" y="251" fill="#0f294a">Hosts: .129 to .190 |   Bcast: .191</text>
    <rect x="536" y="270" width="498" height="36" rx="5" fill="#fef3c7"/><text x="556" y="293" fill="#b45309">Sub 4: 192.168.10.192/26</text><text x="760" y="293" fill="#0f294a">Hosts: .193 to .254 |   Bcast: .255</text>
  </g>
"""))

    # 10. IPv6 128-bit Header & Helper Protocols (ARP, ICMP, IGMP)
    svgs.append(("cn_m5_ipv6_arp", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">IPv6 (128-Bit Next-Gen IP) Advantages</text>
  <rect x="44" y="66" width="472" height="72" rx="8" fill="#0f294a"/><text x="280" y="94" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Massive Address Pool: 2^128 ≈ 3.4 × 10^38 Addresses!</text><text x="280" y="120" text-anchor="middle" font-size="13" fill="#5eead4">Fixed 40-Byte Header (No Checksum / No Router Fragmentation!)</text>
  <rect x="44" y="152" width="472" height="86" rx="8" fill="#fff" stroke="#0d7377"/><text x="280" y="180" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Zero-Compression Rule (Verified Example):</text><text x="280" y="204" text-anchor="middle" font-size="13" fill="#334155">2001:0db8:0000:0000:0000:ff00:0042:8329</text><text x="280" y="226" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">→  2001:db8::ff00:42:8329 (Use :: ONCE!)</text>
  <rect x="44" y="252" width="472" height="68" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="280" y="280" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">IPv4 → IPv6 Migration Tools:</text><text x="280" y="304" text-anchor="middle" font-size="13" fill="#0f294a">1. Dual Stack (Both IPs) • 2. Tunneling (v6 inside v4) • 3. Translation</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="810" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Essential Network Layer Companion Protocols</text>
  <rect x="584" y="66" width="452" height="72" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="602" y="94" font-size="15" font-weight="bold" fill="#0369a1">ARP (Address Resolution): IP → MAC</text><text x="602" y="120" font-size="13" fill="#0f294a">Broadcast Request (Who has IP?) → Unicast Reply (Here is my MAC!)</text>
  <rect x="584" y="152" width="452" height="72" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="602" y="180" font-size="15" font-weight="bold" fill="#b45309">ICMP (Control &amp; Diagnostics): ping &amp; traceroute</text><text x="602" y="206" font-size="13" fill="#0f294a">Reports Destination Unreachable, Time Exceeded (TTL=0) &amp; Echo Reply</text>
  <rect x="584" y="238" width="452" height="82" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="602" y="266" font-size="15" font-weight="bold" fill="#c41414">IGMP &amp; RARP (Group Multicast / Reverse Lookup)</text><text x="602" y="292" font-size="13" fill="#0f294a">IGMP joins/leaves IPTV Multicast groups; RARP replaced by DHCP</text>
"""))

    # 11. Routing Algorithms (RIP, OSPF Dijkstra, BGP) & Traffic Shaping (Leaky vs Token Bucket)
    svgs.append(("cn_m5_routing_qos", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Routing Protocols: RIP (DV) vs OSPF (LS) vs BGP (PV)</text>
  <rect x="42" y="64" width="476" height="74" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="60" y="92" font-size="14" font-weight="bold" fill="#0369a1">RIP (Bellman-Ford Distance Vector | UDP 520)</text><text x="60" y="118" font-size="13" fill="#0f294a">Metric = Hop Count (Max 15 hops!) • Shares table with neighbors every 30s</text>
  <rect x="42" y="150" width="476" height="78" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/><text x="60" y="178" font-size="14" font-weight="bold" fill="#15803d">OSPF (Dijkstra Link-State | IP Proto 89)</text><text x="60" y="204" font-size="13" fill="#0f294a">Metric = Bandwidth Cost • Floods LSAs; fast convergence in multi-Area trees</text>
  <rect x="42" y="240" width="476" height="80" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="60" y="268" font-size="14" font-weight="bold" fill="#b45309">BGP (Path Vector Inter-AS | TCP Port 179)</text><text x="60" y="294" font-size="13" fill="#0f294a">Connects ISPs &amp; Autonomous Systems (AS Paths + Policy prevent loops!)</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="810" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Congestion Control: Leaky Bucket vs Token Bucket</text>
  <rect x="584" y="68" width="452" height="104" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="810" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#7dd3fc">1. Leaky Bucket (Strict Smooth Output)</text>
  <text x="810" y="122" text-anchor="middle" font-size="13" fill="#fff">Turns bursty incoming packets into a fixed steady drip rate</text>
  <text x="810" y="148" text-anchor="middle" font-size="12" fill="#fda4af">Excess packets overflow &amp; drop cleanly (zero bursts allowed)</text>
  <rect x="584" y="186" width="452" height="128" rx="8" fill="#16325c" stroke="#6ee7b7"/>
  <text x="810" y="214" text-anchor="middle" font-size="15" font-weight="bold" fill="#6ee7b7">2. Token Bucket (Allows Controlled Bursts!)</text>
  <text x="810" y="240" text-anchor="middle" font-size="13" fill="#fff">Bucket collects Tokens at steady rate r; 1 packet consumes 1 token</text>
  <text x="810" y="266" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">Saved tokens allow fast bursts when channel wakes idle!</text>
  <text x="810" y="294" text-anchor="middle" font-size="12" fill="#5eead4">Closed-loop fixes: Choke Packets, ECN bits &amp; RED drops</text>
"""))

    # 12. Transport Layer: UDP vs TCP Header & 3-Way Handshake
    svgs.append(("cn_m6_tcp_udp", 1080, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="265" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">TCP (20-Byte Reliable) vs UDP (8-Byte Fast)</text>
  <rect x="44" y="66" width="442" height="72" rx="8" fill="#0f294a"/>
  <text x="265" y="92" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">UDP Header (8 Bytes): Src Port | Dest Port | Len | Checksum</text>
  <text x="265" y="118" text-anchor="middle" font-size="12" fill="#5eead4">Zero handshake! Best for DNS, Live Gaming, VoIP, Video Streams</text>

  <rect x="44" y="152" width="442" height="168" rx="8" fill="#fff" stroke="#0369a1" stroke-width="1.8"/>
  <text x="265" y="178" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">TCP Segment Header (20–60 Bytes)</text>
  <rect x="64" y="192" width="200" height="30" fill="#e0f2fe" stroke="#0369a1"/><text x="164" y="212" text-anchor="middle" font-size="12" font-weight="bold">Source Port (16b)</text>
  <rect x="264" y="192" width="200" height="30" fill="#e0f2fe" stroke="#0369a1"/><text x="364" y="212" text-anchor="middle" font-size="12" font-weight="bold">Dest Port (16b)</text>
  <rect x="64" y="222" width="400" height="28" fill="#ccfbf1" stroke="#0d7377"/><text x="264" y="241" text-anchor="middle" font-size="12" font-weight="bold">32-Bit Sequence Number (Byte Stream Index)</text>
  <rect x="64" y="250" width="400" height="28" fill="#dcfce7" stroke="#15803d"/><text x="264" y="269" text-anchor="middle" font-size="12" font-weight="bold">32-Bit Acknowledgment Number (Next Expected Byte)</text>
  <rect x="64" y="278" width="400" height="30" fill="#fef3c7" stroke="#b45309"/><text x="264" y="298" text-anchor="middle" font-size="12" font-weight="bold">Flags: SYN, ACK, FIN, RST, PSH  |  Window Size (rwnd)</text>

  <rect x="530" y="14" width="530" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="795" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">TCP 3-Way Handshake Connection Setup</text>
  <rect x="580" y="66" width="120" height="36" rx="6" fill="#0369a1"/><text x="640" y="89" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Client (PC)</text>
  <rect x="890" y="66" width="120" height="36" rx="6" fill="#0f294a"/><text x="950" y="89" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">Web Server</text>
  <line x1="640" y1="102" x2="640" y2="270" stroke="#0369a1" stroke-width="3"/>
  <line x1="950" y1="102" x2="950" y2="270" stroke="#0f294a" stroke-width="3"/>
  <line x1="644" y1="118" x2="944" y2="152" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arrB)"/><text x="795" y="122" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">1. SYN = 1, Seq = x (Client ISN)</text>
  <line x1="946" y1="168" x2="646" y2="202" stroke="#b45309" stroke-width="2.5" marker-end="url(#arr)"/><text x="795" y="172" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">2. SYN + ACK, Seq = y, Ack = x + 1</text>
  <line x1="644" y1="220" x2="944" y2="254" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/><text x="795" y="224" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">3. ACK = 1, Ack = y + 1 (ESTABLISHED!)</text>
  <text x="795" y="308" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Teardown uses 4-Way FIN / ACK / FIN / ACK (Supports Half-Close!)</text>
"""))

    # 13. TCP Congestion Control Sawtooth (Slow Start + AIMD + Fast Retransmit)
    svgs.append(("cn_m6_tcp_cong", 1080, 355, """
  <rect x="20" y="14" width="600" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="320" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">TCP Congestion Window (cwnd) Control Lifecycle</text>
  <!-- Axes -->
  <line x1="76" y1="286" x2="588" y2="286" stroke="#cbd5e1" stroke-width="2"/>
  <line x1="76" y1="74" x2="76" y2="286" stroke="#cbd5e1" stroke-width="2"/>
  <text x="48" y="182" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">cwnd</text>
  <text x="332" y="314" text-anchor="middle" font-size="13" font-weight="bold" fill="#e2e8f0">Transmission Rounds (RTTs)</text>
  <!-- ssthresh dashed -->
  <line x1="76" y1="162" x2="584" y2="162" stroke="#fda4af" stroke-width="1.8" stroke-dasharray="6,4"/>
  <text x="134" y="152" font-size="12" font-weight="bold" fill="#fda4af">ssthresh = 8</text>
  <!-- Curve -->
  <polyline points="80,276 115,260 150,224 185,162 275,92 275,276 310,256 345,212 380,162 475,112 475,180 565,126"
            fill="none" stroke="#6ee7b7" stroke-width="3.5" stroke-linejoin="round"/>
  <text x="142" y="256" font-size="12" font-weight="bold" fill="#7dd3fc">1. Slow Start (2x!)</text>
  <text x="232" y="114" font-size="12" font-weight="bold" fill="#fde68a">2. AIMD (+1)</text>
  <text x="315" y="188" font-size="12" font-weight="bold" fill="#fda4af">Timeout → cwnd=1!</text>
  <text x="498" y="206" font-size="12" font-weight="bold" fill="#5eead4">3x Dup ACK → cwnd/2</text>

  <rect x="640" y="14" width="420" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="850" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Flow Control, Congestion &amp; QoS Fixes</text>
  <rect x="662" y="64" width="376" height="74" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="680" y="92" font-size="14" font-weight="bold" fill="#0369a1">Effective Send Window:</text><text x="680" y="116" font-size="14" font-weight="bold" fill="#0f294a">Window = min(Receiver rwnd, Network cwnd)</text>
  <rect x="662" y="150" width="376" height="74" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="680" y="178" font-size="14" font-weight="bold" fill="#b45309">Silly Window &amp; Nagle's Algorithm:</text><text x="680" y="202" font-size="13" fill="#0f294a">Bundles tiny 1-byte keystrokes cleanly to stop header bloat!</text>
  <rect x="662" y="236" width="376" height="82" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="680" y="264" font-size="14" font-weight="bold" fill="#15803d">QoS Improvements (RFC DiffServ / IntServ):</text><text x="680" y="290" font-size="13" fill="#0f294a">Minimize Jitter &amp; Delay via Priority Queues &amp; RSVP</text>
"""))

    # 14. Application Layer: HTTP & DNS Hierarchy + Resolution
    svgs.append(("cn_m7_http_dns", 1080, 355, """
  <rect x="20" y="14" width="480" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="260" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">WWW, URL Anatomy &amp; HTTP Connections</text>
  <rect x="42" y="64" width="436" height="58" rx="8" fill="#0f294a"/><text x="260" y="90" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">URL: http://www.ppsu.ac.in:80/soe/ce/</text><text x="260" y="112" text-anchor="middle" font-size="12" fill="#5eead4">Protocol (http)  |  Host (www.ppsu.ac.in)  |  Port (80)  |  Path</text>
  <rect x="42" y="136" width="436" height="82" rx="8" fill="#fff" stroke="#0369a1"/><text x="60" y="164" font-size="14" font-weight="bold" fill="#0369a1">HTTP 1.0 (Non-Persistent) vs HTTP 1.1 (Persistent):</text><text x="60" y="190" font-size="13" fill="#0f294a">HTTP 1.0 opens a NEW TCP handshake per image (slow!)</text><text x="60" y="208" font-size="13" font-weight="bold" fill="#15803d">HTTP 1.1+ keeps TCP open for ALL assets (HTTPS = Port 443 TLS)</text>
  <rect x="42" y="230" width="436" height="88" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="60" y="256" font-size="14" font-weight="bold" fill="#15803d">Methods: GET, POST, PUT, DELETE + Cookies (State!)</text><text x="60" y="282" font-size="13" fill="#0f294a">Status: 200 OK • 301 Redirect • 404 Not Found • 500 Server Error</text>

  <rect x="520" y="14" width="540" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="790" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Hierarchical DNS Lookup (UDP/53): 'www.ppsu.ac.in'</text>
  <g text-anchor="middle" font-weight="bold" font-size="13">
    <rect x="730" y="64" width="120" height="36" rx="6" fill="#0f294a"/><text x="790" y="87" fill="#fde68a">Root '.' (13 Sets)</text>
    <line x1="750" y1="100" x2="640" y2="140" stroke="#0d7377" stroke-width="2"/>
    <line x1="790" y1="100" x2="790" y2="140" stroke="#0d7377" stroke-width="2"/>
    <line x1="830" y1="100" x2="940" y2="140" stroke="#0d7377" stroke-width="2"/>
    <rect x="580" y="140" width="120" height="34" rx="5" fill="#0369a1"/><text x="640" y="162" fill="#fff">.com / .org</text>
    <rect x="730" y="140" width="120" height="34" rx="5" fill="#15803d"/><text x="790" y="162" fill="#fff">.in (Country TLD)</text>
    <rect x="880" y="140" width="120" height="34" rx="5" fill="#0369a1"/><text x="940" y="162" fill="#fff">.edu</text>
    <line x1="790" y1="174" x2="790" y2="206" stroke="#15803d" stroke-width="2"/>
    <rect x="705" y="206" width="170" height="34" rx="5" fill="#ccfbf1" stroke="#0d7377"/><text x="790" y="228" fill="#0d7377">Authoritative: ppsu.ac.in</text>
  </g>
  <rect x="546" y="254" width="488" height="66" rx="8" fill="#fff" stroke="#0d7377"/>
  <text x="790" y="280" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">Recursive (ISP Resolver finishes full query) vs Iterative (Server returns Referral)</text>
  <text x="790" y="302" text-anchor="middle" font-size="12" font-weight="bold" fill="#c41414">Records: A (IPv4) • AAAA (IPv6) • MX (Mail Server) • CNAME (Alias)</text>
"""))

    # 15. DHCP DORA, FTP Dual Port & Email (SMTP/POP3/IMAP)
    svgs.append(("cn_m7_dhcp_ftp_mail", 1080, 355, """
  <rect x="20" y="14" width="332" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="186" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">DHCP Auto-IP (DORA Cycle)</text>
  <text x="186" y="68" text-anchor="middle" font-size="12" fill="#0f294a">UDP Ports 67 (Server) &amp; 68 (Client)</text>
  <rect x="44" y="84" width="284" height="44" rx="6" fill="#0369a1"/><text x="186" y="111" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">1. DISCOVER (Broadcast 255.255.255.255)</text>
  <rect x="44" y="140" width="284" height="44" rx="6" fill="#0d7377"/><text x="186" y="167" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">2. OFFER (Server proposes Free IP Lease)</text>
  <rect x="44" y="196" width="284" height="44" rx="6" fill="#b45309"/><text x="186" y="223" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">3. REQUEST (Client picks Offered IP)</text>
  <rect x="44" y="252" width="284" height="44" rx="6" fill="#15803d"/><text x="186" y="279" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">4. ACK (Confirms IP + Subnet + DNS!)</text>

  <rect x="374" y="14" width="332" height="326" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">FTP Dual-Connection Model</text>
  <rect x="398" y="72" width="284" height="92" rx="8" fill="#0f294a"/>
  <text x="540" y="102" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">TCP Port 21: Control Connection</text>
  <text x="540" y="130" text-anchor="middle" font-size="13" fill="#fff">Persistent! Sends USER, PASS, LIST, GET</text>
  <text x="540" y="150" text-anchor="middle" font-size="12" fill="#fde68a">(Out-of-Band Control Commands)</text>
  <rect x="398" y="180" width="284" height="92" rx="8" fill="#fff" stroke="#0369a1" stroke-width="2"/>
  <text x="540" y="210" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">TCP Port 20: Data Connection</text>
  <text x="540" y="236" text-anchor="middle" font-size="13" fill="#0f294a">Non-Persistent! Transfers actual file</text>
  <text x="540" y="256" text-anchor="middle" font-size="12" fill="#c41414" font-weight="bold">Use SFTP (SSH Port 22) for encryption!</text>

  <rect x="728" y="14" width="332" height="326" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="894" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">Email Push &amp; Pull Protocols</text>
  <rect x="752" y="70" width="284" height="72" rx="8" fill="#fff" stroke="#c41414"/><text x="894" y="98" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">SMTP (TCP Port 25/587) — PUSH</text><text x="894" y="122" text-anchor="middle" font-size="12" fill="#0f294a">Sends mail Sender → Server → Receiver Server</text>
  <rect x="752" y="154" width="284" height="72" rx="8" fill="#fff" stroke="#0369a1"/><text x="894" y="182" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">POP3 (TCP Port 110) — PULL</text><text x="894" y="206" text-anchor="middle" font-size="12" fill="#0f294a">Downloads inbox to 1 PC (deletes copy)</text>
  <rect x="752" y="238" width="284" height="80" rx="8" fill="#0f294a"/><text x="894" y="266" text-anchor="middle" font-size="14" font-weight="bold" fill="#6ee7b7">IMAP (TCP Port 143) — SYNC PULL</text><text x="894" y="292" text-anchor="middle" font-size="12" fill="#fff">Keeps folders synced on Phone + Laptop + Web!</text>
"""))

    # 16. PRAC-01 SVG: LAN Cables (T568A vs T568B RJ-45 Pinout)
    svgs.append(("cn_p1_rj45_cables", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">TIA/EIA-568 RJ-45 Color Pinouts (8 Copper Wires)</text>
  <rect x="44" y="66" width="220" height="248" rx="8" fill="#e0f2fe" stroke="#0369a1"/>
  <text x="154" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">T568B Standard (Most Used)</text>
  <g font-size="12" font-weight="bold">
    <text x="64" y="120" fill="#b45309">1. White-Orange (Tx+)</text><text x="64" y="144" fill="#d97706">2. Solid Orange (Tx-)</text>
    <text x="64" y="168" fill="#15803d">3. White-Green (Rx+)</text><text x="64" y="192" fill="#0369a1">4. Solid Blue</text>
    <text x="64" y="216" fill="#0284c7">5. White-Blue</text><text x="64" y="240" fill="#15803d">6. Solid Green (Rx-)</text>
    <text x="64" y="264" fill="#78350f">7. White-Brown</text><text x="64" y="288" fill="#451a03">8. Solid Brown</text>
  </g>
  <rect x="284" y="66" width="224" height="248" rx="8" fill="#dcfce7" stroke="#15803d"/>
  <text x="396" y="92" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">T568A Standard (Swaps 1,2 &amp; 3,6)</text>
  <g font-size="12" font-weight="bold">
    <text x="304" y="120" fill="#15803d">1. White-Green (Rx+)</text><text x="304" y="144" fill="#15803d">2. Solid Green (Rx-)</text>
    <text x="304" y="168" fill="#b45309">3. White-Orange (Tx+)</text><text x="304" y="192" fill="#0369a1">4. Solid Blue</text>
    <text x="304" y="216" fill="#0284c7">5. White-Blue</text><text x="304" y="240" fill="#d97706">6. Solid Orange (Tx-)</text>
    <text x="304" y="264" fill="#78350f">7. White-Brown</text><text x="304" y="288" fill="#451a03">8. Solid Brown</text>
  </g>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Three Cable Types &amp; Crimping Tool Lab</text>
  <rect x="576" y="68" width="458" height="72" rx="8" fill="#16325c" stroke="#38bdf8"/><text x="596" y="96" font-size="15" font-weight="bold" fill="#7dd3fc">1. Straight-Through (T568B ↔ T568B)</text><text x="596" y="120" font-size="13" fill="#fff">Connects DIFFERENT Devices: PC ↔ Switch  |  Switch ↔ Router</text>
  <rect x="576" y="154" width="458" height="72" rx="8" fill="#16325c" stroke="#6ee7b7"/><text x="596" y="182" font-size="15" font-weight="bold" fill="#6ee7b7">2. Crossover Cable (T568A ↔ T568B)</text><text x="596" y="206" font-size="13" fill="#fff">Connects LIKE Devices: PC ↔ PC  |  Switch ↔ Switch (Auto-MDIX helps!)</text>
  <rect x="576" y="240" width="458" height="78" rx="8" fill="#134e4a" stroke="#fde68a"/><text x="596" y="268" font-size="15" font-weight="bold" fill="#fde68a">3. Rollover Console Cable (1–8 Reversed 8–1)</text><text x="596" y="294" font-size="13" fill="#e2e8f0">Connects Laptop Serial/USB to Cisco Router/Switch Console Port!</text>
"""))

    # 17. PRAC-02/03 SVG: Network Devices by OSI Layer + Switch vs Router
    svgs.append(("cn_p2_devices_cli", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Network Devices Mapped by OSI Layer &amp; Domain</text>
  <rect x="44" y="66" width="472" height="54" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="62" y="98" font-size="14" font-weight="bold" fill="#c41414">Layer 1 (Physical): Repeater &amp; Hub</text><text x="315" y="98" font-size="13" fill="#0f294a">1 Collision + 1 Broadcast Domain</text>
  <rect x="44" y="130" width="472" height="60" rx="8" fill="#ccfbf1" stroke="#0d7377"/><text x="62" y="158" font-size="14" font-weight="bold" fill="#0d7377">Layer 2 (DLL): Bridge, Switch &amp; NIC</text><text x="62" y="180" font-size="12" fill="#0f294a">Learns MAC Table! Creates N Collision Domains, STILL 1 Broadcast Domain!</text>
  <rect x="44" y="200" width="472" height="60" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="62" y="228" font-size="14" font-weight="bold" fill="#15803d">Layer 3 (Network): Router</text><text x="62" y="250" font-size="12" fill="#0f294a">Uses IP Routing Table! Separates BOTH Collision AND Broadcast Domains!</text>
  <rect x="44" y="270" width="472" height="52" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="280" y="301" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">Gateway (L4–L7 Protocol Translator)  •  Modem (Modulator-Demodulator)</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="810" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Practical 3 Lab: Small LAN Switch + Router Config</text>
  <rect x="615" y="92" width="110" height="44" rx="6" fill="#0369a1"/><text x="670" y="119" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">PC0 (.1.10)</text>
  <rect x="615" y="168" width="110" height="44" rx="6" fill="#0d7377"/><text x="670" y="195" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Switch0 (L2)</text>
  <line x1="670" y1="136" x2="670" y2="168" stroke="#5eead4" stroke-width="2.5"/>
  <line x1="725" y1="190" x2="800" y2="190" stroke="#fde68a" stroke-width="2.5" marker-end="url(#arr)"/>
  <ellipse cx="855" cy="190" rx="52" ry="28" fill="#15803d" stroke="#6ee7b7" stroke-width="2"/><text x="855" y="195" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Router0</text>
  <line x1="907" y1="190" x2="950" y2="190" stroke="#fde68a" stroke-width="2.5"/>
  <rect x="950" y="168" width="90" height="44" rx="6" fill="#b45309"/><text x="995" y="195" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">Net .2.0/24</text>
  <rect x="586" y="238" width="448" height="82" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="810" y="266" text-anchor="middle" font-size="13" font-weight="bold" fill="#7dd3fc">Cisco IOS: 'int g0/0' → 'ip address 192.168.1.1 255.255.255.0' → 'no shut'</text>
  <text x="810" y="294" text-anchor="middle" font-size="13" font-weight="bold" fill="#6ee7b7">Switch forwards within 192.168.1.0; Router connects .1.0 ↔ .2.0!</text>
"""))

    # 18. PRAC-05 SVG: Cisco Packet Tracer Topologies & Lab Layout
    svgs.append(("cn_p5_packet_tracer_topo", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Cisco Packet Tracer Practical 5 Topology (Dual-LAN Star via Router)</text>
  <!-- Left Subnet 1 -->
  <rect x="44" y="64" width="380" height="256" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
  <text x="234" y="90" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">LAN A: 192.168.10.0 / 24 (GW: .10.1)</text>
  <rect x="74" y="114" width="120" height="44" rx="6" fill="#0369a1"/><text x="134" y="141" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">PC0 (.10.10)</text>
  <rect x="274" y="114" width="120" height="44" rx="6" fill="#0369a1"/><text x="334" y="141" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">PC1 (.10.11)</text>
  <rect x="170" y="218" width="128" height="44" rx="6" fill="#0d7377"/><text x="234" y="245" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Switch0 (Star)</text>
  <line x1="134" y1="158" x2="210" y2="218" stroke="#15803d" stroke-width="2.5"/><circle cx="152" cy="172" r="5" fill="#15803d"/>
  <line x1="334" y1="158" x2="258" y2="218" stroke="#15803d" stroke-width="2.5"/><circle cx="316" cy="172" r="5" fill="#15803d"/>
  <text x="234" y="298" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">Green Link Dots = 'no shutdown' Up!</text>

  <!-- Central Router -->
  <line x1="298" y1="240" x2="480" y2="178" stroke="#0f294a" stroke-width="3"/>
  <ellipse cx="540" cy="178" rx="64" ry="34" fill="#0f294a" stroke="#5eead4" stroke-width="2.5"/><text x="540" y="174" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Router0</text><text x="540" y="194" text-anchor="middle" font-size="11" fill="#5eead4">G0/0 ↔ G0/1</text>
  <line x1="604" y1="178" x2="782" y2="240" stroke="#0f294a" stroke-width="3"/>

  <!-- Right Subnet 2 -->
  <rect x="656" y="64" width="380" height="256" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
  <text x="846" y="90" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">LAN B: 192.168.20.0 / 24 (GW: .20.1)</text>
  <rect x="686" y="114" width="120" height="44" rx="6" fill="#15803d"/><text x="746" y="141" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">PC2 (.20.10)</text>
  <rect x="886" y="114" width="120" height="44" rx="6" fill="#b45309"/><text x="946" y="141" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Server (.20.20)</text>
  <rect x="782" y="218" width="128" height="44" rx="6" fill="#0d7377"/><text x="846" y="245" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Switch1</text>
  <line x1="746" y1="158" x2="822" y2="218" stroke="#15803d" stroke-width="2.5"/><circle cx="764" cy="172" r="5" fill="#15803d"/>
  <line x1="946" y1="158" x2="870" y2="218" stroke="#15803d" stroke-width="2.5"/><circle cx="928" cy="172" r="5" fill="#15803d"/>
  <text x="846" y="298" text-anchor="middle" font-size="12" font-weight="bold" fill="#0f294a">Verify: 'ping 192.168.20.20' → 4 Replies!</text>
"""))

    # 19. PRAC-06 SVG: Wireshark 3-Pane Capture Architecture & Filter Bar
    svgs.append(("cn_p6_wireshark_trace", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="540" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Wireshark Packet Analyzer Architecture &amp; Live Display Filters</text>
  <rect x="44" y="64" width="992" height="40" rx="6" fill="#dcfce7" stroke="#15803d"/>
  <text x="64" y="89" font-size="14" font-weight="bold" fill="#15803d">Display Filter (Green = Valid):  'ip.addr == 192.168.10.10 &amp;&amp; (tcp.port == 80 || dns || arp)'</text>

  <rect x="44" y="114" width="992" height="72" rx="6" fill="#16325c" stroke="#38bdf8"/>
  <text x="64" y="138" font-size="14" font-weight="bold" fill="#7dd3fc">1. Packet List Pane:   #1 | Time | Src IP → Dst IP | Protocol (TCP/HTTP/DNS) | Info (SYN / GET / 200 OK)</text>
  <text x="64" y="164" font-size="13" fill="#e2e8f0">Color Coding: Light Green = HTTP • Light Blue = UDP/DNS • Dark Red = Retransmission / RST Error!</text>

  <rect x="44" y="196" width="486" height="124" rx="8" fill="#ffffff" stroke="#0369a1"/>
  <text x="287" y="222" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">2. Packet Details Pane (OSI Layers Decoded!)</text>
  <text x="64" y="248" font-size="13" fill="#0f294a">▶ Frame 14: 74 bytes on wire (Physical)</text>
  <text x="64" y="270" font-size="13" fill="#0f294a">▶ Ethernet II, Src: aa:bb:cc, Dst: 11:22:33 (DLL)</text>
  <text x="64" y="292" font-size="13" font-weight="bold" fill="#15803d">▶ IPv4 + Transmission Control Protocol (L3/L4)</text>

  <rect x="550" y="196" width="486" height="124" rx="8" fill="#16325c" stroke="#fde68a"/>
  <text x="793" y="222" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">3. Packet Bytes Pane (Hex + ASCII Raw)</text>
  <text x="572" y="252" font-size="13" fill="#e2e8f0">0000: 00 50 56 c0 00 08 45 00 00 3c ... .PV...E..</text>
  <text x="572" y="278" font-size="13" fill="#6ee7b7">Tip: Right-click → 'Follow → TCP Stream' reads plain</text>
  <text x="572" y="300" font-size="13" fill="#fda4af">HTTP/FTP text (proving why TLS/HTTPS is vital!)</text>
"""))

    # 20. PRAC-07 SVG: ARP Request/Reply Flow & 'arp -a' Cache Table
    svgs.append(("cn_p7_arp_flow", 1080, 355, """
  <rect x="20" y="14" width="600" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="320" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Address Resolution Protocol (ARP) Request &amp; Reply Trace</text>
  <rect x="56" y="74" width="140" height="58" rx="8" fill="#0f294a"/><text x="126" y="99" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Host A (.1.10)</text><text x="126" y="119" text-anchor="middle" font-size="12" fill="#5eead4">MAC: AA:11</text>
  <rect x="260" y="74" width="120" height="58" rx="8" fill="#e2e8f0" stroke="#64748b"/><text x="320" y="99" text-anchor="middle" font-size="14" font-weight="bold" fill="#334155">Host C (.1.30)</text><text x="320" y="119" text-anchor="middle" font-size="12" fill="#c41414">(Drops Request)</text>
  <rect x="444" y="74" width="140" height="58" rx="8" fill="#15803d"/><text x="514" y="99" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Host B (.1.20)</text><text x="514" y="119" text-anchor="middle" font-size="12" fill="#dcfce7">MAC: BB:22</text>

  <line x1="126" y1="158" x2="510" y2="158" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <text x="320" y="148" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">1. BROADCAST ('FF:FF:FF:FF:FF:FF'): Who has 192.168.1.20? Tell .1.10!</text>

  <line x1="514" y1="212" x2="132" y2="212" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>
  <text x="320" y="202" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">2. UNICAST Reply: 192.168.1.20 is at MAC 'BB:BB:BB:22:22:22'!</text>

  <rect x="56" y="246" width="528" height="72" rx="8" fill="#0f294a"/>
  <text x="320" y="274" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">CLI Command: 'arp -a' displays Dynamic &amp; Static IP ↔ MAC Table</text>
  <text x="320" y="300" text-anchor="middle" font-size="13" fill="#5eead4">Tip: Always 'ping 192.168.1.20' BEFORE running 'arp -a' so cache populates!</text>

  <rect x="640" y="14" width="420" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="850" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Verified 'arp -a' Output Table</text>
  <rect x="664" y="68" width="372" height="36" rx="6" fill="#0f294a"/><text x="735" y="91" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">Internet IP</text><text x="875" y="91" text-anchor="middle" font-size="13" font-weight="bold" fill="#5eead4">Physical MAC</text><text x="990" y="91" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Type</text>
  <rect x="664" y="106" width="372" height="34" fill="#fff" stroke="#cbd5e1"/><text x="735" y="128" text-anchor="middle" font-size="12">192.168.1.1</text><text x="875" y="128" text-anchor="middle" font-size="12">aa-bb-cc-00-01-00</text><text x="990" y="128" text-anchor="middle" font-size="12" fill="#15803d">dynamic</text>
  <rect x="664" y="140" width="372" height="34" fill="#f8fafc" stroke="#cbd5e1"/><text x="735" y="162" text-anchor="middle" font-size="12">192.168.1.20</text><text x="875" y="162" text-anchor="middle" font-size="12">bb-bb-bb-22-22-22</text><text x="990" y="162" text-anchor="middle" font-size="12" fill="#15803d">dynamic</text>
  <rect x="664" y="174" width="372" height="34" fill="#fff" stroke="#cbd5e1"/><text x="735" y="196" text-anchor="middle" font-size="12">255.255.255.255</text><text x="875" y="196" text-anchor="middle" font-size="12">ff-ff-ff-ff-ff-ff</text><text x="990" y="196" text-anchor="middle" font-size="12" fill="#0369a1">static</text>
  <text x="850" y="256" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">Also: 'ipconfig /all' or 'ip link show'</text>
  <text x="850" y="282" text-anchor="middle" font-size="12" fill="#475569">MAC = 48-bit Hex burnt into NIC ROM</text>
"""))

    # 21. PRAC-08 SVG: RIP v2 Multi-Router Topology
    svgs.append(("cn_p8_rip_topo", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Practical 8 Topology: Configuring RIP v2 Across 3 Routers (Max 15 Hops)</text>
  <rect x="48" y="114" width="128" height="44" rx="6" fill="#0369a1"/><text x="112" y="141" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">LAN1 (10.0.0.0)</text>
  <line x1="176" y1="136" x2="240" y2="136" stroke="#0369a1" stroke-width="3"/>
  <ellipse cx="305" cy="136" rx="64" ry="30" fill="#0f294a"/><text x="305" y="141" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">Router R1</text>

  <line x1="369" y1="136" x2="476" y2="136" stroke="#15803d" stroke-width="3"/><text x="422" y="122" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">20.0.0.0/8</text>
  <ellipse cx="540" cy="136" rx="64" ry="30" fill="#0f294a"/><text x="540" y="141" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">Router R2</text>

  <line x1="604" y1="136" x2="711" y2="136" stroke="#15803d" stroke-width="3"/><text x="658" y="122" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">30.0.0.0/8</text>
  <ellipse cx="775" cy="136" rx="64" ry="30" fill="#0f294a"/><text x="775" y="141" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">Router R3</text>

  <line x1="839" y1="136" x2="904" y2="136" stroke="#b45309" stroke-width="3"/>
  <rect x="904" y="114" width="128" height="44" rx="6" fill="#b45309"/><text x="968" y="141" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">LAN3 (40.0.0.0)</text>

  <rect x="48" y="204" width="480" height="114" rx="8" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="70" y="232" font-size="14" font-weight="bold" fill="#7dd3fc">Cisco IOS Config (On R1):</text>
  <text x="70" y="256" font-size="13" fill="#fff">R1(config)# router rip   →   version 2   →   no auto-summary</text>
  <text x="70" y="280" font-size="13" fill="#6ee7b7">R1(config-router)# network 10.0.0.0   |   network 20.0.0.0</text>
  <text x="70" y="302" font-size="12" fill="#fde68a">Verify: 'show ip route' displays 'R 40.0.0.0/8 [120/2] via 20.0.0.2'!</text>

  <rect x="550" y="204" width="482" height="114" rx="8" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="791" y="234" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">RIP v1 vs RIP v2 &amp; Loop Guards</text>
  <text x="791" y="262" text-anchor="middle" font-size="13" fill="#0f294a">• RIP v2 sends Subnet Masks (VLSM/CIDR) via Multicast 224.0.0.9</text>
  <text x="791" y="288" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">• Prevents Count-to-Infinity via Split Horizon + Holddown Timers!</text>
"""))

    # 22. PRAC-09 SVG: OSPF Area 0 Cost Shortest-Path Topology (Verified)
    svgs.append(("cn_p9_ospf_topo", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Practical 9 OSPF Area 0 Shortest-Path Graph (Dijkstra)</text>
  <line x1="120" y1="114" x2="400" y2="114" stroke="#15803d" stroke-width="4.5"/><text x="260" y="102" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Cost = 2</text>
  <line x1="120" y1="114" x2="120" y2="254" stroke="#94a3b8" stroke-width="3"/><text x="58" y="188" font-size="13" font-weight="bold" fill="#64748b">Cost=5</text>
  <line x1="400" y1="114" x2="120" y2="254" stroke="#15803d" stroke-width="4.5"/><rect x="210" y="160" width="76" height="22" rx="5" fill="#dcfce7" stroke="#15803d" stroke-width="1"/><text x="248" y="176" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Cost = 1</text>
  <line x1="120" y1="254" x2="400" y2="254" stroke="#15803d" stroke-width="4.5"/><text x="260" y="244" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Cost = 3</text>
  <line x1="400" y1="114" x2="400" y2="254" stroke="#94a3b8" stroke-width="3"/><text x="436" y="188" font-size="13" font-weight="bold" fill="#64748b">Cost=7</text>
  <circle cx="120" cy="114" r="28" fill="#0f294a"/><text x="120" y="120" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">R1</text>
  <circle cx="400" cy="114" r="28" fill="#0369a1"/><text x="400" y="120" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">R2</text>
  <circle cx="120" cy="254" r="28" fill="#0d7377"/><text x="120" y="260" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">R3</text>
  <circle cx="400" cy="254" r="28" fill="#15803d"/><text x="400" y="260" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">R4</text>
  <text x="280" y="316" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Verified OSPF Path R1→R4: R1 → R2 → R3 → R4 (Total Cost = 6!)</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="810" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Cisco IOS OSPF Commands &amp; Wildcard Mask</text>
  <rect x="584" y="68" width="452" height="120" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="604" y="96" font-size="14" font-weight="bold" fill="#7dd3fc">R1(config)# router ospf 1</text>
  <text x="604" y="124" font-size="13" fill="#fff">R1(config-router)# network 192.168.10.0 0.0.0.255 area 0</text>
  <text x="604" y="152" font-size="13" fill="#6ee7b7">R1(config-router)# network 10.0.0.0 0.0.0.3 area 0</text>
  <text x="604" y="176" font-size="12" fill="#fde68a">Verify: 'show ip ospf neighbor'  &amp;  'show ip route ospf' ('O')</text>

  <rect x="584" y="204" width="452" height="114" rx="8" fill="#134e4a" stroke="#6ee7b7"/>
  <text x="810" y="232" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">Wildcard = 255.255.255.255 − Subnet Mask</text>
  <text x="810" y="260" text-anchor="middle" font-size="13" fill="#ccfbf1">/24 Mask 255.255.255.0 → Wildcard '0.0.0.255'</text>
  <text x="810" y="286" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">AD = 110 (Beats RIP's AD = 120!)  •  Cost = 100 Mbps / BW</text>
"""))

    # 23. PRAC-10 SVG: BGP Autonomous Systems (eBGP Peering Topology)
    svgs.append(("cn_p10_bgp_as", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Practical 10 Inter-Domain Routing: eBGP Across Autonomous Systems</text>
  <!-- AS 100 -->
  <rect x="44" y="66" width="380" height="162" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="234" y="94" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">AS 100 — Enterprise Network (OSPF Inside)</text>
  <rect x="68" y="128" width="110" height="44" rx="6" fill="#0369a1"/><text x="123" y="155" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">192.168.1.0/24</text>
  <line x1="178" y1="150" x2="245" y2="150" stroke="#0369a1" stroke-width="2.5"/>
  <ellipse cx="315" cy="150" rx="70" ry="32" fill="#0f294a"/><text x="315" y="146" text-anchor="middle" font-size="14" font-weight="bold" fill="#7dd3fc">BGP Router 1</text><text x="315" y="166" text-anchor="middle" font-size="12" fill="#fff">200.1.1.1</text>

  <!-- eBGP Link -->
  <line x1="385" y1="150" x2="695" y2="150" stroke="#c41414" stroke-width="4" stroke-dasharray="8,4"/>
  <rect x="448" y="114" width="184" height="58" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="540" y="140" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">eBGP Peering Link</text>
  <text x="540" y="160" text-anchor="middle" font-size="12" font-weight="bold" fill="#0f294a">TCP Port 179 (AD = 20)</text>

  <!-- AS 200 -->
  <rect x="656" y="66" width="380" height="162" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="846" y="94" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">AS 200 — Tier-1 ISP Backbone</text>
  <ellipse cx="765" cy="150" rx="70" ry="32" fill="#0f294a"/><text x="765" y="146" text-anchor="middle" font-size="14" font-weight="bold" fill="#6ee7b7">BGP Router 2</text><text x="765" y="166" text-anchor="middle" font-size="12" fill="#fff">200.1.1.2</text>
  <line x1="835" y1="150" x2="900" y2="150" stroke="#15803d" stroke-width="2.5"/>
  <rect x="900" y="128" width="114" height="44" rx="6" fill="#15803d"/><text x="957" y="155" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">172.16.0.0/16</text>

  <rect x="44" y="244" width="992" height="78" rx="8" fill="#0f294a"/>
  <text x="540" y="274" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">R1(config)# router bgp 100   |   neighbor 200.1.1.2 remote-as 200   |   network 192.168.1.0 mask 255.255.255.0</text>
  <text x="540" y="300" text-anchor="middle" font-size="13" fill="#5eead4">Verify via 'show ip bgp summary' (State != Idle/Active; prefix count &gt;= 1!) &amp; 'show ip route bgp' ('B')</text>
"""))

    # 24. PRAC-11..13 SVG: Application Layer Wireshark Traces (DHCP + DNS + HTTP + FTP)
    svgs.append(("cn_p11_dhcp_ftp_trace", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="540" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Wireshark Application Labs (Practicals 11–13): DHCP, DNS, HTTP &amp; FTP Captures</text>
  <g font-size="13">
    <rect x="44" y="68" width="236" height="248" rx="10" fill="#16325c" stroke="#fde68a" stroke-width="2"/>
    <text x="162" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">DHCP Trace (UDP 67/68)</text>
    <text x="62" y="128" fill="#fff">1. Client → Discover (0.0.0.0)</text>
    <text x="62" y="156" fill="#7dd3fc">2. Server → Offer (.10.50)</text>
    <text x="62" y="184" fill="#fff">3. Client → Request</text>
    <text x="62" y="212" fill="#6ee7b7">4. Server → ACK (Lease!)</text>
    <text x="162" y="264" text-anchor="middle" font-size="12" fill="#fde68a">Filter: 'dhcp' or 'bootp'</text>

    <rect x="296" y="68" width="236" height="248" rx="10" fill="#16325c" stroke="#38bdf8" stroke-width="2"/>
    <text x="414" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#7dd3fc">DNS Trace (UDP/53)</text>
    <text x="314" y="128" fill="#fff">Query: A ppsu.ac.in</text>
    <text x="314" y="156" fill="#6ee7b7">Resp: Type A 103.24.x.x</text>
    <text x="314" y="184" fill="#e2e8f0">Shows Recursion Desired=1</text>
    <text x="314" y="212" fill="#e2e8f0">&amp; TTL cache lifetime!</text>
    <text x="414" y="264" text-anchor="middle" font-size="12" fill="#7dd3fc">Filter: 'dns' ('nslookup')</text>

    <rect x="548" y="68" width="236" height="248" rx="10" fill="#16325c" stroke="#6ee7b7" stroke-width="2"/>
    <text x="666" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#6ee7b7">HTTP Trace (TCP/80)</text>
    <text x="566" y="128" fill="#fff">1. TCP SYN/SYN-ACK/ACK</text>
    <text x="566" y="156" fill="#7dd3fc">2. 'GET /index.html'</text>
    <text x="566" y="184" fill="#6ee7b7">3. 'HTTP/1.1 200 OK'</text>
    <text x="566" y="212" fill="#fda4af">Plaintext HTML readable!</text>
    <text x="666" y="264" text-anchor="middle" font-size="12" fill="#6ee7b7">Filter: 'http' (vs 'tls' 443)</text>

    <rect x="800" y="68" width="236" height="248" rx="10" fill="#16325c" stroke="#5eead4" stroke-width="2"/>
    <text x="918" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">FTP Trace (TCP 21 &amp; 20)</text>
    <text x="818" y="128" fill="#fff">Port 21: 'USER raj' / '230 OK'</text>
    <text x="818" y="156" fill="#fda4af">WARNING: Cleartext PASS!</text>
    <text x="818" y="184" fill="#7dd3fc">Port 20: Transfers File</text>
    <text x="818" y="212" fill="#6ee7b7">Displays 'PASV' data port</text>
    <text x="918" y="264" text-anchor="middle" font-size="12" fill="#5eead4">Filter: 'ftp || ftp-data'</text>
  </g>
"""))
    return svgs


def build_all_cn_svgs() -> dict[str, str]:
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    cover_dir = os.path.join(root, "temp", "covers")
    out_dir = os.path.join(root, "temp", "cn_svgs")
    tmp_dir = os.path.join(root, "temp")
    render_svg_batch(get_cn_cover_svgs(), cover_dir, tmp_dir)
    return render_svg_batch(get_cn_svg_specs(), out_dir, tmp_dir)


if __name__ == "__main__":
    p = build_all_cn_svgs()
    print(f"Rendered {len(p)} Cambria CN SVG PNGs cleanly -> {os.path.dirname(next(iter(p.values())))}")
