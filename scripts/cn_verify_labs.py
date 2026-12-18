"""Verify Computer Networks (SECE2240) math, subnetting, CRC, Hamming & routing computations."""
import ipaddress
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEMP_DIR = os.path.join(ROOT, "temp")


def verify_crc():
    data = "1101011011"
    poly = "10011"
    padded = list(int(b) for b in data + "0" * (len(poly) - 1))
    div = [int(b) for b in poly]
    for i in range(len(data)):
        if padded[i] == 1:
            for j in range(len(div)):
                padded[i + j] ^= div[j]
    rem = "".join(str(b) for b in padded[len(data):])
    return f"Data={data}, Poly={poly} (x^4+x+1)\nCRC Remainder={rem} | Sent={data}{rem}"


def verify_hamming():
    # Encode 4 data bits d3,d5,d6,d7 = 1,0,1,1 into 7-bit even-parity Hamming(7,4)
    d3, d5, d6, d7 = 1, 0, 1, 1
    p1 = d3 ^ d5 ^ d7
    p2 = d3 ^ d6 ^ d7
    p4 = d5 ^ d6 ^ d7
    code = [p1, p2, d3, p4, d5, d6, d7]
    # Flip bit position 6 (index 5) -> verify syndrome detects 6!
    rx = list(code); rx[5] ^= 1
    c1 = rx[0] ^ rx[2] ^ rx[4] ^ rx[6]
    c2 = rx[1] ^ rx[2] ^ rx[5] ^ rx[6]
    c4 = rx[3] ^ rx[4] ^ rx[5] ^ rx[6]
    err_pos = c4 * 4 + c2 * 2 + c1
    return (
        f"Data(1011) -> Hamming(7,4): {''.join(map(str, code))} (p1={p1},p2={p2},p4={p4})\n"
        f"Flip bit 6 -> Syndrome ({c4}{c2}{c1}) = Pos {err_pos} detected & fixed!"
    )


def verify_subnetting():
    net = ipaddress.ip_network("192.168.10.0/24")
    subs = list(net.subnets(prefixlen_diff=2))  # /26 -> 4 subnets of 62 usable hosts
    lines = []
    for idx, s in enumerate(subs, 1):
        hosts = list(s.hosts())
        lines.append(f"Sub{idx}: {s} | Range {hosts[0]}..{hosts[-1]} (Bcast {s.broadcast_address})")
    return f"Mask: {subs[0].netmask} (62 usable hosts/subnet)\n" + "\n".join(lines[:3])


def verify_ipv6_compression():
    addr = ipaddress.IPv6Address("2001:0db8:0000:0000:0000:ff00:0042:8329")
    return f"Full: 2001:0db8:0000:0000:0000:ff00:0042:8329\nCompressed (RFC 5952): {addr.compressed}"


def verify_dijkstra_ospf():
    import heapq
    g = {
        "R1": [("R2", 2), ("R3", 5)],
        "R2": [("R1", 2), ("R3", 1), ("R4", 7)],
        "R3": [("R1", 5), ("R2", 1), ("R4", 3)],
        "R4": [("R2", 7), ("R3", 3)],
    }
    dist = {k: 999 for k in g}; dist["R1"] = 0
    prev = {}
    pq = [(0, "R1")]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
        for v, w in g[u]:
            if d + w < dist[v]:
                dist[v] = d + w; prev[v] = u
                heapq.heappush(pq, (dist[v], v))
    path = []; cur = "R4"
    while cur:
        path.append(cur); cur = prev.get(cur)
    return f"OSPF Shortest Path R1->R4: {' -> '.join(reversed(path))} (Cost={dist['R4']})\nAll Costs from R1: {dist}"


def verify_aloha_and_tcp():
    import math
    g = 0.5
    p_pure = g * math.exp(-2 * g) * 100
    p_slot = 1.0 * math.exp(-1.0) * 100
    return (
        f"Pure ALOHA Max Eff (G=0.5): {p_pure:.2f}% | Slotted ALOHA (G=1.0): {p_slot:.2f}%\n"
        f"TCP Window 65535B, RTT=40ms -> Max Throughput = {65535*8/(0.04*1e6):.2f} Mbps"
    )


if __name__ == "__main__":
    os.makedirs(TEMP_DIR, exist_ok=True)
    out = {
        "crc": verify_crc(),
        "hamming": verify_hamming(),
        "subnet": verify_subnetting(),
        "ipv6": verify_ipv6_compression(),
        "ospf": verify_dijkstra_ospf(),
        "aloha_tcp": verify_aloha_and_tcp(),
    }
    with open(os.path.join(TEMP_DIR, "cn_verified_outputs.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))
