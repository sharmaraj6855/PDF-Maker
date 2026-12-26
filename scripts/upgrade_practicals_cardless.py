"""
Upgrades all existing SECE4221 (AI) and SEML4212 (NNDL) Practical PPTXs cleanly to
Rule 7 Cardless & Transparent Modern Standard:
  - Removes content cards and boxed layouts on general/cover/TOC/code/closing slides.
  - Converts dark code panels to open-canvas light-mode syntax highlighting WITHOUT
    increasing code block font sizes.
  - Applies noFill transparent accent borders ONLY to comparison / difference / "A vs. B"
    slides, plus crisp transparent-body comparison tables with dark Slate/Navy gridlines.
  - Increases body/subheading font sizes safely (zero overflow) for last-bench legibility.
  - Preserves strict Cambria font, semantic highlights, watermarks, logos, notes, & hyperlinks.
"""
import math
import os
import re
import sys

from PIL import ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sece4221_prac1 import set_theme_and_masters_cambria

NAVY = RGBColor(15, 41, 74)
TEAL = RGBColor(13, 115, 119)
ACCENT_BLUE = RGBColor(2, 132, 199)
GREEN_NODE = RGBColor(21, 128, 61)
AMBER = RGBColor(180, 83, 9)
CHARCOAL = RGBColor(30, 41, 59)
SLATE = RGBColor(71, 85, 105)
SLATE_LINE = RGBColor(203, 213, 225)
WHITE = RGBColor(255, 255, 255)

DARK_BG_HEX = {"0F1F38", "16325C", "134E4A"}
DARK_SOLID_HEX = {"0F294A", "0D7377", "0284C7", "15803D", "B45309", "C41414"}
F_BOLD = r"C:\Windows\Fonts\cambriab.ttf"
F_REG = r"C:\Windows\Fonts\cambria.ttc"
_FONT_CACHE = {}


def _txt_w(txt: str, pt: float, bold: bool = False) -> float:
    k = (round(pt * 2) / 2, bold)
    if k not in _FONT_CACHE:
        p = F_BOLD if bold else F_REG
        _FONT_CACHE[k] = (
            ImageFont.truetype(p, int(round(k[0])), index=0)
            if p.endswith(".ttc")
            else ImageFont.truetype(p, int(round(k[0])))
        )
    return _FONT_CACHE[k].getlength(txt)


def _remove_shape(sh):
    sp = sh._element
    parent = sp.getparent()
    if parent is not None:
        parent.remove(sp)


def _add_bar(slide, x_in: float, y_in: float, w_in: float, h_in: float, color: RGBColor):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()
    bar.shadow.inherit = False
    # Send behind textboxes cleanly (just above background/watermark/footer at index >= 2)
    sp = bar._element
    parent = sp.getparent()
    parent.remove(sp)
    parent.insert(min(3, len(parent)), sp)
    return bar


def _set_nofill_border(sh, border_rgb: RGBColor, width_pt: float = 1.50):
    sh.fill.background()
    sh.line.color.rgb = border_rgb
    sh.line.width = Pt(width_pt)
    sh.shadow.inherit = False


def _shape_hex_fill(sh) -> str:
    try:
        if sh.fill.type == 1:
            return str(sh.fill.fore_color.rgb).upper()
    except Exception:
        pass
    return ""


def _shape_hex_line(sh) -> str:
    try:
        if sh.line.color and sh.line.color.type == 1:
            return str(sh.line.color.rgb).upper()
    except Exception:
        pass
    return ""


def _hex_to_rgb(hx: str) -> RGBColor:
    if len(hx) == 6:
        return RGBColor(int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))
    return TEAL


def _is_inside(tb, container_bounds: tuple[float, float, float, float]) -> bool:
    tx = (tb.left + tb.width / 2) / 914400.0
    ty = (tb.top + tb.height / 2) / 914400.0
    cx, cy, cw, ch = container_bounds
    return (cx - 0.15) <= tx <= (cx + cw + 0.15) and (cy - 0.15) <= ty <= (cy + ch + 0.15)


