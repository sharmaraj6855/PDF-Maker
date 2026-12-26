"""
Updates EVERY PDF inside f:/PDF Maker/BPSC TRE 4.0/ to meet 3 layout rules:
  1. Every cell in an Exam-Relevance Priority column displays all three centered
     glowing rounded badges: MIMP (#059669 Emerald)  IMP (#2563EB Electric Blue)
     PYQ (#7C3AED Royal Violet), with bold white Cambria text.
  2. ALL multi-column table cells (headers, modules, descriptions, values, etc.)
     are horizontally center-aligned within their exact cell boundaries, shifting
     text spans and inline highlight rectangles accurately while preserving fonts/colors.
  3. Every page gets an attractive dual-color stylish header pill in the top-right
     corner (`CH 01 • MIMP`, `CH 02 • MIMP`, ...) above existing banners/headers.

Preserves 100% of study content, explanations, questions, answers, examples,
formulas, code, file names, folder structure, TOC links & outline bookmarks.
"""
from __future__ import annotations
import os
import sys
import pymupdf

ROOT = r"f:\PDF Maker\BPSC TRE 4.0"

F_PATH = {
    "CambriaR": r"C:\Windows\Fonts\cambria.ttc",
    "CambriaB": r"C:\Windows\Fonts\cambriab.ttf",
    "CambriaI": r"C:\Windows\Fonts\cambriai.ttf",
    "CambriaBI": r"C:\Windows\Fonts\cambriaz.ttf",
    "ConsolaR": r"C:\Windows\Fonts\consola.ttf",
    "ConsolaB": r"C:\Windows\Fonts\consolab.ttf",
}
CAM_B_FONT = pymupdf.Font(fontfile=F_PATH["CambriaB"])
g0 = getattr(pymupdf, "PDF_REDACT_LINE_ART_NONE", 0)

EMERALD_FILL = (5 / 255, 150 / 255, 105 / 255)   # #059669
EMERALD_GLOW = (16 / 255, 185 / 255, 129 / 255)  # #10B981
BLUE_FILL    = (37 / 255, 99 / 255, 235 / 255)   # #2563EB
BLUE_GLOW    = (96 / 255, 165 / 255, 250 / 255)  # #60A5FA
VIOLET_FILL  = (124 / 255, 58 / 255, 237 / 255)  # #7C3AED
VIOLET_GLOW  = (167 / 255, 139 / 255, 250 / 255) # #A78BFA

HDR_INDIGO   = (30 / 255, 58 / 255, 138 / 255)   # #1E3A8A
HDR_TEAL     = (13 / 255, 115 / 255, 119 / 255)  # #0D7377
HDR_GOLD     = (251 / 255, 191 / 255, 36 / 255)  # #FBBF24
HDR_RIM      = (56 / 255, 189 / 255, 248 / 255)  # #38BDF8

PRIO_HDR_NAMES = {"Priority", "Priority Tier", "Tag"}


def _pick_font_key(font_str: str, flags: int) -> str:
    fl = (font_str or "").lower()
    is_bold = ("bold" in fl) or bool(flags & 16)
    is_ital = ("italic" in fl or "oblique" in fl) or bool(flags & 2)
    if "consola" in fl or "mono" in fl or "courier" in fl:
        return "ConsolaB" if is_bold else "ConsolaR"
    if is_bold and is_ital:
        return "CambriaBI"
    if is_bold:
        return "CambriaB"
    if is_ital:
        return "CambriaI"
    return "CambriaR"


def _int_to_rgb(c: int) -> tuple[float, float, float]:
    return (((c >> 16) & 255) / 255.0, ((c >> 8) & 255) / 255.0, (c & 255) / 255.0)


def _cluster_vals(vals: list[float], tol: float = 2.0) -> list[float]:
    if not vals:
        return []
    sv = sorted(vals)
    out = [[sv[0]]]
    for v in sv[1:]:
        if v - out[-1][-1] <= tol:
            out[-1].append(v)
        else:
            out.append([v])
    return [sum(g) / len(g) for g in out]


