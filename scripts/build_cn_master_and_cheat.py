"""Master Consolidator for BPSC TRE 4.0 Computer Networks:
1. Notes/MASTER_INDEX.pdf (clickable links to all 30 folders & every PDF)
2. Notes/PROJECT_PROGRESS.md
3. CN_Notes.pdf (consolidated master handbook with Page-1 LINK_GOTO TOC & Outline Bookmarks)
4. CN_Cheat.pdf (concise rapid-revision handbook covering 01..21, 25 ports, formulas, SVGs & 40 comparisons)
"""
from __future__ import annotations
import html
import os
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cn_notes_engine import CN_ROOT, NOTES_ROOT, TEMP_DIR, render_batch, pbadge, _uri
from cn_svgs import (
    svg_osi_and_tcpip_encapsulation,
    svg_subnetting_and_fragmentation,
    svg_tcp_udp_and_handshakes,
    svg_routing_and_devices,
)

FOLDER_META = [
    ("01_Introduction_to_Computer_Networks", "Data Comm, Modes, PAN/LAN/MAN/WAN, Client-Server vs P2P & Delays", "IMP"),
    ("02_Network_Topologies", "Bus, Star, Ring, Mesh (Full/Partial), Tree, Hybrid + 10 Solved Numericals", "IMP"),
    ("03_OSI_Reference_Model", "7 Layers, PDUs, Encapsulation, Headers/Trailers, Protocols & Devices", "IMP"),
    ("04_TCP_IP_Model", "4-Layer & 5-Layer Models, Suite Mapping & OSI Comparison", "IMP"),
    ("05_Physical_Layer", "Signals, Media, Line Coding, PCM, QAM, Mux, Nyquist/Shannon + 20 Numericals", "IMP"),
    ("06_Data_Link_Layer", "Framing, CRC Mod-2, Hamming ECC, Stop-Wait/GBN/SR, HDLC/PPP + 25 Numericals", "IMP"),
    ("07_Medium_Access_Control", "Pure/Slotted ALOHA, CSMA/CD, CSMA/CA, Token & CDMA + 15 Numericals", "IMP"),
    ("08_Ethernet_and_LAN", "IEEE 802.3/802.11, Switching (Circuit/Message/Packet), VLAN 802.1Q & STP", "HIGH"),
    ("09_Network_Layer", "IPv4/IPv6 Headers, Classful/CIDR, VLSM, Frag, ARP/DHCP/NAT + 40 Numericals", "IMP"),
    ("10_Routing_Algorithms_and_Protocols", "Bellman-Ford, Dijkstra, Count-to-Infinity, RIP, OSPF, BGP + 15 Numericals", "IMP"),
    ("11_Transport_Layer", "Ports, Sockets, TCP 20B / UDP 8B, 3-Way Handshake, BDP + 20 Numericals", "IMP"),
    ("12_Congestion_Control", "Slow Start, AIMD, Tahoe vs Reno, Leaky/Token Buckets + 15 Numericals", "IMP"),
    ("13_Application_Layer", "HTTP/HTTPS, DNS Hierarchy & Records, FTP/TFTP, SMTP/POP3/IMAP, SSH, SNMP", "IMP"),
    ("14_Network_Security", "CIA, Attacks, DES/AES, RSA, Diffie-Hellman, TLS/IPsec/Firewall + 10 Numericals", "IMP"),
    ("15_Wireless_and_Mobile_Networks", "Wi-Fi 802.11, Bluetooth Piconet, Cellular 1G–5G, Mobile IP & Satellites", "HIGH"),
    ("16_Network_Devices", "Hub, Bridge, Switch, Router, Gateway + 15 Collision/Broadcast Numericals", "IMP"),
    ("17_Network_Performance_and_QoS", "Throughput, Goodput, Multi-Hop Delay, BDP, Jitter, WFQ + 20 Numericals", "IMP"),
    ("18_Network_Standards_and_Protocols", "ISO, IEEE 802, IETF RFCs, Port Ranges & Header Sizes", "HIGH"),
    ("19_Emerging_Networking_Technologies", "SDN/OpenFlow, NFV, Cloud VPC, IoT, Edge/Fog, CDN & Zero Trust", "HIGH"),
    ("20_Network_Troubleshooting", "ping, tracert, ipconfig/ip, netstat/ss, nslookup/dig, arp & Wireshark", "IMP"),
    ("21_Important_Comparisons", "All 40 Essential Computer Networks Comparison Tables", "IMP"),
    ("22_Solved_Numerical_Problems", "160 Solved CN Numericals Compendium + 100 Practice Numericals w/ Key", "IMP"),
    ("23_BPSC_PYQ_Analysis", "BPSC TRE 1.0–3.0 CN PYQ Analysis, 5-Option Strategy & Topic Priority Chart", "IMP"),
    ("24_Topic_Wise_MCQ", "550+ Solved Topic-Wise MCQs (Topics 01–20) + 200 Mixed Practice Questions", "IMP"),
    ("25_Full_Length_Mock_Tests", "10 Full-Length Mock Tests (500 Unique Qs, 45-Min Pattern, Keys & Rubrics)", "IMP"),
    ("26_Quick_Revision_Notes", "IMP Checklist & 1-Day / 3-Day / 7-Day Exam Revision Plans", "IMP"),
    ("27_Formula_and_Shortcut_Sheets", "Master Formula & Exam Shortcut Handbook (All 24 Equation Groups)", "IMP"),
    ("28_Protocol_and_Port_Number_Handbook", "Quick Reference for All 25 Protocols, Layers, Ports & Confused Pairs", "IMP"),
    ("29_Important_Diagrams", "Complete 28 Visual Diagrams & Architectures Compendium", "HIGH"),
    ("30_References_and_Sources", "Verified Platforms (GFG/W3S/TP), RFCs, Textbooks & Official BPSC", "LOW"),
]


