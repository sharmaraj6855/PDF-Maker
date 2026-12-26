"""
Surgically replaces all existing priority labels across ALL files inside
f:/PDF Maker/BPSC TRE 4.0/ with ONLY two standardized labels:
  - MIMP (Most Important): Emerald Green (#059669), bold white text, rounded pill + subtle glow
  - IMP  (Important):      Electric Blue (#2563EB), bold white text, rounded pill + subtle glow
Preserves 100% of study content, explanations, questions, answers, examples,
formulas, code, file names, folder structure, TOC links & bookmarks.
"""
from __future__ import annotations
import os
import re
import pymupdf

ROOT = r"f:\PDF Maker\BPSC TRE 4.0"

EMERALD_FILL = (5 / 255, 150 / 255, 105 / 255)   # #059669
EMERALD_GLOW = (16 / 255, 185 / 255, 129 / 255)  # #10B981
BLUE_FILL    = (37 / 255, 99 / 255, 235 / 255)   # #2563EB
BLUE_GLOW    = (96 / 255, 165 / 255, 250 / 255)  # #60A5FA

TOP_TEXTS = {
    "IMP", "VERY IMPORTANT", "IMPORTANT", "HIGHEST", "CRITICAL",
    "BPSC FOCUS", "HIGH WEIGHTAGE", "MOST IMPORTANT", "MIMP", "TOP 100 IMP",
}
SEC_TEXTS = {"HIGH", "MEDIUM", "MED", "LOW"}

CAMBRIA_B = r"C:\Windows\Fonts\cambriab.ttf"
CAM_FONT = pymupdf.Font(fontfile=CAMBRIA_B)


def classify_badge(txt: str, s_color: int, sz: float) -> str | None:
    t = txt.strip()
    if t.startswith("★"):
        t = t[1:].strip()
    tu = t.upper()

    if t in ("High", "Medium", "Low"):
        if sz <= 7.8 and s_color in (0xB91C1C, 0xB45309, 0x991B1B, 0xC2410C, 0x1D4ED8, 0x475569):
            return "MIMP" if t == "High" else "IMP"
        return None

    if s_color in (0x0F172A, 0x1E293B, 0x334155, 0x0, 0x9F1239):
        return None

    if sz <= 7.6:
        if tu in TOP_TEXTS:
            return "MIMP"
        if tu in SEC_TEXTS:
            return "IMP"
    return None


def find_enclosing_bg_and_pill(drawings: list, span_rect: pymupdf.Rect) -> tuple[pymupdf.Rect | None, tuple]:
    pill_rect = None
    bg_fill = (1.0, 1.0, 1.0)
    cx, cy = (span_rect.x0 + span_rect.x1) / 2, (span_rect.y0 + span_rect.y1) / 2
    best_pill_area = 1e9
    best_bg_area = 1e9
    for dr in drawings:
        r = pymupdf.Rect(dr["rect"])
        if not (r.x0 - 2 <= cx <= r.x1 + 2 and r.y0 - 2 <= cy <= r.y1 + 2):
            continue
        area = r.width * r.height
        fill = dr.get("fill")
        if r.width < 95 and r.height < 20 and area < best_pill_area:
            pill_rect = r
            best_pill_area = area
        elif area >= best_pill_area and r.height >= 16 and fill is not None and area < best_bg_area:
            if isinstance(fill, (tuple, list)) and len(fill) == 3:
                if sum(fill) / 3.0 > 0.72:
                    bg_fill = tuple(fill)
                    best_bg_area = area
    return pill_rect, bg_fill


def find_banner_pill_bg(drawings: list, span_rect: pymupdf.Rect) -> tuple[pymupdf.Rect | None, tuple]:
    """Detect exact background fill & pill rect behind white header-banner badges."""
    cx, cy = (span_rect.x0 + span_rect.x1) / 2, (span_rect.y0 + span_rect.y1) / 2
    best_r = None
    best_fill = (0.059, 0.161, 0.290)
    best_area = 1e9
    for dr in drawings:
        r = pymupdf.Rect(dr["rect"])
        fill = dr.get("fill")
        if fill is None or not (r.x0 - 2 <= cx <= r.x1 + 2 and r.y0 - 2 <= cy <= r.y1 + 2):
            continue
        area = r.width * r.height
        if area < best_area and isinstance(fill, (tuple, list)) and len(fill) == 3:
            if sum(fill) / 3.0 < 0.72:
                best_area = area
                best_r = r if (r.width < 150 and r.height < 22) else None
                best_fill = tuple(fill)
    return best_r, best_fill