def detect_table_grids(drawings: list, page_spans: list[dict]) -> list[dict]:
    """
    Reconstruct every multi-column HTML/ReportLab table cleanly:
      - Collects touching horizontal row cells (`<td>`/`<th>` filled rects AND stroked cells)
      - Bridges unfilled odd white rows cleanly between alternating shaded rows (and trailing row!)
      - Supports colspan rows automatically.
    """
    cand_cells = []  # (Rect, fill_rgb_or_white)
    h_rules = []     # (y, x0, x1)

    for dr in drawings:
        r = pymupdf.Rect(dr["rect"])
        fill = dr.get("fill")
        stroke = dr.get("color")
        if r.height <= 1.8 and r.width >= 35:
            h_rules.append(((r.y0 + r.y1) / 2.0, r.x0, r.x1))
        elif 12.0 <= r.height <= 165.0 and 14.0 <= r.width <= 495.0:
            if r.width < 95 and r.height < 16:
                continue  # skip tiny pills
            if fill is not None and isinstance(fill, (tuple, list)) and len(fill) == 3:
                cand_cells.append((r, tuple(fill)))
            elif stroke is not None:
                cand_cells.append((r, (1.0, 1.0, 1.0)))

    # Deduplicate overlapping rects at same box (keep last drawn / non-white fill)
    by_y_band: list[tuple[float, float, list[tuple[pymupdf.Rect, tuple]]]] = []
    for r, col in cand_cells:
        placed = False
        for idx_b, (by0, by1, arr) in enumerate(by_y_band):
            if abs(by0 - r.y0) <= 1.8 and abs(by1 - r.y1) <= 1.8:
                arr.append((r, col))
                placed = True
                break
        if not placed:
            by_y_band.append((r.y0, r.y1, [(r, col)]))

    # Build confirmed horizontal rows of >= 2 touching contiguous cells
    confirmed_rows = []
    for ry0, ry1, arr in sorted(by_y_band, key=lambda t: t[0]):
        arr.sort(key=lambda t: t[0].x0)
        # Merge duplicate rects with nearly same (x0, x1) keeping darker/newer fill
        dedup = []
        for r, col in arr:
            if dedup and abs(dedup[-1][0].x0 - r.x0) <= 2.0 and abs(dedup[-1][0].x1 - r.x1) <= 2.0:
                if sum(col) < sum(dedup[-1][1]) or sum(dedup[-1][1]) > 0.99:
                    dedup[-1] = (r, col)
            else:
                dedup.append((r, col))
        # Group into horizontal runs where prev.x1 touches next.x0 within 3.5pt
        runs = [[dedup[0]]]
        for item in dedup[1:]:
            if abs(item[0].x0 - runs[-1][-1][0].x1) <= 3.5:
                runs[-1].append(item)
            else:
                runs.append([item])
        for run in runs:
            if len(run) >= 2:
                # Filter out 2+ box layout grids that are > 90pt tall and hold whole cards (only pick table rows, i.e., row0 height<=55 or >=3 rows)
                xs_run = [run[0][0].x0] + [c[0].x1 for c in run]
                confirmed_rows.append({
                    "y0": ry0, "y1": ry1,
                    "x0": xs_run[0], "x1": xs_run[-1],
                    "xs": xs_run,
                    "cells": run,
                })

    if not confirmed_rows:
        return []

    # Group confirmed rows into vertical tables by matching outer (x0, x1) & close y proximity
    tables_raw: list[list[dict]] = []
    for cr_row in confirmed_rows:
        placed = False
        for tbl in reversed(tables_raw):
            last = tbl[-1]
            if abs(last["x0"] - cr_row["x0"]) <= 6.0 and abs(last["x1"] - cr_row["x1"]) <= 6.0:
                if 0 <= cr_row["y0"] - last["y1"] <= 95.0:
                    tbl.append(cr_row)
                    placed = True
                    break
        if not placed:
            tables_raw.append([cr_row])

    out_tables = []
    for tbl in tables_raw:
        # Must have >= 2 rows (either >= 2 confirmed rows OR 1 header + 1 odd white row below)
        tx0 = min(r["x0"] for r in tbl)
        tx1 = max(r["x1"] for r in tbl)
        # Canonical column xs from header row (row 0) or modal xs
        hdr_xs = tbl[0]["xs"]

        # Build complete row list, filling any white gap rows cleanly!
        full_rows = []
        for idx_r, r_obj in enumerate(tbl):
            if idx_r > 0:
                gap_y0, gap_y1 = tbl[idx_r - 1]["y1"], r_obj["y0"]
                if gap_y1 - gap_y0 >= 10.0:
                    # Check intermediate horizontal rule lines inside gap
                    inner_ys = sorted([
                        hy for (hy, hx0, hx1) in h_rules
                        if gap_y0 + 6.0 <= hy <= gap_y1 - 6.0 and hx0 <= tx0 + 20 and hx1 >= tx1 - 20
                    ])
                    splits = [gap_y0] + _cluster_vals(inner_ys, tol=2.0) + [gap_y1]
                    for si in range(len(splits) - 1):
                        wy0, wy1 = splits[si], splits[si + 1]
                        if wy1 - wy0 >= 10.0:
                            w_cells = [(pymupdf.Rect(hdr_xs[ci], wy0, hdr_xs[ci + 1], wy1), (1.0, 1.0, 1.0))
                                       for ci in range(len(hdr_xs) - 1)]
                            full_rows.append({"y0": wy0, "y1": wy1, "cells": w_cells})
            full_rows.append({"y0": r_obj["y0"], "y1": r_obj["y1"], "cells": r_obj["cells"]})

        # Keep valid multi-row tables ONLY inside confirmed grid rows (never guess trailing fake rows into adjacent cards!)
        if len(full_rows) >= 2 and (tbl[0]["y1"] - tbl[0]["y0"] <= 55.0 or len(full_rows) >= 3):
            out_tables.append({
                "xs": hdr_xs,
                "rows": full_rows,
            })

    return out_tables


