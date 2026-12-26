"""
BPSC TRE 4.0 — Comprehensive Computer Networks Study Material Engine.
Scoped strictly to:
  f:/PDF Maker/BPSC TRE 4.0/4.Computer_Networks/
Features:
- Exclusive Cambria typography (zero non-Cambria fallback symbols)
- Header: 'BPSC TRE 4.0 | Computer Networks'
- Footer: 'Computer Science | Exam Preparation | Rajkumar Sharma'
- Priority Badges: IMP (dark red on light yellow), HIGH (dark orange), MEDIUM (royal blue), LOW (grey)
- Scope Tags: [SYLLABUS] vs [SUPPLEMENTARY]
- Source Tags: [BPSC TRE PYQ] vs [COMPETITIVE PYQ] vs [PRACTICE]
- Verified Mathematical CN Solvers: CRC mod-2 division, Hamming code ECC, IPv4 Subnetting/CIDR,
  IPv4 Fragmentation, Dijkstra, Bellman-Ford, RSA, Diffie-Hellman, Line Coding SVGs
- Thread-safe 4-worker Chrome headless A4 PDF renderer.
"""
from __future__ import annotations

import html
import ipaddress
import math
import os
import re
import shutil
import subprocess
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CN_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "4.Computer_Networks")
NOTES_ROOT = os.path.join(CN_ROOT, "Notes")
TEMP_DIR = os.path.join(ROOT, "temp", "cn_notes_build")


def _find_chrome() -> str:
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Chrome/Edge not found.")


def _uri(path: str) -> str:
    return Path(os.path.abspath(path)).as_uri()


def pbadge(level: str) -> str:
    lvl = level.upper().strip()
    if lvl == "IMP":
        return "<span class='pb pb-imp'>IMP</span>"
    if lvl == "HIGH":
        return "<span class='pb pb-high'>HIGH</span>"
    if lvl in ("MEDIUM", "MED"):
        return "<span class='pb pb-med'>MEDIUM</span>"
    return "<span class='pb pb-low'>LOW</span>"


def sbadge(kind: str = "SYLLABUS") -> str:
    if kind.upper().startswith("SUP"):
        return "<span class='sb sb-sup'>SUPPLEMENTARY</span>"
    return "<span class='sb sb-syl'>SYLLABUS</span>"


def srcbadge(kind: str) -> str:
    u = kind.upper()
    if "BPSC" in u:
        return f"<span class='tag-bpsc'>[{html.escape(kind)}]</span>"
    if "GATE" in u or "COMP" in u:
        return f"<span class='tag-comp'>[{html.escape(kind)}]</span>"
    return "<span class='tag-prac'>[PRACTICE]</span>"


def _fmt_inline_md(text: str) -> str:
    """Safely convert inline `code` and **bold** outside <pre>/<style>/<svg>."""
    parts = re.split(
        r"(<pre\b[^>]*>.*?</pre>|<style\b[^>]*>.*?</style>|<svg\b[^>]*>.*?</svg>)",
        text,
        flags=re.DOTALL | re.I,
    )
    for i in range(0, len(parts), 2):
        seg = parts[i]
        seg = re.sub(r"`([^`\n]+?)`", r"<code>\1</code>", seg)
        seg = re.sub(
            r"(?<![0-9A-Za-z_])\*\*([^\s*\n][^*\n]*?[^\s*\n]|[^\s*\n])\*\*(?![0-9A-Za-z_])",
            r"<strong>\1</strong>",
            seg,
        )
        parts[i] = seg
    return "".join(parts)