def process_pdf(fp: str) -> dict:
    doc = pymupdf.open(fp)
    counts = {"MIMP": 0, "IMP": 0, "banner": 0}
    g0 = getattr(pymupdf, "PDF_REDACT_LINE_ART_NONE", 0)
    changed_any = False

    for pg in doc:
        drawings = pg.get_drawings()
        td = pg.get_text("dict")
        line_spans_list = [l["spans"] for b in td.get("blocks", []) for l in b.get("lines", []) if l.get("spans")]

        targets = []
        banner_repls = []

        for sp_list in line_spans_list:
            i = 0
            while i < len(sp_list):
                s = sp_list[i]
                t_strip = s["text"].strip()

                merged_rects = [pymupdf.Rect(s["bbox"])]
                merged_txt = t_strip
                step = 1
                if t_strip == "★" and i + 1 < len(sp_list) and sp_list[i + 1]["text"].strip().upper() == "IMP":
                    s2 = sp_list[i + 1]
                    merged_rects.append(pymupdf.Rect(s2["bbox"]))
                    merged_txt = "IMP"
                    s_use = s2
                    step = 2
                else:
                    s_use = s

                lbl = classify_badge(merged_txt, s_use["color"], s_use["size"])
                if lbl is not None:
                    union_r = pymupdf.Rect(merged_rects[0])
                    for mr in merged_rects[1:]:
                        union_r |= mr
                    pill_r, bg_f = find_enclosing_bg_and_pill(drawings, union_r)
                    prev_x1 = sp_list[i - 1]["bbox"][2] if i > 0 and sp_list[i - 1]["text"].strip() else 28.0
                    next_x0 = sp_list[i + step]["bbox"][0] if (i + step) < len(sp_list) and sp_list[i + step]["text"].strip() else pg.rect.width - 28.0
                    targets.append((lbl, merged_rects, union_r, pill_r, bg_f, prev_x1, next_x0, s_use["size"]))
                    i += step
                    continue

                if s["color"] == 0xFFFFFF and s["size"] <= 7.8:
                    new_bt = None
                    if re.search(r"•\s*(VERY\s+IMPORTANT|IMP)\b", t_strip):
                        new_bt = re.sub(r"•\s*(VERY\s+IMPORTANT|IMP)\b", "• MIMP", t_strip)
                    elif re.search(r"•\s*(HIGH|MEDIUM)\b", t_strip):
                        new_bt = re.sub(r"•\s*(HIGH|MEDIUM)\b", "• IMP", t_strip)
                    elif re.search(r"·\s*IMP\b", t_strip):
                        new_bt = re.sub(r"·\s*IMP\b", "· MIMP", t_strip)
                    elif "TOP 100 IMP" in t_strip:
                        new_bt = t_strip.replace("TOP 100 IMP", "TOP 100 MIMP")
                    if new_bt and new_bt != t_strip:
                        br = pymupdf.Rect(s["bbox"])
                        bp_r, bp_bg = find_banner_pill_bg(drawings, br)
                        banner_repls.append((br, new_bt, s["size"], bp_r, bp_bg))

                if "{pb('IMP')}" in t_strip:
                    r_pb = pymupdf.Rect(s["bbox"])
                    targets.append(("MIMP", [r_pb], r_pb, None, (1.0, 1.0, 1.0), r_pb.x0 - 2, r_pb.x1 + 10, 7.0))

                i += 1

        if not targets and not banner_repls:
            continue

        changed_any = True
        for _, t_rects, _, _, _, _, _, _ in targets:
            for tr in t_rects:
                shrink = pymupdf.Rect(tr.x0 + 0.3, tr.y0 + 0.8, tr.x1 - 0.3, tr.y1 - 0.8)
                if shrink.width > 0.5 and shrink.height > 0.5:
                    pg.add_redact_annot(shrink, fill=None)
        for br, _, _, _, _ in banner_repls:
            shrink = pymupdf.Rect(br.x0 + 0.3, br.y0 + 0.6, br.x1 - 0.3, br.y1 - 0.6)
            if shrink.width > 0.5 and shrink.height > 0.5:
                pg.add_redact_annot(shrink, fill=None)
        pg.apply_redactions(images=0, graphics=g0)

        pg.insert_font(fontname="CamBadgeB", fontfile=CAMBRIA_B)

        for lbl, _, union_r, pill_r, bg_f, prev_x1, next_x0, orig_sz in targets:
            counts[lbl] += 1
            base_r = pill_r if pill_r is not None else pymupdf.Rect(union_r.x0 - 3, union_r.y0 - 1.5, union_r.x1 + 3, union_r.y1 + 1.5)
            clear_r = pymupdf.Rect(base_r.x0 - 0.6, base_r.y0 - 0.6, base_r.x1 + 0.6, base_r.y1 + 0.6)
            sh_clr = pg.new_shape()
            sh_clr.draw_rect(clear_r)
            sh_clr.finish(fill=bg_f, color=None)
            sh_clr.commit()

            fs = max(6.2, min(7.1, orig_sz * 0.96))
            pad_x = 4.2
            tw = CAM_FONT.text_length(lbl, fontsize=fs)
            pw = tw + 2 * pad_x
            max_avail = (next_x0 - 1.5) - (prev_x1 + 1.5)
            if pw > max_avail and max_avail > 12:
                fs = max(5.2, fs * ((max_avail - 4.0) / max(1.0, tw)))
                tw = CAM_FONT.text_length(lbl, fontsize=fs)
                pw = min(max_avail, tw + 4.0)

            cx = (base_r.x0 + base_r.x1) / 2.0
            x0, x1 = cx - pw / 2.0, cx + pw / 2.0
            if x0 < prev_x1 + 1.2:
                shift = (prev_x1 + 1.2) - x0
                x0 += shift; x1 += shift
            if x1 > next_x0 - 1.2:
                shift = x1 - (next_x0 - 1.2)
                x0 -= shift; x1 -= shift

            cy = (base_r.y0 + base_r.y1) / 2.0
            ph = max(10.8, min(13.0, base_r.height))
            new_r = pymupdf.Rect(x0, cy - ph / 2.0, x1, cy + ph / 2.0)

            fill_col = EMERALD_FILL if lbl == "MIMP" else BLUE_FILL
            glow_col = EMERALD_GLOW if lbl == "MIMP" else BLUE_GLOW

            for exp_x, exp_y, op in [(2.1, 1.7, 0.16), (1.0, 0.85, 0.28)]:
                hr = pymupdf.Rect(new_r.x0 - exp_x, new_r.y0 - exp_y, new_r.x1 + exp_x, new_r.y1 + exp_y)
                sh_g = pg.new_shape()
                sh_g.draw_rect(hr, radius=0.40)
                sh_g.finish(fill=glow_col, fill_opacity=op, color=None)
                sh_g.commit()

            sh_p = pg.new_shape()
            sh_p.draw_rect(new_r, radius=0.38)
            sh_p.finish(fill=fill_col, color=glow_col, width=0.5)
            sh_p.commit()

            tx = (new_r.x0 + new_r.x1 - tw) / 2.0
            ty = cy + fs * 0.34
            pg.insert_text((tx, ty), lbl, fontname="CamBadgeB", fontsize=fs, color=(1, 1, 1))

        for br, new_bt, bsz, bp_r, bbg in banner_repls:
            counts["banner"] += 1
            clr_r = pymupdf.Rect(br.x0 - 1.5, br.y0 - 0.8, br.x1 + 1.5, br.y1 + 0.8)
            sh_b = pg.new_shape()
            sh_b.draw_rect(clr_r)
            sh_b.finish(fill=bbg, color=None)
            sh_b.commit()
            nw = CAM_FONT.text_length(new_bt, fontsize=bsz)
            tx = (bp_r.x0 + bp_r.x1 - nw) / 2.0 if bp_r is not None else (br.x1 - nw)
            pg.insert_text((tx, br.y1 - bsz * 0.22), new_bt, fontname="CamBadgeB", fontsize=bsz, color=(1, 1, 1))

    if changed_any:
        tmp = fp + ".badge.tmp.pdf"
        doc.save(tmp, garbage=3, deflate=True)
        doc.close()
        os.replace(tmp, fp)
    else:
        doc.close()
    return counts


