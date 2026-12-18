"""
Re-render ALL SVG and diagram assets into 3D cool-palette artwork without disturbing
PPTX text/highlights, and build exact old_hash -> new_png_path mapping in
temp/flat_to_3d_map.json for in-place upgrade of all 97 PPTXs.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS = os.path.join(ROOT, "scripts")
TEMP = os.path.join(ROOT, "temp")
sys.path.insert(0, SCRIPTS)

import ds_svg_diagrams
import cn_svg_diagrams
import cn_svg_diagrams_ext
import os_svg_diagrams
import os_svg_diagrams_ext
import dbms_svg_diagrams
import ds_engine_diagrams
import generate_module2_diagrams
import build_module2_academic_pptx
import build_nndl_module1_complete
import build_nndl_module2_complete


def main():
    snap_path = os.path.join(TEMP, "flat_hashes_snapshot.json")
    snap = json.load(open(snap_path, encoding="utf-8"))["hashes"]
    rel_to_old_hashes: dict[str, list[str]] = {}
    for h, info in snap.items():
        rel_to_old_hashes.setdefault(info["rel"].replace("\\", "/"), []).append(h)

    print("1/7 Rendering 3D DS SVGs...")
    ds_svg_diagrams.render_svg_batch(
        ds_svg_diagrams.get_all_svg_specs(),
        os.path.join(TEMP, "ds_svgs"),
        TEMP,
    )

    print("2/7 Rendering 3D CN SVGs + Vector Covers...")
    cn_svg_diagrams.render_svg_batch(
        cn_svg_diagrams.get_cn_cover_svgs(),
        os.path.join(TEMP, "covers"),
        TEMP,
    )
    cn_svg_diagrams.render_svg_batch(
        cn_svg_diagrams.get_cn_svg_specs() + cn_svg_diagrams_ext.get_cn_ext_svgs(),
        os.path.join(TEMP, "cn_svgs"),
        TEMP,
    )

    print("3/7 Rendering 3D OS SVGs + Vector Covers...")
    os_svg_diagrams.render_svg_batch(
        os_svg_diagrams.get_os_cover_svgs(),
        os.path.join(TEMP, "covers"),
        TEMP,
    )
    os_svg_diagrams.render_svg_batch(
        os_svg_diagrams.get_os_svg_specs() + os_svg_diagrams_ext.get_os_ext_svgs(),
        os.path.join(TEMP, "os_svgs"),
        TEMP,
    )

    print("4/7 Rendering 3D DBMS SVGs + Vector Covers...")
    dbms_svg_diagrams.render_svg_batch(
        dbms_svg_diagrams.get_dbms_cover_svgs(),
        os.path.join(TEMP, "covers"),
        TEMP,
    )
    dbms_svg_diagrams.render_svg_batch(
        dbms_svg_diagrams.get_dbms_svg_specs(),
        os.path.join(TEMP, "dbms_svgs"),
        TEMP,
    )

    print("5/7 Rendering 3D DS PIL diagrams...")
    ds_engine_diagrams.generate_all_ds_diagrams(os.path.join(TEMP, "ds_diagrams"))

    print("6/7 Rendering 3D AI Module 2 SVGs...")
    generate_module2_diagrams.main()
    hc_png = build_module2_academic_pptx.build_hill_climbing_svg_and_png(ROOT, TEMP)

    print("7/7 Rendering 3D NNDL Module 1 & 2 SVGs...")
    chrome = build_nndl_module1_complete.find_chrome()
    build_nndl_module1_complete.build_cambria_diagrams(chrome, TEMP)
    build_nndl_module2_complete.build_m2_diagrams(chrome, TEMP)

    # Build old_hash -> new_path replacement dictionary
    mapping: dict[str, str] = {}
    for rel, old_hashes in rel_to_old_hashes.items():
        if rel.startswith("assets/"):
            fn = rel.split("/", 1)[1]
            cand = os.path.join(ROOT, "assets", "images", "module_02", fn)
        else:
            cand = os.path.join(TEMP, *rel.split("/"))
        if os.path.isfile(cand):
            new_h = hashlib.md5(open(cand, "rb").read()).hexdigest()
            for oh in old_hashes:
                if oh != new_h:
                    mapping[oh] = cand

    # Known Hill Climbing curve hash in AI MOD-02
    if os.path.isfile(hc_png):
        ai_m2 = os.path.join(
            ROOT, "output", "SECE4221_Artificial_Intelligence", "Lecture", "Slides",
            "MOD-02 - State Space Search  Heuristic Search Techniques - Slides.pptx",
        )
        if os.path.isfile(ai_m2):
            import zipfile
            with zipfile.ZipFile(ai_m2) as z:
                for zn in z.namelist():
                    if zn.startswith("ppt/media/"):
                        zh = hashlib.md5(z.read(zn)).hexdigest()
                        if zh.startswith("4991fde663"):
                            mapping[zh] = hc_png

    out_map = os.path.join(TEMP, "flat_to_3d_map.json")
    with open(out_map, "w", encoding="utf-8") as f:
        json.dump(mapping, f, indent=2)
    print(f"Done! Mapped {len(mapping)} upgraded 3D image hashes -> {out_map}")


if __name__ == "__main__":
    main()