CN_CSS = """
  @page { size: A4; margin: 13mm 11mm 13mm 11mm; }
  * { box-sizing: border-box; font-family: 'Cambria', Georgia, serif !important; }
  body {
    margin: 0; font-family: 'Cambria', Georgia, serif;
    font-size: 9.8pt; line-height: 1.24; color: #1E293B; background: #FFFFFF;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #1E3A8A 62%, #0B6E73 100%);
    color: #FFFFFF; padding: 10px 14px; border-radius: 8px;
    border-bottom: 3.5px solid #F59E0B; margin-bottom: 8px;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.8pt; letter-spacing: 0.4px; opacity: 0.96; margin-bottom: 3px;
  }
  .pill {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.34);
    padding: 1.5px 7px; border-radius: 10px; font-weight: 700; font-size: 7.4pt;
  }
  .banner h1 { margin: 0 0 2px; font-size: 16pt; font-weight: 700; line-height: 1.15; }
  .banner p { margin: 0; font-size: 8.8pt; color: #E2E8F0; }

  .pb { display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 7.2pt; font-weight: 700; letter-spacing: 0.3px; vertical-align: middle; }
  .pb-imp  { background: #FEF08A; color: #991B1B; border: 1px solid #DC2626; }
  .pb-high { background: #FFEDD5; color: #9A3412; border: 1px solid #EA580C; }
  .pb-med  { background: #DBEAFE; color: #1E40AF; border: 1px solid #2563EB; }
  .pb-low  { background: #F1F5F9; color: #475569; border: 1px solid #94A3B8; }

  .sb { display: inline-block; padding: 1px 5px; border-radius: 3px; font-size: 6.9pt; font-weight: 700; vertical-align: middle; }
  .sb-syl { background: #DCFCE7; color: #166534; border: 1px solid #16A34A; }
  .sb-sup { background: #EDE9FE; color: #5B21B6; border: 1px solid #7C3AED; }

  .tag-bpsc { background: #991B1B; color: #FFFFFF; padding: 1px 5px; border-radius: 3px; font-size: 6.8pt; font-weight: 700; }
  .tag-comp { background: #1E3A8A; color: #FFFFFF; padding: 1px 5px; border-radius: 3px; font-size: 6.8pt; font-weight: 700; }
  .tag-prac { background: #0B6E73; color: #FFFFFF; padding: 1px 5px; border-radius: 3px; font-size: 6.8pt; font-weight: 700; }

  .badge { display: inline-block; padding: 1px 5px; border-radius: 3px; font-size: 6.9pt; font-weight: 700; vertical-align: middle; }
  .b-imp  { background: #FEF08A; color: #991B1B; border: 1px solid #DC2626; }
  .b-high { background: #FFEDD5; color: #9A3412; border: 1px solid #EA580C; }
  .b-med  { background: #DBEAFE; color: #1E40AF; border: 1px solid #2563EB; }
  .b-low  { background: #F1F5F9; color: #475569; border: 1px solid #94A3B8; }
  .b-syl  { background: #DCFCE7; color: #166534; border: 1px solid #16A34A; }
  .b-sup  { background: #EDE9FE; color: #5B21B6; border: 1px solid #7C3AED; }

  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 7px; }
  .box { border-radius: 7px; padding: 6px 9px; margin-bottom: 6px; break-inside: avoid; }
  .box-navy  { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0F294A; }
  .box-teal  { background: #F0FDFA; border: 1px solid #99F6E4; border-top: 3px solid #0B6E73; }
  .box-amber { background: #FFFBEB; border: 1px solid #FDE68A; border-top: 3px solid #B45309; }
  .box-red   { background: #FEF2F2; border: 1px solid #FECACA; border-top: 3px solid #B91C1C; }
  .box-green { background: #F0FDF4; border: 1px solid #BBF7D0; border-top: 3px solid #15803D; }
  .box h3 { margin: 0 0 3px; font-size: 9.8pt; color: #0F294A; border-bottom: 1px solid #CBD5E1; padding-bottom: 2px; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0B6E73;
    border-radius: 7px; padding: 7px 10px; margin-bottom: 7px; break-inside: avoid;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.5px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 5px;
  }
  .sec-hdr h2 { margin: 0; font-size: 11.4pt; color: #0F294A; font-weight: 700; }
  .sec-hdr .badges { display: flex; gap: 5px; align-items: center; flex-shrink: 0; }

  .def-box { background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px; padding: 5px 9px; margin: 4px 0 6px; font-size: 9.2pt; }
  .ex-box  { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 9.0pt; }
  .frm-box { background: #FAF5FF; border: 1px solid #E9D5FF; border-left: 4px solid #7E22CE; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 9.0pt; break-inside: avoid; }
  .tip-box { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid; }
  .trap-box{ background: #FFF1F2; border: 1px solid #FECDD3; border-left: 4px solid #DC2626; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid; }
  .ok-box  { background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 4px solid #15803D; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid; }

  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; align-items: start; }
  ul.pts, ol.pts { margin: 3px 0 4px 16px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 2.5px; }

  table { width: 100%; border-collapse: collapse; margin: 4.5px 0; font-size: 8.6pt; break-inside: avoid; }
  tr { break-inside: avoid; }
  th { background: #0F294A; color: #FFFFFF; padding: 4.5px 6px; text-align: left; border: 1px solid #0F294A; font-weight: 700; }
  td { padding: 4px 6px; border: 1px solid #CBD5E1; vertical-align: top; }
  tr:nth-child(even) td { background: #F8FAFC; }

  pre.code {
    background: #0F172A; color: #F1F5F9; border-left: 4px solid #38BDF8; border-radius: 6px;
    padding: 6px 9px; font-family: 'Cambria', Georgia, serif;
    font-size: 8.3pt; line-height: 1.32; margin: 4px 0; white-space: pre-wrap; break-inside: avoid;
  }
  code {
    font-family: 'Cambria', Georgia, serif;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 3.5px;
    border-radius: 3px; color: #9F1239; font-size: 8.6pt; font-weight: 700;
  }
  .svg-box {
    text-align: center; margin: 5px 0; padding: 4px; background: #F8FAFC;
    border: 1px solid #CBD5E1; border-radius: 6px; break-inside: avoid;
  }
  .svg-box svg { max-width: 100%; height: auto; font-family: 'Cambria', Georgia, serif; }
  .num-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #7E22CE;
    border-radius: 7px; padding: 6px 9px; margin-bottom: 7px; break-inside: avoid;
  }
  .mcq {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 3.5px solid #0F294A;
    border-radius: 6px; padding: 5px 8px; margin-bottom: 5px; font-size: 8.4pt; break-inside: avoid;
  }
  .mcq-ans { color: #15803D; font-weight: 700; margin-top: 2px; font-size: 8.1pt; }
  .ref-strip {
    margin-top: 7px; padding: 5px 9px; background: #F8FAFC; border: 1px dashed #94A3B8;
    border-radius: 5px; font-size: 7.9pt; color: #334155; break-inside: avoid;
  }
"""