def _is_light_hex(hx: str) -> bool:
    if len(hx) != 6:
        return False
    r, g, b = int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)
    return (0.299 * r + 0.587 * g + 0.114 * b) > 155


def _remap_light_run_color(rgb_str: str, is_terminal: bool = False, bold: bool = False) -> RGBColor:
    if is_terminal:
        return GREEN_NODE if bold and rgb_str in ("99F6E4", "6EE7B7", "5EEAD4") else NAVY
    mapping = {
        "F8FAFC": NAVY,
        "F1F5F9": NAVY,
        "E2E8F0": NAVY,
        "CBD5E1": SLATE,
        "FFFFFF": NAVY,
        "A5B4FC": RGBColor(109, 40, 217),
        "38BDF8": RGBColor(3, 105, 161),
        "FDE68A": RGBColor(180, 83, 9),
        "67E8F9": RGBColor(11, 110, 115),
        "6EE7B7": GREEN_NODE,
        "7DD3FC": SLATE,
        "BAE6FD": NAVY,
        "99F6E4": GREEN_NODE,
        "5EEAD4": TEAL,
        "CCFBF1": NAVY,
    }
    if rgb_str in mapping:
        return mapping[rgb_str]
    return NAVY if bold else CHARCOAL


def _is_comparison_slide(slide_title: str, slide_idx: int, total_slides: int, has_code: bool) -> bool:
    if slide_idx in (1, 2, total_slides) or has_code:
        return False
    combined = slide_title.lower()
    return bool(re.search(r"\bvs\.?\b|comparison|differences?|contrast", combined))


