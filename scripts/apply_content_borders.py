#!/usr/bin/env python3
"""
Applies clean, purposeful borders around content containers, standalone diagrams,
and borderless data tables across presentations, while avoiding unnecessary borders
on single-line intro strips, brief captions, footers, or already-framed boxes.

Idempotent: safe to run repeatedly without adding duplicate borders or altering font styles/sizes.
"""

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

EMU = 914400.0
PT_EMU = 12700

NAVY_HEX = "0F294A"
TEAL_HEX = "0D7377"
GRID_HEX = "CBD5E1"


def _set_cell_borders(cell, color_hex: str = GRID_HEX, width_emu: int = 9525):
    """Ensure all four cell edges have a crisp solid border in proper OOXML tcPr child order."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    ns_a = "http://schemas.openxmlformats.org/drawingml/2006/main"

    # OOXML schema order inside tcPr: lnL, lnR, lnT, lnB come BEFORE fillProperties / extLst
    border_tags = ("lnL", "lnR", "lnT", "lnB")
    existing_map = {}
    for tag in border_tags:
        el = tcPr.find(f"{{{ns_a}}}{tag}")
        if el is not None:
            tcPr.remove(el)
            if el.find(f"{{{ns_a}}}solidFill") is not None:
                existing_map[tag] = el

    new_els = []
    for tag in border_tags:
        if tag in existing_map:
            new_els.append(existing_map[tag])
        else:
            ln = etree.Element(f"{{{ns_a}}}{tag}", w=str(width_emu), cap="flat", cmpd="sng", algn="ctr")
            sf = etree.SubElement(ln, f"{{{ns_a}}}solidFill")
            etree.SubElement(sf, f"{{{ns_a}}}srgbClr", val=color_hex)
            etree.SubElement(ln, f"{{{ns_a}}}prstDash", val="solid")
            new_els.append(ln)

    for idx, el in enumerate(new_els):
        tcPr.insert(idx, el)


def _insert_card_behind(slide, target_shape, cx: float, cy: float, cw: float, ch: float, border_rgb: RGBColor, fill_rgb: RGBColor):
    """Add a rounded-rectangle card and move its XML node immediately behind `target_shape`."""
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(cx), Inches(cy), Inches(cw), Inches(ch),
    )
    card.adjustments[0] = 0.035
    card.fill.solid()
    card.fill.fore_color.rgb = fill_rgb
    card.line.color.rgb = border_rgb
    card.line.width = Pt(1.35)
    # Remove default PowerPoint drop shadow if any, keep clean crisp outline
    card.shadow.inherit = False

    spTree = slide.shapes._spTree
    card_el = card._element
    target_el = target_shape._element
    spTree.remove(card_el)
    idx = list(spTree).index(target_el)
    spTree.insert(idx, card_el)
    return card


def _find_containers(slide):
    boxes = []
    for sh in slide.shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
            x, y, w, h = sh.left / EMU, sh.top / EMU, sh.width / EMU, sh.height / EMU
            if w >= 1.8 and h >= 0.55 and 1.10 <= y < 6.95:
                boxes.append((x, y, w, h, sh))
    return boxes


def _is_inside_any(x: float, y: float, w: float, h: float, containers) -> bool:
    for cx, cy, cw, ch, _ in containers:
        if cx - 0.15 <= x and x + w <= cx + cw + 0.15 and cy - 0.15 <= y and y + h <= cy + ch + 0.15:
            return True
    return False


def apply_borders_to_presentation(prs: Presentation) -> dict:
    """
    Apply purposeful borders around unboxed content columns, figures, and borderless tables.
    Returns counts of modified items.
    """
    cards_added = 0
    borders_upgraded = 0
    table_borders_added = 0

    n_slides = len(prs.slides)
    for si, sl in enumerate(prs.slides, 1):
        if si == 1 or si == n_slides:
            continue

        # 1. Table cell borders for tables missing explicit solid gridlines
        for sh in sl.shapes:
            if not sh.has_table:
                continue
            tbl = sh.table
            is_puzzle = (len(tbl.rows) in (3, 4) and len(tbl.columns) == 3 and all(
                (c.text.strip().isdigit() or c.text.strip() in ("", "Start", "State", "Goal"))
                for row in tbl.rows for c in row.cells
            ))
            border_hex = NAVY_HEX if is_puzzle else GRID_HEX
            border_emu = int(1.25 * PT_EMU) if is_puzzle else int(0.75 * PT_EMU)

            changed_tbl = False
            ns_a = "http://schemas.openxmlformats.org/drawingml/2006/main"
            for r_idx, row in enumerate(tbl.rows):
                for cell in row.cells:
                    if is_puzzle and r_idx == 0:
                        cell.margin_left = Inches(0.02)
                        cell.margin_right = Inches(0.02)
                    tcPr = cell._tc.get_or_add_tcPr()
                    # Check if border exists AND is positioned before solidFill
                    first_child_tag = tcPr[0].tag.split("}")[-1] if len(tcPr) else ""
                    has_ordered_solid = (
                        first_child_tag == "lnL"
                        and all(
                            tcPr.find(f"{{{ns_a}}}{tag}") is not None
                            and tcPr.find(f"{{{ns_a}}}{tag}").find(f"{{{ns_a}}}solidFill") is not None
                            for tag in ("lnL", "lnR", "lnT", "lnB")
                        )
                    )
                    if not has_ordered_solid:
                        c_hex = "FFFFFF" if (r_idx == 0 and not is_puzzle) else border_hex
                        _set_cell_borders(cell, c_hex, border_emu)
                        changed_tbl = True
            if changed_tbl:
                table_borders_added += 1

        # 2. Strengthen weak faint #CBD5E1 card borders (e.g. diagram/content panels on S10/S14/S17/S21/S32)
        containers = _find_containers(sl)
        for cx, cy, cw, ch, sh in containers:
            if cw >= 3.5 and ch >= 2.8:
                try:
                    if sh.line.fill.type == 1 and str(sh.line.color.rgb) == "CBD5E1":
                        sh.line.color.rgb = RGBColor(0x0D, 0x73, 0x77)
                        sh.line.width = Pt(1.35)
                        borders_upgraded += 1
                except Exception:
                    pass

        # 3. Special slide framing: S30 Hill Climbing chart + overflow guard, S11 8-Puzzle right card
        has_hill_chart = any(
            sh.shape_type == MSO_SHAPE_TYPE.PICTURE
            and 0.45 <= sh.left / EMU <= 0.70
            and 1.50 <= sh.top / EMU <= 1.90
            and sh.width / EMU >= 7.0
            for sh in sl.shapes
        )
        if has_hill_chart:
            pic = next(
                sh for sh in sl.shapes
                if sh.shape_type == MSO_SHAPE_TYPE.PICTURE
                and 0.45 <= sh.left / EMU <= 0.70
                and 1.50 <= sh.top / EMU <= 1.90
                and sh.width / EMU >= 7.0
            )
            if not _is_inside_any(pic.left / EMU, pic.top / EMU, pic.width / EMU, pic.height / EMU, containers):
                _insert_card_behind(sl, pic, 0.55, 1.38, 7.70, 3.74, RGBColor(0x0F, 0x29, 0x4A), RGBColor(0xFF, 0xFF, 0xFF))
                pic.left = Inches(0.65)
                pic.top = Inches(1.74)
                pic.width = Inches(7.50)
                pic.height = Inches(3.32)
                cards_added += 1
            # Fix bottom-left blue box slight vertical overflow without touching font sizes
            for sh in sl.shapes:
                x, y, w, h = sh.left / EMU, sh.top / EMU, sh.width / EMU, sh.height / EMU
                if 0.50 <= x <= 0.75 and 5.15 <= y <= 5.45 and w >= 7.2:
                    if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
                        sh.top = Inches(5.22)
                        sh.height = Inches(1.66)
                    elif sh.has_text_frame and "How to Overcome" in sh.text:
                        sh.top = Inches(5.26)
                        sh.height = Inches(1.58)
                        sh.text_frame.margin_top = Inches(0.02)
                        sh.text_frame.margin_bottom = Inches(0.02)
            containers = _find_containers(sl)

        # S11 right-side 8-Puzzle pair + note, and left card clearance below 2-line intro
        puzzle_tables = [
            sh for sh in sl.shapes
            if sh.has_table and len(sh.table.rows) in (3, 4) and len(sh.table.columns) == 3 and sh.left / EMU >= 7.0
        ]
        if len(puzzle_tables) == 2:
            if not _is_inside_any(7.65, 2.15, 4.95, 3.55, containers):
                _insert_card_behind(sl, puzzle_tables[0], 7.45, 2.00, 5.33, 4.80, RGBColor(0x0F, 0x29, 0x4A), RGBColor(0xF8, 0xFA, 0xFC))
                cards_added += 1
            for sh in sl.shapes:
                sx, sy, sw, shh = sh.left / EMU, sh.top / EMU, sh.width / EMU, sh.height / EMU
                if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and sx < 1.0 and 1.70 <= sy <= 1.98 and sw >= 6.0 and shh >= 4.0:
                    sh.top = Inches(2.00)
                    sh.height = Inches(4.80)
                elif sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and sx >= 7.0 and 1.85 <= sy <= 1.98 and sw >= 5.0 and shh >= 4.0:
                    sh.top = Inches(2.00)
                    sh.height = Inches(4.80)
                elif sh.has_text_frame and sx < 1.0 and 1.82 <= sy <= 2.08 and "8-Puzzle" in sh.text:
                    sh.top = Inches(2.09)
                    sh.height = Inches(4.62)
                elif sh.has_text_frame and 1.18 <= sy <= 1.32 and "Problem formulation means" in sh.text:
                    sh.top = Inches(1.20)
                    sh.text_frame.margin_top = Inches(0.0)
            containers = _find_containers(sl)

        # Check top lead-in sentence bottom edge on slides like S11 so new cards clear wrapped text
        intro_bottom = 1.22
        for ish in sl.shapes:
            if ish.has_text_frame and ish.text.strip():
                ix, iy, iw, ih = ish.left / EMU, ish.top / EMU, ish.width / EMU, ish.height / EMU
                if 1.18 <= iy <= 1.45 and ih <= 0.65 and len(ish.text.strip()) > 60:
                    intro_bottom = max(intro_bottom, iy + ih + 0.16)

        # 4. General rule: Frame bare multi-line content textboxes (`p >= 2` or `h >= 1.25"`)
        #    Avoid unnecessary borders on single-line intro strips / captions (`h < 0.85"` & `len(p) == 1`).
        # Snapshot list since we append shapes
        text_candidates = [sh for sh in sl.shapes if sh.has_text_frame and sh.text.strip()]
        for sh in text_candidates:
            x, y, w, h = sh.left / EMU, sh.top / EMU, sh.width / EMU, sh.height / EMU
            if y < 1.18 or y >= 6.90:
                continue
            if w < 2.2 or h < 0.90:
                continue
            non_empty_paras = [p for p in sh.text_frame.paragraphs if p.text.strip()]
            if len(non_empty_paras) < 2 and h < 1.25:
                continue
            # Skip centered captions or already-bordered shapes
            try:
                if sh.line.fill.type is not None and sh.line.width and sh.line.width > 0:
                    continue
            except Exception:
                pass
            if _is_inside_any(x, y, w, h, containers):
                continue

            # Determine safe card bounds avoiding sibling cards/tables on same row
            cx = max(0.48, x - 0.06)
            right_limit = min(12.84, x + w + 0.06)
            for ox, oy, ow, oh, _ in containers:
                # If container sits to the right in overlapping y-band, stop before it
                if ox >= x + w - 0.15 and oy < y + h and oy + oh > y:
                    right_limit = min(right_limit, ox - 0.18)
            for osh in sl.shapes:
                if osh is sh or osh.has_table:
                    ox, oy, ow, oh = osh.left / EMU, osh.top / EMU, osh.width / EMU, osh.height / EMU
                    if osh.has_table and ox >= x + w - 0.15 and oy < y + h and oy + oh > y:
                        right_limit = min(right_limit, ox - 0.18)

            cw = max(w + 0.08, right_limit - cx)
            cy = max(intro_bottom if y > 1.75 else 1.22, y - 0.08)
            ch = min(6.88 - cy, h + 0.16)

            border_col = RGBColor(0x0D, 0x73, 0x77) if si % 2 == 1 else RGBColor(0x0F, 0x29, 0x4A)
            _insert_card_behind(sl, sh, cx, cy, cw, ch, border_col, RGBColor(0xF8, 0xFA, 0xFC))

            # Clean inner text padding inside card
            sh.left = Inches(cx + 0.16)
            sh.width = Inches(cw - 0.30)
            sh.top = Inches(cy + 0.10)
            sh.height = Inches(ch - 0.18)
            sh.text_frame.margin_left = Inches(0.0)
            sh.text_frame.margin_right = Inches(0.0)
            cards_added += 1
            containers = _find_containers(sl)

    return {
        "cards_added": cards_added,
        "borders_upgraded": borders_upgraded,
        "table_borders_added": table_borders_added,
    }


def main():
    import glob, os
    for subj in ("SECE4221_Artificial_Intelligence", "SEML4212_Neural_Networks_and_Deep_Learning"):
        sdir = rf"f:\PDF Maker\output\{subj}\slides"
        for fn in sorted(glob.glob(os.path.join(sdir, "*.pptx"))):
            if os.path.basename(fn).startswith("~$"):
                continue
            prs = Presentation(fn)
            stats = apply_borders_to_presentation(prs)
            if any(stats.values()):
                prs.save(fn)
            print(f"{os.path.basename(fn)[:45]:45s} | {stats}")


if __name__ == "__main__":
    main()
