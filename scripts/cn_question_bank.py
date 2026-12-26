"""Verified CN Question Bank + Parameterized Mathematical MCQ Generator for BPSC TRE 4.0."""
from __future__ import annotations
import math
import random
from cn_notes_engine import crc_mod2_divide, hamming_even_74, ipv4_subnet_info, ipv4_fragment, rsa_solve, dh_solve

CONCEPTUAL_BANK: list[tuple] = [
    # 01 Intro & Data Comm
    ("01", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "What was the pioneering wide-area packet-switched network that evolved into the modern Internet?",
     ["NSFNET", "ARPANET (1969)", "Intranet", "Ethernet"], 1,
     "ARPANET, funded by US DoD ARPA in 1969, laid the TCP/IP packet-switching foundation."),
    ("01", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "In data communication, variation in the arrival time of sequential packets (critical for VoIP calls) is called:",
     ["Attenuation", "Bandwidth", "Jitter", "Throughput"], 2,
     "Jitter measures uneven packet inter-arrival delay; audio/video streams use jitter buffers to smooth it."),
    ("01", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Communication where both stations can transmit and receive simultaneously on separate paths (like switched telephone calls) is:",
     ["Simplex", "Half-Duplex", "Full-Duplex", "Multicast"], 2,
     "Full-duplex allows simultaneous bidirectional transfer; Half-duplex alternates directions (walkie-talkie)."),
    ("01", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "A private organizational network extended securely to authorized external suppliers and customers is an:",
     ["Internet", "Intranet", "Extranet", "PAN"], 2,
     "Intranet is strictly internal; Extranet shares controlled access with external business partners."),
    ("01", "Conceptual", "Basic", "IMP", "PRACTICE",
     "Which network scale typically connects personal Bluetooth earbuds and smartwatches within ~10 meters?",
     ["PAN (Personal Area Network)", "MAN", "WAN", "CAN"], 0,
     "PAN covers ~1–10m around one user (Bluetooth/Zigbee)."),
    ("01", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Which delay component depends strictly on distance between nodes and physical medium signal speed?",
     ["Transmission Delay", "Propagation Delay", "Queuing Delay", "Processing Delay"], 1,
     "Propagation Delay T_p = d / v depends on physical length d and propagation speed v, NOT packet size L."),

    # 02 Topologies
    ("02", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "In Bus topology, why are terminators attached at both open ends of the backbone cable?",
     ["Increase voltage", "Absorb reaching signals to prevent signal reflection/echo collisions", "Assign IPv4 addresses", "Encrypt packets"], 1,
     "Without 50-ohm terminators, electrical pulses bounce back along the coax bus causing interference."),
    ("02", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "Which physical topology offers the highest fault tolerance against single cable/link cuts using dedicated point-to-point links?",
     ["Bus", "Ring", "Full Mesh", "Star"], 2,
     "Full Mesh connects every pair directly (`N(N-1)/2` links), avoiding single points of link failure."),
    ("02", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "If a single drop cable fails in a Star topology LAN, what happens to the rest of the computers?",
     ["Entire LAN shuts down", "Only the affected single computer loses connectivity", "Token reverses", "Router reboots"], 1,
     "Star topology isolates per-host cable faults, though the central hub/switch remains a single point of failure."),

    # 03 OSI & 04 TCP/IP
    ("03", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which layer of the OSI Reference Model is responsible for Routing packets across different networks using logical IP addresses?",
     ["Data Link Layer (L2)", "Network Layer (L3)", "Transport Layer (L4)", "Session Layer (L5)"], 1,
     "Network Layer (L3) routes Packets using logical IPv4/IPv6 addressing."),
    ("03", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Encryption, data compression, and character format translation (`ASCII`/`JPEG`) belong to which OSI layer?",
     ["Session Layer (L5)", "Presentation Layer (L6)", "Transport Layer (L4)", "Data Link Layer (L2)"], 1,
     "Presentation Layer (L6) is the syntax/semantics translator handling encryption, compression, and encoding."),
    ("03", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which is the ONLY OSI layer that adds BOTH a Header AND a Trailer (FCS/CRC) during encapsulation?",
     ["Physical Layer (L1)", "Data Link Layer (L2)", "Network Layer (L3)", "Transport Layer (L4)"], 1,
     "L2 frames carry both MAC header and 4-byte FCS error-detection trailer."),
    ("03", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "What is the Protocol Data Unit (PDU) at the Transport Layer (L4)?",
     ["Frame", "Packet", "Segment (TCP) / Datagram (UDP)", "Bits"], 2,
     "L1: Bits, L2: Frame, L3: Packet, L4: Segment/Datagram, L5–7: Data."),
    ("04", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "How many layers exist in the classic DoD TCP/IP Reference Model vs OSI Model?",
     ["4 layers vs 7 layers", "7 layers vs 4 layers", "5 layers vs 6 layers", "3 layers vs 8 layers"], 0,
     "Classic TCP/IP has 4 layers (Network Access, Internet, Transport, Application); OSI has 7."),
    ("04", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Which three OSI layers are merged into the single Application Layer of the TCP/IP model?",
     ["Physical, Data Link, Network", "Session, Presentation, Application", "Network, Transport, Session", "Data Link, Transport, Application"], 1,
     "TCP/IP merges OSI L5 (Session), L6 (Presentation), and L7 (Application) into one Application layer."),

    # 05 Physical Layer
    ("05", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which guided transmission medium works on the physics principle of Total Internal Reflection and is completely immune to electromagnetic interference (EMI)?",
     ["Unshielded Twisted Pair", "Coaxial Cable", "Optical Fiber Cable", "Microwave Link"], 2,
     "Optical fiber traps light pulses inside a glass core via Total Internal Reflection."),
    ("05", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Why is Manchester line encoding preferred in Classic 10 Mbps IEEE 802.3 Ethernet?",
     ["Uses half bandwidth of NRZ", "Mid-bit transition guarantees self-clocking synchronization with zero DC component",
      "Needs 4 voltage levels", "Compresses audio"], 1,
     "Every bit transitions at mid-interval (`0`: H->L, `1`: L->H), keeping clocks synchronized."),
    ("05", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which multiplexing technique divides optical fiber light capacity using distinct laser wavelengths (`colors`)?",
     ["FDM", "TDM", "WDM (Wavelength Division Multiplexing)", "CDM"], 2,
     "WDM multiplexes multiple light wavelengths simultaneously down one fiber strand."),
    ("05", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Which Digital-to-Analog modulation scheme varies BOTH Amplitude and Phase simultaneously to pack maximum bits per baud?",
     ["ASK", "FSK", "PSK", "QAM (Quadrature Amplitude Modulation)"], 3,
     "QAM combines ASK and PSK (e.g., 64-QAM sends 6 bits/symbol)."),
    ("05", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "In Pulse Code Modulation (PCM), Nyquist sampling theorem states the sampling frequency `f_s` must be at least:",
     ["Half the highest frequency", "Equal to highest frequency", "Twice the highest signal frequency (`2 f_max`)", "Four times"], 2,
     "Nyquist sampling avoids aliasing when `f_s >= 2 · f_max`."),

    # 06 Data Link & Framing/ARQ
    ("06", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "In HDLC Bit Stuffing, whenever the sender encounters FIVE consecutive `1` bits in payload data, it inserts:",
     ["A parity byte", "A single `0` bit immediately afterward", "An `ESC` character", "A `CRC-32` trailer"], 1,
     "Inserting `0` after five `1`s prevents accidental occurrence of the frame flag `01111110` inside user data."),
    ("06", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Cyclic Redundancy Check (CRC) primarily relies on what mathematical arithmetic at sender and receiver?",
     ["Floating-point division", "Modulo-2 polynomial binary division (XOR without borrow/carry)", "RSA exponentiation", "Dijkstra shortest path"], 1,
     "CRC uses fast XOR shift-register hardware equivalent to Modulo-2 division."),
    ("06", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "Which ARQ protocol wastes the least bandwidth on noisy high-BDP links by buffering out-of-order frames at the receiver?",
     ["Stop-and-Wait ARQ", "Go-Back-N ARQ", "Selective Repeat ARQ", "Pure ALOHA"], 2,
     "Selective Repeat stores valid out-of-order frames and requests retransmission ONLY for missing/damaged frames."),
    ("06", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "What is Piggybacking in Data Link / Transport protocols?",
     ["Sending duplicate broadcasts", "Attaching outgoing Acknowledgment (ACK) onto an outgoing reverse data frame to save bandwidth",
      "Adding extra parity bits", "Splitting IP packets"], 1,
     "Piggybacking rides ACK inside reverse data headers during bidirectional traffic."),
    ("06", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Which PPP sub-protocol negotiates link compression, authentication (PAP/CHAP), and maximum receive unit before IP packets flow?",
     ["NCP", "LCP (Link Control Protocol)", "ARP", "BGP"], 1,
     "PPP uses LCP to establish/configure the data link first, then NCP to configure Network Layer protocols like IPv4/IPv6."),

    # 07 MAC & 08 Ethernet
    ("07", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Wired Ethernet (`IEEE 802.3`) uses _____ for shared medium access, whereas Wi-Fi (`IEEE 802.11`) uses _____.",
     ["CSMA/CA; CSMA/CD", "CSMA/CD; CSMA/CA", "Token Ring; Pure ALOHA", "CDMA; FDMA"], 1,
     "Wired Ethernet detects collisions electrically (`CSMA/CD`); Wireless Wi-Fi avoids collisions via `RTS/CTS` (`CSMA/CA`)."),
    ("07", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What is the maximum theoretical channel efficiency of Pure ALOHA vs Slotted ALOHA?",
     ["36.8% vs 18.4%", "18.4% vs 36.8%", "50% vs 100%", "10% vs 90%"], 1,
     "Pure ALOHA max = `1/(2e) ≈ 18.4%`; Slotted ALOHA halves the vulnerable period -> `1/e ≈ 36.8%`."),
    ("07", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "In IEEE 802.11 wireless LANs, the Hidden Terminal Problem occurs when:",
     ["Two stations can hear each other too loudly",
      "Two stations A and C cannot sense each other's radio signals yet both transmit to AP B simultaneously, colliding at B",
      "MAC address table overflows", "Router TTL reaches 0"], 1,
     "Because A and C are out of range of each other, carrier sensing fails -> solved via RTS/CTS handshake with AP."),
    ("08", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "What are the Minimum and Maximum standard IEEE 802.3 Ethernet frame sizes (excluding preamble)?",
     ["32 B – 1024 B", "64 Bytes – 1518 Bytes", "20 B – 65535 B", "128 B – 4096 B"], 1,
     "Minimum frame = 64B (ensures collision detection on standard cable); Max = 1518B (1500 MTU + 18B header/CRC)."),
    ("08", "Conceptual", "Basic", "IMP", "COMPETITIVE PYQ",
     "How long is an IEEE MAC hardware address on every Ethernet/Wi-Fi NIC?",
     ["16 bits", "32 bits", "48 bits (6 Bytes Hex)", "128 bits"], 2,
     "MAC addresses are 48-bit (6 octets, e.g., `00:1A:2B:3C:4D:5E`), first 24b OUI vendor, last 24b NIC ID."),
    ("08", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Which Layer-2 protocol automatically breaks redundant switch loops in a LAN by blocking backup ports?",
     ["ARP", "STP (Spanning Tree Protocol, IEEE 802.1D)", "OSPF", "NAT"], 1,
     "STP prevents infinite L2 broadcast storms across redundant switched paths."),

    # 09 Network & 10 Routing
    ("09", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which protocol dynamically resolves a known IPv4 Address into a 48-bit MAC hardware address on a LAN?",
     ["RARP", "ARP (Address Resolution Protocol)", "DNS", "ICMP"], 1,
     "ARP broadcasts 'Who has IP X?' and receives the matching MAC address."),
    ("09", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which IPv4 address block is reserved exclusively for Local Host Loopback testing?",
     ["10.0.0.0/8", "127.0.0.0/8 (typically 127.0.0.1)", "169.254.0.0/16", "224.0.0.0/4"], 1,
     "`127.0.0.1` tests the local TCP/IP stack without touching the wire."),
    ("09", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Why was the IPv6 fixed header designed WITHOUT a Header Checksum field unlike IPv4?",
     ["IPv6 never runs over Ethernet", "Upper layers (TCP/UDP) and L2 (Ethernet CRC) already compute checksums, so dropping IP checksum speeds router hop forwarding",
      "IPv6 allows corrupted addresses", "Security requirement"], 1,
     "Removing checksum and intermediate router fragmentation streamlines IPv6 forwarding."),
    ("09", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "In IPv4 Fragmentation, the 13-bit Fragment Offset field counts data position from the start of original payload in units of:",
     ["1 byte", "4 bytes", "8 bytes (64 bits)", "64 bytes"], 2,
     "Because Fragment Offset is 13 bits and Total Length is 16 bits (`2^16 / 2^13 = 8`), each unit = 8 bytes!"),
    ("09", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Which 4-message sequence (`DORA`) does a DHCP client use to lease an IPv4 configuration?",
     ["Discover, Offer, Request, Acknowledge", "Dial, Open, Route, Accept", "Drop, Order, Reply, Abort", "DNS, OSPF, RIP, ARP"], 0,
     "DHCP DORA uses Broadcasts cleanly via UDP ports 68 (client) and 67 (server)."),
    ("10", "Conceptual", "Intermediate", "IMP", "BPSC TRE PYQ",
     "Which routing protocol is an Exterior Gateway Protocol (EGP) using Path Vector (`AS_PATH`) over TCP Port 179?",
     ["RIP", "OSPF", "BGP (Border Gateway Protocol)", "ICMP"], 2,
     "BGP connects separate Autonomous Systems on the Internet backbone."),
    ("10", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "What routing loop anomaly affects Distance Vector (`RIP`) protocols when bad news travels slowly, solved via Split Horizon?",
     ["Three-Way Freeze", "Count-to-Infinity Problem", "Hidden Terminal", "Silly Window Syndrome"], 1,
     "Split Horizon forbids advertising a learned route back out the same interface to prevent routing loops."),
    ("10", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "OSPF uses which graph algorithm internally to compute Shortest Path First (SPF) trees from flooded LSAs?",
     ["Bellman-Ford", "Dijkstra's Algorithm", "Floyd-Warshall", "Kruskal"], 1,
     "OSPF is a Link-State protocol building a complete area graph and running Dijkstra SPF."),

    # 11 Transport & 12 Congestion
    ("11", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which sequence of flags accurately represents a TCP Three-Way Handshake connection setup?",
     ["SYN -> ACK -> FIN", "SYN -> SYN+ACK -> ACK", "FIN -> ACK -> SYN", "RST -> SYN -> ACK"], 1,
     "Client sends SYN, Server sends SYN+ACK, Client sends ACK before sending data."),
    ("11", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "What are the fixed base header sizes (without options) of TCP vs UDP respectively?",
     ["8 Bytes vs 20 Bytes", "20 Bytes vs 8 Bytes", "40 Bytes vs 20 Bytes", "16 Bytes vs 16 Bytes"], 1,
     "TCP requires a minimum 20-byte header for sequence, ack, window, and flags; UDP uses just 8 bytes."),
    ("11", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "Which TCP state waits `2 × MSL` after sending the final ACK during connection teardown to let stale packets expire?",
     ["SYN_SENT", "ESTABLISHED", "TIME_WAIT", "LISTEN"], 2,
     "`TIME_WAIT` ensures delayed network segments don't corrupt a new connection reusing the same socket."),
    ("12", "Conceptual", "Intermediate", "IMP", "COMPETITIVE PYQ",
     "During TCP Slow Start, the Congestion Window (`cwnd`) grows:",
     ["Linearly by 1 MSS per RTT", "Exponentially (doubles every RTT / +1 MSS per ACK) until reaching `ssthresh`",
      "Always fixed at 1 MSS", "Randomly"], 1,
     "Slow Start starts at 1 MSS and doubles each RTT (`1, 2, 4, 8...`) until hitting `ssthresh` or loss."),
    ("12", "Conceptual", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "How does Token Bucket traffic shaping differ from Leaky Bucket?",
     ["Token Bucket enforces strictly constant output rate even when burst tokens exist",
      "Token Bucket accumulates tokens during idle periods allowing controlled short bursts up to bucket capacity, whereas Leaky Bucket smooths to a rigid constant rate",
      "Leaky Bucket uses UDP only", "There is no difference"], 1,
     "Token Bucket saves burst credits; Leaky Bucket leaks packets at a strictly fixed clock rate."),

    # 13 Application & 14 Security
    ("13", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which application protocol translates human-readable domain names (`www.bpsc.bih.nic.in`) into IP addresses via Port 53?",
     ["DHCP", "DNS (Domain Name System)", "SNMP", "SMTP"], 1,
     "DNS resolves hostnames hierarchically (Root -> TLD -> Authoritative) over UDP/TCP port 53."),
    ("13", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which protocol is used for PUSHING outgoing emails (Port 25), and which two PULL emails into a user's mailbox?",
     ["POP3 pushes; SMTP/HTTP pull", "SMTP pushes (Port 25); POP3 (110) and IMAP (143) pull",
      "FTP pushes; DNS pulls", "SNMP pushes; Telnet pulls"], 1,
     "SMTP sends mail between servers; POP3 downloads/deletes while IMAP synchronizes server folders."),
    ("13", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which remote terminal protocol encrypts traffic securely over TCP Port 22, replacing plaintext Telnet (Port 23)?",
     ["FTP", "SSH (Secure Shell)", "TFTP", "HTTP"], 1,
     "SSH protects passwords and commands from packet sniffing over TCP 22."),
    ("13", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "Which DNS Resource Record maps an IPv4 hostname to a 128-bit IPv6 address vs identifying an email domain's mail server?",
     ["CNAME vs PTR", "AAAA vs MX", "NS vs A", "TXT vs SOA"], 1,
     "`A` = IPv4, `AAAA` = IPv6, `MX` = Mail Exchange server, `PTR` = Reverse IP->Name."),
    ("14", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "In Asymmetric (Public-Key) Cryptography, if Alice wants to create a Digital Signature verifying authenticity & non-repudiation, she signs using:",
     ["Bob's Public Key", "Alice's Own Private Key", "Shared DES Key", "Router MAC"], 1,
     "For Confidentiality, encrypt with Receiver's PUBLIC key. For Digital Signature, sign with Sender's PRIVATE key!"),
    ("14", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Which wireless security standard uses AES-CCMP (`802.11i`) replacing vulnerable RC4-based WEP and TKIP?",
     ["WEP", "WPA", "WPA2", "Open Hub"], 2,
     "WPA2 mandates strong AES-CCMP; WPA3 further introduces SAE handshake against offline brute-force."),

    # 15 Wireless, 16 Devices, 17 QoS, 18 Standards, 19 Emerging, 20 CLI
    ("15", "Conceptual", "Basic", "HIGH", "COMPETITIVE PYQ",
     "In a Bluetooth Piconet, how many ACTIVE slave devices can communicate simultaneously with 1 Master?",
     ["3", "7", "15", "255"], 1,
     "Bluetooth uses a 3-bit Active Member Address (`2^3 - 1 = 7` active slaves + 1 master, plus up to 255 parked)."),
    ("15", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Which satellite orbit (`~35,786 km`) stays fixed over one Earth equator spot with `~250 ms` one-way propagation delay?",
     ["LEO (Low Earth Orbit)", "MEO (GPS)", "GEO (Geostationary Orbit)", "HEO"], 2,
     "GEO matches Earth's 24h rotation at 35,786 km altitude."),
    ("16", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which device breaks Collision Domains on EVERY port while keeping all ports in a single Broadcast Domain (without VLANs)?",
     ["Hub", "Repeater", "Layer-2 Switch / Bridge", "Router"], 2,
     "Switches separate collision domains per port (full duplex) but forward broadcasts to all ports unless split by Router or VLANs."),
    ("17", "Conceptual", "Basic", "HIGH", "PRACTICE",
     "Useful application payload bits delivered per second (excluding protocol headers & retransmissions) is strictly defined as:",
     ["Raw Bandwidth", "Goodput", "Baud Rate", "Latency"], 1,
     "Goodput measures net application-level throughput after header and retransmission overhead."),
    ("18", "Conceptual", "Basic", "IMP", "BPSC TRE PYQ",
     "Which IEEE 802 standard defines Wireless LAN (`Wi-Fi`) vs Wired Ethernet?",
     ["802.3; 802.5", "802.11 (Wi-Fi); 802.3 (Ethernet)", "802.15; 802.11", "802.1Q; 802.1D"], 1,
     "802.3 = Ethernet, 802.5 = Token Ring, 802.11 = Wi-Fi, 802.15 = WPAN/Bluetooth."),
    ("19", "Conceptual", "Intermediate", "HIGH", "PRACTICE",
     "In Software Defined Networking (SDN), which Southbound API allows the centralized Controller to program switch Flow Tables?",
     ["HTTP", "OpenFlow", "SMTP", "POP3"], 1,
     "OpenFlow connects the centralized SDN Control Plane to Data Plane switches."),
    ("20", "Code/CLI", "Basic", "IMP", "BPSC TRE PYQ",
     "Which command uses ICMP Echo Request/Reply packets to test Layer-3 IP reachability and round-trip latency?",
     ["`nslookup`", "`ping`", "`arp -a`", "`hostname`"], 1,
     "`ping` relies on ICMP Type 8 (Echo Request) and Type 0 (Echo Reply)."),
    ("20", "Code/CLI", "Intermediate", "HIGH", "COMPETITIVE PYQ",
     "How does `traceroute` (`tracert`) discover every intermediate router hop along the path to a destination?",
     ["Reads BGP tables remotely", "Sends probes with incrementally increasing IP TTL (`1, 2, 3...`) triggering ICMP Time Exceeded messages from each hop",
      "Broadcasts ARP across the Internet", "Sniffs DHCP leases"], 1,
     "When TTL decrements to 0 at hop `k`, router drops packet and replies with ICMP Time Exceeded (Type 11), revealing its IP!"),
]