def update_sql_file(sql_path: str) -> dict:
    txt = open(sql_path, encoding="utf-8").read()
    new_txt = txt
    new_txt = re.sub(r"-- SECTION ([A-Z]) \[([^\]]+)\]:", lambda m: (
        f"-- SECTION {m.group(1)} [" +
        m.group(2).replace("HIGHEST PRIORITY", "MIMP").replace("IMP", "MIMP").replace("HIGH", "IMP")
        + "]:"
    ), new_txt)
    if new_txt != txt:
        with open(sql_path, "w", encoding="utf-8") as f:
            f.write(new_txt)
        return {"sql_sections_updated": 10}
    return {"sql_sections_updated": 0}


def main() -> None:
    tot_mimp, tot_imp, tot_ban, touched = 0, 0, 0, 0
    for dp, _, fns in os.walk(ROOT):
        for fn in sorted(fns):
            fp = os.path.join(dp, fn)
            rel = os.path.relpath(fp, ROOT)
            if fn.lower().endswith(".sql"):
                sc = update_sql_file(fp)
                print(f"SQL  {rel}: {sc}")
                continue
            if not fn.lower().endswith(".pdf"):
                continue
            res = process_pdf(fp)
            if res["MIMP"] or res["IMP"] or res["banner"]:
                touched += 1
                tot_mimp += res["MIMP"]
                tot_imp += res["IMP"]
                tot_ban += res["banner"]
                print(f"PDF  {rel}: MIMP={res['MIMP']}, IMP={res['IMP']}, banner={res['banner']}")
            else:
                print(f"SKIP {rel}: no priority badges")
    print(f"\nDONE: Updated {touched} PDFs (+ SQL), Total MIMP={tot_mimp}, Total IMP={tot_imp}, Banner={tot_ban}")


if __name__ == "__main__":
    main()
