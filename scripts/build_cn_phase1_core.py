"""Phase 1 CN Builder: Folders 01 through 10 (Intro, Topologies, OSI, TCP/IP, Physical, DLL, MAC, Ethernet, Network+40 Nums, Routing+15 Nums)."""
from __future__ import annotations
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cn_notes_engine import (
    NOTES_ROOT, render_batch, pbadge as pb, sbadge as sb, srcbadge,
    crc_mod2_divide, hamming_even_74, hamming_syndrome_check,
    ipv4_subnet_info, ipv4_fragment, dijkstra_trace,
)
from cn_svgs import (
    svg_data_comm_and_topologies,
    svg_osi_and_tcpip_encapsulation,
    svg_media_and_line_coding,
    svg_multiplexing_and_crc_hamming,
    svg_arq_and_ethernet,
    svg_ipv4_ipv6_headers,
    svg_subnetting_and_fragmentation,
    svg_routing_and_devices,
)

REFS_CN = (
    "<div class='ref-strip'><strong>Verified Sources:</strong> GeeksforGeeks (Computer Network Tutorials) · "
    "TutorialsPoint (DCN) · Javatpoint · W3Schools · Kurose &amp; Ross · Tanenbaum · Forouzan · Official BPSC TRE CS Syllabus</div>"
)


def _j(folder: str, fname: str, mod: str, pill: str, title: str, sub: str, body: str) -> dict:
    return {
        "out_pdf": os.path.join(NOTES_ROOT, folder, fname),
        "module_label": mod,
        "pill": pill,
        "doc_title": title,
        "subtitle": sub,
        "body_html": body,
    }


def _topology_num_cards() -> str:
    cases = [
        ("1", "Full Mesh Links for N = 6 Computers", "N = 6", "Links = N(N-1)/2 = 6 × 5 / 2 = 15 cables; Ports/device = N-1 = 5; Total Ports = N(N-1) = 30."),
        ("2", "Full Mesh Links for N = 10 Routers", "N = 10", "Links = 10 × 9 / 2 = 45 dedicated WAN links; each router needs 9 WAN ports."),
        ("3", "Ports Comparison: 8-Node Full Mesh vs Star", "N = 8", "Full Mesh links = 8×7/2 = 28 (49 total ports? Wait: N(N-1) = 56 ports); Star links = 8 cables (16 ports incl. hub)."),
        ("4", "Minimum Links After Adding 1 Node to 7-Node Mesh", "7 -> 8 nodes", "Old = 21 links; New = 8×7/2 = 28 links -> 7 new cables required (matches N_old!)."),
        ("5", "Unidirectional vs Bidirectional Ring (N = 12)", "N = 12", "Uni Ring = 12 simplex links (12 ports total); Dual Ring = 24 simplex or 12 duplex links."),
        ("6", "Star Topology Total Cables & Switch Ports (N = 24 PCs)", "24 hosts + 1 central switch", "Total cables = N = 24 drops; PC NICs = 1 each (24); Switch needs >= 24 ports."),
        ("7", "Bus Topology vs Partial Mesh Redundancy", "N = 5", "Bus uses 1 backbone + 5 drop cables + 2 terminators (breaks all if backbone cuts); Full Mesh needs 10 cables (survives 4 link cuts!)."),
        ("8", "Hybrid Star-Bus Network Cost (3 Stars of 6 Nodes on 1 Bus)", "3 hubs, 6 PCs each", "3 × 6 = 18 Star drops + 1 shared backbone bus linking 3 switches = 19 segments total."),
        ("9", "Binary Tree Topology Link Count for N = 15 Nodes", "N = 15 nodes", "Any spanning tree / Tree topology on N nodes uses ALWAYS exactly N - 1 = 14 links!"),
        ("10", "BPSC PYQ Style: 105 Cables Needed -> Find Nodes N in Full Mesh", "N(N-1)/2 = 105", "N(N-1) = 210 -> 15 × 14 = 210 -> N = 15 nodes (14 ports per node!)."),
    ]
    rows = "".join(f"<tr><td><strong>{i}</strong></td><td>{t}</td><td><code>{g}</code></td><td><strong>{s}</strong></td></tr>" for i, t, g, s in cases)
    return f"""<div class='sec-card'><div class='sec-hdr'><h2>02.2 Topologies: 10 Solved Numerical Problems</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
    <div class='frm-box'><strong>Master Mesh Formulas:</strong> Dedicated Cables = <code>N(N - 1)/2</code> · Ports per node = <code>N - 1</code> · Total Network Ports = <code>N(N - 1)</code> · Star Links = <code>N</code> · Tree Links = <code>N - 1</code>.</div>
    <table><tr><th>#</th><th>Problem</th><th>Given</th><th>Step-by-Step Verified Solution &amp; Answer</th></tr>{rows}</table></div>"""


def _physical_20_nums() -> str:
    items = [
        ("1", "Signal Frequency & Period", "Period T = 20 ms -> f = 1/T = 1/(20×10^-3) = <strong>50 Hz</strong>."),
        ("2", "Wavelength of 100 MHz Radio Wave in Air", "v ≈ 3×10^8 m/s -> λ = v/f = (3×10^8)/(10^8) = <strong>3.0 meters</strong>."),
        ("3", "Bit Rate vs Baud Rate (8-PSK / 3 bits per symbol)", "Baud = 1200 baud, r = log2(8) = 3 bits/sym -> Bit Rate = 1200 × 3 = <strong>3600 bps</strong>."),
        ("4", "Baud Rate for 9600 bps using 16-QAM", "16-QAM carries r = log2(16) = 4 bits/baud -> Baud = 9600 / 4 = <strong>2400 baud</strong>."),
        ("5", "Transmission Delay (L/B)", "1500 Byte frame on 10 Mbps link: T_t = (1500 × 8 bits) / 10^7 bps = 12,000 / 10^7 = <strong>1.2 ms</strong>."),
        ("6", "Propagation Delay (d/v)", "Fiber length d = 2000 km, v = 2×10^8 m/s -> T_p = (2×10^6)/(2×10^8) = <strong>10 ms</strong>."),
        ("7", "Total Delay (1 Hop)", "T_t = 1.2 ms + T_p = 10 ms (neglecting proc/queue) = <strong>11.2 ms</strong>."),
        ("8", "Nyquist Noiseless Bit Rate (L=2 Binary Levels)", "B = 3 kHz, L = 2 -> C = 2 · B · log2(L) = 2 × 3000 × 1 = <strong>6000 bps</strong>."),
        ("9", "Nyquist Noiseless Channel (L=8 Levels, B=4 kHz)", "C = 2 × 4000 × log2(8) = 8000 × 3 = <strong>24,000 bps (24 kbps)</strong>."),
        ("10", "Inverse Nyquist: Min Signal Levels for 30 kbps on 5 kHz", "30000 = 2 × 5000 × log2(L) -> log2(L) = 3 -> L = 2^3 = <strong>8 signal levels</strong>."),
        ("11", "Shannon Capacity (B=3 kHz, SNR=1023)", "C = B · log2(1 + SNR) = 3000 × log2(1024) = 3000 × 10 = <strong>30,000 bps (30 kbps)</strong>."),
        ("12", "Shannon Capacity from SNR_dB = 30 dB, B = 4 kHz", "30 dB = 10 log10(SNR) -> SNR = 10^3 = 1000 -> C = 4000 × log2(1001) ≈ 4000 × 9.967 = <strong>39.87 kbps</strong>."),
        ("13", "Convert Power Ratio SNR = 10,000 to Decibels", "SNR_dB = 10 × log10(10^4) = 10 × 4 = <strong>40 dB</strong>."),
        ("14", "Attenuation dB Drop: P_in = 10 mW, P_out = 5 mW", "dB = 10 log10(5/10) = 10 × (-0.301) = <strong>-3 dB (half power rule!)</strong>."),
        ("15", "Nyquist + Shannon Combined Design Limit", "B = 1 MHz, SNR_dB = 20 dB (SNR=100): Shannon = 1M × log2(101) ≈ <strong>6.66 Mbps</strong> -> Pick Nyquist L <= 8."),
        ("16", "PCM Voice Digitization Bit Rate", "Human voice 4 kHz -> Nyquist f_s = 2×4000 = 8000 samples/s × 8 bits/sample = <strong>64 kbps (DS-0!)</strong>."),
        ("17", "PCM Quantization Levels (12-bit ADC)", "L = 2^12 = <strong>4096 discrete quantization levels</strong>; SNR_quant ≈ 6.02n + 1.76 = 74 dB."),
        ("18", "TDM T1 Carrier Frame Bit Rate (24 Voice Channels)", "24 × 8 bits + 1 framing bit = 193 bits/frame @ 8000 frames/s -> 193 × 8000 = <strong>1.544 Mbps</strong>."),
        ("19", "FDM Total Bandwidth with 5 × 4 kHz Channels + 500 Hz Guards", "5 × 4 kHz + 4 × 0.5 kHz = 20 + 2 = <strong>22 kHz minimum bandwidth</strong>."),
        ("20", "Manchester Encoding Clock Bandwidth vs NRZ", "At 10 Mbps, Manchester needs 2 transitions/bit -> <strong>20 Mbaud</strong> signal rate (2x NRZ bandwidth)."),
    ]
    rows = "".join(f"<tr><td><strong>P{n}</strong></td><td>{t}</td><td>{s}</td></tr>" for n, t, s in items)
    return f"""<div class='sec-card'><div class='sec-hdr'><h2>05.2 Physical Layer: 20 Verified Numericals</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
    <div class='frm-box'><strong>Key Equations:</strong> <code>BitRate = Baud × log2(L)</code> · <strong>Nyquist:</strong> <code>C = 2 B log2(L)</code> · <strong>Shannon:</strong> <code>C = B log2(1 + SNR)</code> · <code>SNR_dB = 10 log10(S/N)</code> · <code>T_t = L/B, T_p = d/v</code>.</div>
    <table style='font-size:8.0pt'><tr><th>#</th><th>Problem Type</th><th>Verified Step-by-Step Solution</th></tr>{rows}</table></div>"""


