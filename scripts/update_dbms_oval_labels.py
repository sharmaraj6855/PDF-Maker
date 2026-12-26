"""
Fix `f:/PDF Maker/BPSC TRE 4.0/5.Database_Management_System/DBMS_Notes.pdf` per user clarification:
  1. REMOVE the newly added top-right yellow-highlighted oval (y=4..25) on all 51 pages,
     restoring the clean minimal transparent underlined text (`CH 01 • MIMP`, `CH 08 • IMP`, etc.,
     including fixing Page 1 so `CH 01 • MIMP` renders crisply above the line).
  2. Replace the opaque dark-yellow/amber `(0.961, 0.62, 0.043)` oval pill INSIDE the dark banner
     (`y=44..57`, `x>380`) on pages 2–12, 15–17, 19–29, and 34 with a sleek translucent
     frosted-glass oval (`#FFFFFF` @ 16% fill opacity, `#FFFFFF` @ 36% border opacity,
     matching Page 1, 30, 51, and `DSA_Notes.pdf`), preserving the banner gradient seamlessly.
  3. Preserve all 44 Page-1 clickable `LINK_GOTO` links, 68 nested bookmarks, footers, and content.
"""
from __future__ import annotations

import os
import re
import pymupdf

PDF_PATH = r"f:\PDF Maker\BPSC TRE 4.0\5.Database_Management_System\DBMS_Notes.pdf"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"
F_BLD = pymupdf.Font(fontfile=CAMBRIA_BLD)

IM0 = getattr(pymupdf, "PDF_REDACT_IMAGE_NONE", 0)
G_TOUCHED = getattr(pymupdf, "PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED", 1)

# Clean transparent top-right label colors (matching all other BPSC TRE 4.0 Notes PDFs)
NAVY_CH  = (15 / 255, 41 / 255, 74 / 255)    # #0F294A
TEAL_DOT = (13 / 255, 148 / 255, 136 / 255)  # #0D9488
MIMP_GRN = (5 / 255, 150 / 255, 105 / 255)   # #059669
IMP_BLU  = (37 / 255, 99 / 255, 235 / 255)   # #2563EB
LINE_L   = (3 / 255, 105 / 255, 161 / 255)   # #0369A1
LINE_R_M = (5 / 255, 150 / 255, 105 / 255)   # #059669
LINE_R_I = (37 / 255, 99 / 255, 235 / 255)   # #2563EB


def parse_top_right_label(pg: pymupdf.Page) -> tuple[str, str]:
    raw = " ".join(
        s["text"].strip()
        for b in pg.get_text("dict").get("blocks", []) if b.get("type") == 0
        for l in b.get("lines", []) if l["bbox"][1] < 26.0 and l["bbox"][0] > 420.0
        for s in l.get("spans", [])
    )
    raw = raw.replace("\xa0", " ").strip()
    m = re.search(r"(CH\s*\d+)\s*[•·\-]\s*(MIMP|IMP)", raw, re.IGNORECASE)
    if m:
        ch = re.sub(r"\s+", " ", m.group(1).upper()).strip()
        prio = m.group(2).upper().strip()
        return ch, prio
    return "CH 01", "MIMP"


def draw_clean_top_right_label(pg: pymupdf.Page, ch_str: str, prio_str: str) -> None:
    """Restore clean transparent underlined top-right label (no oval)."""
    fs = 8.4
    dot_str = " • "
    w_ch = F_BLD.text_length(ch_str, fontsize=fs)
    w_dot = F_BLD.text_length(dot_str, fontsize=fs)
    w_pr = F_BLD.text_length(prio_str, fontsize=fs)

    x1 = 562.0
    x0 = x1 - (w_ch + w_dot + w_pr)
    cy = 18.8

    tw1 = pymupdf.TextWriter(pg.rect)
    tw1.append((x0, cy), ch_str, font=F_BLD, fontsize=fs)
    tw1.write_text(pg, color=NAVY_CH, overlay=True)

    tw2 = pymupdf.TextWriter(pg.rect)
    tw2.append((x0 + w_ch, cy), dot_str, font=F_BLD, fontsize=fs)
    tw2.write_text(pg, color=TEAL_DOT, overlay=True)

    prio_col = MIMP_GRN if prio_str == "MIMP" else IMP_BLU
    tw3 = pymupdf.TextWriter(pg.rect)
    tw3.append((x0 + w_ch + w_dot, cy), prio_str, font=F_BLD, fontsize=fs)
    tw3.write_text(pg, color=prio_col, overlay=True)

    split_x = x0 + w_ch + w_dot * 0.5
    pg.draw_line((x0, 21.8), (split_x - 0.5, 21.8), color=LINE_L, width=0.8)
    pg.draw_line((split_x + 0.5, 21.8), (x1, 21.8), color=(LINE_R_M if prio_str == "MIMP" else LINE_R_I), width=0.8)


