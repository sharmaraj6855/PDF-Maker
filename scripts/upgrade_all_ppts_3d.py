"""
Upgrade all PPTX decks in output/ cleanly in-place to crisp 3D-style visuals:
1. Swap all matching old flat image blobs (ppt/media/*) using temp/flat_to_3d_map.json
   without disturbing slide text, Cambria font, font sizes, highlights, borders, or notes.
2. Apply schema-ordered OOXML 3D elevation (<a:outerShdw>) and cool glass bevels (<a:sp3d>)
   to illustrations, covers, diagram nodes, section pills, and content cards while
   strictly skipping logos, watermarks, divider lines, and huge slide backgrounds.
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import io
import json
import os
import shutil
import zipfile
from PIL import Image
from pptx import Presentation
from pptx.enum.dml import MSO_FILL
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_ROOT = os.path.join(ROOT, "output")
MAP_PATH = os.path.join(ROOT, "temp", "flat_to_3d_map.json")

EMU_PER_INCH = 914400.0

# Known logo / watermark dimensions to strictly protect
LOGO_SIZES = {(541, 160), (508, 168), (607, 197)}
WATERMARK_SIZES = {(500, 500), (1120, 1028)}


def _set_sppr_element_in_order(spPr, tag_local: str, xml_elem):
    """Insert/replace an OOXML child inside <p:spPr> respecting strict OOXML XSD order."""
    order = ["xfrm", "custGeom", "prstGeom", "noFill", "solidFill", "gradFill",
             "blipFill", "pattFill", "grpFill", "ln", "effectLst", "effectDag",
             "scene3d", "sp3d", "extLst"]
    qtag = qn(f"a:{tag_local}")
    for old in list(spPr.findall(qtag)):
        spPr.remove(old)

    target_idx = order.index(tag_local) if tag_local in order else len(order)
    insert_pos = len(spPr)
    for i, child in enumerate(list(spPr)):
        clocal = child.tag.split("}", 1)[-1] if "}" in child.tag else child.tag
        c_idx = order.index(clocal) if clocal in order else len(order)
        if c_idx > target_idx:
            insert_pos = i
            break
    spPr.insert(insert_pos, xml_elem)


def _apply_shadow(spPr, blur: int = 88900, dist: int = 31750, alpha: int = 18000, color: str = "0F294A"):
    el = parse_xml(
        f'<a:effectLst {nsdecls("a")}>'
        f'  <a:outerShdw blurRad="{blur}" dist="{dist}" dir="2700000" algn="tl" rotWithShape="0">'
        f'    <a:srgbClr val="{color}"><a:alpha val="{alpha}"/></a:srgbClr>'
        f'  </a:outerShdw>'
        f'</a:effectLst>'
    )
    _set_sppr_element_in_order(spPr, "effectLst", el)


def _apply_bevel(spPr, bw: int = 44450, bh: int = 19050, prst: str = "softRound", contour_hex: str | None = None):
    contour_xml = ""
    if contour_hex:
        contour_xml = f'<a:contourClr><a:srgbClr val="{contour_hex}"/></a:contourClr>'
    el = parse_xml(
        f'<a:sp3d {nsdecls("a")} z="0">'
        f'  <a:bevelT w="{bw}" h="{bh}" prst="{prst}"/>'
        f'  {contour_xml}'
        f'</a:sp3d>'
    )
    _set_sppr_element_in_order(spPr, "sp3d", el)


def _remove_sp3d(spPr):
    for old in list(spPr.findall(qn("a:sp3d"))):
        spPr.remove(old)


def _is_dark_backdrop_image(blob: bytes) -> bool:
    try:
        with Image.open(io.BytesIO(blob)) as im:
            rgb = im.convert("RGB")
            w, h = rgb.size
            pts = [(2, 2), (max(0, w - 3), 2), (2, max(0, h - 3)), (max(0, w - 3), max(0, h - 3))]
            vals = [sum(rgb.getpixel(p)) / 3.0 for p in pts]
            return (sum(vals) / len(vals)) < 232.0
    except Exception:
        return False


def _is_logo_or_watermark(shape, px_size: tuple[int, int] | None, protected_hashes: set[str], blob_hash: str) -> bool:
    if blob_hash in protected_hashes:
        return True
    if px_size in LOGO_SIZES or px_size in WATERMARK_SIZES:
        return True
    left_in = shape.left / EMU_PER_INCH
    top_in = shape.top / EMU_PER_INCH
    w_in = shape.width / EMU_PER_INCH
    h_in = shape.height / EMU_PER_INCH
    if top_in < 0.55 and left_in > 9.4 and w_in < 3.6 and h_in < 1.3:
        return True
    return False


def _rgb_luminance(rgb) -> float:
    return (0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]) / 255.0


def swap_media_in_pptx_bytes(pptx_path: str, mapping: dict[str, str]) -> tuple[bytes, int]:
    """Replace flat image blobs inside zip in memory, returning (new_bytes, swapped_count)."""
    swapped = 0
    buf = io.BytesIO()
    with zipfile.ZipFile(pptx_path, "r") as zin, zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.startswith("ppt/media/"):
                h = hashlib.md5(data).hexdigest()
                if h in mapping and os.path.isfile(mapping[h]):
                    new_data = open(mapping[h], "rb").read()
                    if new_data != data:
                        data = new_data
                        swapped += 1
            zout.writestr(info, data)
    return buf.getvalue(), swapped


def upgrade_pptx(pptx_path: str, mapping: dict[str, str], protected_hashes: set[str]) -> dict[str, int]:
    """Swap upgraded 3D SVGs & apply non-destructive OOXML 3D elevation/bevel."""
    new_zip_bytes, swapped = swap_media_in_pptx_bytes(pptx_path, mapping)

    prs = Presentation(io.BytesIO(new_zip_bytes))
    pic_3d = 0
    shape_3d = 0

    for sl_idx, slide in enumerate(prs.slides):
        for sh in slide.shapes:
            w_in = sh.width / EMU_PER_INCH
            h_in = sh.height / EMU_PER_INCH
            top_in = sh.top / EMU_PER_INCH

            if sh.shape_type == 13:  # Picture
                try:
                    blob = sh.image.blob
                    px_size = sh.image.size
                except Exception:
                    continue
                bhash = hashlib.md5(blob).hexdigest()
                if _is_logo_or_watermark(sh, px_size, protected_hashes, bhash):
                    continue
                if w_in < 1.6 or h_in < 0.9:
                    continue

                spPr = sh._element.spPr
                is_rich = _is_dark_backdrop_image(blob)
                if is_rich:
                    _apply_shadow(spPr, blur=127000, dist=44450, alpha=24000, color="0F294A")
                    _apply_bevel(spPr, bw=50800, bh=20320, prst="softRound", contour_hex="0D7377")
                elif sl_idx == 0 and w_in <= 5.6 and h_in <= 5.2:
                    # White-canvas cover artwork sits inside a bordered card; keep edges seamless
                    for old_eff in list(spPr.findall(qn("a:effectLst"))):
                        spPr.remove(old_eff)
                    _remove_sp3d(spPr)
                else:
                    # Pure white-canvas SVG diagram: cool floating drop shadow keeps white clean
                    _apply_shadow(spPr, blur=95250, dist=31750, alpha=16000, color="0F294A")
                    _remove_sp3d(spPr)
                pic_3d += 1
                continue

            if sh.shape_type in (1, 5):  # AUTO_SHAPE / FREEFORM
                # Skip tiny dividers, full-slide backdrops, wide header bars
                if w_in < 0.45 or h_in < 0.18:
                    continue
                if w_in > 12.6 and h_in > 6.6:
                    continue
                if w_in > 8.0 and h_in < 0.25:
                    continue

                try:
                    if sh.fill.type != MSO_FILL.SOLID:
                        continue
                    rgb = sh.fill.fore_color.rgb
                except Exception:
                    continue

                if rgb is None:
                    continue

                lum = _rgb_luminance(rgb)
                spPr = sh._element.spPr

                # Section pill badges at top
                if top_in < 0.45 and h_in <= 0.48 and w_in <= 6.2:
                    _apply_shadow(spPr, blur=50800, dist=19050, alpha=15000, color="0F294A")
                    _apply_bevel(spPr, bw=25400, bh=12700, prst="circle")
                    shape_3d += 1
                # Solid dark/saturated blocks & flowchart nodes (not tall giant cover blocks)
                elif lum < 0.55 and h_in <= 4.6 and w_in <= 11.8:
                    _apply_shadow(spPr, blur=82550, dist=28575, alpha=22000, color="0F294A")
                    _apply_bevel(spPr, bw=44450, bh=19050, prst="softRound")
                    shape_3d += 1
                # Soft light cards: subtle floating shadow only (keeps text razor-sharp)
                elif 0.55 <= lum < 0.992 and w_in >= 1.3 and h_in >= 0.65:
                    _apply_shadow(spPr, blur=76200, dist=25400, alpha=11000, color="0F294A")
                    _remove_sp3d(spPr)
                    shape_3d += 1

    tmp_out = pptx_path + ".3dtmp"
    prs.save(tmp_out)
    shutil.move(tmp_out, pptx_path)
    return {"swapped": swapped, "pic_3d": pic_3d, "shape_3d": shape_3d}


def build_protected_hashes() -> set[str]:
    hashes = set()
    for fn in ["soelogo.png", "watermark.png", os.path.join("temp", "watermark_faint.png")]:
        fp = os.path.join(ROOT, fn)
        if os.path.isfile(fp):
            hashes.add(hashlib.md5(open(fp, "rb").read()).hexdigest())
    return hashes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--subjects", nargs="*", default=None, help="Optional subject folders under output/")
    parser.add_argument("--sample", type=int, default=0, help="Process at most N files across selection")
    args = parser.parse_args()

    mapping = json.load(open(MAP_PATH, encoding="utf-8")) if os.path.isfile(MAP_PATH) else {}
    protected = build_protected_hashes()

    files = []
    if args.subjects:
        for s in args.subjects:
            files.extend(sorted(glob.glob(os.path.join(OUTPUT_ROOT, s, "**", "*.pptx"), recursive=True)))
    else:
        files = sorted(glob.glob(os.path.join(OUTPUT_ROOT, "**", "*.pptx"), recursive=True))

    if args.sample > 0:
        files = files[:args.sample]

    tot = {"files": 0, "swapped": 0, "pic_3d": 0, "shape_3d": 0}
    for idx, fp in enumerate(files, 1):
        res = upgrade_pptx(fp, mapping, protected)
        tot["files"] += 1
        for k in ("swapped", "pic_3d", "shape_3d"):
            tot[k] += res[k]
        rel = os.path.relpath(fp, OUTPUT_ROOT)
        print(f"[{idx}/{len(files)}] {rel} -> swapped={res['swapped']} pic3d={res['pic_3d']} shape3d={res['shape_3d']}")

    print("SUMMARY:", tot)


if __name__ == "__main__":
    main()