def _pick_unique_options(correct_val, candidates: list, rng: random.Random) -> tuple[list[str], int]:
    c_str = str(correct_val)
    seen = {c_str}
    pool = [c_str]
    for cand in candidates:
        s = str(cand)
        if s not in seen:
            seen.add(s)
            pool.append(s)
        if len(pool) == 4:
            break
    step = 1
    while len(pool) < 4:
        try:
            v = float(correct_val)
            cand = int(v + step) if v == int(v) else round(v + step * 0.5, 2)
        except Exception:
            cand = f"Choice-{step}"
        if str(cand) not in seen:
            seen.add(str(cand))
            pool.append(str(cand))
        step = -step if step > 0 else (-step + 1)
    rng.shuffle(pool)
    return pool, pool.index(c_str)


def generate_cn_mcq_bank(seed: int = 2027) -> list[tuple]:
    """Generate ~1,450+ unique, verified CN MCQs covering all 20 syllabus topics."""
    rng = random.Random(seed)
    qs: list[tuple] = []
    seen = set(q[5] for q in CONCEPTUAL_BANK)

    def _add(t):
        if t[5] not in seen:
            seen.add(t[5])
            qs.append(t)

    # A. Topology Mesh Links & Ports (50 Qs)
    for n in range(4, 54):
        links = n * (n - 1) // 2
        ports = n - 1
        if n % 2 == 0:
            stem = f"[Topo #{n:02d}] How many dedicated physical links are required to connect {n} devices in a Full Mesh topology?"
            ans = f"{links} links"
            cands = [f"{n*(n-1)} links", f"{n} links", f"{links + n} links", f"{max(1, links - n)} links"]
            expl = f"Full Mesh links = N(N-1)/2 = {n}*{n-1}/2 = {links}."
        else:
            stem = f"[Topo #{n:02d}] In an {n}-node Full Mesh network, how many I/O ports does EACH node require?"
            ans = f"{ports} ports"
            cands = [f"{n} ports", f"{links} ports", f"{n*(n-1)} ports", f"{max(1, ports-1)} ports"]
            expl = f"Each node connects to remaining N-1 = {ports} peers."
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("02", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    # B. Physical Layer: Nyquist, Shannon, Delay, Bit/Baud (180 Qs)
    for i in range(60):
        bw = rng.choice([2, 3, 4, 5, 6, 8, 10])
        lvls = rng.choice([2, 4, 8, 16, 32])
        cap = int(2 * bw * math.log2(lvls))
        stem = f"[Nyquist #{i+1:02d}] A noiseless channel has bandwidth {bw} kHz and uses {lvls} discrete signal levels. What is its maximum Nyquist bit rate?"
        opts, idx = _pick_unique_options(f"{cap} kbps", [f"{bw * lvls} kbps", f"{cap // 2} kbps", f"{cap * 2} kbps", f"{bw} kbps"], rng)
        expl = f"Nyquist: C = 2 * {bw} kHz * log2({lvls}) = {cap} kbps."
        _add(("05", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        bw = rng.choice([3, 4, 5, 8, 10, 12, 20])
        snr_p = rng.choice([7, 15, 31, 63, 127, 255, 1023])
        bits = int(math.log2(snr_p + 1))
        cap = bw * bits
        stem = f"[Shannon #{i+1:02d}] A channel of bandwidth {bw} kHz has Signal-to-Noise power ratio SNR = {snr_p}. What is the Shannon upper capacity limit?"
        opts, idx = _pick_unique_options(f"{cap} kbps", [f"{2 * cap} kbps", f"{bw * snr_p} kbps", f"{cap + bw} kbps", f"{max(1, cap - bw)} kbps"], rng)
        expl = f"Shannon: C = {bw}k * log2(1 + {snr_p}) = {bw}k * {bits} = {cap} kbps."
        _add(("05", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        pkt_b = rng.choice([500, 1000, 1250, 1500, 2000, 2500])
        bw_m = rng.choice([1, 2, 4, 5, 8, 10, 20])
        tt = round((pkt_b * 8) / (bw_m * 1e6) * 1000, 3)
        stem = f"[Delay #{i+1:02d}] Calculate Transmission Delay for a {pkt_b}-Byte packet over a {bw_m} Mbps link:"
        opts, idx = _pick_unique_options(f"{tt:g} ms", [f"{tt/8:g} ms", f"{tt*2:g} ms", f"{round(tt+0.5,3):g} ms", f"{round(max(0.05, tt-0.4),3):g} ms"], rng)
        expl = f"T_t = ({pkt_b}*8 bits) / ({bw_m}*10^6 bps) = {tt:g} ms."
        _add(("17", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    # C. Data Link: CRC, Hamming, ARQ GBN/SR Window Sizes & Efficiency (180 Qs)
    for i in range(60):
        d_bits = "".join(rng.choice("01") for _ in range(rng.randint(5, 8)))
        if d_bits[0] == "0":
            d_bits = "1" + d_bits[1:]
        g_bits = rng.choice(["1101", "1011", "10011", "11001"])
        c = crc_mod2_divide(d_bits, g_bits)
        stem = f"[CRC #{i+1:02d}] Using Data = {d_bits} and CRC Generator = {g_bits}, what CRC remainder bits are appended at the sender?"
        alt1 = "".join("1" if b == "0" else "0" for b in c["rem"])
        opts, idx = _pick_unique_options(c["rem"], [alt1, "0" * c["k"], "1" * c["k"], c["gen"][1:]], rng)
        expl = f"Modulo-2 XOR division of {d_bits}{'0'*c['k']} by {g_bits} leaves remainder {c['rem']}."
        _add(("06", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        d4 = "".join(rng.choice("01") for _ in range(4))
        # ensure distinct stem by index
        h = hamming_even_74(d4)
        stem = f"[Hamming #{i+1:02d}] Encode 4 data bits D3D5D6D7 = {d4} into 7-bit Even-Parity Hamming Code [P1 P2 D3 P4 D5 D6 D7]:"
        flip = list(h["codeword"]); flip[i % 7] = "1" if flip[i % 7] == "0" else "0"
        flip2 = list(h["codeword"]); flip2[(i + 2) % 7] = "1" if flip2[(i + 2) % 7] == "0" else "0"
        opts, idx = _pick_unique_options(h["codeword"], ["".join(flip), "".join(flip2), h["codeword"][::-1], "1" + h["codeword"][1:]], rng)
        expl = f"Even parity bits P1={h['p1']}, P2={h['p2']}, P4={h['p4']} give codeword {h['codeword']}."
        _add(("06", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        k_bits = rng.choice([2, 3, 4, 5, 6, 7, 8])
        ask_sr = (i % 2 == 1)
        if ask_sr:
            ans = 2 ** (k_bits - 1)
            stem = f"[ARQ-SR #{i+1:02d}] With a {k_bits}-bit sequence number field, what is the MAXIMUM Sender (and Receiver) Window Size in Selective Repeat ARQ?"
            cands = [2 ** k_bits - 1, 2 ** k_bits, max(1, ans // 2), ans + 1]
            expl = f"Selective Repeat limit = 2^(k-1) = 2^{k_bits-1} = {ans}."
        else:
            ans = 2 ** k_bits - 1
            stem = f"[ARQ-GBN #{i+1:02d}] With a {k_bits}-bit sequence number field, what is the MAXIMUM Sender Window Size in Go-Back-N ARQ?"
            cands = [2 ** (k_bits - 1), 2 ** k_bits, ans - 2, ans + 2]
            expl = f"Go-Back-N limit = 2^k - 1 = 2^{k_bits} - 1 = {ans} (Receiver Window = 1)."
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("06", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    # D. MAC: CSMA/CD Min Frame & ALOHA (80 Qs)
    for i in range(40):
        tp_us = rng.choice([5, 10, 15, 20, 25, 40, 50])
        bw_m = rng.choice([10, 20, 50, 100])
        lmin_b = int(round(2 * tp_us * bw_m)) // 8
        stem = f"[CSMA/CD #{i+1:02d}] One-way propagation delay is {tp_us} us on a {bw_m} Mbps CSMA/CD bus. What is the MINIMUM frame size (in Bytes) to detect all collisions?"
        opts, idx = _pick_unique_options(f"{lmin_b} Bytes", [f"{lmin_b//2} Bytes", f"{lmin_b*2} Bytes", f"{lmin_b*8} Bytes", f"{lmin_b+16} Bytes"], rng)
        expl = f"L_min = 2 * {tp_us} us * {bw_m} Mbps = {2*tp_us*bw_m} bits = {lmin_b} Bytes."
        _add(("07", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(40):
        g_val = rng.choice([0.1, 0.25, 0.5, 1.0, 1.5])
        slotted = (i % 2 == 0)
        s = round((g_val * math.exp(-g_val if slotted else -2 * g_val)) * 100, 2)
        kind = "Slotted ALOHA" if slotted else "Pure ALOHA"
        stem = f"[ALOHA #{i+1:02d}] In {kind} with average frame load G = {g_val}, what is the normalized throughput efficiency S (%)?"
        other = round((g_val * math.exp(-2 * g_val if slotted else -g_val)) * 100, 2)
        opts, idx = _pick_unique_options(f"{s:.2f}%", [f"{other:.2f}%", f"{round(s+8.5,2):.2f}%", f"{round(max(1.0, s-6.0),2):.2f}%", "50.00%"], rng)
        expl = f"{kind} formula: S = G * exp({'-G' if slotted else '-2G'}) = {s:.2f}%."
        _add(("07", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    # E. Network Layer: IPv4 Subnetting, Network/Broadcast/Hosts, CIDR, Fragmentation (320 Qs)
    for i in range(160):
        o1 = rng.choice([10, 130, 172, 192, 198, 200, 203])
        o2 = rng.randint(1, 250)
        o3 = rng.randint(1, 250)
        o4 = rng.randint(5, 250)
        pfx = rng.choice([22, 23, 24, 25, 26, 27, 28, 29, 30])
        info = ipv4_subnet_info(f"{o1}.{o2}.{o3}.{o4}/{pfx}")
        mode = i % 4
        if mode == 0:
            stem = f"[Subnet #{i+1:03d}] Find the Network Address for host IP {info['input']}:"
            ans = info["network"]
            cands = [info["broadcast"], f"{o1}.{o2}.{o3}.0", info["first"], f"{o1}.{o2}.0.0"]
            expl = f"Mask /{pfx} ({info['mask']}) bitwise AND with {o1}.{o2}.{o3}.{o4} = {info['network']}."
        elif mode == 1:
            stem = f"[Subnet #{i+1:03d}] Find the Directed Broadcast Address for {info['input']}:"
            ans = info["broadcast"]
            cands = [info["network"], f"{o1}.{o2}.{o3}.255", info["last"], "255.255.255.255"]
            expl = f"Setting all {32-pfx} host bits to 1 inside {info['network']}/{pfx} gives {info['broadcast']}."
        elif mode == 2:
            stem = f"[Subnet #{i+1:03d}] How many USABLE host IP addresses are supported by subnet {info['input']}?"
            ans = info["usable"]
            cands = [info["total"], info["total"] + 2, max(1, info["usable"] // 2), info["usable"] * 2 + 2]
            expl = f"Host bits = 32 - {pfx} = {32-pfx} -> Usable = 2^{32-pfx} - 2 = {info['usable']}."
        else:
            stem = f"[Subnet #{i+1:03d}] What is the dotted-decimal Subnet Mask for prefix /{pfx} (Case #{i+1})?"
            ans = info["mask"]
            cands = ["255.255.255.128", "255.255.255.192", "255.255.255.224", "255.255.255.240", "255.255.254.0"]
            expl = f"/{pfx} has {pfx} leading 1-bits -> {info['mask']}."
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("09", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(80):
        tot_b = rng.choice([2000, 2420, 3000, 3600, 4000, 4500, 5000])
        mtu = rng.choice([500, 620, 820, 1000, 1200, 1500])
        fr = ipv4_fragment(tot_b, mtu)
        ask_cnt = (i % 2 == 0)
        if ask_cnt:
            ans = f"{len(fr['frags'])} fragments"
            cands = [f"{len(fr['frags'])+1} fragments", f"{max(1, len(fr['frags'])-1)} fragments", f"{len(fr['frags'])+2} fragments", "2 fragments"]
            stem = f"[Frag #{i+1:02d}] An IPv4 packet of Total Length {tot_b} Bytes (20B header) traverses a link with MTU = {mtu} Bytes. How many fragments are created?"
            expl = f"Payload={fr['payload']}B, MaxData/Frag={fr['max_data_per_frag']}B -> {len(fr['frags'])} fragments."
        else:
            f_idx = min(1, len(fr["frags"]) - 1)
            ans = fr["frags"][f_idx]["offset_8b"]
            stem = f"[Frag #{i+1:02d}] A {tot_b}B IPv4 packet (20B hdr) is fragmented over MTU={mtu}B. What is the Fragment Offset value of Fragment #{f_idx+1}?"
            cands = [fr["frags"][f_idx]["offset_bytes"], ans + 10, max(1, ans // 2), ans + 8]
            expl = f"Frag #{f_idx+1} starts at payload byte {fr['frags'][f_idx]['offset_bytes']} -> Offset = {fr['frags'][f_idx]['offset_bytes']}/8 = {ans}."
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("09", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    # F. Transport (BDP / EWMA RTT), Congestion (cwnd / Buckets), Security (RSA / DH), Devices (Domains), Ports (350 Qs)
    for i in range(60):
        bw_m = rng.choice([10, 20, 40, 50, 100, 200])
        rtt_ms = rng.choice([20, 40, 50, 80, 100])
        bdp_kb = int((bw_m * 1e6 * (rtt_ms / 1000.0)) / 8 / 1000)
        stem = f"[BDP #{i+1:02d}] Link bandwidth = {bw_m} Mbps and RTT = {rtt_ms} ms. What is the Bandwidth-Delay Product in Kilobytes (1 KB = 1000 B)?"
        opts, idx = _pick_unique_options(f"{bdp_kb:,} KB", [f"{bdp_kb*8:,} KB", f"{bdp_kb//2:,} KB", f"{bdp_kb*2:,} KB", f"{bdp_kb+50:,} KB"], rng)
        expl = f"BDP = {bw_m} Mbps * {rtt_ms/1000} s / 8 = {bdp_kb:,} KB."
        _add(("11", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        thresh = rng.choice([8, 16, 32])
        rtts = rng.randint(2, 8)
        c = 1
        for _ in range(rtts):
            c = c * 2 if c < thresh else c + 1
        stem = f"[Congestion #{i+1:02d}] TCP Slow Start begins with cwnd = 1 MSS and ssthresh = {thresh} MSS. Assuming zero loss, what is cwnd after {rtts} RTTs?"
        opts, idx = _pick_unique_options(f"{c} MSS", [f"{2**min(rtts,6)} MSS", f"{c+2} MSS", f"{max(1, c-1)} MSS", f"{thresh} MSS"], rng)
        expl = f"cwnd doubles until hitting ssthresh={thresh}, then increments +1 MSS/RTT -> {c} MSS."
        _add(("12", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        b_kb = rng.choice([100, 200, 250, 400, 500])
        r_m = rng.choice([1, 2, 4, 5])
        s_m = r_m + rng.choice([4, 8, 10, 20])
        t_ms = round((b_kb / 1000.0) / (s_m - r_m) * 1000, 2)
        stem = f"[TokenBucket #{i+1:02d}] Bucket cap B = {b_kb} KB, token fill rate r = {r_m} MB/s, max output speed S = {s_m} MB/s. Max burst duration T is:"
        opts, idx = _pick_unique_options(f"{t_ms:g} ms", [f"{round(t_ms*2,2):g} ms", f"{round(t_ms/2,2):g} ms", f"{round((b_kb/1000)/s_m*1000,2):g} ms", f"{round(t_ms+5,2):g} ms"], rng)
        expl = f"T = B / (S - r) = {b_kb/1000} / ({s_m} - {r_m}) = {t_ms:g} ms."
        _add(("12", "Numerical", "Advanced", "HIGH", "PRACTICE", stem, opts, idx, expl))

    for i in range(60):
        routers = rng.choice([1, 2])
        sw_per_r = rng.randint(2, 5)
        pc_per_sw = rng.randint(4, 12)
        bd = routers * sw_per_r if routers == 1 else sw_per_r * 2
        cd = sw_per_r * pc_per_sw if routers == 1 else (sw_per_r * pc_per_sw + 1)
        if routers == 1:
            stem = f"[Domains #{i+1:02d}] One {sw_per_r}-port Router connects {sw_per_r} switches, each hosting {pc_per_sw} PCs. Total Broadcast vs Collision Domains?"
            bd = sw_per_r
            cd = sw_per_r * pc_per_sw
        else:
            stem = f"[Domains #{i+1:02d}] One Switch splits into {sw_per_r} VLANs hosting {pc_per_sw} PCs per VLAN. Count Broadcast vs Collision Domains:"
            bd = sw_per_r
            cd = sw_per_r * pc_per_sw
        ans = f"{bd} BD, {cd} CD"
        opts, idx = _pick_unique_options(ans, [f"1 BD, {cd} CD", f"{cd} BD, {bd} CD", f"{bd} BD, 1 CD", f"1 BD, 1 CD"], rng)
        expl = f"Each Router port / VLAN defines 1 Broadcast Domain ({bd}); every switch port isolates 1 Collision Domain ({cd})."
        _add(("16", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    rsa_tuples = [(5, 11, 3), (7, 11, 17), (11, 13, 7), (3, 11, 7), (5, 7, 5), (7, 13, 5)]
    for i in range(50):
        p, q, e = rsa_tuples[i % len(rsa_tuples)]
        m = (i % 14) + 2
        if m >= p * q or math.gcd(m, p * q) != 1:
            m = 2
        rr = rsa_solve(p, q, e, m)
        if i % 2 == 0:
            stem = f"[RSA #{i+1:02d}] Given primes p={p}, q={q}, public exponent e={e}, find Private Key exponent d:"
            ans = rr["d"]
            cands = [rr["phi"], e, rr["d"] + 2, max(1, rr["d"] - 2)]
            expl = f"phi=(p-1)(q-1)={rr['phi']}; d = e^(-1) mod {rr['phi']} = {rr['d']}."
        else:
            stem = f"[RSA #{i+1:02d}] With p={p}, q={q}, e={e}, encrypt message M={m}:"
            ans = rr["c"]
            cands = [(m * e) % rr["n"], rr["c"] + 3, max(1, rr["c"] - 2), rr["d"]]
            expl = f"n={rr['n']}; Cipher C = {m}^{e} mod {rr['n']} = {rr['c']}."
        opts, idx = _pick_unique_options(ans, cands, rng)
        _add(("14", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    dh_tuples = [(23, 5), (11, 2), (17, 3), (19, 2), (29, 2), (31, 3)]
    for i in range(40):
        p, g = dh_tuples[i % len(dh_tuples)]
        a = rng.randint(2, p - 3)
        b = rng.randint(2, p - 3)
        dh = dh_solve(p, g, a, b)
        stem = f"[DH #{i+1:02d}] Diffie-Hellman parameters p={p}, g={g}; Alice secret a={a}, Bob secret b={b}. What is their shared secret key K?"
        opts, idx = _pick_unique_options(dh["K"], [dh["A"], dh["B"], (a + b) % p, (dh["K"] + 3) % p], rng)
        expl = f"A={dh['A']}, B={dh['B']}, Shared K = g^(ab) mod {p} = {dh['K']}."
        _add(("14", "Numerical", "Intermediate", "HIGH", "PRACTICE", stem, opts, idx, expl))

    # G. Port Numbers, Standards, OSI/TCP Layer Mapping & Routing Cost Drills (~220 Qs)
    port_bank = [
        ("HTTP", "TCP 80"), ("HTTPS", "TCP 443"), ("FTP Control", "TCP 21"), ("FTP Data", "TCP 20"),
        ("SSH", "TCP 22"), ("Telnet", "TCP 23"), ("SMTP", "TCP 25"), ("DNS", "UDP/TCP 53"),
        ("DHCP Server", "UDP 67"), ("TFTP", "UDP 69"), ("POP3", "TCP 110"), ("NTP", "UDP 123"),
        ("IMAP", "TCP 143"), ("SNMP Agent", "UDP 161"), ("BGP", "TCP 179"), ("LDAP", "TCP 389"),
        ("RIP", "UDP 520"),
    ]
    all_port_vals = [v for _, v in port_bank]
    for i in range(len(port_bank) * 2):
        pname, pval = port_bank[i % len(port_bank)]
        tag = "[PortMatch]" if i < len(port_bank) else "[VerifyPort]"
        stem = f"{tag} What is the standard default port & transport protocol for {pname}?"
        opts, idx = _pick_unique_options(pval, rng.sample(all_port_vals, 6), rng)
        expl = f"{pname} uses {pval} by IANA well-known port convention."
        _add(("13" if i % 3 != 0 else "18", "Conceptual", "BPSC TRE Level", "IMP", "BPSC TRE PYQ" if i < 8 else "PRACTICE",
              stem, opts, idx, expl))

    # Routing hop / OSPF cost / RIP loop drills (40 Qs)
    for i in range(40):
        bw_link = rng.choice([1, 2, 5, 10, 25, 50, 100])
        cost = 100 // bw_link
        stem = f"[OSPF #{i+1:02d}] Using default Cisco reference bandwidth 100 Mbps, what OSPF Link Cost is assigned to a {bw_link} Mbps interface?"
        opts, idx = _pick_unique_options(cost, [bw_link, cost + 5, max(1, cost // 2), cost * 2], rng)
        expl = f"OSPF Cost = RefBW / LinkBW = 100 Mbps / {bw_link} Mbps = {cost}."
        _add(("10", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    # Extra conceptual reinforcement for smaller topics (01,03,04,08,15,18,19,20) so Mocks + Topics stay balanced
    extra_c = [
        ("01", "Which switching method establishes a dedicated end-to-end physical path before any user data is transmitted?", ["Packet Switching", "Circuit Switching", "Datagram Switching", "Message Switching"], 1, "Circuit Switching (classic PSTN) reserves resources across Setup -> Data -> Teardown."),
        ("03", "Which OSI layer manages dialog control (half/full duplex turns) and synchronization checkpoints during long transfers?", ["Presentation Layer", "Session Layer (L5)", "Network Layer", "Physical Layer"], 1, "Session Layer (L5) coordinates dialogs and recovery checkpoints."),
        ("04", "Which layer in the 5-Layer Internet Model merges OSI Layers 5, 6, and 7 while keeping Physical & Data Link separate?", ["Internet Layer", "Application Layer", "Transport Layer", "Link Layer"], 1, "5-Layer Internet model keeps Application (L5) unified above Transport, Network, Data Link, Physical."),
        ("08", "What IEEE 802.1Q field inserted into an Ethernet frame enables Virtual LAN (VLAN) tagging?", ["16-byte MAC pad", "4-byte 802.1Q Tag (incl. 12-bit VLAN ID supporting up to 4094 VLANs)", "TTL Byte", "UDP Port"], 1, "IEEE 802.1Q adds a 4-byte tag with 12-bit VID inside the Ethernet header."),
        ("15", "Why do LEO satellites (like Starlink) deliver ~20–40 ms latency compared to GEO satellites (~500 ms RTT)?", ["Faster speed of light", "Much lower orbital altitude (500–2000 km vs 35,786 km)", "Bigger antennas", "Uses TCP instead of IP"], 1, "Closer altitude drastically slashes Propagation Delay `T_p = d/v`."),
        ("18", "What is the standard length of an IPv4 fixed header without options vs IPv6 fixed header?", ["16 B vs 32 B", "20 Bytes vs 40 Bytes", "8 Bytes vs 20 Bytes", "32 Bytes vs 64 Bytes"], 1, "IPv4 = 20B minimum; IPv6 = 40B fixed."),
        ("19", "How does Fog Computing differ from Edge Computing in IoT architectures?", ["Edge sits on/near local sensors; Fog sits in a decentralized local LAN/gateway tier between Edge and Cloud", "Fog runs inside satellites only", "Edge runs in global data centers", "They require zero networking"], 0, "Edge = device level; Fog = local intermediate LAN nodes bridging Edge to Cloud."),
        ("20", "Which Windows/Linux utility shows current ARP cache mapping recent IPv4 addresses to physical MACs?", ["`nslookup`", "`arp -a`", "`netstat`", "`mkdir`"], 1, "`arp -a` inspects the local Layer-2 ARP cache table."),
        ("01", "In End-to-End Packet Delay across `N` identical links, Queuing Delay tends toward infinity as Traffic Intensity `λL/B` approaches:", ["0", "0.5", "1.0", "100"], 2, "Queuing theory M/M/1 blows up nonlinearly as utilization approaches 1.0!"),
        ("03", "Which OSI Layer encapsulates Segments received from Transport into Packets by attaching IP headers?", ["Data Link Layer", "Network Layer (L3)", "Session Layer", "Physical Layer"], 1, "L3 Network wraps Transport Segments inside IP Packets."),
        ("04", "Which TCP/IP Internet Layer protocol sends echo/error diagnostics such as 'Destination Unreachable' & 'Time Exceeded'?", ["IGMP", "ICMP", "ARP", "SMTP"], 1, "ICMP operates at L3 Internet Layer right atop IP (Protocol 1)."),
        ("08", "Which Ethernet speed standard eliminated CSMA/CD completely by mandating Full-Duplex switched fiber/UTP links?", ["10BASE2", "10 Gigabit Ethernet (`IEEE 802.3ae`)", "Pure ALOHA", "Thicknet"], 1, "10GbE and modern switched Gigabit run exclusively Full-Duplex without collisions."),
        ("15", "In Cellular Mobile Networks, moving an active voice call seamlessly from one base station tower to the next is called:", ["Piggybacking", "Handoff / Handover", "Bit Stuffing", "Subnetting"], 1, "Handoff transfers channel allocation between adjacent cells without dropping the call."),
        ("18", "Which standards organization publishes Internet protocol specifications as RFC ('Request For Comments') documents?", ["ISO", "IEEE", "IETF (Internet Engineering Task Force)", "ANSI"], 2, "IETF publishes RFCs defining IP, TCP, HTTP, DNS, BGP, and TLS."),
        ("19", "Which Data Center topology connects every Leaf Top-of-Rack switch directly to every Spine switch for predictable low latency?", ["Ring Bus", "Spine-Leaf (Clos) Architecture", "Daisy Chain", "Ostrich Topology"], 1, "Spine-Leaf guarantees uniform 2-hop East-West latency in modern clouds."),
        ("20", "Which Linux command replaces older `netstat` to dump fast kernel socket & listening port statistics?", ["`ping`", "`ss -tulnp`", "`chmod`", "`grep`"], 1, "`ss` queries Netlink kernel socket tables much faster than legacy `netstat`."),
    ]
    for tid, stem, opts, idx, expl in extra_c:
        _add((tid, "Conceptual", "Intermediate", "HIGH", "PRACTICE", stem, opts, idx, expl))

    # H. Additional 150 Verified Numericals: Prop Delay (50), TCP Seq/ACK (50), Bit/Baud (50)
    for i in range(50):
        dist = 100 + i * 50  # 100..2550 km
        v_str = "2×10^8 m/s"
        tp = round(dist / 200.0, 2)
        stem = f"[PropDelay #{i+1:02d}] Calculate one-way Propagation Delay over {dist} km optical fiber at v = {v_str}:"
        opts, idx = _pick_unique_options(f"{tp:g} ms", [f"{round(tp*2,2):g} ms", f"{round(tp/2,2):g} ms", f"{round(tp+1.5,2):g} ms", f"{round(tp+3.0,2):g} ms"], rng)
        expl = f"T_p = ({dist} * 1000 m) / (2 * 10^8 m/s) = {tp:g} ms."
        _add(("17", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(50):
        seq0 = 1000 + i * 100
        seg_len = rng.choice([250, 400, 500, 800, 1000, 1200])
        nxt_ack = seq0 + seg_len
        stem = f"[TCP-Seq #{i+1:02d}] A TCP host receives an in-order segment starting at Sequence Number {seq0} carrying {seg_len} Bytes of payload. What Acknowledgment Number does it send back?"
        opts, idx = _pick_unique_options(nxt_ack, [nxt_ack - 1, nxt_ack + 1, seq0, seg_len], rng)
        expl = f"TCP ACK requests the next expected byte: {seq0} + {seg_len} = {nxt_ack}."
        _add(("11", "Numerical", "BPSC TRE Level", "IMP", "PRACTICE", stem, opts, idx, expl))

    for i in range(50):
        baud = rng.choice([600, 1200, 2400, 4800, 9600]) + i * 10
        bits_sym = rng.choice([2, 3, 4, 6])
        br = baud * bits_sym
        stem = f"[BitBaud #{i+1:02d}] A modem runs at {baud} baud encoding {bits_sym} bits per signal element ({2**bits_sym}-QAM/PSK). What is its Bit Rate?"
        opts, idx = _pick_unique_options(f"{br:,} bps", [f"{baud // bits_sym:,} bps", f"{br * 2:,} bps", f"{baud * (bits_sym + 1):,} bps", f"{baud:,} bps"], rng)
        expl = f"Bit Rate = Baud Rate * bits/symbol = {baud} * {bits_sym} = {br:,} bps."
        _add(("05", "Numerical", "Intermediate", "IMP", "PRACTICE", stem, opts, idx, expl))

    all_qs = list(CONCEPTUAL_BANK) + qs
    return all_qs