def find_dark_yellow_banner_pill(pg: pymupdf.Page) -> tuple[pymupdf.Rect | None, str | None]:
    """Detect opaque dark-yellow/amber (#F59E0B) oval inside the top banner."""
    pill_rects = []
    for dr in pg.get_drawings():
        r = dr["rect"]
        fill = dr.get("fill")
        if (
            fill is not None
            and 38.0 <= r.y0 <= 58.0
            and r.y1 <= 62.0
            and r.x0 > 380.0
            and 30.0 <= r.width <= 260.0
            and 8.0 <= r.height <= 22.0
            and fill[0] > 0.85 and 0.45 < fill[1] < 0.75 and fill[2] < 0.15
        ):
            pill_rects.append(r)
    if not pill_rects:
        return None, None

    # Expand union rect slightly to also clean any matching glass outer box around that pill
    ux0 = min(r.x0 for r in pill_rects) - 8.0
    uy0 = min(r.y0 for r in pill_rects) - 2.0
    ux1 = max(r.x1 for r in pill_rects) + 6.0
    uy1 = max(r.y1 for r in pill_rects) + 2.0
    search_r = pymupdf.Rect(ux0, uy0, ux1, uy1)

    txt = " ".join(
        s["text"].replace("\xa0", " ").strip()
        for b in pg.get_text("dict").get("blocks", []) if b.get("type") == 0
        for l in b.get("lines", []) if 40.0 <= l["bbox"][1] <= 58.0 and l["bbox"][0] >= ux0 - 15.0
        for s in l.get("spans", [])
    )
    txt = re.sub(r"\s+", " ", txt).strip()
    return search_r, txt


def draw_transparent_banner_pill(pg: pymupdf.Page, pill_text: str) -> None:
    """Draw sleek translucent frosted-glass oval pill inside the dark banner matching Page 1 & DSA_Notes."""
    fs = 7.4
    tw_w = F_BLD.text_length(pill_text, fontsize=fs)
    pad_x = 9.0
    pw = tw_w + 2.0 * pad_x
    x1 = 554.2
    x0 = x1 - pw
    y0, y1 = 44.2, 57.1
    rect = pymupdf.Rect(x0, y0, x1, y1)

    sh = pg.new_shape()
    sh.draw_rect(rect, radius=0.5)
    sh.finish(
        fill=(1.0, 1.0, 1.0),
        fill_opacity=0.16,
        color=(1.0, 1.0, 1.0),
        stroke_opacity=0.35,
        width=0.65,
    )
    sh.commit(overlay=True)

    cy = (y0 + y1) * 0.5 + fs * 0.34
    tw = pymupdf.TextWriter(pg.rect)
    tw.append((x0 + pad_x, cy), pill_text, font=F_BLD, fontsize=fs)
    tw.write_text(pg, color=(1.0, 1.0, 1.0), overlay=True)


def main() -> None:
    doc = pymupdf.open(PDF_PATH)
    orig_links = list(doc[0].get_links())
    orig_toc = doc.get_toc()

    fixed_banner_pills = 0
    for pno, pg in enumerate(doc, 1):
        pg.clean_contents()
        ch_str, prio_str = parse_top_right_label(pg)
        pill_rect, pill_text = find_dark_yellow_banner_pill(pg)

        # Redact new top-right yellow oval (y=4..25)
        pg.add_redact_annot(pymupdf.Rect(485.0, 4.0, 572.0, 25.0), fill=None)
        # Redact opaque dark-yellow inside-banner oval pill if present (y~42..59)
        if pill_rect is not None and pill_text:
            pg.add_redact_annot(pill_rect, fill=None)

        pg.apply_redactions(images=IM0, graphics=G_TOUCHED)

        # Redraw clean transparent top-right label (no oval)
        draw_clean_top_right_label(pg, ch_str, prio_str)

        # Redraw transparent frosted-glass oval pill inside banner
        if pill_rect is not None and pill_text:
            draw_transparent_banner_pill(pg, pill_text)
            fixed_banner_pills += 1

    if len(doc[0].get_links()) < len(orig_links):
        for lk in orig_links:
            doc[0].insert_link(lk)
    doc.set_toc(orig_toc)

    tmp_path = PDF_PATH + ".fix_tmp.pdf"
    doc.save(tmp_path, garbage=4, deflate=True)
    n_pages = len(doc)
    n_links = len(doc[0].get_links())
    n_toc = len(doc.get_toc())
    doc.close()
    os.replace(tmp_path, PDF_PATH)

    print(
        f"Cleaned {n_pages} pages of DBMS_Notes.pdf | transparent banner pills updated={fixed_banner_pills} "
        f"| p1_links={n_links} | toc={n_toc}"
    )


if __name__ == "__main__":
    main()
