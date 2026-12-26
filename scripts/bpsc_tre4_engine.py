"""
Fresh, Standalone Competitive-Exam PDF Builder for BPSC TRE 4.0 (PGT Computer Science) & DEMO.
Strictly separate from all output/ folder rules, styles, fonts, logos, and watermarks.
"""
from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEMP_DIR = os.path.join(ROOT, "temp", "bpsc_tre4")


def _find_chrome() -> str:
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Chrome/Edge executable not found for headless PDF generation.")


def _uri(path: str) -> str:
    return Path(os.path.abspath(path)).as_uri()


def _pil_font(pt: int, bold: bool = False):
    """Return Cambria font exclusively for BPSC TRE 4.0 charts."""
    if bold and os.path.exists(r"C:\Windows\Fonts\cambriab.ttf"):
        return ImageFont.truetype(r"C:\Windows\Fonts\cambriab.ttf", pt)
    if os.path.exists(r"C:\Windows\Fonts\cambria.ttc"):
        return ImageFont.truetype(r"C:\Windows\Fonts\cambria.ttc", pt, index=0)
    return ImageFont.load_default()


def make_tre_trend_chart(out_png: str, subj_title: str, topics: list[tuple[str, int, int, int, int]]) -> str:
    """
    Generate crisp 2x supersampled grouped bar chart:
    Topic-wise Question Distribution across TRE 1.0, 2.0, 3.0 & Expected TRE 4.0.
    topics item: (Short Topic Name, tre1, tre2, tre3, tre4_exp)
    """
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    n = len(topics)
    W = 1120 * S
    H = max(360, 120 + n * 48) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)

    f_ttl = _pil_font(17 * S, bold=True)
    f_lbl = _pil_font(12 * S, bold=True)
    f_tck = _pil_font(11 * S, bold=False)

    dr.text((W // 2, 24 * S), f"{subj_title}  •  TRE 1.0 vs 2.0 vs 3.0 vs Expected TRE 4.0 (Questions)", font=f_ttl, fill="#1E1B4B", anchor="mm")

    # Legend strip
    leg = [("#64748B", "TRE 1.0 (Aug '23)"), ("#2563EB", "TRE 2.0 (Dec '23)"), ("#059669", "TRE 3.0 (Jul '24)"), ("#EA580C", "Expected TRE 4.0")]
    lx = 220 * S
    for col, txt in leg:
        dr.rectangle([lx, 46 * S, lx + 14 * S, 60 * S], fill=col)
        dr.text((lx + 20 * S, 53 * S), txt, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 210 * S

    x0, y0, x1, y1 = 335 * S, 76 * S, W - 45 * S, H - 38 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)

    max_q = max(max(a, b, c, d) for _, a, b, c, d in topics) + 1
    max_q = max(4, max_q)
    for g in range(max_q + 1):
        gx = x0 + int((g / max_q) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 14 * S), f"{g} Q", font=f_tck, fill="#475569", anchor="mm")

    row_h = (y1 - y0) / max(n, 1)
    cols = ["#64748B", "#2563EB", "#059669", "#EA580C"]
    for idx, (tname, q1, q2, q3, q4) in enumerate(topics):
        ry = y0 + idx * row_h
        if idx > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        lbl_txt = tname if len(tname) <= 44 else tname[:41] + "..."
        dr.text((x0 - 10 * S, ry + row_h / 2), lbl_txt, font=f_lbl, fill="#0F172A", anchor="rm")
        vals = [q1, q2, q3, q4]
        bh = max(4 * S, int((row_h - 10 * S) / 4.2))
        by_start = ry + (row_h - bh * 4 - 3 * S) / 2
        for bi, (v, col) in enumerate(zip(vals, cols)):
            by = by_start + bi * (bh + S)
            bw = int((v / max_q) * (x1 - x0))
            if bw > 0:
                dr.rectangle([x0, by, x0 + bw, by + bh], fill=col)
            if bi == 3:
                dr.text((x0 + bw + 6 * S, by + bh / 2), f"{v}Q", font=_pil_font(10 * S, bold=True), fill="#C2410C", anchor="lm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def make_tre_summary_donut_or_bar(out_png: str, subj_title: str, t1_tot: int, t2_tot: int, t3_tot: int, t4_tot: int, denom: int = 80) -> str:
    """Crisp total subject weightage progression bar chart across TRE 1.0 -> 4.0."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 560 * S, 240 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(14 * S, bold=True)
    f_val = _pil_font(15 * S, bold=True)
    f_lbl = _pil_font(12 * S, bold=True)

    dr.text((W // 2, 20 * S), f"Total {subj_title} Questions (Out of {denom})", font=f_ttl, fill="#1E1B4B", anchor="mm")
    bars = [("TRE 1.0", t1_tot, "#64748B"), ("TRE 2.0", t2_tot, "#2563EB"), ("TRE 3.0", t3_tot, "#059669"), ("TRE 4.0 (Exp)", t4_tot, "#EA580C")]
    mx = max(6, max(v for _, v, _ in bars) + 3)
    x0, y0, x1, y1 = 55 * S, 46 * S, W - 25 * S, H - 36 * S
    dr.line([(x0, y1), (x1, y1)], fill="#64748B", width=2 * S)
    bw = 66 * S
    gap = (x1 - x0 - 4 * bw) / 5
    for i, (lbl, val, col) in enumerate(bars):
        bx = x0 + gap + i * (bw + gap)
        bh = int((val / mx) * (y1 - y0 - 18 * S))
        dr.rectangle([bx, y1 - bh, bx + bw, y1], fill=col)
        dr.text((bx + bw // 2, y1 - bh - 12 * S), f"{val} Q", font=f_val, fill=col, anchor="mm")
        dr.text((bx + bw // 2, y1 + 16 * S), lbl, font=f_lbl, fill="#1E293B", anchor="mm")

    im.resize((560, 240), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def make_master_weightage_chart(out_png: str, items: list[tuple[str, int, int]]) -> str:
    """Horizontal comparative bar chart for Master_Syllabus.pdf: Expected TRE 4.0 (80Q) vs STET Weightage."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    n = len(items)
    W = 1120 * S
    H = max(420, 95 + n * 34) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(16 * S, bold=True)
    f_lbl = _pil_font(11 * S, bold=True)
    f_tck = _pil_font(10 * S, bold=False)

    dr.text((W // 2, 22 * S), "BPSC TRE 4.0 Expected Weightage (80 Qs Core CS) vs STET Unit-I Marks (100 M)", font=f_ttl, fill="#1E1B4B", anchor="mm")
    leg = [("#EA580C", "TRE 4.0 Expected (out of 80 Qs)"), ("#059669", "Bihar STET Unit-I Approx Marks (out of 100)")]
    lx = 320 * S
    for col, txt in leg:
        dr.rectangle([lx, 42 * S, lx + 14 * S, 55 * S], fill=col)
        dr.text((lx + 20 * S, 48 * S), txt, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 330 * S

    x0, y0, x1, y1 = 335 * S, 68 * S, W - 45 * S, H - 34 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = max(14, max(max(a, b) for _, a, b in items) + 2)
    for g in range(0, mx + 1, 2):
        gx = x0 + int((g / mx) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 13 * S), str(g), font=f_tck, fill="#475569", anchor="mm")

    row_h = (y1 - y0) / max(n, 1)
    for idx, (name, q4, stet_m) in enumerate(items):
        ry = y0 + idx * row_h
        if idx > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        dr.text((x0 - 10 * S, ry + row_h / 2), name[:40], font=f_lbl, fill="#0F172A", anchor="rm")
        bh = max(4 * S, int((row_h - 8 * S) / 2.2))
        y_a = ry + (row_h - bh * 2 - 2 * S) / 2
        w1 = int((q4 / mx) * (x1 - x0))
        w2 = int((stet_m / mx) * (x1 - x0))
        dr.rectangle([x0, y_a, x0 + w1, y_a + bh], fill="#EA580C")
        dr.text((x0 + w1 + 5 * S, y_a + bh / 2), f"{q4}Q", font=_pil_font(9 * S, bold=True), fill="#C2410C", anchor="lm")
        dr.rectangle([x0, y_a + bh + 2 * S, x0 + w2, y_a + 2 * bh + 2 * S], fill="#059669")
        dr.text((x0 + w2 + 5 * S, y_a + bh * 1.5 + 2 * S), f"{stet_m}M", font=_pil_font(9 * S, bold=True), fill="#065F46", anchor="lm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def _sanitize_inline_markdown(html_text: str) -> str:
    """Convert inline `code` and **bold** markers outside <pre>...</pre> blocks into HTML tags."""
    parts = re.split(r"(<pre\b[^>]*>.*?</pre>|<style\b[^>]*>.*?</style>)", html_text, flags=re.DOTALL | re.IGNORECASE)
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


def render_html_to_pdf(html_content: str, out_pdf: str, footer_left: str, tmp_tag: str) -> int:
    """Compile clean HTML into A4 PDF via headless Chrome and stamp minimal footer."""
    html_content = _sanitize_inline_markdown(html_content)
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)
    html_p = os.path.join(TEMP_DIR, f"_{tmp_tag}.html")
    raw_p = os.path.join(TEMP_DIR, f"_{tmp_tag}_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(html_content)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={raw_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    doc = pymupdf.open(raw_p)
    tot = len(doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bold_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bold_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bold_p)
        f_reg = "CambriaReg" if os.path.exists(reg_p) else "helv"
        f_bld = "CambriaBold" if os.path.exists(bold_p) else "helv"
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text((32, r.height - 14), footer_left, fontname=f_reg, fontsize=8.2, color=(0.28, 0.35, 0.45))
        pg.insert_text((r.width - 82, r.height - 14), f"Page {pi} of {tot}", fontname=f_bld, fontsize=8.2, color=(0.06, 0.14, 0.36))
    doc.save(out_pdf)
    doc.close()
    for f in (html_p, raw_p):
        if os.path.exists(f):
            os.remove(f)
    return tot


BASE_CSS = """
  @page { size: A4; margin: 11mm 12mm 14mm 12mm; }
  * { box-sizing: border-box; font-family: 'Cambria', 'Cambria Math', Georgia, serif; }
  body {
    font-family: 'Cambria', 'Cambria Math', Georgia, serif;
    color: #0F172A; font-size: 9.2pt; line-height: 1.42; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(125deg, #0F172A 0%, #1E3A8A 55%, #0284C7 125%);
    color: #FFFFFF; border-radius: 10px; padding: 12px 16px; margin-bottom: 10px;
    border-bottom: 3px solid #F59E0B;
    box-shadow: 0 3px 8px rgba(15, 23, 42, 0.14);
  }
  .banner.cheat {
    background: linear-gradient(125deg, #064E3B 0%, #0F766E 58%, #0284C7 128%);
    border-bottom: 3px solid #34D399;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
    font-size: 7.8pt; font-weight: 700; letter-spacing: 0.5px; text-transform: uppercase;
    color: #FDE68A; margin-bottom: 4px;
  }
  .banner.cheat .banner-top { color: #A7F3D0; }
  .pill {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.28);
    padding: 2px 9px; border-radius: 99px; color: #FFFFFF; white-space: nowrap; flex-shrink: 0;
  }
  .banner h1 { margin: 0 0 3px; font-size: 16.2pt; line-height: 1.18; letter-spacing: 0.1px; }
  .banner p { margin: 0; font-size: 9.0pt; color: #E0F2FE; }
  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 10px; }
  .kpi {
    background: linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%);
    border: 1px solid #CBD5E1; border-top: 3.5px solid #1D4ED8;
    border-radius: 8px; padding: 6px 8px; text-align: center;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
  }
  .kpi.orange { border-top-color: #EA580C; }
  .kpi.green { border-top-color: #059669; }
  .kpi .k-lbl { font-size: 7.5pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .kpi .k-val { font-size: 12.2pt; font-weight: 700; color: #0F172A; margin-top: 2px; }
  .card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-radius: 9px;
    padding: 9px 12px; margin-bottom: 9px; page-break-inside: avoid;
    box-shadow: 0 2px 5px rgba(15, 23, 42, 0.05);
  }
  .card h2 {
    margin: 0 0 6px; font-size: 11.2pt; color: #1E3A8A; border-bottom: 1.5px solid #DBEAFE; padding-bottom: 3px;
  }
  .card.cheat-sec { border-left: 4px solid #059669; border-top: 1px solid #A7F3D0; }
  .card.cheat-sec h2 { color: #065F46; border-bottom-color: #D1FAE5; }
  .chart-wrap { text-align: center; margin: 4px 0; }
  .chart-wrap img { max-width: 100%; height: auto; border: 1px solid #CBD5E1; border-radius: 6px; }
  .chart-grid { display: grid; grid-template-columns: 1.9fr 1fr; gap: 8px; align-items: center; }
  table { width: 100%; border-collapse: collapse; margin: 5px 0; font-size: 8.5pt; }
  th { background: #1E3A8A; color: #FFFFFF; padding: 5px 6px; text-align: left; border: 1px solid #1E3A8A; font-weight: 700; }
  .cheat-tbl th { background: #065F46; border-color: #065F46; }
  td { padding: 4px 6px; border: 1px solid #CBD5E1; vertical-align: top; }
  tr:nth-child(even) td { background: #F8FAFC; }
  .badge-hi { background: #FEE2E2; color: #B91C1C; border: 1px solid #FECACA; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.4pt; display: inline-block; }
  .badge-md { background: #FEF3C7; color: #B45309; border: 1px solid #FDE68A; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.4pt; display: inline-block; }
  .badge-lo { background: #E0E7FF; color: #3730A3; border: 1px solid #C7D2FE; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.4pt; display: inline-block; }
  ul.pts { margin: 4px 0 4px 16px; padding: 0; }
  ul.pts li { margin-bottom: 3px; }
  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .callout {
    background: #FFFBEB; border: 1px solid #FDE68A; border-left: 4px solid #D97706; border-radius: 6px;
    padding: 6px 10px; font-size: 8.8pt; margin: 5px 0; page-break-inside: avoid;
  }
  .formula-strip {
    background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 4px solid #059669; border-radius: 6px;
    padding: 6px 10px; font-size: 8.8pt; margin: 5px 0; page-break-inside: avoid;
  }
  .trap-box {
    background: #FFF1F2; border: 1px solid #FECDD3; border-left: 4px solid #E11D48; border-radius: 6px;
    padding: 6px 10px; font-size: 8.6pt; margin: 5px 0; page-break-inside: avoid;
  }
  pre.code {
    background: #0F172A; color: #F1F5F9; border-left: 4px solid #38BDF8; border-radius: 6px; padding: 6px 9px;
    font-family: 'Cambria', 'Cambria Math', Georgia, serif; font-size: 8.3pt; line-height: 1.38;
    margin: 5px 0; white-space: pre-wrap; page-break-inside: avoid;
  }
  code {
    font-family: 'Cambria', 'Cambria Math', Georgia, serif;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 3.5px;
    border-radius: 3px; color: #9F1239; font-size: 8.5pt; font-weight: 700;
  }
"""


def build_marks_analysis_pdf(out_pdf: str, subj_folder: str, subj_title: str, subtitle: str,
                             tot_tuple: tuple[int, int, int, int], difficulty_shift: str,
                             topic_rows: list[tuple[str, int, int, int, int, str, str]],
                             evolution_notes: list[tuple[str, str]],
                             pg_depth_alerts: list[str], strategy_tips: list[str],
                             denom: int = 80, pill_text: str = "PART III: 80 MARKS + BIHAR STET PAPER-II"):
    """Build SubjectName_MarksAnalysis.pdf covering topic marks, TRE 1.0/2.0/3.0 comparison & TRE 4.0 forecast."""
    t1, t2, t3, t4 = tot_tuple
    chart1 = os.path.join(TEMP_DIR, f"{subj_folder}_trend.png")
    chart2 = os.path.join(TEMP_DIR, f"{subj_folder}_tot.png")
    chart_rows = [(r[0], r[1], r[2], r[3], r[4]) for r in topic_rows]
    make_tre_trend_chart(chart1, subj_title, chart_rows)
    make_tre_summary_donut_or_bar(chart2, subj_title, t1, t2, t3, t4, denom=denom)

    tr_html = []
    for name, q1, q2, q3, q4, prio, subtopics in topic_rows:
        pcls = "badge-hi" if prio == "High" else ("badge-md" if prio == "Medium" else "badge-lo")
        pct = round((q4 / float(denom)) * 100, 1)
        tr_html.append(
            f"<tr><td><strong>{name}</strong><br><span style='color:#475569;font-size:7.8pt'>{subtopics}</span></td>"
            f"<td style='text-align:center'>{q1}</td><td style='text-align:center'>{q2}</td>"
            f"<td style='text-align:center'>{q3}</td><td style='text-align:center;font-weight:800;color:#EA580C'>{q4} ({pct}%)</td>"
            f"<td style='text-align:center'><span class='{pcls}'>{prio}</span></td></tr>"
        )

    evo_html = "".join(f"<li><strong>{k}:</strong> {v}</li>" for k, v in evolution_notes)
    pg_html = "".join(f"<li>{x}</li>" for x in pg_depth_alerts)
    strat_html = "".join(f"<li>{x}</li>" for x in strategy_tips)

    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 &amp; BIHAR STET PAPER-II  •  PGT COMPUTER SCIENCE (CLASSES 11–12)</span>
      <span class="pill">{pill_text}</span>
    </div>
    <h1>{subj_title} — Marks &amp; Trend Analysis</h1>
    <p>{subtitle}</p>
  </div>

  <div class="kpi-row">
    <div class="kpi"><div class="k-lbl">TRE 1.0 (2023)</div><div class="k-val">{t1} / {denom} Qs</div></div>
    <div class="kpi"><div class="k-lbl">TRE 2.0 (2023)</div><div class="k-val">{t2} / {denom} Qs</div></div>
    <div class="kpi green"><div class="k-lbl">TRE 3.0 (2024)</div><div class="k-val">{t3} / {denom} Qs</div></div>
    <div class="kpi orange"><div class="k-lbl">TRE 4.0 Expected</div><div class="k-val">{t4} / {denom} Qs ({round(t4/denom*100,1)}%)</div></div>
  </div>

  <div class="card">
    <h2>1. Visual Weightage &amp; Exam Evolution (TRE 1.0 → TRE 4.0)</h2>
    <div class="chart-grid">
      <div class="chart-wrap"><img src="{_uri(chart1)}" alt="Topic Trend Chart"/></div>
      <div class="chart-wrap"><img src="{_uri(chart2)}" alt="Total Progression Chart"/></div>
    </div>
    <div class="callout"><strong>Trend Summary:</strong> {difficulty_shift}</div>
  </div>

  <div class="card">
    <h2>2. Topic-Wise Marks Distribution &amp; Comparative PYQ Breakdown</h2>
    <table>
      <tr>
        <th style="width:43%">Syllabus Topic &amp; Key Sub-Areas</th>
        <th style="width:8%;text-align:center">TRE 1.0</th>
        <th style="width:8%;text-align:center">TRE 2.0</th>
        <th style="width:8%;text-align:center">TRE 3.0</th>
        <th style="width:15%;text-align:center">TRE 4.0 Exp (%)</th>
        <th style="width:10%;text-align:center">Priority</th>
      </tr>
      {''.join(tr_html)}
    </table>
  </div>

  <div class="two-col">
    <div class="card">
      <h2>3. TRE 1.0 vs 2.0 vs 3.0 Phase Shift</h2>
      <ul class="pts">{evo_html}</ul>
      <div class="trap-box"><strong>5-Option Exam Alert (Options D &amp; E):</strong> BPSC frequently uses <em>"More than one of the above"</em> and <em>"None of the above"</em> — avoid guessing without testing boundary conditions!</div>
    </div>
    <div class="card">
      <h2>4. Post-Graduation Depth &amp; Preparation Strategy</h2>
      <ul class="pts">{pg_html}</ul>
      <h2 style="margin-top:8px">5. Score-Maximizing Execution Plan</h2>
      <ul class="pts">{strat_html}</ul>
    </div>
  </div>
</body></html>"""

    return render_html_to_pdf(
        html, out_pdf,
        f"BPSC TRE 4.0 PGT Computer Science  |  {subj_title} — Marks Analysis",
        f"ma_{subj_folder}",
    )


def build_cheat_pdf(out_pdf: str, subj_folder: str, subj_title: str, subtitle: str,
                    sections_html: str, rapid_fire: list[tuple[str, str]]):
    """Build SubjectName_Cheat.pdf for daily practice & last-minute exam revision."""
    rf_rows = "".join(f"<tr><td><strong>{q}</strong></td><td>{a}</td></tr>" for q, a in rapid_fire)
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>
  <div class="banner cheat">
    <div class="banner-top">
      <span>BPSC TRE 4.0  •  QUICK REVISION &amp; FORMULA SHEET</span>
      <span class="pill">DAILY PRACTICE &amp; LAST-MINUTE CHEAT BOOK</span>
    </div>
    <h1>{subj_title} — Concise Cheat Sheet</h1>
    <p>{subtitle}</p>
  </div>

  {sections_html}

  <div class="card cheat-sec">
    <h2>Last-Minute Rapid-Fire One-Liners &amp; High-Yield Traps</h2>
    <table class="cheat-tbl">
      <tr><th style="width:45%">Common Exam Question / Trap</th><th>Verified Answer / Key Rule</th></tr>
      {rf_rows}
    </table>
  </div>
</body></html>"""

    return render_html_to_pdf(
        html, out_pdf,
        f"BPSC TRE 4.0 PGT Computer Science  |  {subj_title} — Quick Revision Cheat Sheet",
        f"ch_{subj_folder}",
    )