def _draw_glow_pill(pg, rect: pymupdf.Rect, text: str, fill_col: tuple, glow_col: tuple, fs: float) -> None:
    for ex, ey, op in [(1.5, 1.2, 0.16), (0.75, 0.65, 0.28)]:
        hr = pymupdf.Rect(rect.x0 - ex, rect.y0 - ey, rect.x1 + ex, rect.y1 + ey)
        sh_g = pg.new_shape()
        sh_g.draw_rect(hr, radius=0.38)
        sh_g.finish(fill=glow_col, fill_opacity=op, color=None)
        sh_g.commit()
    sh_p = pg.new_shape()
    sh_p.draw_rect(rect, radius=0.38)
    sh_p.finish(fill=fill_col, color=glow_col, width=0.45)
    sh_p.commit()
    tw = CAM_B_FONT.text_length(text, fontsize=fs)
    tx = (rect.x0 + rect.x1 - tw) / 2.0
    cy = (rect.y0 + rect.y1) / 2.0
    ty = cy + fs * 0.34
    pg.insert_text((tx, ty), text, fontname="CambriaB", fontsize=fs, color=(1, 1, 1))


def _draw_top_right_ch_badge(pg, page_num: int) -> None:
    ch_str = f"CH {page_num:02d}"
    dot_str = "•"
    imp_str = "MIMP"
    fs = 7.0
    w_ch = CAM_B_FONT.text_length(ch_str, fontsize=fs)
    w_dot = CAM_B_FONT.text_length(dot_str, fontsize=fs)
    w_imp = CAM_B_FONT.text_length(imp_str, fontsize=fs)

    pad_l, pad_mid, pad_r = 5.5, 4.0, 5.5
    left_w = w_ch + pad_l + pad_mid
    dot_w = w_dot + 3.0
    right_w = w_imp + pad_mid + pad_r
    tot_w = left_w + dot_w + right_w

    x1 = 562.0
    x0 = x1 - tot_w
    y0, y1 = 8.5, 22.0
    cap_r = pymupdf.Rect(x0, y0, x1, y1)

    sh_clr = pg.new_shape()
    sh_clr.draw_rect(pymupdf.Rect(x0 - 16, 6.5, x1 + 4, 24.0))
    sh_clr.finish(fill=(1, 1, 1), color=None)
    sh_clr.commit()

    for ex, ey, op in [(2.2, 1.5, 0.14), (1.0, 0.75, 0.24)]:
        sh_g = pg.new_shape()
        sh_g.draw_rect(pymupdf.Rect(x0 - ex, y0 - ey, x1 + ex, y1 + ey), radius=0.48)
        sh_g.finish(fill=EMERALD_GLOW, fill_opacity=op, color=None)
        sh_g.commit()

    sh_l = pg.new_shape()
    sh_l.draw_rect(cap_r, radius=0.46)
    sh_l.finish(fill=HDR_INDIGO, color=None)
    sh_l.commit()

    split_x = x0 + left_w + dot_w * 0.5
    sh_r = pg.new_shape()
    sh_r.draw_rect(pymupdf.Rect(split_x, y0, x1, y1), radius=0.46)
    sh_r.finish(fill=EMERALD_FILL, color=None)
    sh_r.commit()
    sh_mid = pg.new_shape()
    sh_mid.draw_rect(pymupdf.Rect(split_x - dot_w * 0.5, y0, split_x + dot_w * 0.5, y1))
    sh_mid.finish(fill=HDR_TEAL, color=None)
    sh_mid.commit()

    sh_rim = pg.new_shape()
    sh_rim.draw_rect(cap_r, radius=0.46)
    sh_rim.finish(fill=None, color=HDR_RIM, width=0.6)
    sh_rim.commit()

    cy = (y0 + y1) / 2.0 + fs * 0.34
    pg.insert_text((x0 + pad_l + 1.5, cy), ch_str, fontname="CambriaB", fontsize=fs, color=(1, 1, 1))
    pg.insert_text((x0 + left_w + (dot_w - w_dot) / 2.0, cy), dot_str, fontname="CambriaB", fontsize=fs, color=HDR_GOLD)
    pg.insert_text((x1 - pad_r - w_imp - 1.0, cy), imp_str, fontname="CambriaB", fontsize=fs, color=(1, 1, 1))


