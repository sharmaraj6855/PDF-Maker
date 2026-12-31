"""
Unified Part II (General Studies-40) Notes Engine for BPSC TRE 4.0.
Builds multi-chapter comprehensive Subject Notes PDFs matching Part III (DSA, DBMS, OS):
  - Exclusive Cambria typography, Navy/Cobalt/Teal headers & pastel callout cards
  - Page-1 2-Column Clickable Syllabus Portal TOC + 3-Level PDF Bookmarks
  - Transparent top-right `CH XX • MIMP/IMP/PYQ` headers & clean Rajkumar Sharma footers
  - Center-aligned tables, glowing MIMP/IMP/PYQ badges, solved examples, verified PYQs & Mock MCQs
"""
from __future__ import annotations

import html
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_notes_standard import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TocLink,
    TocModule,
    TocSpec,
    build_portal_toc_pdf,
    find_chrome,
    splice_portal_and_bookmarks,
)
from bpsc_cheat_engine import _fmt_inline_md, _stamp_top_right, _uri, pb, pcluster, srcbadge

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PART2_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "Part II (General Studies-40)")
TEMP_DIR = os.path.join(ROOT, "temp", "gs_notes_build")


def syn_badge(is_syllabus: bool = True) -> str:
    return "<span class='pb tag-syl'>[SYLLABUS]</span>" if is_syllabus else "<span class='pb tag-sup'>[SUPPLEMENTARY]</span>"


def _find_y(doc: pymupdf.Document, page_1based: int, *needles: str, fallback: float = 0.0) -> float:
    pg = doc[page_1based - 1]
    lowered = [n.lower() for n in needles]
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            if y0 < 85.0:
                continue
            txt = "".join(s["text"] for s in ln["spans"]).strip().lower()
            if any(n in txt for n in lowered):
                return max(0.0, round(y0 - 16.0, 1))
    return fallback


def mcq_block_notes(items: list[tuple], start_q: int = 1) -> str:
    """Items: (prio, src, topic, stem, opts_list_4_or_5, ans_idx, expl)."""
    letters = ["A", "B", "C", "D", "E"]
    cards = []
    for i, q in enumerate(items):
        qn = start_q + i
        prio, src, topic, stem, opts, ans_i, expl = q
        opt_s = " &nbsp; ".join(f"<b>{letters[k]})</b> {html.escape(str(opts[k]))}" for k in range(len(opts)))
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1.5px'><b>Q{qn}.</b> {pb(prio)} {srcbadge(src)} "
            f"<span class='tbadge'>{html.escape(topic)}</span><br>{stem}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>"
            f"<div class='mcq-ans'>[OK] {letters[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>&mdash; {expl}</span></div>"
            f"</div>"
        )
    return f"<div class='mcq-2col'>{''.join(cards)}</div>"


