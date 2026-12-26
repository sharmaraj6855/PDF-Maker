"""
BPSC TRE 4.0 — Comprehensive Operating Systems Study Material Engine.
Scoped strictly to:
  f:/PDF Maker/BPSC TRE 4.0/3.Operating_Systems/
Features:
- Exclusive Cambria typography (body, headings, tables, formulas, headers, footers, SVGs)
- Priority Badges: IMP (dark red on light yellow), HIGH (dark orange), MEDIUM (royal blue), LOW (grey)
- Scope Tags: [SYLLABUS] vs [SUPPLEMENTARY]
- Source Tags: [BPSC TRE PYQ] vs [COMPETITIVE PYQ] vs [PRACTICE]
- Verified Python OS Numerical Simulators (Scheduling, Banker's, Memory Fit, Paging, Page Replacement, Disk Scheduling)
- Programmatic Cambria SVG Generators (Gantt Charts, Frame Tables, Disk Head Tracks)
- Thread-safe Chrome headless rendering with isolated user-data-dir + unified Cambria headers & Rajkumar Sharma footers.
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OS_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "3.Operating_Systems")
NOTES_ROOT = os.path.join(OS_ROOT, "Notes")
TEMP_DIR = os.path.join(ROOT, "temp", "os_notes_build")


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


def _pil_cambria(pt: int, bold: bool = False):
    if bold and os.path.exists(r"C:\Windows\Fonts\cambriab.ttf"):
        return ImageFont.truetype(r"C:\Windows\Fonts\cambriab.ttf", pt)
    if os.path.exists(r"C:\Windows\Fonts\cambria.ttc"):
        return ImageFont.truetype(r"C:\Windows\Fonts\cambria.ttc", pt, index=0)
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# Priority, Syllabus Scope & PYQ Badges (Exact JSON Color Spec)
# ---------------------------------------------------------------------------
def pbadge(level: str) -> str:
    lvl = level.upper().strip()
    if lvl == "IMP":
        return "<span class='pb pb-imp'>IMP</span>"
    if lvl == "HIGH":
        return "<span class='pb pb-high'>HIGH</span>"
    if lvl == "MEDIUM" or lvl == "MED":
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
    parts = re.split(r"(<pre\b[^>]*>.*?</pre>|<style\b[^>]*>.*?</style>|<svg\b[^>]*>.*?</svg>)", text, flags=re.DOTALL | re.I)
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


# ---------------------------------------------------------------------------
# Cambria Design System Matching Operating System JSON Spec
# ---------------------------------------------------------------------------
OS_CSS = """
  @page { size: A4; margin: 14mm 12mm 14mm 12mm; }
  * { box-sizing: border-box; font-family: 'Cambria', 'Cambria Math', Georgia, serif; }
  body {
    font-family: 'Cambria', 'Cambria Math', Georgia, serif;
    color: #0F172A; font-size: 9.8pt; line-height: 1.38; margin: 0; padding: 0;
  }
  a { color: #1D4ED8; text-decoration: none; font-weight: 700; }
  .banner {
    background: linear-gradient(125deg, #0F294A 0%, #1D4ED8 55%, #0D7377 125%);
    color: #FFFFFF; border-radius: 10px; padding: 11px 16px; margin-bottom: 9px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
    font-size: 7.8pt; font-weight: 700; letter-spacing: 0.4px; text-transform: uppercase;
    color: #FDE68A; margin-bottom: 4px;
  }
  .pill {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.35);
    padding: 2px 9px; border-radius: 99px; color: #FFFFFF; white-space: nowrap; flex-shrink: 0;
  }
  .banner h1 { margin: 0 0 3px; font-size: 16.5pt; line-height: 1.18; color: #FFFFFF; }
  .banner p { margin: 0; font-size: 8.8pt; color: #E0F2FE; }

  /* JSON Priority Color Palette */
  .pb { font-weight: 800; padding: 1.5px 7px; border-radius: 4px; font-size: 7.3pt; display: inline-block; letter-spacing: 0.3px; }
  .pb-imp { background: #FEF08A; color: #991B1B; border: 1.2px solid #991B1B; }
  .pb-high { background: #FFEDD5; color: #C2410C; border: 1px solid #EA580C; }
  .pb-med { background: #DBEAFE; color: #1D4ED8; border: 1px solid #1D4ED8; }
  .pb-low { background: #F1F5F9; color: #475569; border: 1px solid #94A3B8; }

  .sb { font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.0pt; display: inline-block; }
  .sb-syl { background: #E0F2FE; color: #0369A1; border: 1px solid #7DD3FC; }
  .sb-sup { background: #F3E8FF; color: #6D28D9; border: 1px solid #D8B4FE; }

  .tag-bpsc { background: #991B1B; color: #FEF08A; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.1pt; display: inline-block; }
  .tag-comp { background: #1E3A8A; color: #FFFFFF; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.1pt; display: inline-block; }
  .tag-prac { background: #0D7377; color: #FFFFFF; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.1pt; display: inline-block; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-top: 3px solid #0F294A;
    border-radius: 8px; padding: 8px 11px; margin-bottom: 8px;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
    border-bottom: 1.5px solid #DBEAFE; padding-bottom: 3.5px; margin-bottom: 5.5px;
    break-after: avoid; page-break-after: avoid;
  }
  .sec-hdr h2 { margin: 0; font-size: 12pt; color: #0F294A; }
  .sec-hdr .badges { display: flex; gap: 5px; align-items: center; flex-shrink: 0; }

  .def-box {
    background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px;
    padding: 5px 9px; margin: 4px 0 6px; font-size: 9.2pt;
  }
  .ex-box {
    background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377;
    border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 9.0pt;
  }
  .frm-box {
    background: #FAF5FF; border: 1px solid #E9D5FF; border-left: 4px solid #7E22CE;
    border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 9.0pt; break-inside: avoid;
  }
  .tip-box {
    background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C;
    border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid;
  }
  .trap-box {
    background: #FFF1F2; border: 1px solid #FECDD3; border-left: 4px solid #DC2626;
    border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid;
  }
  .ok-box {
    background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 4px solid #15803D;
    border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid;
  }

  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; align-items: start; }
  ul.pts, ol.pts { margin: 3px 0 4px 16px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 2.5px; }

  table { width: 100%; border-collapse: collapse; margin: 4.5px 0; font-size: 8.7pt; break-inside: avoid; }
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
    """Worker to render one HTML string to a header/footer-stamped Cambria A4 PDF."""
    body_html = job["body_html"]
    out_pdf = job["out_pdf"]
    module_label = job["module_label"]
    doc_title = job["doc_title"]
    subtitle = job["subtitle"]
    pill = job["pill"]
    hdr_short = job.get("header_short") or f"BPSC TRE 4.0  |  Operating System  |  {doc_title}"

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{OS_CSS}</style></head><body>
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
                pg.insert_text((r.width - 135, 20), module_label[:26], fontname=fb, fontsize=7.6, color=(0.06, 0.16, 0.29))
            pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
            pg.insert_text(
                (32, r.height - 14),
                "BPSC TRE 4.0 Computer Science  |  Exam Preparation  |  Rajkumar Sharma",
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
    """Render a list of PDF jobs cleanly in parallel with isolated Chrome profiles."""
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        results = list(pool.map(_render_single_job, jobs))
    return results


# ---------------------------------------------------------------------------
# Verified Mathematical OS Numerical Solvers & SVG Chart Builders
# ---------------------------------------------------------------------------
def simulate_cpu_scheduling(algo: str, procs: list[tuple[str, int, int, int]], quantum: int = 2, ctx_sw: int = 0) -> dict:
    """
    procs: list of (pid, arrival, burst, priority) where smaller priority number = higher priority.
    Supports: FCFS, SJF, SRTF, PRIORITY_NP, PRIORITY_P, RR, HRRN.
    Returns exact gantt=[(start, end, pid)], rows=[dict], avg_tat, avg_wt, cpu_util, throughput.
    """
    n = len(procs)
    rem = {p[0]: p[2] for p in procs}
    at = {p[0]: p[1] for p in procs}
    bt = {p[0]: p[2] for p in procs}
    pr = {p[0]: p[3] for p in procs}
    first_start: dict[str, int] = {}
    ct: dict[str, int] = {}
    gantt: list[tuple[int, int, str]] = []
    t = 0
    done = 0
    algo_u = algo.upper()
    prev_pid = None

    if algo_u in ("FCFS", "SJF", "PRIORITY_NP", "HRRN"):
        finished = set()
        while done < n:
            avail = [p for p in procs if p[1] <= t and p[0] not in finished]
            if not avail:
                nxt_t = min(p[1] for p in procs if p[0] not in finished)
                gantt.append((t, nxt_t, "IDLE"))
                t = nxt_t
                prev_pid = "IDLE"
                continue
            if algo_u == "FCFS":
                chosen = min(avail, key=lambda p: (p[1], procs.index(p)))
            elif algo_u == "SJF":
                chosen = min(avail, key=lambda p: (p[2], p[1], procs.index(p)))
            elif algo_u == "PRIORITY_NP":
                chosen = min(avail, key=lambda p: (p[3], p[1], procs.index(p)))
            else:  # HRRN: ((t - at + bt) / bt)
                chosen = max(avail, key=lambda p: ((t - p[1] + p[2]) / p[2], -p[1]))
            pid = chosen[0]
            if ctx_sw and prev_pid not in (None, "IDLE", pid):
                gantt.append((t, t + ctx_sw, "CS"))
                t += ctx_sw
            if pid not in first_start:
                first_start[pid] = t
            gantt.append((t, t + bt[pid], pid))
            t += bt[pid]
            ct[pid] = t
            finished.add(pid)
            done += 1
            prev_pid = pid
    elif algo_u == "RR":
        from collections import deque
        order = sorted(procs, key=lambda p: (p[1], procs.index(p)))
        idx_next = 0
        q = deque()
        while idx_next < n and order[idx_next][1] <= t:
            q.append(order[idx_next][0]); idx_next += 1
        while done < n:
            if not q:
                nxt_t = order[idx_next][1]
                gantt.append((t, nxt_t, "IDLE"))
                t = nxt_t
                prev_pid = "IDLE"
                while idx_next < n and order[idx_next][1] <= t:
                    q.append(order[idx_next][0]); idx_next += 1
                continue
            pid = q.popleft()
            if ctx_sw and prev_pid not in (None, "IDLE", pid):
                gantt.append((t, t + ctx_sw, "CS"))
                t += ctx_sw
            if pid not in first_start:
                first_start[pid] = t
            run = min(quantum, rem[pid])
            gantt.append((t, t + run, pid))
            t += run
            rem[pid] -= run
            while idx_next < n and order[idx_next][1] <= t:
                q.append(order[idx_next][0]); idx_next += 1
            if rem[pid] > 0:
                q.append(pid)
            else:
                ct[pid] = t
                done += 1
            prev_pid = pid
    else:  # Preemptive tick-by-tick (SRTF / PRIORITY_P)
        while done < n:
            avail = [p for p in procs if p[1] <= t and rem[p[0]] > 0]
            if not avail:
                nxt_t = min(p[1] for p in procs if rem[p[0]] > 0)
                gantt.append((t, nxt_t, "IDLE"))
                t = nxt_t; prev_pid = "IDLE"
                continue
            if algo_u == "SRTF":
                chosen = min(avail, key=lambda p: (rem[p[0]], p[1], procs.index(p)))
            else:
                chosen = min(avail, key=lambda p: (p[3], p[1], procs.index(p)))
            pid = chosen[0]
            if ctx_sw and prev_pid not in (None, "IDLE", pid):
                gantt.append((t, t + ctx_sw, "CS"))
                t += ctx_sw
                continue  # re-evaluate if a higher prio arrived during CS
            if pid not in first_start:
                first_start[pid] = t
            if gantt and gantt[-1][2] == pid and gantt[-1][1] == t:
                gantt[-1] = (gantt[-1][0], t + 1, pid)
            else:
                gantt.append((t, t + 1, pid))
            t += 1
            rem[pid] -= 1
            if rem[pid] == 0:
                ct[pid] = t; done += 1
            prev_pid = pid

    rows = []
    for pid, a, b, prio in procs:
        tat = ct[pid] - a
        wt = tat - b
        rt = first_start[pid] - a
        rows.append({"pid": pid, "at": a, "bt": b, "prio": prio, "ct": ct[pid], "tat": tat, "wt": wt, "rt": rt})
    busy = sum(e - s for s, e, p in gantt if p not in ("IDLE", "CS"))
    total_t = gantt[-1][1] if gantt else 0
    return {
        "gantt": gantt, "rows": rows,
        "avg_tat": sum(r["tat"] for r in rows) / n,
        "avg_wt": sum(r["wt"] for r in rows) / n,
        "avg_rt": sum(r["rt"] for r in rows) / n,
        "cpu_util": (busy / total_t * 100.0) if total_t else 0.0,
        "throughput": (n / total_t) if total_t else 0.0,
    }


def svg_gantt(gantt: list[tuple[int, int, str]], title: str = "Gantt Chart") -> str:
    if not gantt:
        return ""
    tot = max(1, gantt[-1][1])
    W = 680
    x0, y0, gw, gh = 20, 26, 640, 32
    pal = {"P1": "#DBEAFE", "P2": "#DCFCE7", "P3": "#FEF3C7", "P4": "#EDE9FE",
           "P5": "#CCFBF1", "P6": "#FFE4E6", "IDLE": "#F1F5F9", "CS": "#FEE2E2"}
    parts = [f"<div class='svg-box'><svg viewBox='0 0 {W} 80' width='655' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>"]
    parts.append(f"<text x='{W/2}' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#0F294A'>{html.escape(title)}</text>")
    parts.append(f"<text x='{x0}' y='{y0+gh+14}' text-anchor='middle' font-size='9' font-weight='bold' fill='#0F172A'>0</text>")
    for s, e, pid in gantt:
        bx = x0 + (s / tot) * gw
        bw = max(12.0, ((e - s) / tot) * gw)
        if bx + bw > x0 + gw:
            bw = x0 + gw - bx
        col = pal.get(pid, "#E0F2FE")
        stk = "#DC2626" if pid == "CS" else ("#94A3B8" if pid == "IDLE" else "#1D4ED8")
        parts.append(f"<rect x='{bx:.1f}' y='{y0}' width='{bw:.1f}' height='{gh}' fill='{col}' stroke='{stk}' stroke-width='1.2'/>")
        parts.append(f"<text x='{bx + bw/2:.1f}' y='{y0 + 20}' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0F172A'>{html.escape(pid)}</text>")
        ex = x0 + (e / tot) * gw
        parts.append(f"<text x='{ex:.1f}' y='{y0+gh+14}' text-anchor='middle' font-size='9' font-weight='bold' fill='#0F172A'>{e}</text>")
    parts.append("</svg></div>")
    return "".join(parts)


def simulate_page_replacement(algo: str, ref: list[int], frames: int) -> dict:
    """Exact Verified Step-by-Step Page Replacement (FIFO, LRU, OPTIMAL, CLOCK)."""
    mem: list[int] = []
    steps = []
    faults = hits = 0
    clock_ptr = 0
    ref_bits: dict[int, int] = {}
    recent: dict[int, int] = {}
    for idx, p in enumerate(ref):
        if p in mem:
            hits += 1
            status = "HIT"
            if algo.upper() == "CLOCK":
                ref_bits[p] = 1
        else:
            faults += 1
            status = "FAULT"
            if len(mem) < frames:
                mem.append(p)
                if algo.upper() == "CLOCK":
                    ref_bits[p] = 1
            else:
                au = algo.upper()
                if au == "FIFO":
                    mem.pop(0); mem.append(p)
                elif au == "LRU":
                    vic = min(mem, key=lambda x: recent[x])
                    mem[mem.index(vic)] = p
                elif au == "OPTIMAL":
                    def nxt_use(x):
                        try:
                            return ref.index(x, idx + 1)
                        except ValueError:
                            return 10**9
                    vic = max(mem, key=nxt_use)
                    mem[mem.index(vic)] = p
                else:  # CLOCK / Second-Chance
                    while True:
                        cand = mem[clock_ptr]
                        if ref_bits.get(cand, 0) == 1:
                            ref_bits[cand] = 0
                            clock_ptr = (clock_ptr + 1) % frames
                        else:
                            del ref_bits[cand]
                            mem[clock_ptr] = p
                            ref_bits[p] = 1
                            clock_ptr = (clock_ptr + 1) % frames
                            break
        recent[p] = idx
        steps.append({"page": p, "frames": list(mem), "status": status})
    return {
        "steps": steps, "faults": faults, "hits": hits,
        "fault_ratio": faults / len(ref), "hit_ratio": hits / len(ref),
    }


def html_page_frame_table(ref: list[int], res: dict, frames: int, caption: str) -> str:
    hdr = "".join(f"<th>{p}</th>" for p in ref)
    rows = []
    for f_i in range(frames):
        tds = "".join(
            f"<td style='text-align:center;font-weight:700'>"
            f"{str(st['frames'][f_i]) if f_i < len(st['frames']) else '—'}</td>"
            for st in res["steps"]
        )
        rows.append(f"<tr><td><strong>F{f_i+1}</strong></td>{tds}</tr>")
    st_tds = "".join(
        f"<td style='text-align:center;font-weight:700;color:{'#15803D' if st['status']=='HIT' else '#C41414'}'>"
        f"{'H' if st['status']=='HIT' else 'F'}</td>"
        for st in res["steps"]
    )
    return (
        f"<table style='font-size:7.6pt;margin:4px 0'>"
        f"<tr><th style='width:42px'>{html.escape(caption)}</th>{hdr}</tr>"
        f"{''.join(rows)}"
        f"<tr><td><strong>H/F</strong></td>{st_tds}</tr></table>"
    )


def simulate_disk_scheduling(algo: str, reqs: list[int], head: int, disk_max: int = 199, direction: str = "right") -> dict:
    """Exact Verified Disk Head Seek Movement (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK)."""
    au = algo.upper()
    seq = [head]
    if au == "FCFS":
        seq += reqs
    elif au == "SSTF":
        rem = list(reqs); cur = head
        while rem:
            nxt = min(rem, key=lambda x: (abs(x - cur), x))
            seq.append(nxt); rem.remove(nxt); cur = nxt
    else:
        left = sorted(x for x in reqs if x < head)
        right = sorted(x for x in reqs if x >= head)
        if au == "SCAN":
            seq += (right + ([disk_max] if left and right[-1:] != [disk_max] else []) + list(reversed(left))) if direction == "right" else (list(reversed(left)) + ([0] if right and left[:1] != [0] else []) + right)
        elif au == "C-SCAN":
            seq += (right + ([disk_max] if right[-1:] != [disk_max] else []) + ([0] if left else []) + left) if direction == "right" else (list(reversed(left)) + ([0] if left[:1] != [0] else []) + ([disk_max] if right else []) + list(reversed(right)))
        elif au == "LOOK":
            seq += (right + list(reversed(left))) if direction == "right" else (list(reversed(left)) + right)
        elif au == "C-LOOK":
            seq += (right + left) if direction == "right" else (list(reversed(left)) + list(reversed(right)))
    moves = [abs(seq[i + 1] - seq[i]) for i in range(len(seq) - 1)]
    return {"seq": seq, "moves": moves, "total": sum(moves), "avg": sum(moves) / max(1, len(reqs))}


def svg_disk_track(seq: list[int], disk_max: int, title: str) -> str:
    W, H = 680, 125
    x0, x1, y0, y1 = 26, 654, 34, 112
    parts = [f"<div class='svg-box'><svg viewBox='0 0 {W} {H}' width='655' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>"]
    parts.append(f"<text x='{W/2}' y='15' text-anchor='middle' font-size='10.2' font-weight='bold' fill='#0F294A'>{html.escape(title)}</text>")
    parts.append(f"<line x1='{x0}' y1='25' x2='{x1}' y2='25' stroke='#94A3B8' stroke-width='1.5'/>")
    pts = []
    n = max(1, len(seq) - 1)
    for i, trk in enumerate(seq):
        px = x0 + (trk / max(1, disk_max)) * (x1 - x0)
        py = y0 + (i / n) * (y1 - y0)
        pts.append((px, py, trk))
    poly = " ".join(f"{px:.1f},{py:.1f}" for px, py, _ in pts)
    parts.append(f"<polyline points='{poly}' fill='none' stroke='#1D4ED8' stroke-width='2'/>")
    for i, (px, py, trk) in enumerate(pts):
        fill = "#DC2626" if i == 0 else ("#059669" if i == len(pts) - 1 else "#0F294A")
        parts.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='3.5' fill='{fill}'/>")
        parts.append(f"<text x='{px:.1f}' y='{py-5:.1f}' text-anchor='middle' font-size='8' font-weight='bold' fill='#0F172A'>{trk}</text>")
    parts.append("</svg></div>")
    return "".join(parts)


def verify_banker(alloc: list[list[int]], max_m: list[list[int]], avail: list[int]) -> dict:
    """Exact Verified Banker's Need Matrix & Safe Sequence finder."""
    n, m = len(alloc), len(avail)
    need = [[max_m[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]
    work = list(avail)
    finish = [False] * n
    seq = []
    traces = []
    progressed = True
    while len(seq) < n and progressed:
        progressed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                before = list(work)
                for j in range(m):
                    work[j] += alloc[i][j]
                finish[i] = True
                seq.append(f"P{i}")
                traces.append(f"P{i}: Need {need[i]} <= Work {before} → Finish=T, New Work={list(work)}")
                progressed = True
    return {"need": need, "safe": all(finish), "seq": seq, "traces": traces}
