"""
Automatic 3D visual & cool-palette enhancer for Cambria-font academic SVGs.
Transforms flat SVG fills into directional multi-stop 3D gradients, radial
3D sphere shading, crisp top-edge specular gloss highlights, and soft drop shadows
while keeping all Cambria labels, formulas, arrows, and bounding boxes sharp.
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET


SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def _norm_hex(color: str | None) -> str | None:
    if not color:
        return None
    c = color.strip().lower()
    if c == "white" or c == "#fff":
        return "#ffffff"
    if c == "black" or c == "#000":
        return "#000000"
    if re.fullmatch(r"#[0-9a-f]{3}", c):
        return "#" + "".join(ch * 2 for ch in c[1:])
    if re.fullmatch(r"#[0-9a-f]{6}", c):
        return c
    return None


def _hex_to_rgb(hx: str) -> tuple[int, int, int]:
    return int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16)


def _rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{max(0, min(255, r)):02x}{max(0, min(255, g)):02x}{max(0, min(255, b)):02x}"


def _mix(c1: str, c2: str, t: float) -> str:
    r1, g1, b1 = _hex_to_rgb(c1)
    r2, g2, b2 = _hex_to_rgb(c2)
    return _rgb_to_hex(
        round(r1 + (r2 - r1) * t),
        round(g1 + (g2 - g1) * t),
        round(b1 + (b2 - b1) * t),
    )


def _luminance(hx: str) -> float:
    r, g, b = _hex_to_rgb(hx)
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255.0


def _num(val: str | None, default: float = 0.0) -> float:
    if not val:
        return default
    m = re.match(r"^\s*([+-]?\d+(?:\.\d+)?)", str(val))
    return float(m.group(1)) if m else default


def _tag_local(elem: ET.Element) -> str:
    return elem.tag.split("}", 1)[-1] if "}" in elem.tag else elem.tag


def _build_linear_grad(gid: str, hx: str, vertical: bool = False) -> ET.Element:
    lum = _luminance(hx)
    if lum < 0.52:
        # Cool bright highlight toward icy white, rich shadow toward deep slate-navy
        c_top = _mix(hx, "#e0f2fe" if _hex_to_rgb(hx)[2] >= _hex_to_rgb(hx)[0] else "#ffffff", 0.36)
        c_mid = hx
        c_bot = _mix(hx, "#020617", 0.34)
    elif lum < 0.995:
        c_top = _mix(hx, "#ffffff", 0.55)
        c_mid = hx
        c_bot = _mix(hx, "#0f294a", 0.10)
    else:
        c_top = "#ffffff"
        c_mid = "#f8fafc"
        c_bot = "#e2e8f0"

    g = ET.Element(f"{{{SVG_NS}}}linearGradient", {
        "id": gid,
        "x1": "0%",
        "y1": "0%",
        "x2": "0%" if vertical else "100%",
        "y2": "100%",
    })
    ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "0%", "stop-color": c_top})
    ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "52%", "stop-color": c_mid})
    ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "100%", "stop-color": c_bot})
    return g


def _build_radial_grad(gid: str, hx: str) -> ET.Element:
    lum = _luminance(hx)
    if lum < 0.55:
        c_hi = _mix(hx, "#ffffff", 0.56)
        c_mid = hx
        c_edge = _mix(hx, "#020617", 0.40)
    else:
        c_hi = "#ffffff"
        c_mid = _mix(hx, "#ffffff", 0.25)
        c_edge = _mix(hx, "#0f294a", 0.18)

    g = ET.Element(f"{{{SVG_NS}}}radialGradient", {
        "id": gid,
        "cx": "34%",
        "cy": "28%",
        "r": "68%",
        "fx": "30%",
        "fy": "24%",
    })
    ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "0%", "stop-color": c_hi})
    ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "46%", "stop-color": c_mid})
    ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "100%", "stop-color": c_edge})
    return g


def _ensure_3d_base_defs(defs: ET.Element) -> None:
    existing_ids = {ch.attrib.get("id") for ch in defs}

    if "drop3d" not in existing_ids:
        flt = ET.Element(f"{{{SVG_NS}}}filter", {
            "id": "drop3d", "x": "-14%", "y": "-14%", "width": "136%", "height": "142%",
        })
        ET.SubElement(flt, f"{{{SVG_NS}}}feDropShadow", {
            "dx": "2", "dy": "4", "stdDeviation": "3.2",
            "flood-color": "#0f294a", "flood-opacity": "0.22",
        })
        defs.append(flt)

    if "card3d" not in existing_ids:
        flt = ET.Element(f"{{{SVG_NS}}}filter", {
            "id": "card3d", "x": "-10%", "y": "-10%", "width": "126%", "height": "130%",
        })
        ET.SubElement(flt, f"{{{SVG_NS}}}feDropShadow", {
            "dx": "1.5", "dy": "3", "stdDeviation": "2.6",
            "flood-color": "#0f294a", "flood-opacity": "0.13",
        })
        defs.append(flt)

    if "sphere3dShadow" not in existing_ids:
        flt = ET.Element(f"{{{SVG_NS}}}filter", {
            "id": "sphere3dShadow", "x": "-20%", "y": "-20%", "width": "150%", "height": "155%",
        })
        ET.SubElement(flt, f"{{{SVG_NS}}}feDropShadow", {
            "dx": "2", "dy": "4.5", "stdDeviation": "3.5",
            "flood-color": "#0f294a", "flood-opacity": "0.28",
        })
        defs.append(flt)

    if "glossTop3d" not in existing_ids:
        g = ET.Element(f"{{{SVG_NS}}}linearGradient", {
            "id": "glossTop3d", "x1": "0%", "y1": "0%", "x2": "0%", "y2": "100%",
        })
        ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "0%", "stop-color": "#ffffff", "stop-opacity": "0.24"})
        ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "100%", "stop-color": "#ffffff", "stop-opacity": "0.0"})
        defs.append(g)

    if "coverAura3d" not in existing_ids:
        g = ET.Element(f"{{{SVG_NS}}}radialGradient", {
            "id": "coverAura3d", "cx": "50%", "cy": "46%", "r": "62%",
        })
        ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "0%", "stop-color": "#eff6ff"})
        ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "58%", "stop-color": "#f8fafc"})
        ET.SubElement(g, f"{{{SVG_NS}}}stop", {"offset": "100%", "stop-color": "#ffffff"})
        defs.append(g)


def stylize_svg_3d(svg_str: str, is_cover: bool = False, transparent_bg: bool = False) -> str:
    """Upgrade a full <svg>...</svg> string into 3D cool-palette artwork.

    Falls back to returning `svg_str` untouched if malformed XML is given.
    """
    try:
        root = ET.fromstring(svg_str)
    except ET.ParseError:
        return svg_str

    cw = _num(root.attrib.get("width"), 1000.0)
    ch = _num(root.attrib.get("height"), 400.0)
    bg_to_remove: list[tuple[ET.Element, ET.Element]] = []

    defs = None
    for child in root:
        if _tag_local(child) == "defs":
            defs = child
            break
    if defs is None:
        defs = ET.Element(f"{{{SVG_NS}}}defs")
        root.insert(0, defs)

    _ensure_3d_base_defs(defs)
    created_grads: set[str] = {el.attrib.get("id", "") for el in defs}

    def get_lg(hx: str, vertical: bool = False) -> str:
        key = hx.lstrip("#")
        gid = f"lg3d_{'v_' if vertical else ''}{key}"
        if gid not in created_grads:
            defs.append(_build_linear_grad(gid, hx, vertical=vertical))
            created_grads.add(gid)
        return f"url(#{gid})"

    def get_rg(hx: str) -> str:
        gid = f"rg3d_{hx.lstrip('#')}"
        if gid not in created_grads:
            defs.append(_build_radial_grad(gid, hx))
            created_grads.add(gid)
        return f"url(#{gid})"

    def process_container(parent: ET.Element, parent_is_root: bool = False) -> None:
        children = list(parent)
        insert_ops: list[tuple[int, ET.Element]] = []

        for idx, el in enumerate(children):
            tag = _tag_local(el)
            if tag in ("defs", "text", "tspan", "line", "polyline", "marker", "filter", "linearGradient", "radialGradient"):
                continue
            if tag == "g":
                process_container(el, parent_is_root=False)
                continue

            fill_raw = el.attrib.get("fill")
            # Also handle inherited fill or style="fill:..."
            if not fill_raw and "style" in el.attrib:
                m = re.search(r"fill\s*:\s*([^;]+)", el.attrib["style"])
                if m:
                    fill_raw = m.group(1).strip()

            hx = _norm_hex(fill_raw)
            has_filter = "filter" in el.attrib
            has_opacity = _num(el.attrib.get("opacity"), 1.0) < 0.9 or _num(el.attrib.get("fill-opacity"), 1.0) < 0.9

            if tag == "rect":
                rx_x = _num(el.attrib.get("x"), 0.0)
                ry_y = _num(el.attrib.get("y"), 0.0)
                rw = _num(el.attrib.get("width"), 0.0)
                rh = _num(el.attrib.get("height"), 0.0)

                # Full-bleed white background canvas
                is_bg = parent_is_root and idx <= 2 and rx_x <= 2 and ry_y <= 2 and rw >= cw * 0.95 and rh >= ch * 0.95
                if is_bg:
                    if transparent_bg:
                        bg_to_remove.append((parent, el))
                    elif is_cover and hx == "#ffffff":
                        el.attrib["fill"] = "url(#coverAura3d)"
                    continue

                if hx is None:
                    # e.g., fill="none" outline frame
                    if fill_raw and fill_raw.strip().lower() == "none" and rw >= 70 and rh >= 45 and not has_filter:
                        el.attrib["filter"] = "url(#card3d)"
                    continue

                # Skip ultra-tiny decorative grid dots/pixels
                if rw < 14 or rh < 10:
                    continue

                lum = _luminance(hx)
                # Replace solid fill with 3D directional gradient
                el.attrib["fill"] = get_lg(hx, vertical=(rh > rw * 1.4))

                if has_opacity:
                    continue

                # Apply subtle elevation shadow to distinct boxes & cards
                if rw >= 34 and rh >= 18 and not has_filter:
                    el.attrib["filter"] = "url(#drop3d)" if lum < 0.52 else "url(#card3d)"

                # Add clean specular top gloss highlight strip on prominent 3D blocks
                if lum < 0.52 and rw >= 44 and rh >= 22:
                    corner = min(_num(el.attrib.get("rx"), 6.0), 8.0)
                    gloss_h = max(4.0, min(14.0, rh * 0.34))
                    gloss = ET.Element(f"{{{SVG_NS}}}rect", {
                        "x": f"{rx_x + 1.5:.1f}",
                        "y": f"{ry_y + 1.2:.1f}",
                        "width": f"{max(4.0, rw - 3.0):.1f}",
                        "height": f"{gloss_h:.1f}",
                        "rx": f"{max(2.0, corner - 1.0):.1f}",
                        "fill": "url(#glossTop3d)",
                        "stroke": "none",
                    })
                    insert_ops.append((idx + 1, gloss))

            elif tag in ("circle", "ellipse"):
                if hx is None:
                    continue
                rad = _num(el.attrib.get("r"), min(_num(el.attrib.get("rx"), 0.0), _num(el.attrib.get("ry"), 0.0)))
                if rad < 5:
                    continue
                el.attrib["fill"] = get_rg(hx)
                if rad >= 12 and not has_filter and not has_opacity:
                    el.attrib["filter"] = "url(#sphere3dShadow)"

            elif tag in ("polygon", "path"):
                if hx is None:
                    continue
                el.attrib["fill"] = get_lg(hx)
                if not has_filter and not has_opacity and _luminance(hx) < 0.92:
                    el.attrib["filter"] = "url(#card3d)"

        # Insert specular gloss rects in reverse index order so indices stay exact
        for ins_idx, new_el in reversed(insert_ops):
            parent.insert(ins_idx, new_el)

    process_container(root, parent_is_root=True)
    for par, bg_el in bg_to_remove:
        par.remove(bg_el)
    return ET.tostring(root, encoding="unicode")