def process_pdf(fp: str, dst_pdf: str | None = None) -> dict:
    doc = pymupdf.open(fp)
    out_path = dst_pdf or fp
    stats = {"prio_cells": 0, "centered_lines": 0, "pages_hdr": 0}

    for pi, pg in enumerate(doc, 1):
        drawings = pg.get_drawings()
        td = pg.get_text("dict")
        page_spans = [
            s for b in td.get("blocks", []) for l in b.get("lines", [])
            for s in l.get("spans", []) if s["text"].strip()
        ]

        topr_redacts = [
            pymupdf.Rect(s["bbox"]) for s in page_spans
            if s["bbox"][1] < 24.0 and s["bbox"][0] >= 440.0
        ]

        grids = detect_table_grids(drawings, page_spans)
        prio_col_rects = []
        center_ops = []

        def spans_in_rect(cr: pymupdf.Rect) -> list[list[dict]]:
            by_y: list[tuple[float, list[dict]]] = []
            for s in page_spans:
                sb = s["bbox"]
                scx, scy = (sb[0] + sb[2]) * 0.5, (sb[1] + sb[3]) * 0.5
                if cr.x0 - 1.0 <= scx <= cr.x1 + 1.0 and cr.y0 - 1.0 <= scy <= cr.y1 + 1.0:
                    by = s["origin"][1]
                    placed = False
                    for gy, sp_arr in by_y:
                        if abs(gy - by) <= 2.2:
                            sp_arr.append(s)
                            placed = True
                            break
                    if not placed:
                        by_y.append((by, [s]))
            for _, sp_arr in by_y:
                sp_arr.sort(key=lambda sp: sp["bbox"][0])
            return [sp_arr for _, sp_arr in sorted(by_y, key=lambda t: t[0])]

        for g in grids:
            rows = g["rows"]
            hdr_cells = rows[0]["cells"]
            prio_col_xs: set[tuple[float, float]] = set()
            for cr, _ in hdr_cells:
                h_lines = spans_in_rect(cr)
                htxt = " ".join(s["text"].strip() for ln in h_lines for s in ln).strip()
                if htxt in PRIO_HDR_NAMES:
                    has_badge = False
                    for dr_row in rows[1:]:
                        for dcr, _ in dr_row["cells"]:
                            if abs(dcr.x0 - cr.x0) <= 3.5 and abs(dcr.x1 - cr.x1) <= 3.5:
                                for ln in spans_in_rect(dcr):
                                    for s in ln:
                                        if s["text"].strip() in ("MIMP", "IMP", "PYQ", "High", "Medium", "Low") and s["size"] <= 7.8:
                                            has_badge = True
                                            break
                    if has_badge:
                        prio_col_xs.add((round(cr.x0, 1), round(cr.x1, 1)))

            for r_idx, r_obj in enumerate(rows):
                for cr, cbg in r_obj["cells"]:
                    is_prio_data_cell = (r_idx > 0) and any(abs(cr.x0 - px0) <= 3.5 and abs(cr.x1 - px1) <= 3.5 for px0, px1 in prio_col_xs)
                    if is_prio_data_cell:
                        prio_col_rects.append((cr, cbg))
                        continue
                    vlines = spans_in_rect(cr)
                    if not vlines:
                        continue
                    line_shifts = []
                    cell_cx = (cr.x0 + cr.x1) * 0.5
                    for sp_arr in vlines:
                        lx0 = min(s["bbox"][0] for s in sp_arr)
                        lx1 = max(s["bbox"][2] for s in sp_arr)
                        dx = cell_cx - (lx0 + lx1) * 0.5
                        if lx0 + dx < cr.x0 + 1.5:
                            dx = (cr.x0 + 1.5) - lx0
                        if lx1 + dx > cr.x1 - 1.5:
                            dx = (cr.x1 - 1.5) - lx1
                        if abs(dx) >= 1.2:
                            line_shifts.append((sp_arr, dx))
                    if line_shifts:
                        center_ops.append((cr, cbg, line_shifts))

        redact_rects = list(topr_redacts)
        for pcr, _ in prio_col_rects:
            redact_rects.append(pymupdf.Rect(pcr.x0 + 1.0, pcr.y0 + 1.0, pcr.x1 - 1.0, pcr.y1 - 1.0))

        needed_fonts = {"CambriaB"}
        cell_inline_draws = []
        for cr, cbg, line_shifts in center_ops:
            line_rects = []
            for sp_arr, dx in line_shifts:
                lr = pymupdf.Rect(min(s["bbox"][0] for s in sp_arr), min(s["bbox"][1] for s in sp_arr),
                                  max(s["bbox"][2] for s in sp_arr), max(s["bbox"][3] for s in sp_arr))
                line_rects.append((lr, dx, sp_arr))
                redact_rects.append(pymupdf.Rect(lr.x0 + 0.2, lr.y0 + 0.4, lr.x1 - 0.2, lr.y1 - 0.4))
                for s in sp_arr:
                    needed_fonts.add(_pick_font_key(s["font"], s["flags"]))
            matched_dr = []
            for dr in drawings:
                dr_r = pymupdf.Rect(dr["rect"])
                if dr_r.x0 >= cr.x0 + 0.8 and dr_r.x1 <= cr.x1 - 0.8 and dr_r.y0 >= cr.y0 + 0.8 and dr_r.y1 <= cr.y1 - 0.8:
                    if dr_r.height <= 15.0 and dr_r.width < cr.width - 3.5 and (dr.get("fill") is not None or dr.get("color") is not None):
                        dcy = (dr_r.y0 + dr_r.y1) * 0.5
                        for lr, dx, _ in line_rects:
                            if lr.y0 - 2.5 <= dcy <= lr.y1 + 2.5:
                                matched_dr.append((dr_r, dr.get("fill"), dr.get("color"), dr.get("width") or 0.5, dx))
                                break
            cell_inline_draws.append((cr, cbg, matched_dr, line_shifts))

        for rr in redact_rects:
            if rr.width > 0.4 and rr.height > 0.4:
                pg.add_redact_annot(rr, fill=None)
        if redact_rects:
            pg.apply_redactions(images=0, graphics=g0)

        for fk in needed_fonts:
            fp_ttf = F_PATH.get(fk)
            if fp_ttf and os.path.exists(fp_ttf):
                pg.insert_font(fontname=fk, fontfile=fp_ttf)

        for cr, cbg, matched_dr, line_shifts in cell_inline_draws:
            for dr_r, _, _, _, _ in matched_dr:
                sh_e = pg.new_shape()
                sh_e.draw_rect(pymupdf.Rect(dr_r.x0 - 2.2, dr_r.y0 - 1.8, dr_r.x1 + 2.2, dr_r.y1 + 1.8))
                sh_e.finish(fill=cbg, color=None)
                sh_e.commit()
            for dr_r, fcol, scol, sw, dx in matched_dr:
                nr = pymupdf.Rect(dr_r.x0 + dx, dr_r.y0, dr_r.x1 + dx, dr_r.y1)
                sh_n = pg.new_shape()
                sh_n.draw_rect(nr, radius=0.25 if fcol is not None else None)
                sh_n.finish(fill=fcol, color=scol, width=sw)
                sh_n.commit()
            for sp_arr, dx in line_shifts:
                stats["centered_lines"] += 1
                for s in sp_arr:
                    fk = _pick_font_key(s["font"], s["flags"])
                    col = _int_to_rgb(s["color"])
                    pg.insert_text((s["origin"][0] + dx, s["origin"][1]), s["text"], fontname=fk, fontsize=s["size"], color=col)

        for cr, cbg in prio_col_rects:
            stats["prio_cells"] += 1
            sh_c = pg.new_shape()
            sh_c.draw_rect(pymupdf.Rect(cr.x0 + 0.9, cr.y0 + 0.9, cr.x1 - 0.9, cr.y1 - 0.9))
            sh_c.finish(fill=cbg, color=None)
            sh_c.commit()

            cw = cr.width - 2.4
            ch = cr.height
            fs = 4.9 if cw >= 50.0 else (4.6 if cw >= 43.0 else 4.25)
            pad_x = 2.4 if cw >= 46.0 else 2.0
            gap = 1.4 if cw >= 46.0 else 1.0

            specs = [
                ("MIMP", EMERALD_FILL, EMERALD_GLOW),
                ("IMP",  BLUE_FILL,    BLUE_GLOW),
                ("PYQ",  VIOLET_FILL,  VIOLET_GLOW),
            ]
            widths = [CAM_B_FONT.text_length(t, fontsize=fs) + 2 * pad_x for t, _, _ in specs]
            tot_w = sum(widths) + gap * 2
            if tot_w > cw:
                scale = (cw - gap * 2 - 4.0) / max(1.0, sum(CAM_B_FONT.text_length(t, fontsize=fs) for t, _, _ in specs))
                fs = max(3.6, fs * scale)
                pad_x = 1.5
                widths = [CAM_B_FONT.text_length(t, fontsize=fs) + 2 * pad_x for t, _, _ in specs]
                tot_w = sum(widths) + gap * 2

            ph = max(8.6, min(11.2, ch - 3.6))
            cy = (cr.y0 + cr.y1) * 0.5
            cur_x = (cr.x0 + cr.x1 - tot_w) * 0.5
            for (lbl, fc, gc), bw in zip(specs, widths):
                br = pymupdf.Rect(cur_x, cy - ph * 0.5, cur_x + bw, cy + ph * 0.5)
                _draw_glow_pill(pg, br, lbl, fc, gc, fs)
                cur_x += bw + gap

        _draw_top_right_ch_badge(pg, pi)
        stats["pages_hdr"] += 1

    tmp = out_path + ".fmt.tmp.pdf"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    os.replace(tmp, out_path)
    return stats