def _dll_25_nums() -> str:
    c1 = crc_mod2_divide("100100", "1101")
    c2 = crc_mod2_divide("1101011011", "10011")
    c3 = crc_mod2_divide("1011001", "1011")
    h1 = hamming_even_74("1011")
    h2 = hamming_even_74("1101")
    # Flip bit 5 on h1
    cw_err = list(h1["codeword"]); cw_err[4] = "1" if cw_err[4] == "0" else "0"
    hc = hamming_syndrome_check("".join(cw_err))
    items = [
        ("1", "Bit Stuffing (HDLC Flag 01111110)", "Input `01111101111110`: Insert `0` after every 5 consecutive `1`s -> <strong>`0111110011111010`</strong>."),
        ("2", "Byte Stuffing (FLAG, ESC)", "Payload `[A, FLAG, ESC, B]` -> Prefix `ESC` before control bytes -> <strong>`[A, ESC, FLAG, ESC, ESC, B]`</strong>."),
        ("3", "Even Parity Generation", "7-bit ASCII `1011001` (4 ones = even) -> Even parity bit = <strong>`0`</strong> -> `10110010`."),
        ("4", "Odd Parity Generation", "Data `11010110` (5 ones = odd) -> Odd parity bit = <strong>`0`</strong> (keeps total 5 odd!)."),
        ("5", "Internet 8-bit Checksum", "Words `01010011` + `01100100` = `10110111` -> 1's Complement Checksum = <strong>`01001000`</strong>."),
        ("6", "CRC Mod-2 Encoding (Forouzan Classic)", f"Data `{c1['data']}`, Divisor `{c1['gen']}` (k=3 zeros appended): Mod-2 Rem = <strong>`{c1['rem']}`</strong> -> Send <strong>`{c1['codeword']}`</strong>."),
        ("7", "CRC Mod-2 Encoding (Tanenbaum 10-bit)", f"Data `{c2['data']}`, Gen `{c2['gen']}` (`x^4+x+1`, k=4): Rem = <strong>`{c2['rem']}`</strong> -> Transmitted = <strong>`{c2['codeword']}`</strong>."),
        ("8", "CRC Remainder Check at Sender", f"Data `{c3['data']}`, Gen `{c3['gen']}` (k=3): Rem = <strong>`{c3['rem']}`</strong> -> Transmitted = <strong>`{c3['codeword']}`</strong>."),
        ("9", "CRC Error Verification at Receiver", f"Receiver divides received word by `{c1['gen']}`; Rem == `000` -> Accept [OK]; Non-zero -> Corrupt frame dropped!"),
        ("10", "Hamming Redundant Bits Count (m = 7)", "Find min `r` for `2^r >= m + r + 1`: Try `r=4`: `16 >= 7+4+1 = 12` [OK] -> <strong>r = 4 parity bits</strong> (11-bit word)."),
        ("11", "Hamming Redundant Bits Count (m = 16)", "Try `r=5`: `32 >= 16+5+1 = 22` [OK] -> <strong>r = 5 parity bits</strong>."),
        ("12", "Hamming (7,4) Even-Parity Encoding", f"Data D3D5D6D7=`{h1['data']}` -> P1=`{h1['p1']}`, P2=`{h1['p2']}`, P4=`{h1['p4']}` -> Codeword = <strong>`{h1['codeword']}`</strong>."),
        ("13", "Hamming (7,4) Encode Data `1101`", f"P1=1^0^1=`{h2['p1']}`, P2=1^1^1=`{h2['p2']}`, P4=0^1^1=`{h2['p4']}` -> Codeword = <strong>`{h2['codeword']}`</strong>."),
        ("14", "Hamming Syndrome Error Correction", f"Received `{hc['rx']}` -> Check bits C4C2C1 = `{hc['c4']}{hc['c2']}{hc['c1']}` = binary <strong>Bit #{hc['err_pos']}</strong>! Flip bit {hc['err_pos']} -> Corrected = <strong>`{hc['corrected']}`</strong>."),
        ("15", "Hamming Distance Between `10110` & `11010`", "Count differing positions via XOR `10110 ^ 11010 = 01100` -> weight = <strong>d = 2</strong>."),
        ("16", "Detect vs Correct Error Bounds (d_min = 5)", "Detect `s <= d_min - 1 = 4` errors; Correct `t <= floor((d_min-1)/2) = 2` errors!"),
        ("17", "Min Hamming Distance to Correct 3 Errors", "Need `d_min >= 2t + 1 = 2(3) + 1 =` <strong>`7`</strong>."),
        ("18", "Propagation Ratio `a = T_p / T_t`", "T_t = 2 ms, T_p = 10 ms -> `a = 10 / 2 =` <strong>`5`</strong>."),
        ("19", "Stop-and-Wait Efficiency (a = 5)", "η = 1 / (1 + 2a) = 1 / (1 + 10) = 1/11 = <strong>9.09%</strong>."),
        ("20", "Stop-and-Wait Link (1 KB frame, 1 Mbps, 20 ms RTT)", "T_t = 8000/10^6 = 8 ms, 2T_p = 20 ms -> η = 8 / (8 + 20) = <strong>28.57%</strong>; Effective Tput = 285.7 kbps."),
        ("21", "Go-Back-N Max Window Size (k = 4 seq bits)", "Max Sender Window W_s = `2^k - 1 = 2^4 - 1 =` <strong>`15`</strong>; Receiver W_r = `1`."),
        ("22", "Selective Repeat Max Window Size (k = 4 seq bits)", "Max Sender = Receiver Window W = `2^(k-1) = 2^3 =` <strong>`8`</strong>."),
        ("23", "Optimal Window Size for ~100% Efficiency (a = 12)", "Need `W >= 1 + 2a = 1 + 24 =` <strong>`25 frames`</strong> -> Min seq bits `k` (GBN): `2^k - 1 >= 25` -> `k = 5 bits`!"),
        ("24", "Sliding Window Efficiency (W = 8, a = 5)", "η = min(1, W / (1 + 2a)) = 8 / 11 = <strong>72.73%</strong>."),
        ("25", "Max Sequence Bits Required for Window W = 64 in SR", "SR requires `2^(k-1) >= 64 = 2^6` -> `k - 1 >= 6` -> <strong>`k = 7 bits`</strong> (NOT 6!)."),
    ]
    rows = "".join(f"<tr><td><strong>D{n}</strong></td><td>{t}</td><td>{s}</td></tr>" for n, t, s in items)
    return f"""<div class='sec-card'><div class='sec-hdr'><h2>06.2 Data Link Layer: 25 Verified Numericals (CRC, Hamming, ARQ)</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
    <table style='font-size:7.9pt'><tr><th>#</th><th>Problem Topic</th><th>Verified Calculation &amp; Answer</th></tr>{rows}</table></div>"""