NOTES_CSS = """
  @page { size: A4; margin: 13mm 10.5mm 13mm 10.5mm; }
  * { box-sizing: border-box; }
  body { font-family: 'Cambria', Georgia, serif; font-size: 9.35pt; line-height: 1.38; color: #1E293B; margin: 0; padding: 0; }
  .mod-hdr {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 60%, #0D7377 100%);
    color: #FFFFFF; border-radius: 8px; padding: 8px 13px; margin-bottom: 7px;
    border-bottom: 3px solid #F59E0B; break-after: avoid;
  }
  .mod-top { display: flex; justify-content: space-between; align-items: center; font-size: 7.2pt; color: #BAE6FD; font-weight: 700; margin-bottom: 2px; }
  .mod-hdr h1 { margin: 0; font-size: 13.5pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .mod-hdr p { margin: 2px 0 0; font-size: 8.0pt; color: #E0F2FE; }
  .mod-pill { background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.38); padding: 1px 8px; border-radius: 99px; font-size: 6.9pt; color: #FFF; font-weight: 700; white-space: nowrap; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 7px; padding: 7px 11px; margin-bottom: 7px; break-inside: avoid;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.3px solid #E2E8F0; padding-bottom: 2.5px; margin-bottom: 4.5px;
  }
  .sec-hdr h2 { margin: 0; font-size: 10.7pt; color: #0F294A; font-weight: 700; }
  .subtag { display: block; font-size: 7.6pt; color: #0D7377; font-weight: 700; margin-top: 1px; }

  .pb {
    display: inline-block; padding: 1px 5.5px; border-radius: 99px;
    font-size: 6.35pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .tag-bpsc { background: #7C3AED; color: #FFFFFF; }
  .tag-comp { background: #0369A1; color: #FFFFFF; }
  .tag-prac { background: #F1F5F9; color: #334155; border: 1px solid #CBD5E1; font-weight: 700; }
  .tag-syl  { background: #DCFCE7; color: #166534; border: 1px solid #86EFAC; font-weight: 700; }
  .tag-sup  { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; font-weight: 700; }
  .tbadge   { background: #E0F2FE; color: #0369A1; padding: 0.5px 4.5px; border-radius: 3px; font-size: 6.5pt; font-weight: 700; }

  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.5pt; padding: 1px 3.8px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; } .pb3-i { background: #2563EB; } .pb3-p { background: #7C3AED; }

  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin: 3px 0; }
  .box { border-radius: 6px; padding: 4.5px 7.5px; break-inside: avoid; }
  .box-navy  { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 2.8px solid #0F294A; }
  .box-teal  { background: #F0FDFA; border: 1px solid #99F6E4; border-top: 2.8px solid #0D7377; }
  .box-amber { background: #FFFBEB; border: 1px solid #FDE68A; border-top: 2.8px solid #D97706; }
  .box-blue  { background: #EFF6FF; border: 1px solid #BFDBFE; border-top: 2.8px solid #0369A1; }
  .box h3 { margin: 0 0 2px; font-size: 8.5pt; color: #0F294A; border-bottom: 1px solid #CBD5E1; padding-bottom: 1.5px; }

  .def-box { background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.85pt; }
  .fml-box { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 4px solid #6D28D9; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.75pt; font-weight: 700; color: #3B0764; }
  .ex-box  { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.75pt; }
  .tip-box { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.7pt; }

  ul.pts, ol.pts { margin: 2.5px 0 3px 16px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 2.2px; }

  table { width: 100%; border-collapse: collapse; margin: 4px 0; font-size: 8.2pt; break-inside: avoid; }
  th { background: #0F294A; color: #FFFFFF; padding: 3.2px 5px; text-align: center !important; vertical-align: middle !important; border: 1px solid #0F294A; font-weight: 700; }
  td { padding: 3.0px 5px; border: 1px solid #CBD5E1; text-align: center !important; vertical-align: middle !important; }
  tr:nth-child(even) td { background: #F8FAFC; }

  .expr, code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.5px; border-radius: 3px; font-size: 7.7pt;
  }
  .svg-box { text-align: center; margin: 3px 0; padding: 1px; break-inside: avoid; }
  .svg-box svg { max-width: 98%; max-height: 155px; width: auto; height: auto; font-family: 'Cambria', Georgia, serif; }

  .mcq-2col { column-count: 2; column-gap: 8.5px; }
  .mcq-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #0F294A; border-radius: 5px;
    padding: 4.2px 7px; margin-bottom: 4.2px; break-inside: avoid; background: #FFF; font-size: 8.0pt; line-height: 1.26;
  }
  .mcq-ans { color: #15803D; font-weight: 700; font-size: 7.7pt; margin-top: 1.5px; }
  .pb-break { page-break-before: always; break-before: page; }
"""


def ncard(title: str, prio: str, body: str, sub: str = "", syl: bool = True) -> str:
    sub_h = f"<span class='subtag'>{html.escape(sub)}</span>" if sub else ""
    return (
        f"<div class='sec-card'>"
        f"<div class='sec-hdr'><div><h2>{title}</h2>{sub_h}</div>"
        f"<div>{syn_badge(syl)} {pb(prio)}</div></div>"
        f"{body}</div>"
    )