def run_test() -> None:
    test_out = r"f:\PDF Maker\temp\center_test2"
    os.makedirs(test_out, exist_ok=True)
    samples = [
        ("OS_Notes", r"3.Operating_Systems\OS_Notes.pdf", [0, 8, 55]),
        ("CN_Notes", r"4.Computer_Networks\CN_Notes.pdf", [0, 1]),
        ("DL_Notes", r"7.Digital_Logic\DL_Notes.pdf", [0, 1]),
        ("COA_Notes", r"8.Computer_Organization_and_Architecture\COA_Notes.pdf", [0]),
        ("Prog_OOP_Notes", r"1.Programming_and_OOP\Prog_OOP_Notes.pdf", [3, 13]),
    ]
    for name, rel, pgs in samples:
        src = os.path.join(ROOT, rel)
        dst = os.path.join(test_out, f"{name}.pdf")
        st = process_pdf(src, dst)
        print(f"TEST {name}: {st}", flush=True)
        d = pymupdf.open(dst)
        for p0 in pgs:
            d[p0].get_pixmap(dpi=135).save(os.path.join(test_out, f"{name}_p{p0+1}.png"))
        d.close()


def run_all() -> None:
    tot_p, tot_c, tot_h, n_pdfs = 0, 0, 0, 0
    for dp, _, fns in os.walk(ROOT):
        for fn in sorted(fns):
            if not fn.lower().endswith(".pdf"):
                continue
            fp = os.path.join(dp, fn)
            rel = os.path.relpath(fp, ROOT)
            st = process_pdf(fp, None)
            n_pdfs += 1
            tot_p += st["prio_cells"]
            tot_c += st["centered_lines"]
            tot_h += st["pages_hdr"]
            print(f"OK {rel}: prio_cells={st['prio_cells']}, centered_lines={st['centered_lines']}, ch_hdrs={st['pages_hdr']}", flush=True)
    print(f"\nALL DONE: {n_pdfs} PDFs | Priority Cells (MIMP IMP PYQ)={tot_p} | Centered Table Lines={tot_c} | Top-Right CH Headers={tot_h}", flush=True)


if __name__ == "__main__":
    if "--test" in sys.argv:
        run_test()
    else:
        run_all()