def _network_40_nums() -> str:
    s1 = ipv4_subnet_info("192.168.10.45/26")
    s2 = ipv4_subnet_info("172.16.50.130/22")
    s3 = ipv4_subnet_info("10.20.30.40/28")
    f1 = ipv4_fragment(4000, 1500)
    f2 = ipv4_fragment(2420, 620)
    items = [
        ("1", "Identify Class & Loopback of `127.0.5.1`", "First octet 127 -> <strong>Loopback Address</strong> (excluded from usable Class A 1–126 hosts)."),
        ("2", "Identify Class & Default Mask of `150.45.10.1`", "128–191 -> <strong>Class B</strong>, Default Mask `255.255.0.0 (/16)`."),
        ("3", "Identify Private IP from `[11.0.0.1, 172.32.0.1, 172.20.5.1, 192.169.1.1]`", "Only <strong>`172.20.5.1`</strong> falls in RFC 1918 `172.16.0.0–172.31.255.255`!"),
        ("4", f"Full Analysis `{s1['input']}`", f"Mask `{s1['mask']}` | Net: <strong>`{s1['network']}`</strong> | Bcast: `{s1['broadcast']}` | Hosts: `{s1['first']}–{s1['last']}` ({s1['usable']} usable)."),
        ("5", f"Full Analysis `{s2['input']}`", f"Mask `{s2['mask']}` | Net: <strong>`{s2['network']}`</strong> | Bcast: `{s2['broadcast']}` | {s2['total']} IPs ({s2['usable']} usable)."),
        ("6", f"Full Analysis `{s3['input']}`", f"Mask `{s3['mask']}` | Net: <strong>`{s3['network']}`</strong> | Bcast: `{s3['broadcast']}` | Usable: <strong>{s3['usable']}</strong> (`{s3['first']}–{s3['last']}`)."),
        ("7", "Usable Hosts in `/27` Mask (`255.255.255.224`)", "Host bits h = 32 - 27 = 5 -> `2^5 - 2 =` <strong>`30 usable hosts`</strong>."),
        ("8", "Usable Hosts in Point-to-Point WAN Link `/30`", "Host bits h = 2 -> `2^2 - 2 =` <strong>`2 usable router IPs`</strong> (zero wasted host slots!)."),
        ("9", "Split Class C `200.1.2.0/24` into 4 Equal Subnets", "Need 2 borrowed bits -> `/26` (`255.255.255.192`), Block size 64: `.0`, `.64`, `.128`, `.192` (62 hosts each)."),
        ("10", "Subnets Created When Class B uses `255.255.240.0`", "Default `/16`, new `/20` -> 4 subnet bits borrowed -> `2^4 =` <strong>`16 subnets`</strong> of `4094` usable hosts."),
        ("11", "CIDR Mask Needed for at least 500 Hosts", "Need `2^h - 2 >= 500` -> `2^9 - 2 = 510` -> `h = 9` -> Prefix `32 - 9 =` <strong>`/23 (255.255.254.0)`</strong>."),
        ("12", "VLSM Allocation: Depts Need 100, 50, 20 Hosts on `192.168.5.0/24`", "Sort descending! 100 -> `/25` (`.0–.127`); 50 -> `/26` (`.128–.191`); 20 -> `/27` (`.192–.223`)."),
        ("13", "Supernetting (Route Aggregation) of 4 Class Cs: `192.168.0..3.0/24`", "Block of 4 `/24`s aligned at 0 shares 22 leading bits -> <strong>`192.168.0.0/22`</strong> (`255.255.252.0`)."),
        ("14", "Check Validity of Supernet `198.10.1.0/22`", "Block of 4 requires 3rd octet divisible by 4! `1 % 4 != 0` -> <strong>Invalid start address</strong> (starts at `.0.0/22`)."),
        ("15", "Longest Prefix Match for Dest `128.96.170.5`", "Routes: `128.96.168.0/21` (matches!), `128.96.170.0/24` (matches!), `0.0.0.0/0` -> Picks <strong>`/24` (longest prefix = 24 bits!)</strong>."),
        ("16", f"Fragment 4000B IP Packet over MTU = 1500B", f"Payload={f1['payload']}B, MaxData/Frag={f1['max_data_per_frag']}B -> <strong>{len(f1['frags'])} Fragments</strong>: Lengths {[x['total_len'] for x in f1['frags']]}, Offsets {[x['offset_8b'] for x in f1['frags']]}."),
        ("17", f"Fragment 2420B Packet over MTU = 620B", f"Payload={f2['payload']}B, MaxData=floor(600/8)*8={f2['max_data_per_frag']}B -> <strong>{len(f2['frags'])} Fragments</strong>: Offsets {[x['offset_8b'] for x in f2['frags']]}."),
        ("18", "Decode IP Fragment Header: `TotalLen=620, HLEN=5, DF=0, MF=1, Offset=185`", "Hdr=5×4=20B -> Payload=600B starting at byte `185×8 =` <strong>`1480..2079`</strong> (More fragments follow!)."),
        ("19", "Wildcard Mask for `255.255.248.0 (/21)`", "`255.255.255.255 - 255.255.248.0 =` <strong>`0.0.7.255`</strong>."),
        ("20", "IPv6 Zero Compression of `2001:0db8:0000:0000:0001:0000:0000:00a1`", "Use `::` ONCE for longest zero run + drop leading zeros -> <strong>`2001:db8::1:0:0:a1`</strong>."),
        ("21", "Expand Compressed IPv6 `fe80::1:ab`", "Fill `::` with five `0000` groups -> <strong>`fe80:0000:0000:0000:0000:0000:0001:00ab`</strong>."),
        ("22", "Total Addresses in Class A / Class B / Class C", "Class A: `2^31` (~2.14B, 126 usable nets); Class B: `2^30`; Class C: `2^29` (2M nets × 254 hosts)."),
        ("23", "IPv4 Header Size When Options = 12 Bytes", "HLEN = `(20 + 12) / 4 =` <strong>`8`</strong> -> Total Header = `32 bytes`."),
        ("24", "NAT Translation Table Concept", "LAN private `10.0.0.5:5100` -> Router PAT maps to Public `203.0.113.1:4001` allowing 65k hosts to share 1 public IP!"),
        ("25", "ARP Request vs ARP Reply", "ARP Request is <strong>Layer-2 Broadcast (`FF:FF:FF:FF:FF:FF`)</strong>; ARP Reply is <strong>Unicast</strong> back to requester MAC."),
    ]
    rows = "".join(f"<tr><td><strong>N{n}</strong></td><td>{t}</td><td>{s}</td></tr>" for n, t, s in items)
    return f"""<div class='sec-card'><div class='sec-hdr'><h2>09.3 Network Layer: 25+ High-Yield IPv4, CIDR, Fragmentation &amp; IPv6 Numericals</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
    <table style='font-size:7.9pt'><tr><th>#</th><th>Problem Type</th><th>Verified Solution &amp; Exam Formula</th></tr>{rows}</table></div>"""