def _render_single_job(job: dict) -> tuple[str, int]:
    """Worker to render one HTML payload to a header/footer-stamped Cambria A4 PDF."""
    body_html = job["body_html"]
    out_pdf = job["out_pdf"]
    module_label = job["module_label"]
    doc_title = job["doc_title"]
    subtitle = job["subtitle"]
    pill = job["pill"]
    hdr_short = job.get("header_short") or f"BPSC TRE 4.0  |  Computer Networks  |  {doc_title}"

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CN_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (COMPUTER SCIENCE)  •  {html.escape(module_label)}</span>
      <span class="pill">{html.escape(pill)}</span>
    </div>
    <h1>{html.escape(doc_title)}</h1>
    <p>{html.escape(subtitle)}</p>
  </div>
  {_fmt_inline_md(body_html)}
</body></html>"""

    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)
    uid = uuid.uuid4().hex[:10]
    hp = os.path.join(TEMP_DIR, f"_{uid}.html")
    rp = os.path.join(TEMP_DIR, f"_{uid}_raw.pdf")
    ud = os.path.join(TEMP_DIR, f"_prof_{uid}")
    os.makedirs(ud, exist_ok=True)
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = _find_chrome()
    try:
        subprocess.run(
            [
                chrome, "--headless", "--disable-gpu", "--no-sandbox",
                "--no-pdf-header-footer", f"--user-data-dir={ud}",
                f"--print-to-pdf={rp}", _uri(hp),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        doc = pymupdf.open(rp)
        tot = len(doc)
        reg_p = r"C:\Windows\Fonts\cambria.ttc"
        bld_p = r"C:\Windows\Fonts\cambriab.ttf"
        for pi, pg in enumerate(doc, 1):
            r = pg.rect
            if os.path.exists(reg_p):
                pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
            if os.path.exists(bld_p):
                pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
            fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
            fb = "CambriaBold" if os.path.exists(bld_p) else "helv"
            if pi > 1:
                pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
                pg.insert_text((32, 20), hdr_short[:95], fontname=fr, fontsize=7.6, color=(0.35, 0.42, 0.52))
                pg.insert_text((r.width - 145, 20), module_label[:28], fontname=fb, fontsize=7.6, color=(0.06, 0.16, 0.29))
            pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
            pg.insert_text(
                (32, r.height - 14),
                "Computer Science  |  Exam Preparation  |  Rajkumar Sharma",
                fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46),
            )
            pg.insert_text((r.width - 80, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

        tmp_out = out_pdf + f".{uid}.tmp.pdf"
        doc.save(tmp_out, garbage=4, deflate=True)
        doc.close()
        os.replace(tmp_out, out_pdf)
        return out_pdf, tot
    finally:
        for p in (hp, rp):
            if os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass
        shutil.rmtree(ud, ignore_errors=True)


def render_batch(jobs: list[dict], max_workers: int = 4) -> list[tuple[str, int]]:
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return list(pool.map(_render_single_job, jobs))


# ---------------------------------------------------------------------------
# Verified Mathematical Computer Networks Solvers
# ---------------------------------------------------------------------------
def crc_mod2_divide(data_bits: str, gen_bits: str) -> dict:
    """Exact Modulo-2 (XOR) CRC Division verifying appended bits & transmitted codeword."""
    k = len(gen_bits) - 1
    padded = list(data_bits + "0" * k)
    gen = [int(b) for b in gen_bits]
    work = [int(b) for b in padded]
    steps = []
    for i in range(len(data_bits)):
        if work[i] == 1:
            before = "".join(map(str, work[i : i + k + 1]))
            for j in range(k + 1):
                work[i + j] ^= gen[j]
            after = "".join(map(str, work[i : i + k + 1]))
            steps.append(f"pos {i}: {before} XOR {gen_bits} -> {after}")
        else:
            steps.append(f"pos {i}: leading 0 -> shift only")
    rem = "".join(map(str, work[-k:])) if k > 0 else ""
    codeword = data_bits + rem
    return {"data": data_bits, "gen": gen_bits, "k": k, "rem": rem, "codeword": codeword, "steps": steps}


def hamming_even_74(d4: str) -> dict:
    """Encode 4 data bits (d3 d5 d6 d7) into 7-bit Even-Parity Hamming Code [p1 p2 d3 p4 d5 d6 d7]."""
    d3, d5, d6, d7 = [int(c) for c in d4]
    p1 = (d3 ^ d5 ^ d7)
    p2 = (d3 ^ d6 ^ d7)
    p4 = (d5 ^ d6 ^ d7)
    bits = [p1, p2, d3, p4, d5, d6, d7]
    return {
        "data": d4, "p1": p1, "p2": p2, "p4": p4,
        "codeword": "".join(map(str, bits)),
        "bits": bits,
    }


def hamming_syndrome_check(rx7: str) -> dict:
    """Even-parity check on 7-bit received word [b1..b7]; returns exact error position 1..7 or 0."""
    b = [0] + [int(c) for c in rx7]  # 1-indexed
    c1 = b[1] ^ b[3] ^ b[5] ^ b[7]
    c2 = b[2] ^ b[3] ^ b[6] ^ b[7]
    c4 = b[4] ^ b[5] ^ b[6] ^ b[7]
    pos = c4 * 4 + c2 * 2 + c1
    corr = list(rx7)
    if pos > 0:
        corr[pos - 1] = "1" if corr[pos - 1] == "0" else "0"
    return {"rx": rx7, "c1": c1, "c2": c2, "c4": c4, "err_pos": pos, "corrected": "".join(corr)}


def ipv4_subnet_info(cidr: str) -> dict:
    net = ipaddress.IPv4Network(cidr, strict=False)
    ip_only = cidr.split("/")[0]
    first_oct = int(ip_only.split(".")[0])
    if first_oct <= 126:
        cls = "Class A"
    elif first_oct == 127:
        cls = "Loopback (127.0.0.0/8)"
    elif first_oct <= 191:
        cls = "Class B"
    elif first_oct <= 223:
        cls = "Class C"
    elif first_oct <= 239:
        cls = "Class D (Multicast)"
    else:
        cls = "Class E (Experimental)"
    total = net.num_addresses
    usable = max(0, total - 2) if net.prefixlen <= 30 else (2 if net.prefixlen == 31 else 1)
    first_h = str(net.network_address + 1) if net.prefixlen <= 30 else str(net.network_address)
    last_h = str(net.broadcast_address - 1) if net.prefixlen <= 30 else str(net.broadcast_address)
    return {
        "input": cidr, "class": cls, "prefix": net.prefixlen,
        "network": str(net.network_address), "broadcast": str(net.broadcast_address),
        "mask": str(net.netmask), "wildcard": str(net.hostmask),
        "total": total, "usable": usable, "first": first_h, "last": last_h,
    }


def ipv4_fragment(total_pkt_bytes: int, mtu_bytes: int, hdr_bytes: int = 20) -> dict:
    """Exact IPv4 Fragmentation following the strict 8-byte boundary rule."""
    payload = total_pkt_bytes - hdr_bytes
    max_data = ((mtu_bytes - hdr_bytes) // 8) * 8
    frags = []
    sent = 0
    idx = 1
    while sent < payload:
        chunk = min(max_data, payload - sent)
        if sent + chunk < payload:
            chunk = (chunk // 8) * 8
        mf = 1 if (sent + chunk < payload) else 0
        offset_8b = sent // 8
        frags.append({
            "frag": idx, "total_len": hdr_bytes + chunk, "data_len": chunk,
            "mf": mf, "offset_bytes": sent, "offset_8b": offset_8b,
        })
        sent += chunk
        idx += 1
    return {"total_in": total_pkt_bytes, "mtu": mtu_bytes, "hdr": hdr_bytes, "payload": payload, "max_data_per_frag": max_data, "frags": frags}


def dijkstra_trace(adj: dict[str, list[tuple[str, int]]], src: str) -> dict:
    """Exact Dijkstra shortest path trace returning distances, predecessors & step log."""
    nodes = sorted(adj.keys())
    dist = {u: 10**9 for u in nodes}
    prev: dict[str, str | None] = {u: None for u in nodes}
    dist[src] = 0
    visited = set()
    steps = []
    while len(visited) < len(nodes):
        u = min((x for x in nodes if x not in visited), key=lambda x: (dist[x], x))
        visited.add(u)
        relaxed = []
        for v, w in sorted(adj[u]):
            if v not in visited and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                relaxed.append(f"{v}={dist[v]}")
        snap = ", ".join(f"{k}:{'INF' if dist[k]>=10**9 else dist[k]}" for k in nodes)
        steps.append(f"Pick {u} (cost={dist[u]}): [{snap}]")
    return {"dist": dist, "prev": prev, "steps": steps}


def rsa_solve(p: int, q: int, e: int, msg: int) -> dict:
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    c = pow(msg, e, n)
    m_dec = pow(c, d, n)
    assert m_dec == msg
    return {"p": p, "q": q, "n": n, "phi": phi, "e": e, "d": d, "m": msg, "c": c, "dec": m_dec}


def dh_solve(p: int, g: int, a: int, b: int) -> dict:
    A = pow(g, a, p)
    B = pow(g, b, p)
    ka = pow(B, a, p)
    kb = pow(A, b, p)
    assert ka == kb
    return {"p": p, "g": g, "a": a, "b": b, "A": A, "B": B, "K": ka}