def _count_pages(pdf_path: str) -> int:
    try:
        with pymupdf.open(pdf_path) as d:
            return len(d)
    except Exception:
        return 0


def build_consolidated_cn_notes() -> None:
    """Merge ALL 30 folders (01..30 incl. 554 MCQs, 200 Mixed & 10 Mocks) into CN_Notes.pdf."""
    source_docs: list[tuple[str, str, str, str]] = []
    for folder, _, prio in FOLDER_META:
        fpath = os.path.join(NOTES_ROOT, folder)
        if not os.path.isdir(fpath):
            continue
        for fn in sorted(f for f in os.listdir(fpath) if f.lower().endswith(".pdf")):
            clean_name = fn.replace(".pdf", "").replace("_", " ")
            source_docs.append((folder, f"{folder[:2]}: {clean_name}", prio, os.path.join(fpath, fn)))

    merged_body = pymupdf.open()
    entries: list[tuple[int, str, str, str, int, int]] = []
    cur_pg = 0
    for idx, (folder, label, prio, spath) in enumerate(source_docs, 1):
        with pymupdf.open(spath) as sd:
            cnt = len(sd)
            merged_body.insert_pdf(sd)
        entries.append((idx, folder, label, prio, cur_pg, cnt))
        cur_pg += cnt

    def _render_toc(toc_cnt: int) -> str:
        trs = []
        for idx, folder, label, prio, st, cnt in entries:
            actual_pg = toc_cnt + st + 1
            anchor_id = f"[SEC-{idx:02d}]"
            trs.append(
                f"<tr><td style='width:34px'><strong>{idx:02d}</strong></td>"
                f"<td><span style='color:#0F294A;font-weight:700'>{html.escape(anchor_id)} {html.escape(label[:68])}</span></td>"
                f"<td style='width:54px'>{pbadge(prio)}</td>"
                f"<td style='width:42px;text-align:center'><strong>{cnt}p</strong></td>"
                f"<td style='width:50px;text-align:right;color:#0369A1;font-weight:700'>p. {actual_pg}</td></tr>"
            )
        return f"""
        <div class='box box-navy'>
          <h3>Master Consolidated Edition — How to Use This Handbook</h3>
          <p style='font-size:8.4pt'>Self-contained master book unifying all <strong>21 Syllabus Modules</strong>, <strong>160 Solved + 100 Practice Numericals</strong>, <strong>554 Topic-Wise Solved MCQs + 200 Mixed Questions</strong>, <strong>10 Full-Length Mock Tests (500 Qs)</strong>, <strong>25 Protocol/Port Handbook</strong>, <strong>Master Formula Sheet</strong>, and <strong>28 Visual Diagrams</strong>. Click any row below to jump directly.</p>
        </div>
        <div class='sec-card' style='break-inside:auto'>
          <div class='sec-hdr'><h2>Table of Contents — Click Any Unit to Jump Directly</h2></div>
          <table style='font-size:7.6pt;break-inside:auto'>
            <tr><th>#</th><th>Module / Section Title (Click to Jump)</th><th>Priority</th><th>Pages</th><th>Page No.</th></tr>
            {"".join(trs)}
          </table>
        </div>"""

    cover_tmp = os.path.join(TEMP_DIR, "_cn_notes_cover.pdf")
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED MASTER BOOK",
        "pill": "UNITS 01–30",
        "doc_title": "BPSC TRE 4.0 Computer Networks — Master Study Notes",
        "subtitle": "Complete Syllabus (01–21), 160+ Solved Numericals, 25 Protocols/Ports, Formulas, 28 Diagrams & PYQ Analysis",
        "body_html": _render_toc(2),
    }], max_workers=1)
    with pymupdf.open(cover_tmp) as cd_chk:
        toc_cnt = len(cd_chk)

    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED MASTER BOOK",
        "pill": f"{toc_cnt + cur_pg} PAGES",
        "doc_title": "BPSC TRE 4.0 Computer Networks — Master Study Notes",
        "subtitle": "Complete Syllabus (01–21), 160+ Solved Numericals, 25 Protocols/Ports, Formulas, 28 Diagrams & PYQ Analysis",
        "body_html": _render_toc(toc_cnt),
    }], max_workers=1)

    final_doc = pymupdf.open(cover_tmp)
    final_doc.insert_pdf(merged_body)
    merged_body.close()

    bookmarks = [[1, "Table of Contents & Study Guide", 1]]
    for idx, folder, label, prio, st, cnt in entries:
        target_0 = toc_cnt + st
        anchor_id = f"[SEC-{idx:02d}]"
        bookmarks.append([1, f"{label[:72]} (p. {target_0+1})", target_0 + 1])
        for p_i in range(toc_cnt):
            pg = final_doc[p_i]
            hits = pg.search_for(anchor_id)
            if hits:
                rect = hits[0]
                full_row_rect = pymupdf.Rect(30, rect.y0 - 2, pg.rect.width - 30, rect.y1 + 2)
                pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": full_row_rect, "page": target_0, "to": pymupdf.Point(0, 0)})
                break

    final_doc.set_toc(bookmarks)

    tot = len(final_doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, pg in enumerate(final_doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
        fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
        fb = "CambriaBold" if os.path.exists(bld_p) else "helv"
        pg.draw_rect(pymupdf.Rect(0, r.height - 27, r.width, r.height), color=None, fill=(1, 1, 1))
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text((32, r.height - 14), "Computer Science  |  Exam Preparation  |  Rajkumar Sharma", fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46))
        pg.insert_text((r.width - 85, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

    out_notes = os.path.join(CN_ROOT, "CN_Notes.pdf")
    tmp_save = out_notes + ".tmp.pdf"
    final_doc.save(tmp_save, garbage=4, deflate=True)
    final_doc.close()
    os.replace(tmp_save, out_notes)
    if os.path.exists(cover_tmp):
        os.remove(cover_tmp)
    print(f"Consolidated CN_Notes.pdf -> {tot} pages ({len(bookmarks)} clickable TOC rows + bookmarks)")


def build_cn_cheat_sheet() -> None:
    """Concise, exam-ready CN Cheat Sheet covering ALL Topics 01..21 + 25 Ports + Formulas + 40 Comparisons + SVGs."""
    cheat_html = f"""
    <div class='box box-navy'>
      <h3>BPSC TRE 4.0 Computer Networks Rapid-Revision Blueprint (Topics 01–21)</h3>
      <p style='font-size:8.2pt'>Focus daily revision on highlighted {pbadge('IMP')} formulas, ports, domain counts, framing/ARQ windows &amp; subnet shortcuts.</p>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>01–02. Comm, Modes &amp; Topologies</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>5 Comm Parts:</strong> Sender, Receiver, Message, Medium, Protocol. Criteria: Performance, Reliability, Security. Jitter = arrival time variance.</li>
          <li><strong>Modes &amp; Scale:</strong> Simplex / Half-Duplex / Full-Duplex · PAN (~10m) / LAN / MAN / WAN · Intranet / Extranet / Internet.</li>
          <li><strong>Topologies:</strong> Full Mesh Links = <code>N(N-1)/2</code>, Ports/node = <code>N-1</code>; Star = <code>N</code> drops; Bus needs <strong>Terminators</strong>; Tree = <code>N-1</code> links.</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>03–04. OSI 7-Layer &amp; TCP/IP</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>PDUs:</strong> L1 Bits, L2 Frame (+ Trailer!), L3 Packet, L4 Segment/Datagram, L5–7 Data.</li>
          <li><strong>Layers:</strong> 1.Phys (Hub/Fiber) · 2.DLL (Switch/MAC) · 3.Net (Router/IP) · 4.Trans (TCP/UDP Ports) · 5.Sess (Sync) · 6.Pres (Crypto/MIME) · 7.App (HTTP/DNS).</li>
          <li><strong>TCP/IP:</strong> 4 Layers (Network Access, Internet, Transport, Application) — protocols built before model!</li>
        </ul>
      </div>
    </div>
    <div class='svg-box'>{svg_osi_and_tcpip_encapsulation()}</div>

    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>05. Physical Layer Limits &amp; Media</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>Formulas:</strong> <code>T_t = L/B</code> · <code>T_p = d/v</code> (`2×10^8` m/s) · <code>BitRate = Baud × log2(L)</code>.</li>
          <li><strong>Nyquist:</strong> <code>C = 2·B·log2(L)</code> (Noiseless). <strong>Shannon:</strong> <code>C = B·log2(1 + SNR)</code> where <code>SNR = 10^(dB/10)</code>!</li>
          <li><strong>Media &amp; Coding:</strong> Fiber = Total Internal Reflection (zero EMI); Manchester = self-clocking; PCM = <code>64 kbps</code> voice; FDM/TDM/WDM/CDM.</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>06–08. DLL, CRC, Hamming &amp; MAC</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>Stuffing:</strong> HDLC Bit Stuffing adds <code>0</code> after five <code>1</code>s (`01111110` flag). <strong>CRC:</strong> XOR Mod-2 div (`k` zeros appended).</li>
          <li><strong>Hamming ECC:</strong> <code>2^r &gt;= m+r+1</code>; Parity at 1,2,4,8; Detect <code>d_min-1</code>, Fix <code>floor((d_min-1)/2)</code>.</li>
          <li><strong>ARQ &amp; ALOHA:</strong> Stop-Wait `1/(1+2a)`; <strong>GBN = `2^k - 1`</strong>; <strong>SR = `2^(k-1)`</strong>. Pure ALOHA `18.4%` (`2T_fr`); Slotted `36.8%` (`T_fr`). Ethernet `64–1518B` (CSMA/CD); Wi-Fi CSMA/CA (RTS/CTS).</li>
        </ul>
      </div>
    </div>

    <div class='sec-card'><div class='sec-hdr'><h2>09–10. IPv4 Subnetting, CIDR, Fragmentation &amp; Routing</h2> {pbadge('IMP')}</div>
      <ul class='pts'>
        <li><strong>Classes:</strong> A (`1–126`, `/8`, Private `10.x`), Loopback (`127.0.0.1`), B (`128–191`, `/16`, Private `172.16–31`), C (`192–223`, `/24`, Private `192.168`), D (Multicast `224–239`), E (`240–255`), APIPA (`169.254.x.x`).</li>
        <li><strong>Subnetting &amp; Frag:</strong> Usable Hosts = <code>2^(32-n) - 2</code>. Frag Offset = <code>StartByte / 8</code> (non-last frag payload divisible by 8!).</li>
        <li><strong>IPv6 &amp; Routing:</strong> 128-bit hex (`::` zero compress once, 40B fixed hdr, NO checksum!). <strong>RIP</strong> (DV/Bellman-Ford, Hop<=15, UDP 520, Split Horizon), <strong>OSPF</strong> (LS/Dijkstra, IP 89), <strong>BGP</strong> (Path Vector EGP, TCP 179).</li>
      </ul>
      <div class='svg-box'>{svg_subnetting_and_fragmentation()}</div>
    </div>

    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>11–12. TCP, UDP &amp; Congestion Control</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>Headers:</strong> TCP = <strong>20B</strong> (UAPRSF flags, 3-Way `SYN/SYN-ACK/ACK`, 4-Way `FIN/TIME_WAIT=2MSL`); UDP = <strong>8B</strong>.</li>
          <li><strong>Congestion:</strong> <strong>Slow Start</strong> (`cwnd` doubles/RTT to `ssthresh`), <strong>AIMD</strong> (+1/RTT). Timeout -> `cwnd=1`; Reno 3-dup ACK -> <code>cwnd=ssthresh</code>!</li>
          <li><strong>Buckets:</strong> Leaky Bucket = rigid rate; Token Bucket allows bursts (`T = B / (S - r)`).</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>13–20. Ports, Security, Wireless, Devices &amp; CLI</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>Key Ports:</strong> FTP `20/21`, SSH `22`, Telnet `23`, SMTP `25`, DNS `53`, DHCP `67/68`, TFTP `69`, HTTP `80`, POP3 `110`, NTP `123`, IMAP `143`, SNMP `161`, BGP `179`, LDAP `389`, HTTPS `443`.</li>
          <li><strong>Domains:</strong> Hub (`1 CD, 1 BD`) · Switch (`N CD, 1 BD`) · Router (`N CD, N BD`) · VLAN splits BD!</li>
          <li><strong>Crypto &amp; CLI:</strong> RSA `n=pq, φ=(p-1)(q-1), ed≡1`; DH `K=g^(ab) mod p`; WPA2=AES; BT=`7` slaves; SDN=`OpenFlow`; `ping`/`tracert`=`ICMP`.</li>
        </ul>
      </div>
    </div>
    <div class='svg-box'>{svg_routing_and_devices()}{svg_tcp_udp_and_handshakes()}</div>

    <div class='sec-card' style='break-inside:auto'><div class='sec-hdr'><h2>21. All 40 Essential CN Comparisons Cheat Matrix</h2> {pbadge('IMP')}</div>
      <table style='font-size:7.15pt;break-inside:auto'>
        <tr><th>#</th><th>Comparison Pair</th><th>Crucial Exam Difference</th><th>#</th><th>Comparison Pair</th><th>Crucial Exam Difference</th></tr>
        <tr><td>1</td><td><strong>LAN/MAN/WAN</strong></td><td>Room / City / Global</td><td>21</td><td><strong>IPv4 vs IPv6</strong></td><td>32b 20B Hdr vs 128b 40B No-Checksum</td></tr>
        <tr><td>2</td><td><strong>Net/Intra/Extra</strong></td><td>Public / Org / Partner</td><td>22</td><td><strong>Classful vs CIDR</strong></td><td>Fixed /8,/16,/24 vs Variable /n VLSM</td></tr>
        <tr><td>3</td><td><strong>C-S vs P2P</strong></td><td>Central server vs Symmetric peers</td><td>23</td><td><strong>Public vs Private IP</strong></td><td>WAN routable vs LAN RFC 1918</td></tr>
        <tr><td>4</td><td><strong>Simp/Half/Full</strong></td><td>1-way / Turn / Simultaneous</td><td>24</td><td><strong>Static vs Dynamic</strong></td><td>Manual vs RIP/OSPF/BGP daemons</td></tr>
        <tr><td>5</td><td><strong>Circuit vs Pkt</strong></td><td>Reserved PSTN vs Shared Internet</td><td>25</td><td><strong>DV vs Link State</strong></td><td>Bellman-Ford vs Dijkstra global LSA</td></tr>
        <tr><td>6</td><td><strong>OSI vs TCP/IP</strong></td><td>7 theory layers vs 4 practical suite</td><td>26</td><td><strong>RIP / OSPF / BGP</strong></td><td>Hop15(520) / Cost(89) / AS-Path(179)</td></tr>
        <tr><td>7</td><td><strong>Analog vs Digital</strong></td><td>Continuous vs Discrete pulses</td><td>27</td><td><strong>TCP vs UDP</strong></td><td>Reliable 20B vs Fast 8B</td></tr>
        <tr><td>8</td><td><strong>Guided vs Air</strong></td><td>Cables vs Wireless RF/IR</td><td>28</td><td><strong>Flow vs Congest</strong></td><td>1-receiver pacing vs Router-load control</td></tr>
        <tr><td>9</td><td><strong>Fiber/UTP/Coax</strong></td><td>TIR zero EMI vs Cheap EMI vs Shield</td><td>29</td><td><strong>Leaky vs Token</strong></td><td>Rigid rate vs Burst credits</td></tr>
        <tr><td>10</td><td><strong>Bit vs Baud</strong></td><td><code>Bit = Baud × log2(L)</code></td><td>30</td><td><strong>HTTP vs HTTPS</strong></td><td>Plain TCP 80 vs Encrypted TLS 443</td></tr>
        <tr><td>11</td><td><strong>BW vs Throughput</strong></td><td>Max theoretical vs Real delivered</td><td>31</td><td><strong>FTP vs TFTP</strong></td><td>TCP 20/21 auth vs UDP 69 light</td></tr>
        <tr><td>12</td><td><strong>T_t vs T_p</strong></td><td><code>L/B</code> push vs <code>d/v</code> wire travel</td><td>32</td><td><strong>SMTP/POP3/IMAP</strong></td><td>Push 25 / Download-Del 110 / Sync 143</td></tr>
        <tr><td>13</td><td><strong>Detect vs Fix</strong></td><td>CRC detects vs Hamming fixes 1-bit</td><td>33</td><td><strong>Telnet vs SSH</strong></td><td>Plain 23 vs Encrypted 22</td></tr>
        <tr><td>14</td><td><strong>GBN vs SR ARQ</strong></td><td>Win 2^k-1 discard vs 2^(k-1) buffer</td><td>34</td><td><strong>DNS Rec vs Iter</strong></td><td>Full work vs Referral chain</td></tr>
        <tr><td>15</td><td><strong>Pure vs Slot ALOHA</strong></td><td>18.4% (2Tfr) vs 36.8% (Tfr)</td><td>35</td><td><strong>ARP vs RARP</strong></td><td>IP→MAC vs MAC→IP</td></tr>
        <tr><td>16</td><td><strong>CSMA/CD vs CA</strong></td><td>802.3 Detect vs 802.11 RTS/CTS Avoid</td><td>36</td><td><strong>Uni/Multi/Bcast</strong></td><td>1:1 vs 1:Group vs 1:SubnetAll</td></tr>
        <tr><td>17</td><td><strong>FDMA/TDMA/CDMA</strong></td><td>Freq vs Time Slots vs Walsh Codes</td><td>37</td><td><strong>Sym vs Asym</strong></td><td>AES 1-key vs RSA Public+Private</td></tr>
        <tr><td>18</td><td><strong>Hub/Switch/Router</strong></td><td>L1 Flood / L2 MAC / L3 IP</td><td>38</td><td><strong>Firewall/IDS/IPS</strong></td><td>Block rules / Alert / Active Drop</td></tr>
        <tr><td>19</td><td><strong>Bridge vs Switch</strong></td><td>Soft 2-port vs ASIC multi-port</td><td>39</td><td><strong>Wi-Fi vs BT</strong></td><td>802.11 LAN vs 802.15.1 PAN (7 slaves)</td></tr>
        <tr><td>20</td><td><strong>Router vs Gateway</strong></td><td>L3 IP net vs L7 protocol translator</td><td>40</td><td><strong>SDN vs Trad Net</strong></td><td>Central Control Plane vs Distributed</td></tr>
      </table>
    </div>
    """
    render_batch([{
        "out_pdf": os.path.join(CN_ROOT, "CN_Cheat.pdf"),
        "module_label": "QUICK REVISION CHEAT SHEET",
        "pill": "21 TOPICS + 25 PORTS + 40 CMP",
        "doc_title": "BPSC TRE 4.0 Computer Networks — Quick Revision Cheat Sheet",
        "subtitle": "Complete 01–21 Rapid Notes, Formulas, Protocols & Ports, Domains, SVGs & All 40 Comparisons",
        "body_html": cheat_html,
    }], max_workers=1)
    print("Built updated CN_Cheat.pdf!")


def build_master_index_and_progress() -> None:
    quick_jumps = [
        ("Consolidated CN Master Notes (CN_Notes.pdf)", os.path.join(CN_ROOT, "CN_Notes.pdf"), "All Core Units + Diagrams + 160 Numericals + Ports"),
        ("Quick Revision Cheat Sheet (CN_Cheat.pdf)", os.path.join(CN_ROOT, "CN_Cheat.pdf"), "Concise 01–21 Summary + 25 Ports + 40 Comparisons"),
        ("160 Solved CN Numericals Compendium", os.path.join(NOTES_ROOT, "22_Solved_Numerical_Problems", "01_160_Solved_CN_Numericals_Compendium.pdf"), "Mesh, Nyquist, Shannon, CRC, Hamming, IPv4, Frag, TCP, RSA"),
        ("100 Unsolved Numerical Practice + Key", os.path.join(NOTES_ROOT, "22_Solved_Numerical_Problems", "02_100_Practice_CN_Numericals_with_Answer_Key.pdf"), "Self-Test Numerical Drill"),
        ("Master 25-Protocol & Port Handbook", os.path.join(NOTES_ROOT, "28_Protocol_and_Port_Number_Handbook", "01_Complete_25_Protocols_and_Port_Numbers_Reference.pdf"), "HTTP..LDAP Ports, Layers, Headers & Confused Pairs"),
        ("Master Formula & Shortcut Handbook", os.path.join(NOTES_ROOT, "27_Formula_and_Shortcut_Sheets", "01_CN_Master_Formula_and_Shortcut_Handbook.pdf"), "All 24 Core Equation Groups & Traps"),
        ("200 Mixed Syllabus Practice Qs", os.path.join(NOTES_ROOT, "24_Topic_Wise_MCQ", "07_200_Mixed_Practice_Questions_with_Solutions.pdf"), "Full-Syllabus Mixed Drill"),
        ("1/3/7-Day Revision & IMP Checklist", os.path.join(NOTES_ROOT, "26_Quick_Revision_Notes", "01_CN_IMP_Checklist_1Day_3Day_7Day_Plans.pdf"), "Exam-Eve Structured Study Plan"),
    ]
    qj_cards = "".join(
        f"<div style='border:1px solid #CBD5E1;border-left:3.5px solid #0369A1;border-radius:6px;padding:5px 8px;background:#F8FAFC'>"
        f"<a href='{html.escape(_uri(p))}' style='font-weight:700;color:#0F294A;text-decoration:none'>{html.escape(lbl)}</a>"
        f"<div style='font-size:7.6pt;color:#475569'>{html.escape(desc)}</div></div>"
        for lbl, p, desc in quick_jumps
    )

    dir_rows, md_rows = [], []
    total_pdfs, total_pages = 0, 0
    for idx, (folder, desc, prio) in enumerate(FOLDER_META, 1):
        fpath = os.path.join(NOTES_ROOT, folder)
        pdfs = sorted(f for f in os.listdir(fpath) if f.lower().endswith(".pdf")) if os.path.isdir(fpath) else []
        f_pages = 0
        link_items = []
        for fn in pdfs:
            ap = os.path.join(fpath, fn)
            pg = _count_pages(ap)
            f_pages += pg
            total_pdfs += 1
            total_pages += pg
            link_items.append(
                f"<div><a href='{html.escape(_uri(ap))}' style='color:#0369A1;text-decoration:underline'>{html.escape(fn)}</a> "
                f"<span style='color:#64748B;font-size:7.5pt'>({pg}p)</span></div>"
            )
        dir_rows.append(
            f"<tr><td><strong>{idx:02d}</strong></td>"
            f"<td><strong><a href='{html.escape(_uri(fpath))}' style='color:#0F294A;text-decoration:none'>{html.escape(folder)}</a></strong>"
            f"<div style='font-size:7.3pt;color:#475569'>{html.escape(desc)}</div></td>"
            f"<td>{pbadge(prio)}</td><td><span class='badge b-syl'>Completed</span></td>"
            f"<td style='text-align:center'><strong>{len(pdfs)}</strong><br><span style='font-size:7.2pt'>({f_pages}p)</span></td>"
            f"<td>{''.join(link_items)}</td></tr>"
        )
        md_rows.append(f"| {idx:02d} | `{folder}` | {prio} | Completed | {len(pdfs)} PDFs ({f_pages} pgs) |")

    index_html = f"""
    <div class='box box-navy'>
      <h3>Recommended Study Order &amp; Priority Guide (BPSC TRE 4.0 Computer Networks)</h3>
      <p style='font-size:8.4pt'><strong>Step 1:</strong> Folders <code>01–04</code> &amp; <code>28</code> (OSI, TCP/IP, 25 Ports) → <strong>Step 2:</strong> <code>05–08</code> &amp; <code>16</code> (Nyquist/Shannon, CRC, Hamming, ARQ, ALOHA, Domains) → <strong>Step 3:</strong> <code>09–12</code> (IPv4 Subnetting, CIDR, Frag, Dijkstra, TCP, Congestion) → <strong>Step 4:</strong> <code>22–27</code> (160 Numericals, 550+ Topic MCQs, 10 Mock Tests &amp; Revision Plans).</p>
    </div>
    <div class='sec-card'>
      <div class='sec-hdr'><h2>Quick Direct Jump Links</h2></div>
      <div style='display:grid;grid-template-columns:1fr 1fr;gap:6px'>{qj_cards}</div>
    </div>
    <div class='sec-card' style='break-inside:auto'>
      <div class='sec-hdr'><h2>Complete Directory Index — All 30 CN Folders ({total_pdfs} PDFs · {total_pages} Pages)</h2></div>
      <table style='break-inside:auto'>
        <tr><th style='width:24px'>#</th><th style='width:190px'>Folder &amp; Scope</th><th style='width:55px'>Priority</th><th style='width:62px'>Status</th><th style='width:46px'>Files</th><th>Clickable PDF Resources</th></tr>
        {"".join(dir_rows)}
      </table>
    </div>"""

    mi_path = os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf")
    render_batch([{
        "out_pdf": mi_path,
        "module_label": "MASTER NAVIGATION INDEX",
        "pill": f"30 FOLDERS • {total_pdfs} PDFs",
        "doc_title": "BPSC TRE 4.0 Computer Networks — MASTER INDEX",
        "subtitle": "Clickable Syllabus Directory (01–30), Protocols/Ports, 160+ Numericals, 550+ Topic MCQs & 10 Mock Tests",
        "body_html": index_html,
    }], max_workers=1)

    with open(os.path.join(NOTES_ROOT, "PROJECT_PROGRESS.md"), "w", encoding="utf-8") as f:
        f.write(
            f"# BPSC TRE 4.0 — Computer Networks Master Project Progress\n\n"
            f"- **Target Directory:** `f:\\PDF Maker\\BPSC TRE 4.0\\4.Computer_Networks\\Notes\\`\n"
            f"- **Typography Standard:** Exclusive `Cambria` across all PDFs, SVGs, headers, and footers.\n"
            f"- **Total Folders:** 30 (`01_Introduction_to_Computer_Networks` through `30_References_and_Sources`)\n"
            f"- **Modular PDFs:** {total_pdfs} PDFs ({total_pages} pages)\n"
            f"- **Solved Numericals:** 160+ in `22_Solved_Numerical_Problems\\01_160_Solved_CN_Numericals_Compendium.pdf` + 100 practice numericals with key\n"
            f"- **MCQs & Mocks:** 550+ unique Topic-Wise Solved MCQs (`01–20`), 200 Mixed Practice Questions, and 10 Mock Tests x 50 Qs (500 unique Qs)\n\n"
            f"| # | Folder Name | Priority | Status | Output Summary |\n|---|---|---|---|---|\n" + "\n".join(md_rows) + "\n"
        )
    print(f"Built MASTER_INDEX.pdf ({total_pdfs} modular PDFs, {total_pages} pages) & PROJECT_PROGRESS.md")


if __name__ == "__main__":
    build_consolidated_cn_notes()
    build_cn_cheat_sheet()