def build_phase1() -> list[tuple[str, int]]:
    d_adj = {
        "A": [("B", 4), ("C", 2)],
        "B": [("A", 4), ("C", 1), ("D", 5)],
        "C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
        "D": [("B", 5), ("C", 8), ("E", 2), ("Z", 6)],
        "E": [("C", 10), ("D", 2), ("Z", 3)],
        "Z": [("D", 6), ("E", 3)],
    }
    dj = dijkstra_trace(d_adj, "A")

    jobs = [
        # 01 Intro
        _j("01_Introduction_to_Computer_Networks", "01_Data_Communication_Modes_Networks_and_Delay.pdf",
           "01. INTRO TO NETWORKS", "TOPIC 01 • IMP", "01. Introduction to Computer Networks & Data Communication",
           "Components, Duplex Modes, PAN/LAN/MAN/WAN, Client-Server vs P2P, Bandwidth, Throughput & 4 Network Delays",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>01.1 Data Communication Components, Modes &amp; Scale</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <div class='def-box'><strong>Computer Network:</strong> An interconnected set of autonomous computing devices exchanging data over guided/unguided media via agreed rules (<strong>Protocols</strong>). Originated with <strong>ARPANET (1969)</strong> → NSFNET → Internet.</div>
           <ul class='pts'>
             <li><strong>5 Components &amp; 4 Characteristics:</strong> <strong>Sender, Receiver, Message, Medium, Protocol</strong> (Syntax, Semantics, Timing). Quality depends on <strong>Delivery, Accuracy, Timeliness, Jitter</strong> (variation in packet arrival time — critical for VoIP!).</li>
             <li><strong>Data Representation:</strong> Text (ASCII/UTF-8), Numbers (Binary), Images (RGB bitmap/vector), Audio/Video (sampling/frames). Criteria: <strong>Performance, Reliability (MTBF), Security</strong>.</li>
             <li><strong>Link &amp; Direction Modes {pb('IMP')}:</strong> <strong>Point-to-Point</strong> (dedicated 2-node link) vs <strong>Multipoint</strong> (shared bus). <strong>Simplex</strong> (1-way: keyboard, TV broadcast), <strong>Half-Duplex</strong> (2-way alternating: walkie-talkie), <strong>Full-Duplex</strong> (2-way simultaneous: telephone, switched Ethernet).</li>
             <li><strong>PAN/LAN/MAN/WAN &amp; Intranet/Extranet:</strong> <strong>PAN</strong> (~10m Bluetooth), <strong>LAN</strong> (building, Ethernet/Wi-Fi, high Mbps–Gbps), <strong>MAN</strong> (city, cable TV), <strong>WAN</strong> (country/global, Internet). <strong>Intranet</strong> (private org net), <strong>Extranet</strong> (partner-accessible), <strong>Internet</strong> (public).</li>
             <li><strong>Client-Server vs P2P:</strong> Central dedicated server (web/SQL) vs symmetric peers sharing resources directly (BitTorrent).</li>
           </ul>{svg_data_comm_and_topologies()}</div>
           <div class='sec-card'><div class='sec-hdr'><h2>01.2 Bandwidth, Throughput &amp; 4 Sources of Network Delay</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
             <table>
               <tr><th>Delay Type</th><th>Formula</th><th>Physical Meaning (Road / Courier Analogy)</th></tr>
               <tr><td><strong>Transmission Delay (T_t)</strong></td><td><code>L / B</code></td><td>Time to push all <code>L</code> bits onto wire at bandwidth <code>B</code> bps (toll-booth service time).</td></tr>
               <tr><td><strong>Propagation Delay (T_p)</strong></td><td><code>d / v</code></td><td>Time for 1 bit to travel distance <code>d</code> at signal speed <code>v ≈ 2×10^8 m/s</code> (highway driving time!).</td></tr>
               <tr><td><strong>Queuing &amp; Processing</strong></td><td><code>T_q + T_proc</code></td><td>Router buffer wait under burst traffic + header lookup/checksum delay.</td></tr>
             </table>{REFS_CN}</div>"""),

        # 02 Topologies
        _j("02_Network_Topologies", "01_Network_Topologies_and_10_Numericals.pdf",
           "02. TOPOLOGIES", "TOPIC 02 • IMP", "02. Physical & Logical Topologies + 10 Solved Numericals",
           "Bus, Star, Ring, Mesh (Full/Partial), Tree, Hybrid, Reliability Cost Tradeoffs & Port Calculations",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>02.1 Physical vs Logical Topology Comparison</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <p style='font-size:8.6pt;margin:2px 0'><strong>Physical Topology</strong> = physical cable geometry; <strong>Logical Topology</strong> = how data/tokens flow (e.g., Ethernet Hub is physically Star, logically shared Bus!).</p>
           <table style='font-size:8.1pt'>
             <tr><th>Topology</th><th>Links Formula</th><th>Ports/Node</th><th>Fault Tolerance &amp; Key Exam Point</th></tr>
             <tr><td><strong>Mesh (Full)</strong> {pb('IMP')}</td><td><code>N(N-1)/2</code></td><td><code>N - 1</code></td><td>Highest reliability (dedicated paths); expensive cabling &amp; I/O ports.</td></tr>
             <tr><td><strong>Star</strong> {pb('IMP')}</td><td><code>N</code> (to hub)</td><td><code>1</code></td><td>Most common LAN! 1 cable failure breaks only 1 PC; hub/switch = single SPOF.</td></tr>
             <tr><td><strong>Bus</strong></td><td><code>1</code> backbone</td><td><code>1</code> drop</td><td>Cheapest initially; needs 50-ohm <strong>Terminators</strong>; backbone break downs entire LAN!</td></tr>
             <tr><td><strong>Ring</strong></td><td><code>N</code></td><td><code>2</code></td><td>Token-passing; dual ring (FDDI) survives 1 cut; adding node disrupts single ring.</td></tr>
             <tr><td><strong>Tree / Hybrid</strong></td><td><code>N - 1</code> (Tree)</td><td>Varies</td><td>Hierarchical campus networks (Core → Dist → Access); Hybrid mixes Star+Ring/Bus.</td></tr>
           </table></div>{_topology_num_cards()}{REFS_CN}"""),

        # 03 OSI
        _j("03_OSI_Reference_Model", "01_OSI_7_Layer_Architecture_PDUs_Devices.pdf",
           "03. OSI MODEL", "TOPIC 03 • IMP", "03. OSI 7-Layer Reference Model, Protocols, Devices & PDUs",
           "Layered Abstraction, Encapsulation/Decapsulation, Header/Trailer & Layer-by-Layer Exam Cheat Table",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>03.1 Why Layered Architecture &amp; OSI 7 Layers</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <div class='def-box'><strong>ISO OSI Model (1984):</strong> Standardizes network communication into 7 independent layers so hardware/software vendors interoperate cleanly via defined <strong>Service Interfaces</strong> and peer-to-peer <strong>Protocols</strong>.</div>
           <table style='font-size:7.9pt'>
             <tr><th>Layer</th><th>PDU</th><th>Addressing / Header-Trailer</th><th>Key Functions</th><th>Devices &amp; Protocols</th></tr>
             <tr><td><strong>7. Application</strong></td><td>Data</td><td>Domain/URL</td><td>User network interface</td><td>Gateway | HTTP, FTP, SMTP, DNS</td></tr>
             <tr><td><strong>6. Presentation</strong></td><td>Data</td><td>Encoding tag</td><td>Syntax, Encryption, Compression</td><td>Gateway | TLS/SSL, JPEG, ASCII</td></tr>
             <tr><td><strong>5. Session</strong></td><td>Data</td><td>Session ID</td><td>Dialog control, Sync checkpoints</td><td>Gateway | RPC, NetBIOS, PPTP</td></tr>
             <tr><td><strong>4. Transport</strong></td><td><strong>Segment/Dgram</strong></td><td><strong>16-bit Port</strong></td><td>Process-to-process, Flow, Error, Mux</td><td>Firewall/L4 | TCP, UDP, SCTP</td></tr>
             <tr><td><strong>3. Network</strong></td><td><strong>Packet</strong></td><td><strong>32/128-bit IP</strong></td><td>Logical IP, Packet Routing, Frag</td><td><strong>Router / L3 Switch</strong> | IP, ICMP, ARP</td></tr>
             <tr><td><strong>2. Data Link</strong></td><td><strong>Frame</strong></td><td><strong>48-bit MAC + FCS Trailer</strong></td><td>Framing, CRC Error, Flow, MAC</td><td><strong>Switch / Bridge</strong> | Ethernet, PPP</td></tr>
             <tr><td><strong>1. Physical</strong></td><td><strong>Bits</strong></td><td>Voltages/Light</td><td>Bit transmission, Topology, Media</td><td><strong>Hub / Repeater / NIC</strong> | RJ45, Fiber</td></tr>
           </table>
           <p style='font-size:8.2pt'><strong>Exam Memory Mnemonic (L1→L7):</strong> <em>Please Do Not Throw Sausage Pizza Away</em>! Only <strong>Data Link Layer (L2)</strong> adds BOTH a Header AND a Trailer (FCS/CRC)!</p>
           {svg_osi_and_tcpip_encapsulation()}</div>{REFS_CN}"""),

        # 04 TCP/IP
        _j("04_TCP_IP_Model", "01_TCP_IP_4_and_5_Layer_Models_vs_OSI.pdf",
           "04. TCP/IP MODEL", "TOPIC 04 • IMP", "04. TCP/IP Reference Model & Suite Mapping",
           "4-Layer DoD Model, 5-Layer Internet Model, PDUs, Protocol Suite & Differences vs OSI",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>04.1 TCP/IP 4-Layer vs 5-Layer &amp; OSI Mapping</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Historical Fact {pb('IMP')}:</strong> Unlike OSI (designed top-down as theory before implementation), <strong>TCP/IP protocols (RFCs) came FIRST</strong>, and the 4-layer model was written afterward!</li>
             <li><strong>4-Layer Classic TCP/IP:</strong> (1) <strong>Network Access / Host-to-Network</strong> (OSI L1+L2), (2) <strong>Internet</strong> (OSI L3: IP, ARP, RARP, ICMP, IGMP), (3) <strong>Transport</strong> (OSI L4: TCP, UDP, SCTP), (4) <strong>Application</strong> (OSI L5+L6+L7: HTTP, DNS, FTP, SMTP, SSH).</li>
             <li><strong>5-Layer Textbook Model (Kurose/Forouzan):</strong> Splits Network Access cleanly back into <strong>Physical (L1) + Data Link (L2)</strong> while keeping Application merged at L5.</li>
           </ul>
           <table>
             <tr><th>Dimension</th><th>OSI Reference Model</th><th>TCP/IP Protocol Suite</th></tr>
             <tr><td><strong>Layers</strong></td><td>7 Strict Layers</td><td>4 Layers (or 5-Layer Internet Model)</td></tr>
             <tr><td><strong>Origin</strong></td><td>Model first, protocols later</td><td>Protocols built first (ARPANET), model documented later</td></tr>
             <tr><td><strong>Network Layer</strong></td><td>Supports Connection-Oriented &amp; Connectionless</td><td>Internet Layer is strictly Connectionless (IP); TCP gives reliability at L4</td></tr>
             <tr><td><strong>Strictness</strong></td><td>Strictly isolates Service, Interface, Protocol</td><td>Merged Application + Session + Presentation cleanly</td></tr>
           </table></div>{REFS_CN}"""),

        # 05 Physical Layer
        _j("05_Physical_Layer", "01_Signals_Media_LineCoding_Modulation_Mux_and_20_Numericals.pdf",
           "05. PHYSICAL LAYER", "TOPIC 05 • IMP", "05. Physical Layer: Signals, Media, Encoding, Nyquist/Shannon & 20 Numericals",
           "Analog/Digital, Twisted/Coax/Fiber, NRZ/Manchester/AMI, PCM, ASK/FSK/PSK/QAM, FDM/TDM/WDM & Theorems",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>05.1 Signals, Transmission Media, Line Coding &amp; Multiplexing</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Signals &amp; Impairments:</strong> Periodic vs Non-periodic; <strong>Bandwidth</strong> (freq range <code>f_max - f_min</code> Hz or bit capacity bps). 3 Impairments: <strong>Attenuation</strong> (signal loss, solved by amplifiers/repeaters), <strong>Distortion</strong> (phase shift), <strong>Noise</strong> (Thermal/Impulse/Crosstalk).</li>
             <li><strong>Line Coding {pb('IMP')}:</strong> Unipolar (DC component problem), <strong>NRZ-L</strong> (level = bit), <strong>NRZ-I</strong> (`1` inverts), <strong>Manchester</strong> (IEEE 802.3: mid-bit transition provides self-clocking; `0`=H→L, `1`=L→H), <strong>Diff Manchester</strong>, <strong>Bipolar AMI</strong> (`0`=0V, `1` alternates +V/−V).</li>
             <li><strong>ADC &amp; DAC:</strong> <strong>PCM</strong> = Sampling (Nyquist <code>f_s >= 2 f_max</code>) + Quantization + Encoding. DAC: <strong>ASK</strong> (amplitude), <strong>FSK</strong> (frequency), <strong>PSK</strong> (phase), <strong>QAM</strong> (Amplitude + Phase — highest bits/baud!).</li>
           </ul>{svg_media_and_line_coding()}{svg_multiplexing_and_crc_hamming()}</div>{_physical_20_nums()}{REFS_CN}"""),

        # 06 Data Link Layer
        _j("06_Data_Link_Layer", "01_Framing_CRC_Hamming_ARQ_HDLC_PPP_and_25_Numericals.pdf",
           "06. DATA LINK LAYER", "TOPIC 06 • IMP", "06. Data Link Layer: Framing, Error/Flow Control & 25 Solved Numericals",
           "Byte/Bit Stuffing, Parity, Checksum, CRC Mod-2, Hamming ECC, Stop-Wait/GBN/SR ARQ, HDLC & PPP",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>06.1 Framing, Error Control (CRC/Hamming) &amp; Sliding Window ARQ</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Framing (4 Methods):</strong> Character Count (fails if count corrupt!), Byte Stuffing (`ESC` byte), <strong>Bit Stuffing</strong> (HDLC inserts `0` after five consecutive `1`s to prevent fake `01111110` flags!), Coding Violations (Manchester).</li>
             <li><strong>HDLC &amp; PPP:</strong> HDLC (bit-oriented: I-frames data, S-frames flow/ARQ, U-frames control). <strong>PPP</strong> (byte-oriented point-to-point ISP dialup/DSL using LCP link setup + NCP IP setup + PAP/CHAP auth).</li>
             <li><strong>ARQ Flow Control {pb('IMP')}:</strong> <strong>Stop-and-Wait</strong> (max 1 unacked frame, low efficiency `1/(1+2a)`). <strong>Go-Back-N</strong> (sender window `2^k - 1`, recv `1`, discards out-of-order). <strong>Selective Repeat</strong> (sender = recv window = `2^(k-1)`, buffers out-of-order!). <strong>Piggybacking</strong> embeds ACK inside outgoing reverse data frames!</li>
           </ul>{svg_arq_and_ethernet()}</div>{_dll_25_nums()}{REFS_CN}"""),

        # 07 MAC
        _j("07_Medium_Access_Control", "01_ALOHA_CSMA_CD_CA_CDMA_and_15_Numericals.pdf",
           "07. MAC SUBLAYER", "TOPIC 07 • IMP", "07. Medium Access Control: ALOHA, CSMA/CD, CSMA/CA, Token & CDMA + 15 Numericals",
           "Random Access, Vulnerable Times, Binary Exponential Backoff, Hidden/Exposed Terminals & Walsh Code Numericals",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>07.1 Random, Controlled &amp; Channelization Protocols</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <table>
             <tr><th>Protocol</th><th>Throughput S(G)</th><th>Max Efficiency</th><th>Vulnerable Time &amp; Key Exam Fact</th></tr>
             <tr><td><strong>Pure ALOHA</strong> {pb('IMP')}</td><td><code>G · e^(-2G)</code></td><td><strong>18.4%</strong> (at G=0.5)</td><td><code>2 · T_fr</code> (Send anytime without sensing!)</td></tr>
             <tr><td><strong>Slotted ALOHA</strong> {pb('IMP')}</td><td><code>G · e^(-G)</code></td><td><strong>36.8%</strong> (at G=1.0)</td><td><code>1 · T_fr</code> (Send only at synchronized slot boundaries!)</td></tr>
             <tr><td><strong>CSMA/CD (802.3)</strong></td><td>Listen before/while talk</td><td>Wired Ethernet</td><td>Stops immediately + sends Jamming Signal + <strong>Binary Exp Backoff</strong> `[0..2^k-1]`!</td></tr>
             <tr><td><strong>CSMA/CA (802.11)</strong></td><td>IFS + RTS/CTS + ACK</td><td>Wireless Wi-Fi</td><td>Solves <strong>Hidden Terminal</strong> via RTS/CTS (cannot detect RF collisions while transmitting!)</td></tr>
           </table>
           <p style='font-size:8.4pt;margin:3px 0'><strong>CSMA Modes:</strong> `1-persistent` (transmit immediately on idle — higher collisions), `Non-persistent` (wait random backoff if busy), `p-persistent` (slotted prob p). <strong>Controlled:</strong> Reservation, Polling, Token Ring. <strong>Channelization:</strong> FDMA, TDMA, <strong>CDMA</strong> (orthogonality Walsh chips `d_i · c_i` — everyone transmits simultaneously over full band!).</p></div>
           <div class='sec-card'><div class='sec-hdr'><h2>07.2 MAC Sublayer: 15 Verified Numerical Problems</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ol class='pts' style='font-size:8.1pt'>
             <li><strong>Pure ALOHA (10 kbps, 1000b frame):</strong> Max throughput = `0.184 × 10,000 =` <strong>1840 bps (~1.84 frames/s)</strong>.</li>
             <li><strong>Slotted ALOHA (56 kbps, 200b frame):</strong> Frame slots/s = 280 -> Max throughput = `0.368 × 280 =` <strong>103 frames/s (20.6 kbps)</strong>.</li>
             <li><strong>Pure vs Slotted Vulnerable Period:</strong> T_fr = 5 ms -> Pure = `2×5 =` <strong>10 ms</strong>; Slotted = <strong>5 ms</strong>.</li>
             <li><strong>Pure ALOHA S when G = 0.25:</strong> `S = 0.25 × e^(-0.5) = 0.25 × 0.6065 =` <strong>15.16%</strong>.</li>
             <li><strong>Slotted ALOHA S when G = 1.0:</strong> `S = 1 × e^(-1) =` <strong>36.79%</strong>.</li>
             <li><strong>CSMA/CD Min Frame Size (B = 10 Mbps, T_p = 25.6 us):</strong> `L_min = 2 × T_p × B = 2 × 25.6 us × 10 Mbps =` <strong>512 bits (64 Bytes!)</strong>.</li>
             <li><strong>CSMA/CD Max Cable Distance (L = 1000B, B = 100 Mbps, v = 2×10^8 m/s):</strong> `T_t = 8000 / 10^8 = 80 us`. Need `2 d/v <= 80 us` -> `d <= 40 us × 2×10^8 =` <strong>8000 m (8 km)</strong>!</li>
             <li><strong>CSMA/CD 10 Gbps Fiber Limit for 64B Frame:</strong> `T_t = 512 / 10^10 = 51.2 ns` -> Max distance shrinks to ~5m (why Full-Duplex switched Gigabit dropped CSMA/CD!).</li>
             <li><strong>Binary Exponential Backoff after k = 3 collisions:</strong> Window `[0, 2^3 - 1]` = <strong>`[0..7]` slots</strong> (Avg = 3.5 × 51.2 us).</li>
             <li><strong>Backoff Cap:</strong> After 12 collisions, `k` caps at `10` (`[0..1023]`), drops frame at `16`!</li>
             <li><strong>CDMA Orthogonal Codes Check:</strong> A=`[+1,+1,+1,+1]`, B=`[+1,-1,+1,-1]` -> Dot product `(+1-1+1-1)/4 =` <strong>`0` (Orthogonal!)</strong>.</li>
             <li><strong>CDMA Encoding (Data: A sends 1 (+1), B sends 0 (-1)):</strong> `S = (+1)·A + (-1)·B = [+1,+1,+1,+1] + [-1,+1,-1,+1] =` <strong>`[0, +2, 0, +2]`</strong>.</li>
             <li><strong>CDMA Decoding Receiver A on `[0, +2, 0, +2]`:</strong> Dot w/ A / 4 = `(0+2+0+2)/4 = +1` -> <strong>Decoded Bit = `1`</strong>!</li>
             <li><strong>CDMA Decoding Receiver B on `[0, +2, 0, +2]`:</strong> Dot w/ B / 4 = `(0-2+0-2)/4 = -1` -> <strong>Decoded Bit = `0`</strong>!</li>
             <li><strong>CSMA/CA ACK Timeout vs DIFS:</strong> Short SIFS precedes CTS/ACK giving control frames strict priority over new data frames (DIFS).</li>
           </ol></div>{REFS_CN}"""),

        # 08 Ethernet & LAN
        _j("08_Ethernet_and_LAN", "01_Ethernet_IEEE802_Switching_VLAN_and_STP.pdf",
           "08. ETHERNET & LAN", "TOPIC 08 • HIGH", "08. Ethernet (IEEE 802.3), LAN Standards, Switching & VLANs",
           "Standard/Fast/Gigabit/10GbE, Circuit/Message/Packet Switching, VLAN 802.1Q Tagging & Spanning Tree Protocol",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>08.1 IEEE 802 Standards &amp; Ethernet Evolution</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <table>
             <tr><th>Standard</th><th>Generation &amp; Speed</th><th>Cable / Encoding / Key Fact</th></tr>
             <tr><td><strong>IEEE 802.3</strong></td><td>Standard Ethernet (<strong>10 Mbps</strong>)</td><td>Manchester coding, Coax/UTP, min 64B, max 1518B frame</td></tr>
             <tr><td><strong>IEEE 802.3u</strong></td><td>Fast Ethernet (<strong>100 Mbps</strong>)</td><td>100BASE-TX (Cat5), 4B/5B + MLT-3</td></tr>
             <tr><td><strong>IEEE 802.3z/ab</strong></td><td>Gigabit Ethernet (<strong>1 Gbps</strong>)</td><td>1000BASE-T (4-pair Cat5e), PAM-5, full-duplex switch</td></tr>
             <tr><td><strong>IEEE 802.3ae</strong></td><td>10 Gigabit Ethernet (<strong>10 Gbps</strong>)</td><td>Optical Fiber / Cat6a — <strong>No CSMA/CD (full-duplex only!)</strong></td></tr>
             <tr><td><strong>IEEE 802.11 / 802.15</strong></td><td>Wi-Fi WLAN / Bluetooth PAN</td><td>CSMA/CA wireless LAN / short-range WPAN</td></tr>
             <tr><td><strong>IEEE 802.1D / 802.1Q</strong></td><td>STP Loop Prevention / VLAN Tag</td><td>STP blocks redundant switch loops; 802.1Q adds <strong>4-byte VLAN tag</strong>!</td></tr>
           </table></div>
           <div class='sec-card'><div class='sec-hdr'><h2>08.2 Switching Techniques &amp; VLAN / STP</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
             <ul class='pts'>
               <li><strong>Circuit Switching (PSTN):</strong> Reserves dedicated physical path during 3 phases (Setup, Data, Teardown); guaranteed delay, wastes idle bandwidth.</li>
               <li><strong>Message Switching:</strong> Store-and-forward entire messages disk-to-disk; obsolete high latency.</li>
               <li><strong>Packet Switching (Internet):</strong> Breaks data into bounded Packets: <strong>Datagram</strong> (connectionless, independent routing, packets may reorder — IP) vs <strong>Virtual Circuit</strong> (call-setup VCI path labels, fixed order — ATM/MPLS).</li>
               <li><strong>VLANs (IEEE 802.1Q):</strong> Logically partitions one physical L2 Switch into separate <strong>Broadcast Domains</strong> without buying extra routers; needs L3 Switch or Router-on-a-Stick for inter-VLAN traffic.</li>
             </ul></div>{REFS_CN}"""),

        # 09 Network Layer + 40 Numericals
        _j("09_Network_Layer", "01_IPv4_IPv6_Subnetting_CIDR_ARP_ICMP_DHCP_NAT.pdf",
           "09. NETWORK LAYER", "TOPIC 09 • IMP", "09. Network Layer: IPv4, Subnetting, CIDR, Fragmentation, IPv6, ARP, DHCP & NAT",
           "Classful A–E, Private/Loopback IPs, Longest Prefix Matching, 8B Frag Offset, IPv6 Compression & Control Protocols",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>09.1 IPv4 Classes, Special Addresses, ARP, ICMP, IGMP, DHCP &amp; NAT</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <table>
             <tr><th>Class</th><th>1st Octet / Prefix</th><th>Default Mask</th><th>RFC 1918 Private Range</th><th>Hosts / Usage</th></tr>
             <tr><td><strong>Class A</strong></td><td><code>1 – 126</code> (Lead `0`)</td><td><code>255.0.0.0 (/8)</code></td><td><code>10.0.0.0 – 10.255.255.255</code></td><td><code>2^24 - 2 = 16.7M</code> hosts</td></tr>
             <tr><td><strong>Class B</strong></td><td><code>128 – 191</code> (Lead `10`)</td><td><code>255.255.0.0 (/16)</code></td><td><code>172.16.0.0 – 172.31.255.255</code></td><td><code>2^16 - 2 = 65,534</code> hosts</td></tr>
             <tr><td><strong>Class C</strong></td><td><code>192 – 223</code> (Lead `110`)</td><td><code>255.255.255.0 (/24)</code></td><td><code>192.168.0.0 – 192.168.255.255</code></td><td><code>2^8 - 2 = 254</code> hosts</td></tr>
             <tr><td><strong>D / E</strong></td><td><code>224–239</code> / <code>240–255</code></td><td>None</td><td>Multicast (D) / Experimental (E)</td><td>APIPA Link-Local: <code>169.254.x.x</code></td></tr>
           </table>
           <ul class='pts'>
             <li><strong>Companion L3 Protocols {pb('IMP')}:</strong> <strong>ARP</strong> (IP → 48-bit MAC), <strong>RARP</strong> (MAC → IP, replaced by DHCP), <strong>ICMP</strong> (Error/Ping echo Type 8/0 &amp; TTL Exceeded Type 11), <strong>IGMP</strong> (IP Multicast group management), <strong>DHCP</strong> (DORA: Discover, Offer, Request, ACK — UDP Ports 67/68), <strong>NAT/PAT</strong> (Maps private LAN IPs/ports to shared Public WAN IP).</li>
           </ul>{svg_ipv4_ipv6_headers()}{svg_subnetting_and_fragmentation()}</div>"""),

        _j("09_Network_Layer", "02_Network_Layer_25_Solved_IPv4_CIDR_Frag_Numericals.pdf",
           "09. NETWORK NUMERICALS", "TOPIC 09 • PART 2/2", "09.2 Solved IPv4, Subnetting, VLSM, CIDR, Longest Prefix & Fragmentation Numericals",
           "Step-by-step Verified Mathematical Solutions using Python ipaddress & Fragmentation Rules",
           _network_40_nums() + """<div class='sec-card'><div class='sec-hdr'><h2>09.4 Additional 15 Quick Subnetting &amp; CIDR Drills (N26–N40 = 40 Solved!)</h2></div>
           <ol class='pts' style='font-size:8.1pt' start='26'>
             <li><strong>Broadcast of `192.168.12.75/28`:</strong> Block 16 (64..79) -> Net `.64`, <strong>Broadcast = `192.168.12.79`</strong>.</li>
             <li><strong>First &amp; Last Host of `10.1.4.200/25`:</strong> Block 128 -> Net `.128`, Hosts <strong>`.129 – .254`</strong>, Bcast `.255`.</li>
             <li><strong>Subnet Mask for `/29`:</strong> `255.255.255.248` (6 usable hosts, block = 8).</li>
             <li><strong>Subnet Mask for `/19`:</strong> `255.255.224.0` (block size 32 in 3rd octet, `8190` hosts).</li>
             <li><strong>Can `172.16.10.255` ever be a valid Host IP?</strong> YES in `/23` or `/16` (`255` is host byte, NOT broadcast `172.16.255.255`!).</li>
             <li><strong>Can two hosts `192.168.1.30/27` &amp; `192.168.1.35/27` talk without a Router?</strong> NO! `.30` is in `0..31`; `.35` is in `32..63` (different subnets!).</li>
             <li><strong>Max Fragments from 5000B packet over MTU 576B:</strong> Payload=4980B, MaxData=floor(556/8)×8=552B -> `ceil(4980/552) =` <strong>`10 fragments`</strong>.</li>
             <li><strong>Fragmentation Allowed Header Change:</strong> Routers modify ONLY <strong>Total Length, MF Flag, Fragment Offset, TTL, Checksum</strong> (Identification stays same!).</li>
             <li><strong>Identify Private IPv6 Prefix:</strong> Unique Local Addresses start with <strong>`fc00::/7` (`fd00::/8`)</strong>; Link-Local = <strong>`fe80::/10`</strong>; Loopback = <strong>`::1`</strong>.</li>
             <li><strong>Max Length Field in IPv4 Header:</strong> 16 bits -> `2^16 - 1 =` <strong>`65,535 bytes`</strong>.</li>
             <li><strong>Max HLEN Value in IPv4:</strong> 4 bits = 15 (`15 × 4 = 60 bytes` max header -> max `40 bytes` of Options).</li>
             <li><strong>Calculate Route Aggregation for `200.23.16.0/23` + `200.23.18.0/23`:</strong> 3rd octets `00010000` &amp; `00010010` match top 6 bits -> <strong>`200.23.16.0/22`</strong>!</li>
             <li><strong>How many `/26` subnets fit inside one `/22` CIDR block?</strong> `2^(26 - 22) =` <strong>`16 subnets`</strong>.</li>
             <li><strong>Check IP `224.0.0.1` role:</strong> Class D Multicast (`All-Hosts on Local Subnet`!).</li>
             <li><strong>Check `255.255.255.255` role:</strong> <strong>Limited Broadcast</strong> (never forwarded beyond local router!).</li>
           </ol></div>""" + REFS_CN),

        # 10 Routing + 15 Numericals
        _j("10_Routing_Algorithms_and_Protocols", "01_Routing_Dijkstra_BellmanFord_RIP_OSPF_BGP_and_15_Numericals.pdf",
           "10. ROUTING ALGORITHMS", "TOPIC 10 • IMP", "10. Routing Algorithms & Protocols: Bellman-Ford, Dijkstra, RIP, OSPF & BGP + 15 Numericals",
           "Distance Vector, Count-to-Infinity, Split Horizon, Link State SPF, Path Vector & 15 Verified Traces",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>10.1 Routing Classifications, Problems &amp; IGP/EGP Comparison</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <table>
             <tr><th>Protocol</th><th>Type &amp; Algorithm</th><th>Metric</th><th>Transport / Port / Scope</th></tr>
             <tr><td><strong>RIP v1 / v2</strong> {pb('IMP')}</td><td>IGP · Distance Vector (<strong>Bellman-Ford</strong>)</td><td>Hop Count (Max 15; 16 = Inf)</td><td>UDP 520 · v1 classful; v2 supports CIDR/multicast</td></tr>
             <tr><td><strong>OSPF</strong> {pb('IMP')}</td><td>IGP · Link State (<strong>Dijkstra SPF</strong>)</td><td>Cost (`100 Mbps / BW`)</td><td>IP Proto 89 · Fast convergence, Area hierarchy</td></tr>
             <tr><td><strong>BGP</strong> {pb('IMP')}</td><td><strong>EGP</strong> · Path Vector (AS-PATH)</td><td>Policy / AS Hops</td><td><strong>TCP Port 179</strong> · Backbone between Autonomous Systems!</td></tr>
           </table>
           <p style='font-size:8.4pt;margin:3px 0'><strong>Count-to-Infinity Problem (RIP Trap):</strong> Slow bad-news propagation bounces loop metrics up to 16. Fixes: <strong>Split Horizon</strong> (never advertise route back out the interface learned from) &amp; <strong>Poison Reverse</strong> (advertise back as `infinity = 16`). <strong>Broadcast</strong> (RPF), <strong>Multicast</strong> (IGMP/PIM), <strong>Anycast</strong> (nearest CDN instance shares same IP!).</p>
           {svg_routing_and_devices()}</div>
           <div class='sec-card'><div class='sec-hdr'><h2>10.2 Routing: 15 Verified Dijkstra &amp; Bellman-Ford Traces</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
             <div class='ex-box'><strong>Verified Dijkstra Run (Graph A→C:2, A→B:4, B→C:1, B→D:5, C→D:8, D→E:2, C→E:10, D→Z:6, E→Z:3):</strong><br>
             {('<br>'.join(dj['steps']))}<br><strong>Final Shortest Distances from A:</strong> <code>{dj['dist']}</code> (Optimal Path A→Z = <strong>A → C → B → D → E → Z = 13!</strong>)</div>
             <ol class='pts' style='font-size:8.0pt' start='2'>
               <li><strong>Bellman-Ford Update Formula:</strong> `D_x(y) = min_v {{ c(x, v) + D_v(y) }}` (at most `V - 1` iterations for `V` nodes!).</li>
               <li><strong>DV Trace (A-B=1, B-C=2, A-C=5):</strong> Direct A→C=5; via B gives `1 + 2 = 3` -> A updates C cost to <strong>`3` via B</strong>.</li>
               <li><strong>Count-to-Infinity Step Trace:</strong> Link X-A drops; B thinks C has path 2 to A -> C learns B=3 -> bounces 3,4,5...16!</li>
               <li><strong>RIP Max Network Diameter:</strong> 15 hops -> 16th router unreachable (`Infinite`!).</li>
               <li><strong>OSPF Cost Calculation (100 Mbps Ref BW):</strong> Fast Ethernet 100M -> Cost = `1`; 10 Mbps -> Cost = `10`; 1 Gbps -> Cost = `1`.</li>
               <li><strong>BGP Loop Prevention:</strong> Rejects any route whose `AS_PATH` already contains its own AS Number!</li>
               <li><strong>Dijkstra Negative Edge Warning:</strong> Dijkstra FAILS on negative link weights (Bellman-Ford detects negative cycles!).</li>
               <li><strong>Flooding Hop Limit Suppression:</strong> Decrement TTL/hop-counter and keep seen sequence numbers so packets don't loop infinitely.</li>
               <li><strong>Default Route Entry:</strong> Destination `0.0.0.0/0` matches when no more specific prefix exists in routing table.</li>
               <li><strong>Routing Table Choice Ties:</strong> 1st Longest Prefix Match -> 2nd Lowest Administrative Distance (OSPF 110 beats RIP 120!) -> 3rd Metric.</li>
               <li><strong>Hierarchical Routing Table Savings:</strong> 720-node flat table (`720 entries`) -> Split into 24 regions × 30 routers drops table to ~`53 entries`!</li>
               <li><strong>Unicast vs Multicast vs Anycast Packet Copies:</strong> Unicast = 1 copy to 1 target; Anycast = 1 copy to NEAREST node sharing IP; Multicast = tree replication.</li>
               <li><strong>AS (Autonomous System) Identifier:</strong> 16/32-bit ASN assigned by RIRs (ARIN/APNIC) for BGP inter-domain routing.</li>
               <li><strong>OSPF Area 0 Rule:</strong> All non-backbone OSPF areas must connect to <strong>Backbone Area 0</strong>.</li>
             </ol></div>{REFS_CN}"""),
    ]

    res = render_batch(jobs, max_workers=4)
    for p, pgs in res:
        print(f"CN Phase 1 Built: {os.path.relpath(p, NOTES_ROOT)} ({pgs} pgs)")
    return res


if __name__ == "__main__":
    build_phase1()