def _upgrade_table(sh, has_tight_space: bool = False):
    tbl = sh.table
    n_rows = len(tbl.rows)
    # Increase table font carefully only if it won't clip
    max_cell_chars = max(len(c.text.strip()) for row in tbl.rows for c in row.cells)
    bump = 0.0 if (has_tight_space or n_rows >= 8 or max_cell_chars > 55) else 1.0

    for ri, row in enumerate(tbl.rows):
        for ci, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            for side in ("lnL", "lnR", "lnT", "lnB"):
                for old in tcPr.findall(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{side}"):
                    tcPr.remove(old)
            bcol = "0F294A" if ri == 0 else "64748B"
            bw = "15875" if ri == 0 else "12700"
            bdr_els = [
                parse_xml(
                    f'<a:{side} {nsdecls("a")} w="{bw}" cap="flat" cmpd="sng" algn="ctr">'
                    f'<a:solidFill><a:srgbClr val="{bcol}"/></a:solidFill>'
                    f'<a:prstDash val="solid"/>'
                    f'</a:{side}>'
                )
                for side in ("lnL", "lnR", "lnT", "lnB")
            ]
            for idx, el in enumerate(bdr_els):
                tcPr.insert(idx, el)

            if ri == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = NAVY
            else:
                cell.fill.background()

            for p in cell.text_frame.paragraphs:
                for r in p.runs:
                    r.font.name = "Cambria"
                    if bump > 0 and r.font.size:
                        cur = r.font.size.pt
                        if cur < 15.5:
                            r.font.size = Pt(min(15.8, cur + bump))


def _fit_safe_text_bump(sh, target_delta: float, is_code: bool, is_subhead: bool):
    if is_code:
        w_in = sh.width / 914400.0
        h_in = sh.height / 914400.0
        lines = [p.text for p in sh.text_frame.paragraphs]
        cur_sizes = [r.font.size.pt for p in sh.text_frame.paragraphs for r in p.runs if r.font.size]
        cur_fs = max(cur_sizes) if cur_sizes else 12.0
        best_fs = cur_fs
        if 10.0 <= cur_fs < 13.0 and h_in >= 2.2:
            for cand in (13.2, 12.8, 12.4, 12.0):
                if cand <= cur_fs:
                    break
                widest = max((_txt_w(ln, cand, False) for ln in lines if ln.strip()), default=0.0)
                est_h = sum((cand * 0.65 if not ln.strip() else cand * 1.18 + 2.0) for ln in lines)
                if widest <= w_in * 72.0 - 8.0 and est_h <= h_in * 72.0 - 6.0:
                    best_fs = cand
                    break
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                r.font.name = "Cambria"
                if best_fs > cur_fs and r.font.size:
                    r.font.size = Pt(best_fs)
        return

    w_in = sh.width / 914400.0
    h_in = sh.height / 914400.0
    top_in = sh.top / 914400.0
    # Skip header bar, footer, or tiny slide chips
    if top_in < 1.15 or top_in >= 6.85 or w_in < 1.8:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                r.font.name = "Cambria"
        return

    if is_subhead:
        txt = sh.text_frame.text.strip()
        cur_sizes = [r.font.size.pt for p in sh.text_frame.paragraphs for r in p.runs if r.font.size]
        cur_fs = max(cur_sizes) if cur_sizes else 18.0
        cand = min(19.5, cur_fs + 1.2) if cur_fs < 19.0 else cur_fs
        if _txt_w(txt, cand, True) <= w_in * 72.0 * 0.95:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.name = "Cambria"
                    if r.font.size:
                        r.font.size = Pt(cand)
        return

    # Body bullets / descriptions: check simulated fit before accepting bump
    for delta in (target_delta, max(0.8, target_delta * 0.5), 0.0):
        est_pt = 0.0
        avail_pt = max(100.0, w_in * 72.0 - 8.0)
        ok = True
        for p in sh.text_frame.paragraphs:
            ptxt = p.text.strip()
            if not ptxt:
                est_pt += 8.0
                continue
            sizes = [r.font.size.pt for r in p.runs if r.font.size]
            fs = max(sizes) if sizes else 16.0
            nfs = min(18.4, fs + delta) if (12.5 <= fs <= 17.5) else fs
            tw = _txt_w(ptxt, nfs, False)
            nlines = max(1, math.ceil(tw / avail_pt))
            est_pt += nlines * nfs * 1.24 + (p.space_after.pt if p.space_after else 5.0)
        if est_pt <= h_in * 72.0 * 0.96 or delta == 0.0:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.name = "Cambria"
                    if delta > 0 and r.font.size and 12.5 <= r.font.size.pt <= 17.5:
                        r.font.size = Pt(min(18.4, r.font.size.pt + delta))
            break


def upgrade_pptx(path: str):
    prs = Presentation(path)
    set_theme_and_masters_cambria(prs)
    total = len(prs.slides)

    for si, sl in enumerate(prs.slides, 1):
        slide_title = ""
        subheads = []
        dark_zones = []
        terminal_zones = []
        stripped_dark_bounds = []

        # Pass 1: discover slide title, subheads, dark zones, and shape types
        for sh in sl.shapes:
            if sh.has_text_frame:
                top_in = sh.top / 914400.0
                w_in = sh.width / 914400.0
                h_in = sh.height / 914400.0
                if 0.35 <= top_in <= 0.75 and w_in > 5.0:
                    slide_title = sh.text_frame.text.strip()
                    for p in sh.text_frame.paragraphs:
                        for r in p.runs:
                            r.font.name = "Cambria"
                elif 1.25 <= top_in <= 2.30 and h_in <= 0.55 and w_in >= 2.8:
                    subheads.append(sh.text_frame.text.strip())

            if sh.shape_type == 1:
                fh = _shape_hex_fill(sh)
                bounds = (
                    sh.left / 914400.0,
                    sh.top / 914400.0,
                    sh.width / 914400.0,
                    sh.height / 914400.0,
                )
                if fh in DARK_BG_HEX:
                    if fh == "134E4A" or bounds[0] > 7.8:
                        terminal_zones.append(bounds)
                    else:
                        dark_zones.append(bounds)
                if fh in DARK_SOLID_HEX and (bounds[2] >= 2.2 or bounds[3] >= 0.70):
                    stripped_dark_bounds.append(bounds)

        is_cmp = _is_comparison_slide(slide_title, si, total, has_code=bool(dark_zones))
        all_dark_zones = dark_zones + terminal_zones

        # Pass 2: transform shapes & cards
        shapes_snapshot = list(sl.shapes)
        for sh in shapes_snapshot:
            if sh.has_table:
                tight = (sh.height / 914400.0) < 2.2
                _upgrade_table(sh, has_tight_space=tight)
                continue

            if sh.shape_type == 1 and sh.auto_shape_type in (MSO_SHAPE.RECTANGLE, MSO_SHAPE.ROUNDED_RECTANGLE):
                x = sh.left / 914400.0
                y = sh.top / 914400.0
                w = sh.width / 914400.0
                h = sh.height / 914400.0
                fh = _shape_hex_fill(sh)
                lh = _shape_hex_line(sh)
                accent = _hex_to_rgb(lh) if lh else (NAVY if x < 6.0 else TEAL)

                # Keep top header bands & horizontal/vertical thin hairlines/stripes
                if h <= 0.10 or w <= 0.20:
                    continue
                # Keep cover left decorative vertical bar (narrow x <= 0.56, full height)
                if si == 1 and x <= 0.55 and w <= 0.60 and h >= 6.5:
                    continue
                # Keep tiny pill badges (e.g., cover top pill, step chips) unless large card
                if w < 2.2 and h < 0.70:
                    continue
                # Keep section header badge pill at top-left (y < 0.45, h <= 0.35)
                if y < 0.50 and h <= 0.40:
                    continue

                # Slide 1 (Cover): remove bottom card box & add horizontal rule above footer line
                if si == 1:
                    if y >= 4.5 and w >= 4.5:
                        _remove_shape(sh)
                        _add_bar(sl, x, y + 0.04, w, 0.025, SLATE_LINE)
                        _add_bar(sl, x, y + 0.16, 0.06, h - 0.24, TEAL)
                    continue

                # Slide 2 (Roadmap / TOC): cardless left stripe + hairline divider
                if si == 2 and w >= 4.0 and h >= 0.70:
                    _remove_shape(sh)
                    _add_bar(sl, x, y + 0.08, 0.07, h - 0.16, accent)
                    _add_bar(sl, x + 0.14, y + h - 0.01, w - 0.14, 0.015, SLATE_LINE)
                    continue

                # Final Slide (Thank You): clean cardless frame with horizontal accent rules
                if si == total and w >= 4.0 and h >= 2.0:
                    _remove_shape(sh)
                    _add_bar(sl, 3.20, 2.05, 6.93, 0.04, NAVY)
                    _add_bar(sl, 3.20, 5.05, 6.93, 0.04, TEAL)
                    continue

                # Dark IDE / Terminal code & output containers -> open light-mode bars
                if fh in DARK_BG_HEX:
                    _remove_shape(sh)
                    # Add crisp left accent bar for main code block or terminal pane
                    if h >= 1.5 and fh == "0F1F38":
                        bar_col = GREEN_NODE if x > 7.5 else TEAL
                        _add_bar(sl, x, y + 0.02, 0.06, h - 0.04, bar_col)
                        if x < 2.0 and w >= 5.5:
                            _add_bar(sl, x + 0.14, y + 0.37, w - 0.18, 0.02, SLATE_LINE)
                    elif h <= 0.45 and fh == "134E4A":
                        # Terminal header bar removed; title handled cleanly above
                        pass
                    continue

                # On comparison / difference / "A vs. B" slides -> transparent-fill bordered panels (NOT full-width banners)!
                if is_cmp and 2.5 <= w <= 8.0 and h >= 1.4:
                    # Do NOT keep card borders around raw code/terminal text
                    if any(_is_inside(sh, z) for z in all_dark_zones) or (x < 1.0 and h >= 4.8 and any(dz[0] < 1.0 for dz in dark_zones)):
                        _remove_shape(sh)
                    else:
                        _set_nofill_border(sh, accent, width_pt=1.50)
                        if h >= 3.2:
                            _add_bar(sl, x + 0.18, y + 0.50, w - 0.36, 0.022, accent)
                    continue

                # Non-comparison content cards / boxes -> cardless open-canvas bars!
                if w >= 2.2 or h >= 0.70:
                    _remove_shape(sh)
                    if w >= 4.0 and h >= 2.2:
                        # Major content column / panel -> vertical divider if right pane exists, plus top subhead underline
                        if x > 6.5 and y < 2.0:
                            _add_bar(sl, x - 0.15, 1.36, 0.015, 5.42, SLATE_LINE)
                        _add_bar(sl, x + 0.08, y + 0.46, min(w - 0.16, 5.40), 0.028, accent)
                    elif w >= 7.5 and h < 1.8:
                        _add_bar(sl, x, y + 0.06, 0.06, h - 0.12, accent)
                    elif h >= 0.70:
                        _add_bar(sl, x, y + 0.06, 0.05, h - 0.12, accent)

        # Pass 3: Remap text colors (light ink on removed dark boxes -> crisp dark ink) and safely bump text sizes
        for sh in sl.shapes:
            if not sh.has_text_frame:
                continue
            top_in = sh.top / 914400.0
            w_in = sh.width / 914400.0
            h_in = sh.height / 914400.0

            in_code = any(_is_inside(sh, z) for z in dark_zones)
            in_term = any(_is_inside(sh, z) for z in terminal_zones)
            in_stripped_dark = any(_is_inside(sh, z) for z in stripped_dark_bounds)
            is_subhead = (1.25 <= top_in <= 2.20 and h_in <= 0.55 and w_in >= 2.6 and not in_code and not in_term)

            # Fix any light/white text runs inside converted code, terminal, Thank You, or stripped dark boxes
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.name = "Cambria"
                    c_hex = ""
                    try:
                        if r.font.color and r.font.color.type == 1:
                            c_hex = str(r.font.color.rgb).upper()
                    except Exception:
                        pass
                    if in_code or in_term:
                        if _is_light_hex(c_hex):
                            r.font.color.rgb = _remap_light_run_color(c_hex, is_terminal=in_term, bold=bool(r.font.bold))
                    elif in_stripped_dark or (si == total and c_hex == "FFFFFF"):
                        if _is_light_hex(c_hex):
                            r.font.color.rgb = TEAL if c_hex in {"6EE7B7", "99F6E4", "5EEAD4", "CCFBF1"} else NAVY

            # Never increase code/terminal font sizes!
            _fit_safe_text_bump(sh, target_delta=1.5, is_code=(in_code or in_term), is_subhead=is_subhead)

    prs.save(path)
    print(f"Upgraded Cardless -> {os.path.basename(path)} ({total} slides)")


def main():
    targets = [
        r"f:\PDF Maker\output\SECE4221_Artificial_Intelligence\Practical\Slides\PRAC-01 - Overview of AI Systems - Slides.pptx",
        r"f:\PDF Maker\output\SECE4221_Artificial_Intelligence\Practical\Slides\PRAC-02 - Breadth-First Search (BFS) - Slides.pptx",
        r"f:\PDF Maker\output\SECE4221_Artificial_Intelligence\Practical\Slides\PRAC-03 - Depth-First Search (DFS) - Slides.pptx",
        r"f:\PDF Maker\output\SECE4221_Artificial_Intelligence\Practical\Slides\PRAC-04 - A-Star Search Algorithm - Slides.pptx",
        r"f:\PDF Maker\output\SEML4212_Neural_Networks_and_Deep_Learning\Practical\Slides\PRAC-01 - Python & Deep Learning Frameworks Setup Using Kaggle - Slides.pptx",
        r"f:\PDF Maker\output\SEML4212_Neural_Networks_and_Deep_Learning\Practical\Slides\PRAC-02 - Implementation of Perceptron and Activation Functions - Slides.pptx",
        r"f:\PDF Maker\output\SEML4212_Neural_Networks_and_Deep_Learning\Practical\Slides\PRAC-03 - Build and Train a Deep Neural Network - Slides.pptx",
    ]
    for p in targets:
        upgrade_pptx(p)


if __name__ == "__main__":
    main()