def render_gs_notes_book(spec: dict) -> dict:
    """
    spec = {
      'folder': '1.Elementary_Mathematics',
      'out_name': 'Math_Notes.pdf',
      'subject_tag': 'ELEMENTARY MATHEMATICS',
      'priority_label': 'PART II #1 • 8/40 CORE Qs (20%)',
      'title': 'Elementary Mathematics — Complete Study Material',
      'subtitle': 'Number System, Percentage, Profit/Loss, SI/CI, Algebra, Geometry, Mensuration, Stats & TRE PYQs',
      'summary_title': 'Consolidated BPSC TRE 4.0 Part-II Mathematics Resource',
      'summary_body': '...',
      'footer_subject': 'Elementary Mathematics (Part II)',
      'modules': [
        {
          'ch': 1, 'title': '01. Number System, Divisibility & Fractions',
          'banner_sub': 'Natural/Rational Numbers, Unit Digits, Remainders, LCM/HCF & Recurring Fractions',
          'prio': 'MIMP', 'col': 'left',
          'topics': [('1.1 Real Numbers, Divisibility Rules & Remainders', ['2/3/4/5/8/9/11 Rules']), ...],
          'html': '...',
        },
        ...
      ],
    }
    """
    os.makedirs(TEMP_DIR, exist_ok=True)
    out_dir = os.path.join(PART2_ROOT, spec["folder"])
    os.makedirs(out_dir, exist_ok=True)
    out_pdf = os.path.join(out_dir, spec["out_name"])

    tag = re.sub(r"[^a-zA-Z0-9]+", "_", spec["out_name"])
    body_blocks = []
    for i, mod in enumerate(spec["modules"]):
        pb_cls = " style='page-break-before:always;break-before:page'" if i > 0 else ""
        hdr = (
            f"<div class='mod-hdr'{pb_cls}>"
            f"<div class='mod-top'><span>BPSC TRE 4.0 (PART II GS) &bull; CH {mod['ch']:02d}</span>"
            f"<span class='mod-pill'>{mod['prio']} &bull; VERIFIED SYLLABUS</span></div>"
            f"<h1>{html.escape(mod['title'])}</h1>"
            f"<p>{html.escape(mod['banner_sub'])}</p></div>"
        )
        body_blocks.append(hdr + _fmt_inline_md(mod["html"]))

    body_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{NOTES_CSS}</style></head><body>{''.join(body_blocks)}</body></html>"
    html_p = os.path.join(TEMP_DIR, f"{tag}_body.html")
    raw_body_p = os.path.join(TEMP_DIR, f"{tag}_body.pdf")
    Path(html_p).write_text(body_html, encoding="utf-8")

    chrome = find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={raw_body_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    body_doc = pymupdf.open(raw_body_p)
    body_pages = len(body_doc)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)

    # Locate exact start page of each module in body_doc (+1 later for Portal Page 1!)
    mod_starts: list[int] = []
    for mod in spec["modules"]:
        found = 1
        needle = mod["title"][:35]
        for pi, pg in enumerate(body_doc, 1):
            if needle in pg.get_text():
                found = pi
                break
        mod_starts.append(found)

    # Stamp CH headers and footers across body_doc (temporary until splice shifts pages +1)
    # Wait: stamp footers AFTER splicing Page-1 Portal so Page numbering is exact (2..tot+1)!

    left_mods, right_mods = [], []
    bookmarks: list[list] = [[1, f"{spec['title']} (Clickable Syllabus Portal)", 1]]

    for m_idx, mod in enumerate(spec["modules"]):
        start_body_p = mod_starts[m_idx]
        end_body_p = (mod_starts[m_idx + 1] - 1) if (m_idx + 1 < len(mod_starts)) else body_pages
        start_final_p = start_body_p + 1  # Page 1 is Portal!
        p_span = f"{max(1, end_body_p - start_body_p + 1)}p"

        bookmarks.append([1, f"CH {mod['ch']:02d}. {mod['title']}", start_final_p])
        links: list[TocLink] = []
        for t_title, subtopics in mod.get("topics", []):
            # Find target page inside module page slice
            t_pg_body = start_body_p
            t_needle = t_title[:28]
            for pi in range(start_body_p, end_body_p + 1):
                if t_needle.lower() in body_doc[pi - 1].get_text().lower():
                    t_pg_body = pi
                    break
            t_y = _find_y(body_doc, t_pg_body, t_needle, fallback=0.0)
            t_final_p = t_pg_body + 1
            links.append(TocLink(t_title, t_final_p, t_y, is_subtopic=False))
            bookmarks.append([2, t_title, t_final_p])
            for sub_lbl in subtopics:
                links.append(TocLink(sub_lbl, t_final_p, t_y, is_subtopic=True))
                bookmarks.append([3, sub_lbl, t_final_p])

        tm = TocModule(title=mod["title"], parts_label=p_span, links=links, column=mod.get("col", "auto"))
        if mod.get("col") == "right" or (mod.get("col", "auto") == "auto" and m_idx >= len(spec["modules"]) // 2):
            right_mods.append(tm)
        else:
            left_mods.append(tm)

    toc_spec = TocSpec(
        subject_tag=spec["subject_tag"],
        priority_label=spec["priority_label"],
        doc_title=spec["title"],
        subtitle=spec["subtitle"],
        summary_title=spec["summary_title"],
        summary_body=spec["summary_body"],
        footer_subject=spec["footer_subject"],
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=7.25,
        compact=False,
    )
    portal_p = os.path.join(TEMP_DIR, f"{tag}_portal.pdf")
    toc_pages = build_portal_toc_pdf(
        toc_spec, body_pages + 1, portal_p, top_right_tag=f"TOC • {spec['modules'][0]['prio']}"
    )
    if toc_pages > 1:
        toc_spec.compact = True
        toc_pages = build_portal_toc_pdf(
            toc_spec, body_pages + 1, portal_p, top_right_tag=f"TOC • {spec['modules'][0]['prio']}"
        )

    padded_p = os.path.join(TEMP_DIR, f"{tag}_padded.pdf")
    pad_doc = pymupdf.open()
    pad_doc.new_page()
    pad_doc.insert_pdf(body_doc)
    pad_doc.save(padded_p)
    pad_doc.close()
    body_doc.close()

    splice_portal_and_bookmarks(padded_p, portal_p, bookmarks, out_pdf)

    # Now stamp exact Page 2..tot headers + top-right CH XX • PRIO + Rajkumar Sharma Page X of Y footers!
    fin = pymupdf.open(out_pdf)
    tot = len(fin)
    for pi in range(2, tot + 1):
        pg = fin[pi - 1]
        r = pg.rect
        ch_id, ch_prio = 1, "MIMP"
        for m_idx, sp_body in enumerate(mod_starts):
            if sp_body + 1 <= pi:
                ch_id = spec["modules"][m_idx]["ch"]
                ch_prio = spec["modules"][m_idx]["prio"]

        sh = pg.new_shape()
        sh.draw_line((28, 22), (r.width - 28, 22))
        sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
        sh.commit(overlay=True)

        tw = pymupdf.TextWriter(r)
        tw.append((28, 17), f"BPSC TRE 4.0 Part II  |  {spec['footer_subject']} — Exam Study Material", font=f_reg, fontsize=7.5)
        tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, f"CH {ch_id:02d}", ch_prio)

        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append((28, r.height - 13), f"BPSC TRE 4.0 Computer Science  |  {spec['footer_subject']}  |  Rajkumar Sharma", font=f_reg, fontsize=7.7)
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        tw_p = pymupdf.TextWriter(r)
        pstr = f"Page {pi} of {tot}"
        pw = f_bld.text_length(pstr, fontsize=7.7)
        tw_p.append((r.width - 28 - pw, r.height - 13), pstr, font=f_bld, fontsize=7.7)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    tmp_fin = out_pdf + ".fin.pdf"
    fin.save(tmp_fin, garbage=4, deflate=True)
    fin.close()
    os.replace(tmp_fin, out_pdf)

    chk = pymupdf.open(out_pdf)
    sp = [i for i, p in enumerate(chk, 1) if len(p.get_text()) < 750]
    res = {
        "file": spec["out_name"],
        "pages": len(chk),
        "toc": len(chk.get_toc()),
        "p1_links": len(chk[0].get_links()),
        "sparse": sp,
        "sizeMB": round(os.path.getsize(out_pdf) / 1048576.0, 2),
    }
    chk.close()
    return res
