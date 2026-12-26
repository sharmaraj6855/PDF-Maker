"""Phase 2 CN Builder: Folders 11 through 21 (Transport+20 Nums, Congestion+15, App, Security+10, Wireless, Devices+15, QoS+20, Standards, Emerging, CLI, 40 Comparisons)."""
from __future__ import annotations
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cn_notes_engine import (
    NOTES_ROOT, render_batch, pbadge as pb, sbadge as sb,
    rsa_solve, dh_solve,
)
from cn_svgs import (
    svg_tcp_udp_and_handshakes,
    svg_congestion_and_buckets,
    svg_dns_and_email,
    svg_wireless_security_sdn,
)

REFS_CN = (
    "<div class='ref-strip'><strong>Verified Sources:</strong> GeeksforGeeks · TutorialsPoint · Javatpoint · "
    "W3Schools · Kurose &amp; Ross · Tanenbaum · RFC Editor · Official BPSC TRE CS Syllabus</div>"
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


def _transport_20_nums() -> str:
    items = [
        ("1", "3-Way Handshake SYN=1000, SYN-ACK=5000", "Client sends SYN `seq=1000`; Server replies `SYN=1, ACK=1, seq=5000, ack=1001`; Client sends `ACK, seq=1001, ack=5001`."),
        ("2", "Data Segment Sequence Trace (Start=1001, 500B Data)", "Client sends `seq=1001..1500` (500 bytes); Server expects byte `1501` so returns <strong>`ack = 1501`</strong>!"),
        ("3", "TCP Segment Sequence Roll-Over Time (1 Gbps Ethernet)", "2^32 bytes = `4×10^9 B` = `32×10^9 bits`. Wrap time = `32×10^9 / 10^9 =` <strong>`32 seconds`</strong> (why PAWS exists!)."),
        ("4", "Bandwidth-Delay Product (B = 100 Mbps, RTT = 40 ms)", "`BDP = 100×10^6 × 0.04 = 4×10^6 bits =` <strong>`500,000 Bytes (~488 KB)`</strong> window needed to saturate pipe!"),
        ("5", "Optimal TCP Window Size Scaling (W = 16-bit max 65,535 B)", "On a 1 Gbps × 100 ms RTT (`BDP = 12.5 MB`), standard 64 KB cap wastes >99% -> Fixed by <strong>TCP Window Scale Option</strong> (up to 1 GB)."),
        ("6", "Max TCP Throughput with Window 64 KB & RTT = 50 ms", "`Throughput = 65536 × 8 / 0.05 =` <strong>`10.48 Mbps`</strong> max regardless of 1 Gbps NIC!"),
        ("7", "TCP Flag Bits Decoding (`0x12` Hex)", "`0x12` = binary `010010` (`SYN=1, ACK=1`) -> Handshake Step 2 <strong>SYN-ACK</strong> packet!"),
        ("8", "TCP Flag Bits Decoding (`0x11` Hex)", "`0x11` = binary `010001` (`FIN=1, ACK=1`) -> Graceful teardown packet."),
        ("9", "TCP Effective Payload Inside 1500B IPv4 MTU (No Options)", "`1500 - 20(IP) - 20(TCP) =` <strong>`1460 Bytes MSS`</strong> (Maximum Segment Size!)."),
        ("10", "UDP Effective Payload Inside 1500B MTU", "`1500 - 20(IP) - 8(UDP) =` <strong>`1472 Bytes`</strong> max UDP payload without IP fragmentation."),
        ("11", "TCP HLEN Field `0x8` -> Total TCP Header Bytes", "`8 × 4 =` <strong>`32 bytes`</strong> (`20B fixed + 12B Options`)."),
        ("12", "UDP Total Length = 48 Bytes -> Payload Bytes", "`48 - 8 (UDP Header) =` <strong>`40 bytes application data`</strong>."),
        ("13", "Total Sockets Supported per `(ClientIP:Port, ServerIP:80)`", "65,535 ephemeral ports per client IP allow ~64k concurrent connections to one server port!"),
        ("14", "TCP `TIME_WAIT` Duration Rule", "Wait <strong>`2 × MSL`</strong> (typically 60–120s) to clear delayed old duplicates before reusing `(src, dst)` socket tuple."),
        ("15", "TCP Silly Window Syndrome Cause & Fixes", "1-byte writes/reads fill headers; fixed via <strong>Nagle's Algorithm</strong> (sender) & <strong>Clark's Solution</strong> (receiver)."),
        ("16", "TCP RTT Smoothing (EWMA Alpha = 0.125, Est=100ms, Sample=140ms)", "`New EstRTT = (1 - 0.125)×100 + 0.125×140 = 87.5 + 17.5 =` <strong>`105 ms`</strong>!"),
        ("17", "Retransmission Timeout (RTO) from EstRTT=100ms, DevRTT=15ms", "`RTO = EstRTT + 4 × DevRTT = 100 + 60 =` <strong>`160 ms`</strong>."),
        ("18", "Out-of-Order Segment `seq=2001..2500` Arriving Before `1501..2000`", "Receiver buffers `2001..2500`, sends <strong>Duplicate ACK = `1501`</strong>!"),
        ("19", "UDP Zero Checksum vs Non-Zero Rule", "If sender computes 16-bit checksum `0xFFFF`, complement becomes `0x0000`; transmitted as `0xFFFF` (`0x0000` means disabled!)."),
        ("20", "Identify Ephemeral vs Registered Port Ranges", "`0–1023` Well-Known · `1024–49151` Registered · `49152–65535` Dynamic/Private Ephemeral."),
    ]
    rows = "".join(f"<tr><td><strong>T{n}</strong></td><td>{t}</td><td>{s}</td></tr>" for n, t, s in items)
    return f"""<div class='sec-card'><div class='sec-hdr'><h2>11.2 Transport Layer: 20 Verified TCP/UDP Numericals</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
    <table style='font-size:7.9pt'><tr><th>#</th><th>Numerical Concept</th><th>Step-by-Step Verified Solution</th></tr>{rows}</table></div>"""


def _congestion_15_nums() -> str:
    items = [
        ("1", "Leaky Bucket Output Rate (Cap=10 MB, Out=2 MB/s, Input Burst=12 MB over 2s)", "Rate In = 6 MB/s > Out 2 MB/s -> Net fill = 4 MB/s × 2s = 8 MB <= 10 MB -> <strong>Zero drop</strong>; empties in `8/2 = 4s`!"),
        ("2", "Leaky Bucket Drop Calc (Cap=25 MB, Out=3 MB/s, Burst 10 MB/s for 5s)", "Net fill = `(10-3)×5 = 35 MB > 25 MB` -> Drops `35 - 25 =` <strong>`10 MB dropped`</strong>!"),
        ("3", "Token Bucket Max Burst Duration `T` (Cap B=250 KB, r=2 MB/s, MaxRate S=25 MB/s)", "`T = B / (S - r) = 0.25 / (25 - 2) = 0.25 / 23 =` <strong>`10.87 ms`</strong>!"),
        ("4", "Token Bucket Output Bytes Over `t = 4s` (Init full B=1 MB, r=500 KB/s)", "Max bytes sent = `B + r·t = 1 MB + 0.5×4 MB =` <strong>`3.0 MB`</strong>."),
        ("5", "Slow Start cwnd After `k = 5` RTTs (Initial 1 MSS, Zero Loss)", "Doubles every RTT: `1 -> 2 -> 4 -> 8 -> 16 -> 32 MSS` -> <strong>`cwnd = 32 MSS`</strong>!"),
        ("6", "Slow Start Transition to Congestion Avoidance (`ssthresh = 16 MSS`)", "RTT0=1, RTT1=2, RTT2=4, RTT3=8, RTT4=16 (hits ssthresh!), RTT5=17, RTT6=<strong>18 MSS</strong> (AIMD +1/RTT!)."),
        ("7", "Slow Start Exact Exponential Time to Reach 64 KB (MSS = 1 KB)", "RTTs needed = `log2(64) =` <strong>`6 RTTs`</strong>."),
        ("8", "TCP Tahoe Timeout at `cwnd = 32 MSS`", "`ssthresh = 32 / 2 =` <strong>`16 MSS`</strong> and `cwnd =` <strong>`1 MSS`</strong> (restarts Slow Start!)."),
        ("9", "TCP Tahoe on 3 Duplicate ACKs at `cwnd = 24 MSS`", "Tahoe treats 3 dup-ACKs JUST like timeout: `ssthresh = 12 MSS`, <strong>`cwnd = 1 MSS`</strong>!"),
        ("10", "TCP Reno on 3 Duplicate ACKs at `cwnd = 24 MSS`", "Reno triggers Fast Retransmit + Fast Recovery: `ssthresh = 12 MSS`, <strong>`cwnd = 12 MSS`</strong> (+1/RTT next)!"),
        ("11", "TCP Reno Timeout at `cwnd = 24 MSS`", "Even Reno resets to Slow Start on Timeout: `ssthresh = 12 MSS`, <strong>`cwnd = 1 MSS`</strong>!"),
        ("12", "Effective TCP Send Window `min(cwnd, rwnd)`", "If `cwnd = 48 KB` and Receiver advertises `rwnd = 32 KB` -> Sender caps flight at <strong>`32 KB`</strong>!"),
        ("13", "AIMD Rate Oscillation Sawtooth Average Throughput", "Between `W/2` and `W` -> Average rate ≈ <strong>`0.75 · W / RTT`</strong>."),
        ("14", "Token Bucket Needed for Steady 10 Mbps + 5s Burst of 14 Mbps", "`r = 10 Mbps`; Extra burst needs `(14 - 10) × 5s = 20 Mbits =` <strong>`2.5 MB bucket B`</strong>!"),
        ("15", "RED (Random Early Detection) Drop Probability Zone", "If AvgQueue < `min_th`: Drop=0; Between `min_th..max_th`: Linear probabilistic drop (prevents TCP global synchronization!)."),
    ]
    rows = "".join(f"<tr><td><strong>C{n}</strong></td><td>{t}</td><td>{s}</td></tr>" for n, t, s in items)
    return f"""<div class='sec-card'><div class='sec-hdr'><h2>12.2 Congestion Control &amp; Shaping: 15 Verified Numericals</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
    <table style='font-size:7.9pt'><tr><th>#</th><th>Problem Statement</th><th>Verified Solution</th></tr>{rows}</table></div>"""


def build_phase2() -> list[tuple[str, int]]:
    r1 = rsa_solve(7, 11, 17, 5)
    r2 = rsa_solve(5, 11, 3, 9)
    r3 = rsa_solve(11, 13, 7, 4)
    dh1 = dh_solve(23, 5, 6, 15)
    dh2 = dh_solve(11, 2, 3, 4)

    cmp_rows_1_20 = [
        ("1", "LAN vs MAN vs WAN", "Building/Mbps-Gbps vs City-wide vs Country/Global Internet"),
        ("2", "Internet vs Intranet vs Extranet", "Public global net vs Private org net vs Partner-shared private extension"),
        ("3", "Client-Server vs Peer-to-Peer", "Dedicated server bottleneck vs Symmetric peers sharing resources directly"),
        ("4", "Simplex vs Half vs Full Duplex", "1-way vs Turn-taking 2-way vs Simultaneous bidirectional"),
        ("5", "Circuit vs Packet Switching", "Dedicated pre-reserved path (PSTN) vs Dynamic statistical packet sharing"),
        ("6", "OSI vs TCP/IP Model", "7 theoretical strict layers vs 4 pragmatic Internet protocol suite layers"),
        ("7", "Analog vs Digital Signals", "Continuous infinite amplitude wave vs Discrete binary square voltage pulses"),
        ("8", "Guided vs Unguided Media", "Bounded physical cables vs Wireless electromagnetic air propagation"),
        ("9", "Fiber vs Twisted Pair vs Coax", "Optical TIR light (zero EMI, Gbps) vs UTP copper (EMI, cheap) vs Shielded coax"),
        ("10", "Bit Rate vs Baud Rate", "Bits transmitted/sec (`B = Baud × r`) vs Signal level changes/symbols per second"),
        ("11", "Bandwidth vs Throughput", "Theoretical max link bit capacity vs Actual delivered useful speed under traffic"),
        ("12", "T_trans vs T_prop Delay", "Pushing L bits onto wire (`L/B`) vs Signal travel time over wire length (`d/v`)"),
        ("13", "Error Detection vs Correction", "Finds error only (`CRC`, Parity -> retransmit) vs Locates & fixes bit (`Hamming`)"),
        ("14", "Go-Back-N vs Selective Repeat", "W=2^k-1, discards out-of-order vs W=2^(k-1), buffers out-of-order"),
        ("15", "Pure vs Slotted ALOHA", "Unsynchronized `S_max=18.4%` (`2T_fr`) vs Time-slotted `S_max=36.8%` (`1T_fr`)"),
        ("16", "CSMA/CD vs CSMA/CA", "Wired 802.3 Collision Detection vs Wireless 802.11 Collision Avoidance (RTS/CTS)"),
        ("17", "FDMA vs TDMA vs CDMA", "Divide frequency bands vs Divide time slots vs Shared band via orthogonal codes"),
        ("18", "Hub vs Switch vs Router", "L1 dummy broadcast vs L2 MAC frame unicast vs L3 IP packet routing"),
        ("19", "Bridge vs Switch", "Software L2 (2–4 ports) vs Hardware ASIC L2 (8–48+ full-duplex ports)"),
        ("20", "Router vs Gateway", "L3 connects networks using same IP rules vs L7 protocol/architecture translator"),
    ]
    cmp_rows_21_40 = [
        ("21", "IPv4 vs IPv6", "32-bit dotted decimal (4B, checksum) vs 128-bit colon-hex (zero checksum, 40B hdr)"),
        ("22", "Classful vs Classless (CIDR)", "Fixed `/8,/16,/24` wasting IPs vs Flexible `/n` VLSM & route aggregation"),
        ("23", "Public vs Private IP", "Globally routable unique IP vs RFC 1918 LAN reuse (`10.x, 172.16-31, 192.168.x`)"),
        ("24", "Static vs Dynamic Routing", "Manual admin routes vs Auto-adapting RIP/OSPF/BGP daemons"),
        ("25", "Distance Vector vs Link State", "Shares whole table with neighbors (Bellman-Ford) vs Floods LSAs globally (Dijkstra)"),
        ("26", "RIP vs OSPF vs BGP", "IGP Hop-15 (UDP 520) vs IGP Cost/Dijkstra (IP 89) vs EGP AS-Path (TCP 179)"),
        ("27", "TCP vs UDP", "Connection-oriented reliable 20B hdr vs Connectionless fast 8B header"),
        ("28", "Flow Control vs Congestion Control", "Prevents fast sender flooding slow 1 receiver vs Prevents overloading shared routers"),
        ("29", "Leaky Bucket vs Token Bucket", "Rigid fixed constant out rate vs Token bank allowing controlled short bursts"),
        ("30", "HTTP vs HTTPS", "Plaintext TCP Port 80 vs Encrypted TLS/SSL TCP Port 443"),
        ("31", "FTP vs TFTP", "TCP 20/21 auth + reliable directories vs UDP 69 ultra-simple unauthenticated"),
        ("32", "SMTP vs POP3 vs IMAP", "SMTP:25 sends mail; POP3:110 downloads & deletes; IMAP:143 syncs server folders"),
        ("33", "Telnet vs SSH", "TCP 23 plaintext insecure vs TCP 22 strong encrypted remote CLI"),
        ("34", "DNS Recursive vs Iterative", "Resolver does full work vs Server returns next best referral step-by-step"),
        ("35", "ARP vs RARP", "Know IP -> Finds 48-bit MAC vs Know MAC -> Found IP (superseded by DHCP)"),
        ("36", "Unicast vs Multicast vs Broadcast", "One-to-One vs One-to-Selected Group vs One-to-All in subnet"),
        ("37", "Symmetric vs Asymmetric Crypto", "1 shared secret key (AES fast) vs Public + Private pair (RSA signatures/keys)"),
        ("38", "Firewall vs IDS vs IPS", "Blocks by L3/L4 policy rules vs Alerts on intrusions passively vs Actively drops attacks"),
        ("39", "Wi-Fi vs Bluetooth", "802.11 high-speed LAN (30–100m, Mbps–Gbps) vs 802.15.1 low-power PAN (~10m)"),
        ("40", "SDN vs Traditional Networking", "Centralized Control Plane decoupled from switches vs Coupled distributed per-box routing"),
    ]

    jobs = [
        # 11 Transport Layer
        _j("11_Transport_Layer", "01_TCP_UDP_Ports_Sockets_Handshakes_and_20_Numericals.pdf",
           "11. TRANSPORT LAYER", "TOPIC 11 • IMP", "11. Transport Layer: TCP, UDP, Ports, 3-Way Handshake & 20 Numericals",
           "Process-to-Process Delivery, Sockets, Mux/Demux, TCP Flags, State Diagram, Flow/Error Control, SCTP & BDP",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>11.1 Transport Functions, TCP Header, States &amp; UDP</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Core Purpose:</strong> Network Layer delivers host-to-host (`IP`); <strong>Transport Layer</strong> provides logical <strong>Process-to-Process delivery</strong> via <strong>16-bit Port Numbers</strong> (`Socket = IP : Port`) using <strong>Multiplexing</strong> (sender gathers sockets) and <strong>Demultiplexing</strong> (receiver routes to matching port).</li>
             <li><strong>TCP (20B Fixed Header):</strong> Connection-oriented, full-duplex reliable byte stream using <strong>Sequence/ACK #</strong>, <strong>6 Core Flags</strong> (`URG, ACK, PSH, RST, SYN, FIN`), <strong>Sliding Window</strong> (`rwnd`), Checksum. Setup: <strong>3-Way Handshake</strong> (`SYN -> SYN-ACK -> ACK`); Close: <strong>4-Way FIN-ACK</strong> entering <code>TIME_WAIT</code> (`2 × MSL`).</li>
             <li><strong>UDP (8B Fixed Header):</strong> Connectionless, minimal overhead (DNS, DHCP, SNMP, VoIP/RTP, live streaming); optional checksum (mandatory in IPv6!). <strong>SCTP</strong> adds multi-streaming + multi-homing.</li>
           </ul>{svg_tcp_udp_and_handshakes()}</div>{_transport_20_nums()}{REFS_CN}"""),

        # 12 Congestion Control
        _j("12_Congestion_Control", "01_Congestion_Leaky_Token_Bucket_TCP_Tahoe_Reno_15_Numericals.pdf",
           "12. CONGESTION CONTROL", "TOPIC 12 • IMP", "12. Congestion Control: Open/Closed Loop, Leaky/Token Buckets & TCP Reno/Tahoe + 15 Numericals",
           "Causes/Effects, Congestion vs Flow Control, Traffic Shaping, Slow Start, AIMD, Fast Recovery & RED",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>12.1 Congestion Policies, Traffic Shaping &amp; TCP Algorithms</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Open-Loop (Prevention) vs Closed-Loop (Feedback):</strong> Open-loop prevents overload upfront (Retransmission, Window, Admission policies, Leaky/Token Buckets); Closed-loop reacts after detection (Backpressure, Choke Packets, Implicit ECN/TCP drops).</li>
             <li><strong>TCP Congestion Control Phases {pb('IMP')}:</strong> (1) <strong>Slow Start</strong> (`cwnd` starts `1 MSS`, doubles every RTT until `ssthresh`); (2) <strong>Congestion Avoidance (AIMD)</strong> (`cwnd += 1 MSS` per RTT linearly); (3) <strong>Loss Event:</strong> Timeout cuts `ssthresh = cwnd/2, cwnd = 1`; <strong>3 Dup ACKs (Fast Retransmit)</strong> enters <strong>Fast Recovery</strong> in <strong>TCP Reno</strong> (`cwnd = ssthresh`, skips Slow Start!).</li>
           </ul>{svg_congestion_and_buckets()}</div>{_congestion_15_nums()}{REFS_CN}"""),

        # 13 Application Layer
        _j("13_Application_Layer", "01_HTTP_DNS_FTP_Email_SMTP_POP3_IMAP_SSH_DHCP_SNMP.pdf",
           "13. APPLICATION LAYER", "TOPIC 13 • IMP", "13. Application Layer: HTTP/HTTPS, DNS, FTP, Email, SSH, SNMP & Port Master",
           "Client-Server vs P2P, Persistent HTTP, Cookies, Proxies, DNS Hierarchy & Records, MIME & URI/URL",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>13.1 Web (HTTP/HTTPS), DNS Hierarchy &amp; Mail / File Protocols</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>HTTP (TCP 80) &amp; HTTPS (TCP 443):</strong> Stateless request/response. Methods: <strong>GET</strong> (fetch), <strong>POST</strong> (submit), <strong>PUT</strong> (replace), <strong>DELETE</strong>. Status Codes: `200 OK`, `301 Moved`, `403 Forbidden`, `404 Not Found`, `500 Server Error`. <strong>Non-Persistent</strong> closes TCP per object (2 RTTs/obj); <strong>Persistent HTTP/1.1</strong> pipelines over 1 TCP connection. <strong>Cookies</strong> track user session state; <strong>Proxy/CDN</strong> caches close to user!</li>
             <li><strong>DNS (UDP/TCP 53):</strong> Hierarchical namespace (`Root . -> TLD .org/.in -> Authoritative`). Client sends <strong>Recursive</strong> query to Local ISP DNS, which performs <strong>Iterative</strong> hops. Records: <strong>`A`</strong> (IPv4), <strong>`AAAA`</strong> (IPv6), <strong>`MX`</strong> (Mail server), <strong>`CNAME`</strong> (Alias), <strong>`NS`</strong>, <strong>`PTR`</strong> (Reverse IP→Name!).</li>
             <li><strong>FTP (TCP 20 Data / 21 Control) vs TFTP (UDP 69):</strong> Out-of-band control connection (`21`); TFTP lightweight diskless boot. <strong>Email:</strong> <strong>SMTP (25)</strong> pushes mail; <strong>POP3 (110)</strong> / <strong>IMAP (143)</strong> pull mail; <strong>MIME</strong> encodes attachments. <strong>Telnet (23)</strong> plain vs <strong>SSH (22)</strong> encrypted; <strong>SNMP (161/162)</strong> monitoring; <strong>NTP (123)</strong> clock sync. <strong>URL</strong> locates resource (`https://host:port/path`); URI encompasses URL + URN!</li>
           </ul>{svg_dns_and_email()}</div>{REFS_CN}"""),

        # 14 Network Security + 10 Numericals
        _j("14_Network_Security", "01_CIA_Attacks_AES_RSA_DiffieHellman_TLS_IPsec_Firewall_10_Nums.pdf",
           "14. NETWORK SECURITY", "TOPIC 14 • IMP", "14. Network Security: CIA, Attacks, DES/AES, RSA, Diffie-Hellman, TLS & Firewalls + 10 Numericals",
           "Active vs Passive Attacks, PKI & Certificates, IPsec VPN, IDS/IPS, WEP/WPA2/WPA3 & Solved Crypto Math",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>14.1 CIA Triad, Attacks, Crypto, TLS, IPsec, Firewalls &amp; Wi-Fi Security</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Goals:</strong> <strong>CIA Triad</strong> (Confidentiality, Integrity, Availability) + <strong>Authentication, Authorization, Non-Repudiation</strong> (proves sender cannot deny signing!).</li>
             <li><strong>Passive vs Active Attacks:</strong> <strong>Passive</strong> (Eavesdropping, Traffic Analysis — hard to detect, stopped by Encryption) vs <strong>Active</strong> (Spoofing, Phishing, MITM, Replay, DoS/DDoS). Malware: Virus (host file), Worm (self-replicates), Trojan (disguised).</li>
             <li><strong>Crypto &amp; Hashes:</strong> <strong>DES</strong> (56-bit key, 64-bit block, broken), <strong>AES</strong> (128/192/256-bit key, 128-bit block), <strong>RSA &amp; Diffie-Hellman</strong>, Hashes (`MD5` 128b, `SHA-256` fixed digest). <strong>PKI &amp; Digital Certificates (X.509)</strong> bind public key to identity via trusted <strong>CA</strong>!</li>
             <li><strong>Protocols &amp; Defense:</strong> <strong>TLS/SSL</strong> secures Transport (HTTPS); <strong>IPsec (AH + ESP, Tunnel VPN)</strong> secures L3 IP packets; Firewalls (Packet Filter L3/4, Stateful, L7 Proxy) + IDS/IPS. Wireless: <strong>WEP</strong> (broken RC4) → <strong>WPA</strong> (TKIP) → <strong>WPA2</strong> (AES-CCMP) → <strong>WPA3</strong> (SAE!).</li>
           </ul>{svg_wireless_security_sdn()}</div>
           <div class='sec-card'><div class='sec-hdr'><h2>14.2 Network Security: 10 Verified RSA, Diffie-Hellman &amp; Modular Numericals</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ol class='pts' style='font-size:8.0pt'>
             <li><strong>RSA Key &amp; Encrypt (`p={r1['p']}, q={r1['q']}, e={r1['e']}, M={r1['m']}`):</strong> `n = {r1['n']}`, `φ(n) = 6×10 = {r1['phi']}`, Private `d = {r1['d']}` (`17×53=901≡1 mod 60`), Cipher `C = 5^17 mod 77 =` <strong>`{r1['c']}`</strong>; Decrypt `C^{r1['d']} mod 77 =` <strong>`{r1['dec']}`</strong>!</li>
             <li><strong>RSA Key &amp; Encrypt (`p={r2['p']}, q={r2['q']}, e={r2['e']}, M={r2['m']}`):</strong> `n = {r2['n']}`, `φ = 4×10 = {r2['phi']}`, `d = {r2['d']}`, Cipher `C = 9^3 mod 55 =` <strong>`{r2['c']}`</strong>; Decrypt `{r2['c']}^{r2['d']} mod 55 =` <strong>`{r2['dec']}`</strong>.</li>
             <li><strong>RSA Key &amp; Encrypt (`p={r3['p']}, q={r3['q']}, e={r3['e']}, M={r3['m']}`):</strong> `n = {r3['n']}`, `φ = {r3['phi']}`, `d = {r3['d']}`, `C = 4^7 mod 143 =` <strong>`{r3['c']}`</strong>; Decrypt = `{r3['dec']}`.</li>
             <li><strong>Diffie-Hellman Shared Key (`p={dh1['p']}, g={dh1['g']}, a={dh1['a']}, b={dh1['b']}`):</strong> Alice sends `A = 5^6 mod 23 = {dh1['A']}`; Bob sends `B = 5^15 mod 23 = {dh1['B']}`; Shared Secret `K = {dh1['B']}^6 mod 23 = {dh1['A']}^15 mod 23 =` <strong>`{dh1['K']}`</strong>!</li>
             <li><strong>Diffie-Hellman Trace (`p={dh2['p']}, g={dh2['g']}, a={dh2['a']}, b={dh2['b']}`):</strong> `A = 2^3 mod 11 = {dh2['A']}`, `B = 2^4 mod 11 = {dh2['B']}`, Shared `K =` <strong>`{dh2['K']}`</strong>.</li>
             <li><strong>RSA Valid Public Exponent Check (`φ = 40`):</strong> Pick `e` coprime to `φ` (`gcd(e, 40) = 1`): `e = 7` VALID [OK]; `e = 10` INVALID (`gcd = 10`).</li>
             <li><strong>Symmetric vs Asymmetric Keys Count for N = 100 Users:</strong> Symmetric = `100×99/2 = 4950` keys; Asymmetric = `2 × 100 =` <strong>`200 keys`</strong>!</li>
             <li><strong>Caesar Shift Cipher Encrypt `"BPSC"` (+3):</strong> `B→E, P→S, S→V, C→F` -> <strong>`"ESVF"`</strong>.</li>
             <li><strong>Vernam / OTP XOR Cipher:</strong> Plain `10110` XOR Key `11001` = <strong>`01111`</strong> (unbreakable if key truly random, used once, same length).</li>
             <li><strong>Verify Digital Signature Flow:</strong> Alice signs Digest with <strong>Alice PRIVATE key</strong>; Bob verifies with <strong>Alice PUBLIC key</strong> (proves Auth + Integrity + Non-Repudiation!).</li>
           </ol></div>{REFS_CN}"""),

        # 15 Wireless & Mobile
        _j("15_Wireless_and_Mobile_Networks", "01_WiFi_80211_Bluetooth_Zigbee_Cellular_1G5G_Satellites.pdf",
           "15. WIRELESS & MOBILE", "TOPIC 15 • HIGH", "15. Wireless & Mobile Networks: Wi-Fi, Bluetooth, Cellular (1G–5G) & Satellites",
           "IEEE 802.11 Generations, BSS/ESS, Piconet/Scatternet, Frequency Reuse, Handoff, Mobile IP & GEO/MEO/LEO",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>15.1 Wireless LAN (802.11), WPAN (Bluetooth/Zigbee/NFC) &amp; Mobile / Satellites</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>IEEE 802.11 Wi-Fi Generations:</strong> `802.11a` (5GHz, 54M), `802.11b` (2.4GHz, 11M), `802.11g` (2.4GHz, 54M), `802.11n (Wi-Fi 4)` (MIMO 600M), `802.11ac (Wi-Fi 5)` (5GHz MU-MIMO), `802.11ax (Wi-Fi 6)` (OFDMA). <strong>BSS</strong> = 1 AP + stations (Infrastructure) vs <strong>IBSS</strong> (Ad Hoc); <strong>ESS</strong> links multiple BSS over Distribution System (roaming).</li>
             <li><strong>Bluetooth (802.15.1, 2.4 GHz FHSS):</strong> <strong>Piconet</strong> = 1 Master + up to <strong>7 Active Slaves</strong> (255 parked); <strong>Scatternet</strong> bridges multiple Piconets. <strong>Zigbee (802.15.4)</strong> low-power IoT mesh; <strong>NFC</strong> (&lt;10 cm tap payments).</li>
             <li><strong>Cellular &amp; Mobile IP:</strong> Hexagonal cells enable <strong>Frequency Reuse</strong> (`N = i^2 + i·j + j^2`, e.g., N=7); <strong>Handoff</strong> switches base station mid-call. Generations: `1G` (Analog voice), `2G` (GSM TDMA/CDMA SMS), `3G` (WCDMA data), `4G` (All-IP LTE/VoLTE), `5G` (mmWave, massive IoT, sub-1ms URLLC). <strong>Mobile IP</strong> uses <strong>Home Agent</strong> + <strong>Foreign Agent</strong> + Care-of Address (`CoA`) triangle routing!</li>
             <li><strong>Satellites:</strong> <strong>GEO</strong> (~35,786 km, geostationary, ~250 ms RTT, TV/weather, 3 cover globe), <strong>MEO</strong> (~10–20k km, GPS navigation), <strong>LEO</strong> (~500–2000 km, low ~20ms delay, Starlink!).</li>
           </ul></div>{REFS_CN}"""),

        # 16 Network Devices + 15 Numericals
        _j("16_Network_Devices", "01_Devices_Collision_Broadcast_Domains_and_15_Numericals.pdf",
           "16. NETWORK DEVICES", "TOPIC 16 • IMP", "16. Network Devices & Internetworking: NIC, Hub, Bridge, Switch, Router + 15 Domain Numericals",
           "MAC Learning & Filtering, L2 vs L3 Switches, STP, VLANs & Collision/Broadcast Domain Calculations",
           """<div class='sec-card'><div class='sec-hdr'><h2>16.1 Complete Layer-Wise Network Devices Table</h2> <span class='sb sb-syl'>SYLLABUS</span> <span class='pb pb-imp'>IMP</span></div>
           <table style='font-size:8.0pt'>
             <tr><th>Device</th><th>OSI Layer</th><th>Collision Domains</th><th>Broadcast Domains</th><th>Core Function &amp; Exam Distinction</th></tr>
             <tr><td><strong>Repeater / Hub</strong></td><td>L1 Physical</td><td>1 Shared</td><td>1 Shared</td><td>Regenerates electrical bits / floods every port blindly (Half-duplex!)</td></tr>
             <tr><td><strong>Bridge / L2 Switch</strong></td><td>L2 Data Link</td><td><strong>1 per Port!</strong></td><td>1 Shared (unless VLAN)</td><td>Learns <strong>MAC Address Table</strong> by inspecting Src MAC; filters frames unicast</td></tr>
             <tr><td><strong>Router / L3 Switch</strong></td><td>L3 Network</td><td>1 per Port</td><td><strong>1 per Port / Subnet!</strong></td><td>Forwards IP Packets across networks via Routing Table; stops L2 broadcasts!</td></tr>
             <tr><td><strong>Modem / WAP / Gateway</strong></td><td>L1 / L2 / L7</td><td>Varies</td><td>Varies</td><td>Modem (Mod-Demod analog/digital); Gateway translates full L7 protocols</td></tr>
           </table></div>
           <div class='sec-card'><div class='sec-hdr'><h2>16.2 Collision &amp; Broadcast Domain + Switch: 15 Solved Numericals</h2> <span class='sb sb-syl'>SYLLABUS</span> <span class='pb pb-imp'>IMP</span></div>
           <ol class='pts' style='font-size:8.0pt'>
             <li><strong>Single 16-Port Hub with 16 PCs:</strong> Collision Domains (CD) = <strong>1</strong>; Broadcast Domains (BD) = <strong>1</strong>.</li>
             <li><strong>Single 24-Port Switch with 24 PCs (No VLANs):</strong> CD = <strong>24</strong>; BD = <strong>1</strong>.</li>
             <li><strong>4-Port Router Connecting 4 Switches (Each has 10 PCs):</strong> CD = `4 × 11` (wait: 10 PC links + 1 router uplink per switch) = <strong>44 CDs</strong>; BD = <strong>4</strong> (1 per Router port!).</li>
             <li><strong>Router Linking 2 Hubs (Hub 1 has 8 PCs, Hub 2 has 6 PCs):</strong> CD = <strong>2</strong> (1 per hub/router port); BD = <strong>2</strong>!</li>
             <li><strong>Switch Port Count Connecting 3 Hubs (6 PCs each) &amp; 5 Direct PCs:</strong> Direct PCs (5) + Hub Ports (3) = <strong>8 Collision Domains</strong>; BD = <strong>1</strong>!</li>
             <li><strong>24-Port Switch Split into 3 VLANs (VLAN 10, 20, 30):</strong> CD = <strong>24</strong>; BD = <strong>3</strong> (each VLAN forms its own broadcast domain!).</li>
             <li><strong>Switch Self-Learning Step 1 (Empty CAM Table, PC-A sends Frame to PC-B):</strong> Records <code>(MAC_A -> Port 1)</code> then <strong>FLOODS</strong> all ports except Port 1!</li>
             <li><strong>Switch Step 2 (PC-B Replies to PC-A):</strong> Records <code>(MAC_B -> Port 4)</code> and forwards strictly <strong>UNICAST</strong> out Port 1 (no flooding!).</li>
             <li><strong>Switch Receiving Broadcast `FF:FF:FF:FF:FF:FF`:</strong> Always floods ALL ports inside that same VLAN (except incoming port).</li>
             <li><strong>Minimum Bridges/Switches to Connect `N=5` Segments (Tree):</strong> <strong>`N - 1` or STP</strong> prevents broadcast storms!</li>
             <li><strong>Spanning Tree Protocol Root Selection:</strong> Switch with LOWEST Bridge ID (`Priority + MAC`) becomes Root Bridge!</li>
             <li><strong>Cisco EtherChannel (4 × 1 Gbps Links Aggregated via LACP):</strong> Logical bandwidth doubles/scales to <strong>4 Gbps</strong> full-duplex.</li>
             <li><strong>Straight-Through vs Crossover Cable Rule:</strong> Dissimilar layers (PC–Switch, Switch–Router) = Straight; Like layers (PC–PC, Switch–Switch legacy) = Crossover (`Auto-MDIX` automates today!).</li>
             <li><strong>Can a Bridge forward IP packets across two different IP subnets?</strong> NO — Bridges inspect ONLY L2 MAC headers; L3 Routers route subnets!</li>
             <li><strong>Gateway vs Proxy Firewall:</strong> Application Gateway inspects/translates full L7 application payloads (`HTTP/SIP`).</li>
           </ol></div>""" + REFS_CN),

        # 17 Performance & QoS + 20 Numericals
        _j("17_Network_Performance_and_QoS", "01_Delays_BDP_QoS_Scheduling_and_20_Numericals.pdf",
           "17. PERFORMANCE & QOS", "TOPIC 17 • IMP", "17. Network Performance, End-to-End Delay & QoS + 20 Solved Numericals",
           "Bandwidth/Throughput/Goodput, BDP, Multi-Hop Pipelined Delay, Jitter & FIFO/Priority/WFQ Scheduling",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>17.1 Throughput, Goodput, Multi-Hop Delay &amp; QoS Queuing</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Bandwidth vs Throughput vs Goodput:</strong> Rated link speed (e.g., 100 Mbps) vs Actual bit rate across bottlenecks (`min(B_1, B_2, ...)`) vs <strong>Goodput</strong> (useful application payload excluding protocol headers &amp; retransmissions!).</li>
             <li><strong>Multi-Hop Packet Switching Delay {pb('IMP')}:</strong> Sending 1 packet of size `L` across `N` links (`N - 1` store-and-forward routers) takes `N · (L/B + T_p) + (N-1) · (T_proc + T_q)`. Sending `P` back-to-back packets pipelines: First arrives at `N·T_t + ΣT_p`, next `(P - 1)` arrive 1 `T_t` apart -> <strong>`(N + P - 1) · T_t + ΣT_p`</strong>!</li>
             <li><strong>QoS Scheduling:</strong> FIFO (tail-drop), <strong>Priority Queuing</strong> (starves low class), <strong>Weighted Fair Queuing (WFQ)</strong> (guarantees proportional minimum bandwidth shares without starvation!).</li>
           </ul></div>
           <div class='sec-card'><div class='sec-hdr'><h2>17.2 Network Performance: 20 Solved Delay, Bottleneck &amp; Efficiency Numericals</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ol class='pts' style='font-size:7.9pt'>
             <li><strong>Bottleneck Link Throughput (Links: 100 Mbps → 2 Mbps → 50 Mbps):</strong> End-to-end max throughput = <code>min(100, 2, 50) =</code> <strong>2 Mbps</strong>!</li>
             <li><strong>File Download Time (10 MB File on 2 Mbps Bottleneck):</strong> `(10 × 8 × 10^6) / (2 × 10^6) =` <strong>`40 seconds`</strong> (or 41.94 s using MiB=2^20!).</li>
             <li><strong>Transmission Delay (`10,000 B` Packet on `10 Mbps` Link):</strong> `80,000 / 10^7 =` <strong>`8 ms`</strong>.</li>
             <li><strong>Propagation Delay (`500 km` Copper, `v = 2×10^8 m/s`):</strong> `500,000 / 2×10^8 =` <strong>`2.5 ms`</strong>.</li>
             <li><strong>3-Hop Equal Links Delay for 1 Packet (`T_t = 2 ms, T_p = 5 ms` each hop):</strong> `3 × (2 + 5) =` <strong>`21 ms`</strong>!</li>
             <li><strong>3-Hop Pipelined Delay for `P = 10` Back-to-Back Packets:</strong> `(3 + 10 - 1)×2 + 3×5 = 24 + 15 =` <strong>`39 ms`</strong> (instead of 210 ms unpipelined!).</li>
             <li><strong>Pipelining Packet Splitting Savings (10,000B broken into 10 × 1000B over 2 hops, B=1Mbps):</strong> T_t_frag=8ms -> `(2+10-1)×8 = 88 ms` (vs single packet `2×80 = 160 ms`)!</li>
             <li><strong>BDP (Link 1 Gbps, d = 1000 km, v = 2×10^8 m/s):</strong> `T_p = 5 ms` -> One-way BDP = `10^9 × 0.005 = 5 Mbits =` <strong>`625 KB`</strong>!</li>
             <li><strong>Goodput vs Throughput (1500B Frame carries 1460B Data, Link Tput = 100 Mbps):</strong> Goodput = `100 × (1460 / 1518) =` <strong>`96.18 Mbps`</strong>.</li>
             <li><strong>RTT Packet-Pair Latency (`T_t = 1 ms, T_p = 12 ms` one-way, ACK negligible):</strong> Total turnaround = `1 + 12 + 12 =` <strong>`25 ms`</strong>.</li>
             <li><strong>Minimum `100%` Utilization Frame Window (`L=1000B, B=4Mbps -> T_t=2ms`, `RTT=20ms`):</strong> `a = 10/2 = 5` -> `W >= 1 + 2(5) =` <strong>`11 frames`</strong>!</li>
             <li><strong>Queuing Intensity `ρ = Arrival / Service` (`λ = 800 pkt/s, μ = 1000 pkt/s`):</strong> `ρ = 0.8` -> Avg queue length `ρ/(1-ρ) = 4 pkts` (explodes as `ρ → 1`!).</li>
             <li><strong>Packet Loss Effective Rate (`5%` loss on `1000` sent):</strong> `50` lost -> Effective delivery = <strong>950 pkts</strong>.</li>
             <li><strong>Jitter Calculation (Inter-arrival times: `20, 25, 19, 24 ms`):</strong> Consecutive diffs `|25-20|=5, |19-25|=6, |24-19|=5` -> Avg Jitter ≈ <strong>`5.33 ms`</strong>.</li>
             <li><strong>Message Switching vs Packet Switching over 3 Hops (Message 100 KB, zero hdr vs 1 KB pkts):</strong> Message pays `3×T_msg`; Packet pays `3×T_pkt + 99×T_pkt` (huge speedup!).</li>
             <li><strong>Non-Persistent HTTP Total Time (1 HTML + 4 Images, `RTT = 30 ms`):</strong> Initial TCP+HTML `2 RTT` + 4 parallel or sequential images (`4×2 RTT` seq = `10 RTT = 300 ms`; Persistent pipelined = `3 RTT = 90 ms`!).</li>
             <li><strong>WFQ Bandwidth Allocation (`100 Mbps`, Weights `3:2:1` under heavy load):</strong> Class A = `50 Mbps`, B = `33.3 Mbps`, C = `16.7 Mbps`!</li>
             <li><strong>Link Utilization with Stop-Wait (`L=1500B, B=100Mbps, d=10km, v=2e8`):</strong> `T_t=0.12ms, T_p=0.05ms, a=0.417` -> `η = 1 / 1.833 =` <strong>`54.5%`</strong>.</li>
             <li><strong>Fiber vs Copper Propagation Speed Advantage:</strong> Vacuum `3×10^8`, Fiber/Copper ~`2×10^8` m/s (5 us per km!).</li>
             <li><strong>Effective Data Rate with 10% Packet Error Retransmission (`10 Mbps`):</strong> `10 × 0.90 =` <strong>`9.0 Mbps`</strong>.</li>
           </ol></div>{REFS_CN}"""),

        # 18 Standards, 19 Emerging, 20 Troubleshooting
        _j("18_Network_Standards_and_Protocols", "01_ISO_IEEE802_IETF_Standards_RFCs_and_Headers.pdf",
           "18. STANDARDS & PORTS", "TOPIC 18 • HIGH", "18. Network Standards (ISO, IEEE 802, IETF, RFCs) & Protocol Header Sizes",
           "Standards Bodies, IEEE 802 Family, Well-Known/Registered Ports & Essential Header Sizes",
           """<div class='sec-card'><div class='sec-hdr'><h2>18.1 Standards Bodies, IEEE 802 Family &amp; Header Sizes</h2> <span class='sb sb-syl'>SYLLABUS</span> <span class='pb pb-imp'>IMP</span></div>
           <table>
             <tr><th>Body / Std</th><th>Full Form &amp; Scope</th><th>Exam Header / Bit Sizes to Memorize</th></tr>
             <tr><td><strong>ISO / ANSI</strong></td><td>Int'l Org for Standardization (OSI) / US National Standards (ASCII)</td><td>MAC Addr = <strong>48 bits (6B)</strong> · Ethernet Min Frame = <strong>64B</strong> (Max 1518B)</td></tr>
             <tr><td><strong>IEEE 802</strong></td><td>802.1 (VLAN/STP), .2 (LLC), .3 (Ethernet), .5 (Token Ring), .11 (Wi-Fi), .15 (PAN/BT/Zigbee), .16 (WiMAX)</td><td><strong>IPv4 Header = 20B</strong> (up to 60B) · Addr = <strong>32b</strong> · <strong>IPv6 = 40B fixed</strong> (128b)</td></tr>
             <tr><td><strong>IETF / RFC</strong></td><td>Internet Engineering Task Force (`RFC` = Request For Comments)</td><td><strong>TCP Header = 20B</strong> (up to 60B) · <strong>UDP Header = 8B</strong> · Ports = 16b</td></tr>
             <tr><td><strong>ITU-T / ICANN</strong></td><td>Telecom standards (V-series modems) / Global DNS &amp; IP (IANA) root control</td><td>ARP Request = <strong>28B</strong> · ICMP Echo = <strong>8B</strong> · IEEE 802.1Q VLAN Tag = <strong>4B</strong></td></tr>
           </table></div>""" + REFS_CN),

        _j("19_Emerging_Networking_Technologies", "01_SDN_OpenFlow_NFV_IoT_Edge_Fog_CDN_ZeroTrust.pdf",
           "19. EMERGING TECH", "TOPIC 19 • HIGH", "19. Emerging Networking Technologies: SDN, NFV, IoT, Edge/Fog, CDN & Zero Trust",
           "Control vs Data Plane Separation, OpenFlow, SD-WAN, Cloud VPC, Zero Trust & Data Center Spine-Leaf",
           """<div class='sec-card'><div class='sec-hdr'><h2>19.1 SDN, NFV, Cloud VPC, IoT, Edge/Fog &amp; Zero Trust</h2> <span class='sb sb-syl'>SYLLABUS</span> <span class='pb pb-high'>HIGH</span></div>
           <ul class='pts'>
             <li><strong>SDN (Software Defined Networking) {pb('IMP')}:</strong> Decouples programmable <strong>Control Plane</strong> (central controller computing routes globally) from dumb hardware <strong>Data Plane</strong> switches communicating via Southbound <strong>OpenFlow</strong> protocol (`Match-Action` tables).</li>
             <li><strong>NFV &amp; SD-WAN:</strong> <strong>NFV</strong> replaces dedicated hardware routers/firewalls with Virtual Machines/containers (`VNF`); <strong>SD-WAN</strong> intelligently balances enterprise WAN traffic across MPLS + broadband + 5G.</li>
             <li><strong>IoT, Edge &amp; Fog Computing:</strong> <strong>Edge</strong> processes sensor data right on the device/gateway (lowest ms latency for autonomous cars); <strong>Fog</strong> forms an intermediate local mini-cloud tier between IoT edge and central Cloud data centers.</li>
             <li><strong>Zero Trust &amp; CDN:</strong> <strong>Zero Trust</strong> ("Never Trust, Always Verify" micro-segmentation regardless of inside/outside LAN); <strong>CDN</strong> (Cloudflare/Akamai caches media using Anycast DNS close to end users!).</li>
           </ul></div>""" + REFS_CN),

        _j("20_Network_Troubleshooting", "01_Troubleshooting_Commands_Ping_Tracert_Netstat_Dig_Wireshark.pdf",
           "20. CLI & WIRESHARK", "TOPIC 20 • IMP", "20. Network Troubleshooting CLI Commands & Wireshark Packet Analysis",
           "ping, tracert/traceroute, ipconfig/ifconfig/ip, netstat/ss, nslookup/dig, arp, route & Packet Capture",
           """<div class='sec-card'><div class='sec-hdr'><h2>20.1 Essential Troubleshooting Commands (Windows &amp; Linux)</h2> <span class='sb sb-syl'>SYLLABUS</span> <span class='pb pb-imp'>IMP</span></div>
           <table style='font-size:8.0pt'>
             <tr><th>Command</th><th>Protocol Used</th><th>Primary Purpose &amp; Exam Question</th></tr>
             <tr><td><strong><code>ping &lt;host&gt;</code></strong> {pb('IMP')}</td><td>ICMP Echo Req/Reply</td><td>Tests Layer-3 reachability &amp; RTT! Check local NIC via <code>ping 127.0.0.1</code>!</td></tr>
             <tr><td><strong><code>tracert</code> / <code>traceroute</code></strong></td><td>ICMP (TTL=1,2,3...)</td><td>Maps every intermediate router hop using <strong>ICMP Time Exceeded (TTL=0)</strong>!</td></tr>
             <tr><td><strong><code>ipconfig</code> / <code>ifconfig</code> / <code>ip addr</code></strong></td><td>Local NIC Stack</td><td>Shows IP, Subnet Mask, Default Gateway, MAC (<code>ipconfig /all</code> on Win).</td></tr>
             <tr><td><strong><code>netstat</code> / <code>ss -tulnp</code></strong></td><td>Kernel TCP/UDP</td><td>Lists active TCP/UDP sockets, listening ports &amp; owning PIDs.</td></tr>
             <tr><td><strong><code>nslookup</code> / <code>dig</code></strong></td><td>DNS (UDP 53)</td><td>Queries DNS servers for A, MX, NS, CNAME &amp; PTR records.</td></tr>
             <tr><td><strong><code>arp -a</code> / <code>route print</code></strong></td><td>ARP / Kernel FIB</td><td>Displays cached IP-to-MAC table / local IP routing table &amp; default gateway.</td></tr>
           </table>
           <p style='font-size:8.3pt'><strong>Wireshark Filters:</strong> Display filters (`ip.addr == 10.0.0.1`, `tcp.port == 443`, `http.request`, `dns`) inspect captured `.pcap` frames layer-by-layer (L1→L7) to diagnose retransmissions or plain-text leaks.</p></div>""" + REFS_CN),

        # 21 All 40 Important Comparisons
        _j("21_Important_Comparisons", "01_Important_CN_Comparisons_1_to_20.pdf",
           "21. COMPARISONS (1–20)", "TOPIC 21 • IMP", "21. Essential Computer Networks Comparisons (Part 1: 1 to 20)",
           "Scale, Switching, OSI vs TCP/IP, Media, Rate vs Baud, ARQ, ALOHA, CSMA, FDMA/TDMA/CDMA & Devices",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>21.1 Master Comparison Tables 1 to 20</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <table style='font-size:8.1pt'><tr><th style='width:24px'>#</th><th style='width:185px'>Comparison Pair</th><th>Crucial Exam Differences</th></tr>
           {''.join(f'<tr><td><strong>{i}</strong></td><td><strong>{p}</strong></td><td>{d}</td></tr>' for i,p,d in cmp_rows_1_20)}
           </table></div>{REFS_CN}"""),

        _j("21_Important_Comparisons", "02_Important_CN_Comparisons_21_to_40.pdf",
           "21. COMPARISONS (21–40)", "TOPIC 21 • IMP", "21. Essential Computer Networks Comparisons (Part 2: 21 to 40)",
           "IPv4/IPv6, CIDR, Routing, RIP/OSPF/BGP, TCP/UDP, Flow vs Congestion, HTTP/FTP/Email, Crypto, Firewalls & SDN",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>21.2 Master Comparison Tables 21 to 40</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <table style='font-size:8.1pt'><tr><th style='width:24px'>#</th><th style='width:185px'>Comparison Pair</th><th>Crucial Exam Differences</th></tr>
           {''.join(f'<tr><td><strong>{i}</strong></td><td><strong>{p}</strong></td><td>{d}</td></tr>' for i,p,d in cmp_rows_21_40)}
           </table></div>{REFS_CN}"""),
    ]

    res = render_batch(jobs, max_workers=4)
    for p, pgs in res:
        print(f"CN Phase 2 Built: {os.path.relpath(p, NOTES_ROOT)} ({pgs} pgs)")
    return res


if __name__ == "__main__":
    build_phase2()
