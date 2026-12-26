"""
Generate 25+ crisp Cambria-font SVG diagrams & flowcharts rendered via Chrome headless
for SECE2221 Data Structures Modules 1-9 (matching AI Module 1 & 2 SVG standard).
"""
import hashlib
import os
import subprocess
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg_3d_styler import stylize_svg_3d

CHROME_CANDIDATES = [
    r"C:\Users\HP\.cache\puppeteer\chrome-headless-shell\win64-156.0.8078.47\chrome-headless-shell-win64\chrome-headless-shell.exe",
    r"C:\Users\HP\.cache\puppeteer\chrome\win64-156.0.8078.47\chrome-win64\chrome.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]

SVG_DEFS = """<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f294a"/>
  </marker>
  <marker id="arrT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 1 L 10 5 L 0 9 z" fill="#0d7377"/>
  </marker>
  <marker id="arrR" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 1 L 10 5 L 0 9 z" fill="#c41414"/>
  </marker>
  <marker id="arrG" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 1 L 10 5 L 0 9 z" fill="#15803d"/>
  </marker>
  <marker id="arrB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 1 L 10 5 L 0 9 z" fill="#0369a1"/>
  </marker>
</defs>"""


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Chrome binary not found.")


def render_svg_batch(
    svgs: list[tuple[str, int, int, str]],
    out_dir: str,
    temp_dir: str,
    transparent_bg: bool = False,
) -> dict[str, str]:
    """Render all SVG strings into crisp 2x scale PNGs cleanly."""
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(temp_dir, exist_ok=True)
    chrome = find_chrome()
    paths = {}
    html_p = os.path.join(temp_dir, "_ds_svg_tmp.html")
    raw_p = os.path.join(temp_dir, "_ds_svg_raw.png")

    for name, w, h, body in svgs:
        dst = os.path.join(out_dir, f"{name}.png")
        sig_p = os.path.join(out_dir, f"{name}.sig")
        if transparent_bg:
            svg_full = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Cambria, Georgia, serif">\n{SVG_DEFS}\n{body}\n</svg>'
        else:
            svg_full = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Cambria, Georgia, serif">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n{SVG_DEFS}\n{body}\n</svg>'
        svg_full = stylize_svg_3d(svg_full, is_cover=name.startswith("cover_"), transparent_bg=transparent_bg)
        sig = hashlib.md5((("T|" if transparent_bg else "W|") + svg_full).encode("utf-8")).hexdigest()
        if os.path.exists(dst) and os.path.exists(sig_p):
            with open(sig_p, "r", encoding="utf-8") as sf:
                if sf.read().strip() == sig:
                    paths[name] = dst
                    continue
        body_bg = "transparent" if transparent_bg else "#ffffff"
        html_str = f'<!DOCTYPE html><html><body style="margin:0;padding:0;background:{body_bg};overflow:hidden;">{svg_full}</body></html>'
        with open(html_p, "w", encoding="utf-8") as f:
            f.write(html_str)
        url = "file:///" + html_p.replace("\\", "/").lstrip("/")
        cmd = [
            chrome, "--headless", "--disable-gpu", "--no-sandbox",
            f"--window-size={w},{h + 24}", "--force-device-scale-factor=2",
        ]
        if transparent_bg:
            cmd.append("--default-background-color=00000000")
        cmd.extend([f"--screenshot={raw_p}", url])
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with Image.open(raw_p) as im:
            im.crop((0, 0, min(im.width, w * 2), min(im.height, h * 2))).save(dst)
        with open(sig_p, "w", encoding="utf-8") as sf:
            sf.write(sig)
        paths[name] = dst

    for p in (html_p, raw_p):
        if os.path.exists(p):
            os.remove(p)
    return paths


def get_all_svg_specs() -> list[tuple[str, int, int, str]]:
    """Return list of (name, width, height, svg_inner_xml) covering Modules 1 through 9."""
    svgs = []

    # --- MOD 1: Classification Hierarchy ---
    svgs.append(("m1_classify", 1080, 390, """
  <rect x="350" y="14" width="380" height="52" rx="12" fill="#0f294a"/>
  <text x="540" y="47" text-anchor="middle" font-size="22" font-weight="bold" fill="#ffffff">Data Structures Classification</text>
  <line x1="460" y1="66" x2="255" y2="112" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
  <line x1="620" y1="66" x2="775" y2="112" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/>
  <rect x="75" y="114" width="360" height="48" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="255" y="145" text-anchor="middle" font-size="19" font-weight="bold" fill="#0369a1">Primitive Data Types</text>
  <rect x="520" y="114" width="510" height="48" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="775" y="145" text-anchor="middle" font-size="19" font-weight="bold" fill="#0d7377">Non-Primitive Data Structures</text>
  <rect x="75" y="190" width="360" height="176" rx="12" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="255" y="222" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Atomic Built-In Types</text>
  <text x="255" y="256" text-anchor="middle" font-size="16" fill="#1e293b">• int (4 bytes)  • float (4 bytes)</text>
  <text x="255" y="286" text-anchor="middle" font-size="16" fill="#1e293b">• char (1 byte) • double (8 bytes)</text>
  <text x="255" y="316" text-anchor="middle" font-size="16" fill="#1e293b">• bool (flag)    • pointer (address)</text>
  <text x="255" y="346" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">Holds ONE single value directly</text>
  <line x1="680" y1="162" x2="625" y2="206" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <line x1="870" y1="162" x2="930" y2="206" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <rect x="475" y="208" width="295" height="158" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="622" y="238" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Linear (Sequential)</text>
  <text x="622" y="270" text-anchor="middle" font-size="16" fill="#1e293b">• Array (Contiguous O(1))</text>
  <text x="622" y="298" text-anchor="middle" font-size="16" fill="#1e293b">• Linked List (Nodes + ptr)</text>
  <text x="622" y="326" text-anchor="middle" font-size="16" fill="#1e293b">• Stack (LIFO) • Queue (FIFO)</text>
  <text x="622" y="352" text-anchor="middle" font-size="15" fill="#15803d" font-weight="bold">• Deque &amp; Strings</text>
  <rect x="795" y="208" width="265" height="158" rx="12" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="927" y="238" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">Non-Linear (Network)</text>
  <text x="927" y="270" text-anchor="middle" font-size="16" fill="#1e293b">• Trees (BT, BST, AVL)</text>
  <text x="927" y="298" text-anchor="middle" font-size="16" fill="#1e293b">• Heap, B-Tree &amp; B+ Tree</text>
  <text x="927" y="326" text-anchor="middle" font-size="16" fill="#1e293b">• Graphs (Directed/Weighted)</text>
  <text x="927" y="352" text-anchor="middle" font-size="15" fill="#c41414" font-weight="bold">• Tries &amp; Hash Tables</text>
"""))

    # --- MOD 1: Big-O Time Complexity Curve + Record Hierarchy ---
    svgs.append(("m1_bigo", 1080, 380, """
  <rect x="16" y="16" width="530" height="348" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="281" y="46" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">How Operations Scale (Big-O Complexity)</text>
  <line x1="75" y1="315" x2="510" y2="315" stroke="#475569" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="75" y1="315" x2="75" y2="70" stroke="#475569" stroke-width="2" marker-end="url(#arr)"/>
  <text x="290" y="346" text-anchor="middle" font-size="15" font-weight="bold" fill="#334155">Input Size (n) →</text>
  <text x="42" y="190" text-anchor="middle" font-size="15" font-weight="bold" fill="#334155" transform="rotate(-90 42 190)">Operations →</text>
  <line x1="75" y1="300" x2="495" y2="300" stroke="#15803d" stroke-width="3"/>
  <text x="498" y="304" font-size="14" font-weight="bold" fill="#15803d">O(1)</text>
  <path d="M 75 300 Q 170 262 495 256" fill="none" stroke="#0d7377" stroke-width="3"/>
  <text x="498" y="256" font-size="14" font-weight="bold" fill="#0d7377">O(log n)</text>
  <line x1="75" y1="300" x2="475" y2="165" stroke="#0369a1" stroke-width="3"/>
  <text x="478" y="165" font-size="14" font-weight="bold" fill="#0369a1">O(n)</text>
  <path d="M 75 300 Q 190 250 320 80" fill="none" stroke="#c41414" stroke-width="3.5"/>
  <text x="328" y="92" font-size="15" font-weight="bold" fill="#c41414">O(n²) Slow!</text>
  <path d="M 75 300 Q 130 270 190 80" fill="none" stroke="#b45309" stroke-width="3" stroke-dasharray="6,4"/>
  <text x="198" y="92" font-size="14" font-weight="bold" fill="#b45309">O(2ⁿ)</text>
  <rect x="570" y="16" width="494" height="348" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="817" y="48" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Data → Information → ADT Pipeline</text>
  <rect x="615" y="72" width="405" height="52" rx="8" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>
  <text x="817" y="104" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">1. Raw Data: 101, "Riya", 92 (Unorganized)</text>
  <line x1="817" y1="124" x2="817" y2="146" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="615" y="148" width="405" height="52" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>
  <text x="817" y="180" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">2. Record (Fields): {Roll=101, Name="Riya", Marks=92}</text>
  <line x1="817" y1="200" x2="817" y2="222" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="615" y="224" width="405" height="52" rx="8" fill="#ccfbf1" stroke="#0d7377" stroke-width="1.5"/>
  <text x="817" y="256" text-anchor="middle" font-size="16" font-weight="bold" fill="#0d7377">3. File / Collection of 10,000 Student Records</text>
  <line x1="817" y1="276" x2="817" y2="296" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="615" y="298" width="405" height="48" rx="8" fill="#0f294a"/>
  <text x="817" y="328" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">4. Data Structure (BST / Hash) → Fast O(1) Lookup!</text>
"""))

    # --- MOD 2: 1D Address Calculation + Sparse Triplet SVG ---
    svgs.append(("m2_address", 1080, 360, """
  <rect x="20" y="16" width="1040" height="150" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="45" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">1D Contiguous Array Memory Map (int arr[5] — 4 Bytes per Element)</text>
  <rect x="115" y="64" width="160" height="52" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="195" y="96" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">10  (arr[0])</text>
  <rect x="275" y="64" width="160" height="52" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="355" y="96" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">20  (arr[1])</text>
  <rect x="435" y="64" width="160" height="52" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
  <text x="515" y="96" text-anchor="middle" font-size="20" font-weight="bold" fill="#15803d">30  (arr[2])</text>
  <rect x="595" y="64" width="160" height="52" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="675" y="96" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">40  (arr[3])</text>
  <rect x="755" y="64" width="160" height="52" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="835" y="96" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">50  (arr[4])</text>
  <text x="195" y="142" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Addr: 1000</text>
  <text x="355" y="142" text-anchor="middle" font-size="15" fill="#475569">Addr: 1004</text>
  <text x="515" y="142" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">1000 + 2×4 = 1008</text>
  <text x="675" y="142" text-anchor="middle" font-size="15" fill="#475569">Addr: 1012</text>
  <text x="835" y="142" text-anchor="middle" font-size="15" fill="#475569">Addr: 1016</text>

  <rect x="20" y="186" width="510" height="158" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="216" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Row-Major Order (C Language Standard)</text>
  <text x="275" y="246" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Matrix [[1, 2], [3, 4]] → RAM: [ 1 | 2 | 3 | 4 ]</text>
  <text x="275" y="280" text-anchor="middle" font-size="16" fill="#1e293b">Addr(A[i][j]) = Base + ( i × Cols + j ) × Size</text>
  <text x="275" y="314" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Row 0 sits first, followed immediately by Row 1</text>

  <rect x="550" y="186" width="510" height="158" rx="12" fill="#fef2f2" stroke="#c41414" stroke-width="2"/>
  <text x="805" y="216" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">Column-Major Order (Fortran / MATLAB)</text>
  <text x="805" y="246" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Matrix [[1, 2], [3, 4]] → RAM: [ 1 | 3 | 2 | 4 ]</text>
  <text x="805" y="280" text-anchor="middle" font-size="16" fill="#1e293b">Addr(A[i][j]) = Base + ( j × Rows + i ) × Size</text>
  <text x="805" y="314" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Col 0 sits first, followed immediately by Col 1</text>
"""))

    svgs.append(("m2_sparse", 1080, 360, """
  <rect x="20" y="16" width="480" height="328" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="260" y="48" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Original 4×4 Sparse Matrix (16 Cells)</text>
  <g font-size="18" font-weight="bold" text-anchor="middle">
    <rect x="90" y="72" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="128" y="102" fill="#94a3b8">0</text>
    <rect x="174" y="72" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="212" y="102" fill="#94a3b8">0</text>
    <rect x="258" y="72" width="76" height="48" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="296" y="102" fill="#15803d">5</text>
    <rect x="342" y="72" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="380" y="102" fill="#94a3b8">0</text>

    <rect x="90" y="128" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="128" y="158" fill="#94a3b8">0</text>
    <rect x="174" y="128" width="76" height="48" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="212" y="158" fill="#15803d">8</text>
    <rect x="258" y="128" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="296" y="158" fill="#94a3b8">0</text>
    <rect x="342" y="128" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="380" y="158" fill="#94a3b8">0</text>

    <rect x="90" y="184" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="128" y="214" fill="#94a3b8">0</text>
    <rect x="174" y="184" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="212" y="214" fill="#94a3b8">0</text>
    <rect x="258" y="184" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="296" y="214" fill="#94a3b8">0</text>
    <rect x="342" y="184" width="76" height="48" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="380" y="214" fill="#15803d">9</text>

    <rect x="90" y="240" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="128" y="270" fill="#94a3b8">0</text>
    <rect x="174" y="240" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="212" y="270" fill="#94a3b8">0</text>
    <rect x="258" y="240" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="296" y="270" fill="#94a3b8">0</text>
    <rect x="342" y="240" width="76" height="48" fill="#f1f5f9" stroke="#cbd5e1"/><text x="380" y="270" fill="#94a3b8">0</text>
  </g>
  <text x="260" y="322" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">13 of 16 entries are ZERO (81% wasted RAM!)</text>

  <line x1="510" y1="180" x2="575" y2="180" stroke="#0d7377" stroke-width="3.5" marker-end="url(#arrT)"/>
  <text x="542" y="165" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">Compress</text>

  <rect x="585" y="16" width="475" height="328" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="822" y="48" text-anchor="middle" font-size="19" font-weight="bold" fill="#0d7377">Triplet Array Representation</text>
  <g font-size="17" text-anchor="middle">
    <rect x="645" y="76" width="118" height="42" fill="#0f294a"/><text x="704" y="103" fill="#fff" font-weight="bold">Row</text>
    <rect x="763" y="76" width="118" height="42" fill="#0f294a"/><text x="822" y="103" fill="#fff" font-weight="bold">Column</text>
    <rect x="881" y="76" width="118" height="42" fill="#0f294a"/><text x="940" y="103" fill="#fff" font-weight="bold">Value</text>
    <rect x="645" y="118" width="118" height="42" fill="#fef3c7" stroke="#cbd5e1"/><text x="704" y="145" fill="#b45309" font-weight="bold">4 (Rows)</text>
    <rect x="763" y="118" width="118" height="42" fill="#fef3c7" stroke="#cbd5e1"/><text x="822" y="145" fill="#b45309" font-weight="bold">4 (Cols)</text>
    <rect x="881" y="118" width="118" height="42" fill="#fef3c7" stroke="#cbd5e1"/><text x="940" y="145" fill="#c41414" font-weight="bold">3 (Count)</text>
    <rect x="645" y="160" width="118" height="42" fill="#ffffff" stroke="#cbd5e1"/><text x="704" y="187">0</text>
    <rect x="763" y="160" width="118" height="42" fill="#ffffff" stroke="#cbd5e1"/><text x="822" y="187">2</text>
    <rect x="881" y="160" width="118" height="42" fill="#dcfce7" stroke="#cbd5e1"/><text x="940" y="187" fill="#15803d" font-weight="bold">5</text>
    <rect x="645" y="202" width="118" height="42" fill="#f8fafc" stroke="#cbd5e1"/><text x="704" y="229">1</text>
    <rect x="763" y="202" width="118" height="42" fill="#f8fafc" stroke="#cbd5e1"/><text x="822" y="229">1</text>
    <rect x="881" y="202" width="118" height="42" fill="#dcfce7" stroke="#cbd5e1"/><text x="940" y="229" fill="#15803d" font-weight="bold">8</text>
    <rect x="645" y="244" width="118" height="42" fill="#ffffff" stroke="#cbd5e1"/><text x="704" y="271">2</text>
    <rect x="763" y="244" width="118" height="42" fill="#ffffff" stroke="#cbd5e1"/><text x="822" y="271">3</text>
    <rect x="881" y="244" width="118" height="42" fill="#dcfce7" stroke="#cbd5e1"/><text x="940" y="271" fill="#15803d" font-weight="bold">9</text>
  </g>
  <text x="822" y="322" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Row 0 stores Metadata; Rows 1..3 hold Non-Zeros</text>
"""))

    # --- MOD 3: Searching Flowcharts (Linear & Binary) + Radix Sort Passes ---
    svgs.append(("m3_search_flow", 1080, 380, """
  <rect x="18" y="14" width="490" height="352" rx="12" fill="#f8fafc" stroke="#0369a1" stroke-width="2"/>
  <text x="263" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Linear Search Flowchart (Unsorted Allowed)</text>
  <rect x="155" y="64" width="216" height="40" rx="20" fill="#0f294a"/><text x="263" y="90" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">Start: i = 0</text>
  <line x1="263" y1="104" x2="263" y2="128" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <polygon points="243,130 368,165 243,200 118,165" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="243" y="170" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">i &lt; n?</text>
  <line x1="368" y1="165" x2="405" y2="165" stroke="#c41414" stroke-width="2" marker-end="url(#arrR)"/>
  <text x="415" y="170" font-size="14" font-weight="bold" fill="#c41414">No → -1</text>
  <line x1="243" y1="200" x2="243" y2="226" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <polygon points="243,228 368,263 243,298 118,263" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="243" y="268" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">arr[i] == key?</text>
  <line x1="368" y1="263" x2="405" y2="263" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <text x="415" y="268" font-size="14" font-weight="bold" fill="#15803d">Yes → i</text>
  <path d="M 118 263 L 76 263 L 76 165 L 116 165" fill="none" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <text x="44" y="218" font-size="14" font-weight="bold" fill="#0369a1">i++</text>
  <text x="263" y="344" text-anchor="middle" font-size="15" font-weight="bold" fill="#334155">Time: Best O(1), Worst O(n) | Space: O(1)</text>

  <rect x="530" y="14" width="530" height="352" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="795" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Binary Search Halving Trace (Key = 80)</text>
  <rect x="555" y="68" width="480" height="82" rx="8" fill="#ffffff" stroke="#0369a1" stroke-width="1.5"/>
  <text x="795" y="90" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">Pass 1: low=0, high=6, mid=3 (arr[3]=50 &lt; 80 → low=4)</text>
  <text x="795" y="128" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[ 10 ]  [ 20 ]  [ 30 ]  [ <tspan fill="#0369a1">50*</tspan> ]  [ 60 ]  [ 80 ]  [ 110 ]</text>
  <rect x="555" y="166" width="480" height="82" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="2"/>
  <text x="795" y="188" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Pass 2: low=4, high=6, mid=5 (arr[5]=80 == 80 → FOUND!)</text>
  <text x="795" y="226" text-anchor="middle" font-size="17" font-weight="bold" fill="#94a3b8">[ 10 ]  [ 20 ]  [ 30 ]  [ 50 ]  <tspan fill="#0f294a">[ 60 ]  [ </tspan><tspan fill="#15803d">80*</tspan><tspan fill="#0f294a"> ]  [ 110 ]</tspan></text>
  <rect x="555" y="268" width="480" height="76" rx="8" fill="#0f294a"/>
  <text x="795" y="300" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">Must Be Sorted First! Overflow-safe Midpoint:</text>
  <text x="795" y="326" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">mid = low + (high - low) / 2   |   Time: O(log n)</text>
"""))

    svgs.append(("m3_radix", 1080, 360, """
  <rect x="20" y="16" width="1040" height="328" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="48" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Radix Sort Step-by-Step Trace (LSD → MSD Using Stable Counting Sort)</text>
  <rect x="55" y="72" width="970" height="52" rx="8" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>
  <text x="165" y="104" font-size="16" font-weight="bold" fill="#0f294a">Input Array:</text>
  <text x="615" y="104" text-anchor="middle" font-size="18" font-weight="bold" fill="#1e293b">170 ,   45 ,   75 ,   90 ,   802 ,   24 ,   2 ,   66</text>

  <line x1="540" y1="124" x2="540" y2="142" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <rect x="55" y="144" width="970" height="52" rx="8" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
  <text x="165" y="176" font-size="16" font-weight="bold" fill="#0369a1">Pass 1 (1s):</text>
  <text x="615" y="176" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">17<tspan fill="#c41414">0</tspan> ,  9<tspan fill="#c41414">0</tspan> ,  80<tspan fill="#c41414">2</tspan> ,  <tspan fill="#c41414">2</tspan> ,  2<tspan fill="#c41414">4</tspan> ,  4<tspan fill="#c41414">5</tspan> ,  7<tspan fill="#c41414">5</tspan> ,  6<tspan fill="#c41414">6</tspan></text>

  <line x1="540" y1="196" x2="540" y2="214" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
  <rect x="55" y="216" width="970" height="52" rx="8" fill="#ccfbf1" stroke="#0d7377" stroke-width="1.8"/>
  <text x="165" y="248" font-size="16" font-weight="bold" fill="#0d7377">Pass 2 (10s):</text>
  <text x="615" y="248" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">8<tspan fill="#c41414">0</tspan>2 ,  <tspan fill="#c41414">0</tspan>2 ,  <tspan fill="#c41414">2</tspan>4 ,  <tspan fill="#c41414">4</tspan>5 ,  <tspan fill="#c41414">6</tspan>6 ,  1<tspan fill="#c41414">7</tspan>0 ,  <tspan fill="#c41414">7</tspan>5 ,  <tspan fill="#c41414">9</tspan>0</text>

  <line x1="540" y1="268" x2="540" y2="284" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <rect x="55" y="286" width="970" height="46" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="165" y="315" font-size="16" font-weight="bold" fill="#15803d">Pass 3 (100s):</text>
  <text x="615" y="315" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">2 ,   24 ,   45 ,   66 ,   75 ,   90 ,   170 ,   802   (Sorted in O(n·k)!)</text>
"""))

    # --- MOD 4: Stack + Hanoi Recursion Tree + Circular Queue ---
    svgs.append(("m4_hanoi", 1080, 380, """
  <rect x="20" y="16" width="1040" height="348" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="46" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Tower of Hanoi Recursion Tree (N = 3 Disks → 2³ − 1 = 7 Moves)</text>
  <rect x="405" y="64" width="270" height="44" rx="10" fill="#0f294a"/>
  <text x="540" y="92" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Hanoi(3, A → C via B)</text>
  <line x1="470" y1="108" x2="250" y2="148" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arrB)"/>
  <line x1="540" y1="108" x2="540" y2="148" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <line x1="610" y1="108" x2="830" y2="148" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>

  <rect x="130" y="150" width="240" height="42" rx="8" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="250" y="176" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">1. Hanoi(2, A→B)</text>
  <rect x="435" y="150" width="210" height="42" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="540" y="176" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">Move 4: Disk 3 A→C</text>
  <rect x="710" y="150" width="240" height="42" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="830" y="176" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">2. Hanoi(2, B→C)</text>

  <line x1="185" y1="192" x2="115" y2="232" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <line x1="250" y1="192" x2="250" y2="232" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <line x1="315" y1="192" x2="385" y2="232" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <rect x="45" y="234" width="130" height="36" rx="6" fill="#ffffff" stroke="#0369a1"/><text x="110" y="257" text-anchor="middle" font-size="14" font-weight="bold">M1: D1 A→C</text>
  <rect x="185" y="234" width="130" height="36" rx="6" fill="#ffffff" stroke="#0369a1"/><text x="250" y="257" text-anchor="middle" font-size="14" font-weight="bold">M2: D2 A→B</text>
  <rect x="325" y="234" width="130" height="36" rx="6" fill="#ffffff" stroke="#0369a1"/><text x="390" y="257" text-anchor="middle" font-size="14" font-weight="bold">M3: D1 C→B</text>

  <line x1="765" y1="192" x2="695" y2="232" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <line x1="830" y1="192" x2="830" y2="232" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <line x1="895" y1="192" x2="965" y2="232" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <rect x="625" y="234" width="130" height="36" rx="6" fill="#ffffff" stroke="#15803d"/><text x="690" y="257" text-anchor="middle" font-size="14" font-weight="bold">M5: D1 B→A</text>
  <rect x="765" y="234" width="130" height="36" rx="6" fill="#ffffff" stroke="#15803d"/><text x="830" y="257" text-anchor="middle" font-size="14" font-weight="bold">M6: D2 B→C</text>
  <rect x="905" y="234" width="130" height="36" rx="6" fill="#ffffff" stroke="#15803d"/><text x="970" y="257" text-anchor="middle" font-size="14" font-weight="bold">M7: D1 A→C</text>

  <rect x="130" y="294" width="820" height="48" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>
  <text x="540" y="324" text-anchor="middle" font-size="16" font-weight="bold" fill="#b45309">Read Leaves Left-to-Right: M1 → M2 → M3 → M4 (Base Disk 3) → M5 → M6 → M7</text>
"""))

    svgs.append(("m4_stack_queue", 1080, 380, """
  <rect x="20" y="16" width="490" height="348" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="265" y="46" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">LIFO Stack (push / pop via TOP)</text>
  <line x1="115" y1="88" x2="170" y2="122" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>
  <text x="105" y="78" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">PUSH(30)</text>
  <line x1="360" y1="122" x2="415" y2="88" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <text x="425" y="78" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">POP()=30</text>
  <rect x="175" y="122" width="180" height="46" rx="8" fill="#dbeafe" stroke="#0369a1" stroke-width="2.5"/>
  <text x="265" y="151" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">30  (top = 2)</text>
  <rect x="175" y="176" width="180" height="46" rx="8" fill="#ffffff" stroke="#0f294a" stroke-width="1.5"/>
  <text x="265" y="205" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">20  (index 1)</text>
  <rect x="175" y="230" width="180" height="46" rx="8" fill="#ffffff" stroke="#0f294a" stroke-width="1.5"/>
  <text x="265" y="259" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">10  (bottom 0)</text>
  <text x="265" y="324" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">Empty: top == -1   |   Full: top == MAX - 1</text>

  <rect x="535" y="16" width="525" height="348" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="797" y="46" text-anchor="middle" font-size="19" font-weight="bold" fill="#0d7377">Circular Queue (Modulo Wrap-Around Ring)</text>
  <circle cx="797" cy="188" r="95" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="6,4"/>
  <circle cx="797" cy="93" r="28" fill="#15803d" stroke="#fff" stroke-width="2"/><text x="797" y="99" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">10 F</text>
  <circle cx="882" cy="140" r="28" fill="#0369a1" stroke="#fff" stroke-width="2"/><text x="882" y="146" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">20</text>
  <circle cx="882" cy="235" r="28" fill="#0369a1" stroke="#fff" stroke-width="2"/><text x="882" y="241" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">30</text>
  <circle cx="797" cy="283" r="28" fill="#c41414" stroke="#fff" stroke-width="2"/><text x="797" y="289" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">40 R</text>
  <circle cx="712" cy="235" r="28" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/><text x="712" y="241" text-anchor="middle" font-size="13" fill="#475569">free</text>
  <circle cx="712" cy="140" r="28" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/><text x="712" y="146" text-anchor="middle" font-size="13" fill="#475569">free</text>
  <text x="797" y="340" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Full: (rear + 1) % MAX == front</text>
"""))

    # --- MOD 5 & 6: Linked List Chains + Linked Stack/Queue + Polynomial LL ---
    svgs.append(("m5_linked_lists", 1080, 380, """
  <text x="140" y="64" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Singly Linked List</text>
  <text x="140" y="86" text-anchor="middle" font-size="14" fill="#0369a1">(next → NULL)</text>
  <g font-size="17" font-weight="bold" text-anchor="middle">
    <rect x="275" y="38" width="150" height="52" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
    <line x1="355" y1="38" x2="355" y2="90" stroke="#0369a1" stroke-width="2"/>
    <text x="315" y="70" fill="#0f294a">10</text><text x="390" y="70" font-size="14" fill="#0369a1">next</text>
    <line x1="425" y1="64" x2="485" y2="64" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
    <rect x="490" y="38" width="150" height="52" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
    <line x1="570" y1="38" x2="570" y2="90" stroke="#0369a1" stroke-width="2"/>
    <text x="530" y="70" fill="#0f294a">20</text><text x="605" y="70" font-size="14" fill="#0369a1">next</text>
    <line x1="640" y1="64" x2="700" y2="64" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
    <rect x="705" y="38" width="150" height="52" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
    <line x1="785" y1="38" x2="785" y2="90" stroke="#0369a1" stroke-width="2"/>
    <text x="745" y="70" fill="#0f294a">30</text><text x="820" y="70" font-size="14" fill="#0369a1">next</text>
    <line x1="855" y1="64" x2="915" y2="64" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
    <text x="955" y="70" fill="#c41414">NULL</text>
  </g>

  <text x="140" y="184" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Doubly Linked List</text>
  <text x="140" y="206" text-anchor="middle" font-size="14" fill="#0d7377">(prev &amp; next)</text>
  <g font-size="17" font-weight="bold" text-anchor="middle">
    <text x="240" y="190" font-size="15" fill="#c41414">NULL</text>
    <rect x="275" y="158" width="175" height="52" rx="6" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
    <line x1="330" y1="158" x2="330" y2="210" stroke="#0d7377" stroke-width="2"/>
    <line x1="395" y1="158" x2="395" y2="210" stroke="#0d7377" stroke-width="2"/>
    <text x="302" y="190" font-size="13" fill="#0d7377">prev</text><text x="362" y="190">10</text><text x="422" y="190" font-size="13" fill="#0d7377">next</text>
    <line x1="450" y1="175" x2="510" y2="175" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <line x1="510" y1="196" x2="450" y2="196" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
    <rect x="515" y="158" width="175" height="52" rx="6" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
    <line x1="570" y1="158" x2="570" y2="210" stroke="#0d7377" stroke-width="2"/>
    <line x1="635" y1="158" x2="635" y2="210" stroke="#0d7377" stroke-width="2"/>
    <text x="542" y="190" font-size="13" fill="#0d7377">prev</text><text x="602" y="190">20</text><text x="662" y="190" font-size="13" fill="#0d7377">next</text>
    <line x1="690" y1="175" x2="750" y2="175" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <line x1="750" y1="196" x2="690" y2="196" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
    <rect x="755" y="158" width="175" height="52" rx="6" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
    <line x1="810" y1="158" x2="810" y2="210" stroke="#0d7377" stroke-width="2"/>
    <line x1="875" y1="158" x2="875" y2="210" stroke="#0d7377" stroke-width="2"/>
    <text x="782" y="190" font-size="13" fill="#0d7377">prev</text><text x="842" y="190">30</text><text x="902" y="190" font-size="13" fill="#0d7377">next</text>
    <text x="970" y="190" font-size="15" fill="#c41414">NULL</text>
  </g>

  <text x="140" y="302" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Circular Linked List</text>
  <text x="140" y="324" text-anchor="middle" font-size="14" fill="#15803d">(loops back to Head)</text>
  <g font-size="17" font-weight="bold" text-anchor="middle">
    <rect x="275" y="276" width="150" height="52" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
    <line x1="355" y1="276" x2="355" y2="328" stroke="#15803d" stroke-width="2"/><text x="315" y="308">10</text><text x="390" y="308" font-size="14" fill="#15803d">next</text>
    <line x1="425" y1="302" x2="485" y2="302" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
    <rect x="490" y="276" width="150" height="52" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
    <line x1="570" y1="276" x2="570" y2="328" stroke="#15803d" stroke-width="2"/><text x="530" y="308">20</text><text x="605" y="308" font-size="14" fill="#15803d">next</text>
    <line x1="640" y1="302" x2="700" y2="302" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
    <rect x="705" y="276" width="150" height="52" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
    <line x1="785" y1="276" x2="785" y2="328" stroke="#15803d" stroke-width="2"/><text x="745" y="308">30</text><text x="820" y="308" font-size="14" fill="#15803d">next</text>
    <path d="M 855 302 L 910 302 L 910 356 L 350 356 L 350 330" fill="none" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  </g>
"""))

    svgs.append(("m6_poly_sq", 1080, 360, """
  <rect x="20" y="14" width="1040" height="158" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Linked Stack (top at Head) &amp; Linked Queue (front → rear)</text>
  <text x="115" y="88" font-size="16" font-weight="bold" fill="#0369a1">Stack top →</text>
  <rect x="220" y="64" width="95" height="40" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/><text x="267" y="90" text-anchor="middle" font-size="16" font-weight="bold">30</text>
  <line x1="315" y1="84" x2="345" y2="84" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="348" y="64" width="95" height="40" rx="6" fill="#fff" stroke="#0f294a"/><text x="395" y="90" text-anchor="middle" font-size="16" font-weight="bold">20</text>
  <line x1="443" y1="84" x2="473" y2="84" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="476" y="64" width="95" height="40" rx="6" fill="#fff" stroke="#0f294a"/><text x="523" y="90" text-anchor="middle" font-size="16" font-weight="bold">10</text>
  <text x="615" y="90" font-size="15" font-weight="bold" fill="#c41414">→ NULL</text>
  <text x="860" y="90" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Push &amp; Pop at Head: Both O(1)!</text>

  <text x="115" y="142" font-size="16" font-weight="bold" fill="#0d7377">Queue front →</text>
  <rect x="240" y="118" width="95" height="40" rx="6" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/><text x="287" y="144" text-anchor="middle" font-size="16" font-weight="bold">10</text>
  <line x1="335" y1="138" x2="365" y2="138" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
  <rect x="368" y="118" width="95" height="40" rx="6" fill="#fff" stroke="#0d7377"/><text x="415" y="144" text-anchor="middle" font-size="16" font-weight="bold">20</text>
  <line x1="463" y1="138" x2="493" y2="138" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
  <rect x="496" y="118" width="95" height="40" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="543" y="144" text-anchor="middle" font-size="16" font-weight="bold">30</text>
  <text x="645" y="144" font-size="15" font-weight="bold" fill="#c41414">← rear</text>
  <text x="860" y="144" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Empty Reset: if(!front) rear=NULL;</text>

  <rect x="20" y="190" width="1040" height="154" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="540" y="220" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Polynomial Arithmetic via Linked List:  5x³ + 4x¹ + 2x⁰</text>
  <g font-size="16" font-weight="bold" text-anchor="middle">
    <rect x="115" y="244" width="210" height="54" rx="8" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
    <line x1="185" y1="244" x2="185" y2="298" stroke="#0369a1"/><line x1="255" y1="244" x2="255" y2="298" stroke="#0369a1"/>
    <text x="150" y="276" fill="#15803d">5</text><text x="220" y="276" fill="#c41414">exp:3</text><text x="290" y="276" fill="#0369a1">next</text>
    <line x1="325" y1="271" x2="395" y2="271" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
    <rect x="400" y="244" width="210" height="54" rx="8" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
    <line x1="470" y1="244" x2="470" y2="298" stroke="#0369a1"/><line x1="540" y1="244" x2="540" y2="298" stroke="#0369a1"/>
    <text x="435" y="276" fill="#15803d">4</text><text x="505" y="276" fill="#c41414">exp:1</text><text x="575" y="276" fill="#0369a1">next</text>
    <line x1="610" y1="271" x2="680" y2="271" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
    <rect x="685" y="244" width="210" height="54" rx="8" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
    <line x1="755" y1="244" x2="755" y2="298" stroke="#0369a1"/><line x1="825" y1="244" x2="825" y2="298" stroke="#0369a1"/>
    <text x="720" y="276" fill="#15803d">2</text><text x="790" y="276" fill="#c41414">exp:0</text><text x="860" y="276" fill="#0369a1">next</text>
    <line x1="895" y1="271" x2="945" y2="271" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
    <text x="985" y="276" fill="#c41414">NULL</text>
  </g>
  <text x="540" y="328" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Sparse Polynomial 9x¹⁰⁰⁰ + 1 uses only 2 nodes instead of 1001 array slots!</text>
"""))

    # --- MOD 7: BST, Huffman, Threaded BT, Graph BFS/DFS, Kruskal MST ---
    svgs.append(("m7_bst", 1040, 380, """
  <line x1="520" y1="70" x2="290" y2="175" stroke="#0f294a" stroke-width="3"/>
  <line x1="520" y1="70" x2="750" y2="175" stroke="#0f294a" stroke-width="3"/>
  <line x1="290" y1="175" x2="175" y2="285" stroke="#0369a1" stroke-width="3"/>
  <line x1="290" y1="175" x2="405" y2="285" stroke="#0369a1" stroke-width="3"/>
  <line x1="750" y1="175" x2="635" y2="285" stroke="#0d7377" stroke-width="3"/>
  <line x1="750" y1="175" x2="865" y2="285" stroke="#0d7377" stroke-width="3"/>
  <g font-size="21" font-weight="bold" fill="#ffffff" text-anchor="middle">
    <circle cx="520" cy="70" r="32" fill="#0f294a"/><text x="520" y="77">50</text>
    <circle cx="290" cy="175" r="32" fill="#0369a1"/><text x="290" y="182">30</text>
    <circle cx="750" cy="175" r="32" fill="#0d7377"/><text x="750" y="182">70</text>
    <circle cx="175" cy="285" r="30" fill="#15803d"/><text x="175" y="292">20</text>
    <circle cx="405" cy="285" r="30" fill="#15803d"/><text x="405" y="292">40</text>
    <circle cx="635" cy="285" r="30" fill="#15803d"/><text x="635" y="292">60</text>
    <circle cx="865" cy="285" r="30" fill="#15803d"/><text x="865" y="292">80</text>
  </g>
  <rect x="60" y="330" width="920" height="38" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>
  <text x="520" y="355" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Inorder: 20 30 40 50 60 70 80   |   Preorder: 50 30 20 40 70 60 80   |   Postorder: 20 40 30 60 80 70 50</text>
"""))

    svgs.append(("m7_threaded", 1040, 360, """
  <rect x="20" y="14" width="1000" height="332" rx="12" fill="#f8fafc" stroke="#0d7377" stroke-width="2"/>
  <text x="520" y="46" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Single-Threaded Binary Tree (Dotted Threads → Inorder Successor)</text>
  <line x1="520" y1="100" x2="340" y2="195" stroke="#0f294a" stroke-width="3"/>
  <line x1="520" y1="100" x2="700" y2="195" stroke="#0f294a" stroke-width="3"/>
  <line x1="340" y1="195" x2="220" y2="290" stroke="#0369a1" stroke-width="3"/>
  <path d="M 250 290 Q 335 280 340 227" fill="none" stroke="#c41414" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#arrR)"/>
  <path d="M 370 195 Q 485 180 510 132" fill="none" stroke="#c41414" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#arrR)"/>
  <g font-size="20" font-weight="bold" fill="#ffffff" text-anchor="middle">
    <circle cx="520" cy="100" r="30" fill="#0f294a"/><text x="520" y="107">6</text>
    <circle cx="340" cy="195" r="30" fill="#0369a1"/><text x="340" y="202">3</text>
    <circle cx="700" cy="195" r="30" fill="#0d7377"/><text x="700" y="202">8</text>
    <circle cx="220" cy="290" r="28" fill="#15803d"/><text x="220" y="297">1</text>
  </g>
  <text x="760" y="290" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">Dotted Right Threads avoid Recursion/Stack O(1) space!</text>
"""))

    svgs.append(("m7_huffman", 1040, 390, """
  <line x1="500" y1="50" x2="210" y2="145" stroke="#0d7377" stroke-width="3"/>
  <line x1="500" y1="50" x2="720" y2="145" stroke="#c41414" stroke-width="3"/>
  <line x1="720" y1="145" x2="530" y2="235" stroke="#0d7377" stroke-width="3"/>
  <line x1="720" y1="145" x2="880" y2="235" stroke="#c41414" stroke-width="3"/>
  <line x1="530" y1="235" x2="440" y2="330" stroke="#0d7377" stroke-width="3"/>
  <line x1="530" y1="235" x2="620" y2="330" stroke="#c41414" stroke-width="3"/>
  <line x1="880" y1="235" x2="790" y2="310" stroke="#0d7377" stroke-width="3"/>
  <line x1="880" y1="235" x2="970" y2="310" stroke="#c41414" stroke-width="3"/>
  <line x1="790" y1="310" x2="730" y2="365" stroke="#0d7377" stroke-width="2.5"/>
  <line x1="790" y1="310" x2="850" y2="365" stroke="#c41414" stroke-width="2.5"/>
  <g font-size="16" font-weight="bold">
    <text x="340" y="88" fill="#0d7377">0</text><text x="615" y="88" fill="#c41414">1</text>
    <text x="615" y="182" fill="#0d7377">0</text><text x="808" y="182" fill="#c41414">1</text>
    <text x="470" y="278" fill="#0d7377">0</text><text x="582" y="278" fill="#c41414">1</text>
    <text x="822" y="266" fill="#0d7377">0</text><text x="935" y="266" fill="#c41414">1</text>
    <text x="742" y="338" fill="#0d7377">0</text><text x="825" y="338" fill="#c41414">1</text>
  </g>
  <g font-size="15" font-weight="bold" fill="#fff" text-anchor="middle">
    <circle cx="500" cy="50" r="28" fill="#0f294a"/><text x="500" y="56">100</text>
    <circle cx="210" cy="145" r="28" fill="#15803d"/><text x="210" y="151">f:45</text>
    <circle cx="720" cy="145" r="27" fill="#0f294a"/><text x="720" y="151">55</text>
    <circle cx="530" cy="235" r="27" fill="#0f294a"/><text x="530" y="241">25</text>
    <circle cx="880" cy="235" r="27" fill="#0f294a"/><text x="880" y="241">30</text>
    <circle cx="440" cy="330" r="27" fill="#15803d"/><text x="440" y="336">c:12</text>
    <circle cx="620" cy="330" r="27" fill="#15803d"/><text x="620" y="336">d:13</text>
    <circle cx="790" cy="310" r="24" fill="#0f294a"/><text x="790" y="316">14</text>
    <circle cx="970" cy="310" r="27" fill="#15803d"/><text x="970" y="316">e:16</text>
    <circle cx="730" cy="365" r="24" fill="#15803d"/><text x="730" y="371">a:5</text>
    <circle cx="850" cy="365" r="24" fill="#15803d"/><text x="850" y="371">b:9</text>
  </g>
  <rect x="45" y="220" width="320" height="140" rx="10" fill="#eff6ff" stroke="#0369a1" stroke-width="1.8"/>
  <text x="205" y="250" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Prefix Codes (224 vs 800 bits!)</text>
  <text x="205" y="280" text-anchor="middle" font-size="16" fill="#15803d" font-weight="bold">f = 0 (1 bit)  |  c = 100  |  d = 101</text>
  <text x="205" y="310" text-anchor="middle" font-size="16" fill="#0369a1" font-weight="bold">e = 111  |  a = 1100  |  b = 1101</text>
  <text x="205" y="340" text-anchor="middle" font-size="15" fill="#c41414" font-weight="bold">Zero Prefix Ambiguity!</text>
"""))

    svgs.append(("m7_graph", 1040, 360, """
  <rect x="20" y="16" width="660" height="328" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <line x1="160" y1="180" x2="340" y2="85" stroke="#0f294a" stroke-width="3"/>
  <line x1="160" y1="180" x2="340" y2="275" stroke="#0f294a" stroke-width="3"/>
  <line x1="340" y1="85" x2="550" y2="85" stroke="#0f294a" stroke-width="3"/>
  <line x1="340" y1="85" x2="550" y2="235" stroke="#0f294a" stroke-width="3"/>
  <line x1="340" y1="275" x2="550" y2="235" stroke="#0f294a" stroke-width="3"/>
  <g font-size="21" font-weight="bold" fill="#fff" text-anchor="middle">
    <circle cx="160" cy="180" r="30" fill="#15803d"/><text x="160" y="187">0</text>
    <circle cx="340" cy="85" r="30" fill="#0369a1"/><text x="340" y="92">1</text>
    <circle cx="340" cy="275" r="30" fill="#0369a1"/><text x="340" y="282">2</text>
    <circle cx="550" cy="85" r="30" fill="#0d7377"/><text x="550" y="92">3</text>
    <circle cx="550" cy="235" r="30" fill="#0d7377"/><text x="550" y="242">4</text>
  </g>
  <rect x="705" y="16" width="315" height="328" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="862" y="58" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Start Vertex = 0</text>
  <text x="862" y="115" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">BFS (Level Queue):</text>
  <text x="862" y="146" text-anchor="middle" font-size="20" font-weight="bold" fill="#15803d">0 → 1 → 2 → 3 → 4</text>
  <text x="862" y="218" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">DFS (Depth Stack):</text>
  <text x="862" y="249" text-anchor="middle" font-size="20" font-weight="bold" fill="#c41414">0 → 1 → 3 → 4 → 2</text>
  <text x="862" y="315" text-anchor="middle" font-size="15" font-weight="bold" fill="#334155">Both run in O(V + E)</text>
"""))

    svgs.append(("m7_mst", 1080, 380, """
  <rect x="20" y="16" width="725" height="348" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <line x1="135" y1="95" x2="135" y2="290" stroke="#cbd5e1" stroke-width="2.5"/><text x="115" y="198" font-size="14" fill="#64748b">15</text>
  <line x1="655" y1="95" x2="435" y2="195" stroke="#cbd5e1" stroke-width="2.5"/><text x="555" y="158" font-size="14" fill="#64748b">17</text>
  <line x1="435" y1="195" x2="655" y2="295" stroke="#cbd5e1" stroke-width="2.5"/><text x="558" y="236" font-size="14" fill="#64748b">22</text>
  <line x1="135" y1="290" x2="655" y2="95" stroke="#cbd5e1" stroke-width="2.5"/><text x="275" y="220" font-size="14" fill="#64748b">25</text>

  <line x1="135" y1="95" x2="395" y2="75" stroke="#15803d" stroke-width="4.5"/><text x="265" y="72" font-size="17" font-weight="bold" fill="#c41414">6</text>
  <line x1="395" y1="75" x2="655" y2="95" stroke="#15803d" stroke-width="4.5"/><text x="525" y="72" font-size="17" font-weight="bold" fill="#c41414">11</text>
  <line x1="395" y1="75" x2="435" y2="195" stroke="#15803d" stroke-width="4.5"/><text x="430" y="135" font-size="17" font-weight="bold" fill="#c41414">5</text>
  <line x1="655" y1="95" x2="395" y2="305" stroke="#15803d" stroke-width="4.5"/><text x="505" y="236" font-size="17" font-weight="bold" fill="#c41414">9</text>
  <line x1="395" y1="305" x2="655" y2="295" stroke="#15803d" stroke-width="4.5"/><text x="525" y="325" font-size="17" font-weight="bold" fill="#c41414">10</text>
  <line x1="135" y1="290" x2="395" y2="305" stroke="#15803d" stroke-width="4.5"/><text x="265" y="320" font-size="17" font-weight="bold" fill="#c41414">12</text>

  <g font-size="18" font-weight="bold" fill="#fff" text-anchor="middle">
    <circle cx="135" cy="95" r="25" fill="#0f294a"/><text x="135" y="101">A</text>
    <circle cx="395" cy="75" r="25" fill="#0f294a"/><text x="395" y="81">B</text>
    <circle cx="655" cy="95" r="25" fill="#0f294a"/><text x="655" y="101">C</text>
    <circle cx="435" cy="195" r="25" fill="#0f294a"/><text x="435" y="201">D</text>
    <circle cx="655" cy="295" r="25" fill="#0f294a"/><text x="655" y="301">E</text>
    <circle cx="395" cy="305" r="25" fill="#0f294a"/><text x="395" y="311">F</text>
    <circle cx="135" cy="290" r="25" fill="#0f294a"/><text x="135" y="296">G</text>
  </g>
  <rect x="765" y="16" width="295" height="348" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="912" y="54" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Kruskal MST Order</text>
  <text x="912" y="98" text-anchor="middle" font-size="16" font-weight="bold" fill="#1e293b">1. B–D = 5</text>
  <text x="912" y="130" text-anchor="middle" font-size="16" font-weight="bold" fill="#1e293b">2. A–B = 6</text>
  <text x="912" y="162" text-anchor="middle" font-size="16" font-weight="bold" fill="#1e293b">3. C–F = 9</text>
  <text x="912" y="194" text-anchor="middle" font-size="16" font-weight="bold" fill="#1e293b">4. F–E = 10</text>
  <text x="912" y="226" text-anchor="middle" font-size="16" font-weight="bold" fill="#1e293b">5. B–C = 11</text>
  <text x="912" y="258" text-anchor="middle" font-size="16" font-weight="bold" fill="#1e293b">6. G–F = 12</text>
  <rect x="795" y="286" width="235" height="48" rx="8" fill="#0f294a"/>
  <text x="912" y="316" text-anchor="middle" font-size="18" font-weight="bold" fill="#fde68a">Total MST Cost = 53</text>
"""))

    # --- MOD 8: Compiler Symbol Table Phases + Hashing Chaining vs Linear Probing ---
    svgs.append(("m8_compiler_symtab", 1080, 340, """
  <rect x="20" y="16" width="1040" height="308" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="48" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Symbol Table ADT Usage Across 6 Compiler Phases (Hash Table Under the Hood)</text>
  <rect x="45" y="80" width="145" height="58" rx="8" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/><text x="117" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">1. Lexical</text>
  <rect x="210" y="80" width="145" height="58" rx="8" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/><text x="282" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">2. Syntax</text>
  <rect x="375" y="80" width="145" height="58" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="2"/><text x="447" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">3. Semantic</text>
  <rect x="540" y="80" width="155" height="58" rx="8" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/><text x="617" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">4. Interm Code</text>
  <rect x="715" y="80" width="155" height="58" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="792" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">5. Optimizer</text>
  <rect x="890" y="80" width="145" height="58" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="962" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">6. Target Gen</text>
  <line x1="117" y1="138" x2="380" y2="196" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <line x1="282" y1="138" x2="430" y2="196" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <line x1="447" y1="138" x2="495" y2="196" stroke="#c41414" stroke-width="2" marker-end="url(#arrR)"/>
  <line x1="617" y1="138" x2="575" y2="196" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
  <line x1="792" y1="138" x2="640" y2="196" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <line x1="962" y1="138" x2="700" y2="196" stroke="#b45309" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="210" y="198" width="660" height="102" rx="12" fill="#0f294a"/>
  <text x="540" y="232" text-anchor="middle" font-size="19" font-weight="bold" fill="#fde68a">Hash-Backed Symbol Table (O(1) Lookup)</text>
  <text x="540" y="264" text-anchor="middle" font-size="16" fill="#e2e8f0">Entries:  [ Name: "x" | Type: int | Scope: Local | Addr: 2000 ]</text>
  <text x="540" y="288" text-anchor="middle" font-size="15" fill="#5eead4">Hashing h(key) maps identifier names straight to array buckets!</text>
"""))

    svgs.append(("m8_hashing", 1080, 380, """
  <rect x="20" y="16" width="500" height="348" rx="12" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
  <text x="270" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Separate Chaining (h(k) = k % 5)</text>
  <g font-size="15" font-weight="bold" text-anchor="middle">
    <rect x="55" y="72" width="70" height="40" rx="5" fill="#eff6ff" stroke="#0369a1"/><text x="90" y="98">[0]</text>
    <line x1="125" y1="92" x2="165" y2="92" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="170" y="72" width="75" height="40" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="207" y="98">15</text>
    <line x1="245" y1="92" x2="285" y2="92" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="290" y="72" width="75" height="40" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="327" y="98">25</text>

    <rect x="55" y="124" width="70" height="40" rx="5" fill="#eff6ff" stroke="#0369a1"/><text x="90" y="150">[1]</text>
    <text x="190" y="150" fill="#c41414">→ NULL</text>

    <rect x="55" y="176" width="70" height="40" rx="5" fill="#eff6ff" stroke="#0369a1"/><text x="90" y="202">[2]</text>
    <line x1="125" y1="196" x2="165" y2="196" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="170" y="176" width="75" height="40" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="207" y="202">12</text>
    <line x1="245" y1="196" x2="285" y2="196" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="290" y="176" width="75" height="40" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="327" y="202">22</text>
    <line x1="365" y1="196" x2="405" y2="196" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="410" y="176" width="75" height="40" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="447" y="202">37</text>

    <rect x="55" y="228" width="70" height="40" rx="5" fill="#eff6ff" stroke="#0369a1"/><text x="90" y="254">[3]</text>
    <text x="190" y="254" fill="#c41414">→ NULL</text>
    <rect x="55" y="280" width="70" height="40" rx="5" fill="#eff6ff" stroke="#0369a1"/><text x="90" y="306">[4]</text>
    <text x="190" y="306" fill="#c41414">→ NULL</text>
  </g>

  <rect x="545" y="16" width="515" height="348" rx="12" fill="#ffffff" stroke="#0d7377" stroke-width="2"/>
  <text x="802" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Linear Probing (m=7: 50,700,76,85,92,73)</text>
  <g font-size="15" font-weight="bold" text-anchor="middle">
    <rect x="600" y="68" width="90" height="35" rx="5" fill="#0f294a"/><text x="645" y="91" fill="#fff">Slot 0</text>
    <rect x="702" y="68" width="305" height="35" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="854" y="91" fill="#15803d">700 (direct)</text>
    <rect x="600" y="109" width="90" height="35" rx="5" fill="#0f294a"/><text x="645" y="132" fill="#fff">Slot 1</text>
    <rect x="702" y="109" width="305" height="35" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="854" y="132" fill="#15803d">50 (direct)</text>
    <rect x="600" y="150" width="90" height="35" rx="5" fill="#0f294a"/><text x="645" y="173" fill="#fff">Slot 2</text>
    <rect x="702" y="150" width="305" height="35" rx="5" fill="#fef3c7" stroke="#b45309"/><text x="854" y="173" fill="#b45309">85 (collided @1, +1 probe)</text>
    <rect x="600" y="191" width="90" height="35" rx="5" fill="#0f294a"/><text x="645" y="214" fill="#fff">Slot 3</text>
    <rect x="702" y="191" width="305" height="35" rx="5" fill="#fef3c7" stroke="#b45309"/><text x="854" y="214" fill="#b45309">92 (collided @1, +2 probes)</text>
    <rect x="600" y="232" width="90" height="35" rx="5" fill="#0f294a"/><text x="645" y="255" fill="#fff">Slot 4</text>
    <rect x="702" y="232" width="305" height="35" rx="5" fill="#fef3c7" stroke="#b45309"/><text x="854" y="255" fill="#b45309">73 (collided @3, +1 probe)</text>
    <rect x="600" y="273" width="90" height="35" rx="5" fill="#0f294a"/><text x="645" y="296" fill="#fff">Slot 5</text>
    <rect x="702" y="273" width="305" height="35" rx="5" fill="#f1f5f9" stroke="#cbd5e1"/><text x="854" y="296" fill="#64748b">EMPTY (-1)</text>
    <rect x="600" y="314" width="90" height="35" rx="5" fill="#0f294a"/><text x="645" y="337" fill="#fff">Slot 6</text>
    <rect x="702" y="314" width="305" height="35" rx="5" fill="#dcfce7" stroke="#15803d"/><text x="854" y="337" fill="#15803d">76 (direct)</text>
  </g>
"""))

    # --- MOD 9: AVL Rotations + B+ Tree + Trie ---
    svgs.append(("m9_avl", 1080, 380, """
  <rect x="20" y="16" width="248" height="348" rx="12" fill="#fff" stroke="#0369a1" stroke-width="2"/>
  <text x="144" y="48" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">LL (Clockwise Right)</text>
  <rect x="44" y="76" width="200" height="68" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="144" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Imbalanced (BF=+2):</text><text x="144" y="130" text-anchor="middle" font-size="16" font-weight="bold">A → Left B → Left C</text>
  <line x1="144" y1="152" x2="144" y2="212" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>
  <rect x="44" y="220" width="200" height="96" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="144" y="256" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Balanced Tree:</text><text x="144" y="286" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Root = B (Left C, Right A)</text>

  <rect x="284" y="16" width="248" height="348" rx="12" fill="#fff" stroke="#0d7377" stroke-width="2"/>
  <text x="408" y="48" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">RR (Anti-Clockwise)</text>
  <rect x="308" y="76" width="200" height="68" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="408" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Imbalanced (BF=-2):</text><text x="408" y="130" text-anchor="middle" font-size="16" font-weight="bold">A → Right B → Right C</text>
  <line x1="408" y1="152" x2="408" y2="212" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>
  <rect x="308" y="220" width="200" height="96" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="408" y="256" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Balanced Tree:</text><text x="408" y="286" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Root = B (Left A, Right C)</text>

  <rect x="548" y="16" width="248" height="348" rx="12" fill="#fff" stroke="#15803d" stroke-width="2"/>
  <text x="672" y="48" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">LR (RR + LL Double)</text>
  <rect x="572" y="76" width="200" height="68" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="672" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Zig-Zag (BF=+2):</text><text x="672" y="130" text-anchor="middle" font-size="16" font-weight="bold">C → Left A → Right B</text>
  <line x1="672" y1="152" x2="672" y2="212" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>
  <rect x="572" y="220" width="200" height="96" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="672" y="256" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Balanced Tree:</text><text x="672" y="286" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Root = B (Left A, Right C)</text>

  <rect x="812" y="16" width="248" height="348" rx="12" fill="#fff" stroke="#c41414" stroke-width="2"/>
  <text x="936" y="48" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">RL (LL + RR Double)</text>
  <rect x="836" y="76" width="200" height="68" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="936" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Zag-Zig (BF=-2):</text><text x="936" y="130" text-anchor="middle" font-size="16" font-weight="bold">A → Right C → Left B</text>
  <line x1="936" y1="152" x2="936" y2="212" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <rect x="836" y="220" width="200" height="96" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="936" y="256" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Balanced Tree:</text><text x="936" y="286" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Root = B (Left A, Right C)</text>
"""))

    svgs.append(("m9_bplus", 1080, 360, """
  <rect x="20" y="14" width="1040" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="46" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">B+ Tree Architecture: Routing Internal Keys vs Linked Data Leaves (Pnext)</text>
  <rect x="405" y="68" width="270" height="48" rx="8" fill="#0f294a"/><text x="540" y="98" text-anchor="middle" font-size="18" font-weight="bold" fill="#fde68a">Root Index: [  30  |  60  ]</text>
  <line x1="460" y1="116" x2="210" y2="165" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arrB)"/>
  <line x1="540" y1="116" x2="540" y2="165" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/>
  <line x1="620" y1="116" x2="870" y2="165" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>

  <rect x="65" y="168" width="275" height="58" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="202" y="203" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Leaf 1: &lt;10, D1&gt; &lt;20, D2&gt;</text>
  <line x1="340" y1="197" x2="395" y2="197" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <rect x="400" y="168" width="280" height="58" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="540" y="203" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Leaf 2: &lt;30, D3&gt; &lt;45, D4&gt;</text>
  <line x1="680" y1="197" x2="735" y2="197" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <rect x="740" y="168" width="280" height="58" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="880" y="203" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Leaf 3: &lt;60, D5&gt; &lt;80, D6&gt;</text>
  <text x="367" y="185" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Pnext</text>
  <text x="707" y="185" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Pnext</text>

  <rect x="90" y="256" width="900" height="66" rx="10" fill="#eff6ff" stroke="#0369a1" stroke-width="1.5"/>
  <text x="540" y="284" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">SQL Range Query (SELECT * WHERE key BETWEEN 20 AND 60):</text>
  <text x="540" y="308" text-anchor="middle" font-size="16" fill="#1e293b">Descend once to Leaf 1 → Follow red Pnext links sequentially without climbing back up!</text>
"""))

    svgs.append(("m9_trie", 1040, 360, """
  <line x1="520" y1="50" x2="340" y2="135" stroke="#0f294a" stroke-width="3"/>
  <line x1="520" y1="50" x2="700" y2="135" stroke="#0f294a" stroke-width="3"/>
  <line x1="340" y1="135" x2="340" y2="225" stroke="#0369a1" stroke-width="3"/>
  <line x1="340" y1="225" x2="240" y2="310" stroke="#15803d" stroke-width="3"/>
  <line x1="340" y1="225" x2="440" y2="310" stroke="#15803d" stroke-width="3"/>
  <line x1="700" y1="135" x2="700" y2="225" stroke="#0369a1" stroke-width="3"/>
  <line x1="700" y1="225" x2="700" y2="310" stroke="#15803d" stroke-width="3"/>
  <g font-size="18" font-weight="bold" fill="#fff" text-anchor="middle">
    <circle cx="520" cy="50" r="28" fill="#0f294a"/><text x="520" y="56">root</text>
    <circle cx="340" cy="135" r="27" fill="#0369a1"/><text x="340" y="141">a</text>
    <circle cx="700" cy="135" r="27" fill="#0369a1"/><text x="700" y="141">d</text>
    <circle cx="340" cy="225" r="27" fill="#0d7377"/><text x="340" y="231">n</text>
    <circle cx="700" cy="225" r="27" fill="#0d7377"/><text x="700" y="231">a</text>
    <circle cx="240" cy="310" r="28" fill="#15803d"/><text x="240" y="316">d*</text>
    <circle cx="440" cy="310" r="28" fill="#15803d"/><text x="440" y="316">t*</text>
    <circle cx="700" cy="310" r="28" fill="#15803d"/><text x="700" y="316">d*</text>
  </g>
  <rect x="45" y="150" width="215" height="108" rx="10" fill="#ecfdf5" stroke="#0d7377" stroke-width="1.5"/>
  <text x="152" y="182" text-anchor="middle" font-size="16" font-weight="bold" fill="#0d7377">Shared Prefixes:</text>
  <text x="152" y="210" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">"and" &amp; "ant"</text>
  <text x="152" y="238" text-anchor="middle" font-size="15" fill="#15803d" font-weight="bold">O(L) Time Lookup</text>
  <rect x="780" y="150" width="225" height="108" rx="10" fill="#eff6ff" stroke="#0369a1" stroke-width="1.5"/>
  <text x="892" y="182" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Prefix Search "da":</text>
  <text x="892" y="210" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Stops at d→a = True</text>
  <text x="892" y="238" text-anchor="middle" font-size="15" fill="#c41414" font-weight="bold">* Marks wordEnd = 1</text>
"""))

    # --- 11 EXTRA SYLLABUS FLOWCHARTS & CONCEPT DIAGRAMS ---
    svgs.append(("m1_ops_flow", 1080, 355, """
  <rect x="20" y="14" width="1040" height="178" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Six Core Operations Performed on Every Data Structure</text>
  <g text-anchor="middle" font-weight="bold">
    <rect x="42" y="62" width="150" height="108" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
    <text x="117" y="92" font-size="16" fill="#0369a1">1. Traversing</text>
    <text x="117" y="118" font-size="13" font-weight="normal" fill="#1e293b">Visit every node</text>
    <text x="117" y="138" font-size="13" font-weight="normal" fill="#1e293b">exactly once</text>
    <text x="117" y="158" font-size="13" fill="#c41414">O(n)</text>

    <rect x="210" y="62" width="150" height="108" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="1.8"/>
    <text x="285" y="92" font-size="16" fill="#0d7377">2. Searching</text>
    <text x="285" y="118" font-size="13" font-weight="normal" fill="#1e293b">Find location of</text>
    <text x="285" y="138" font-size="13" font-weight="normal" fill="#1e293b">given key</text>
    <text x="285" y="158" font-size="13" fill="#15803d">O(log n) to O(n)</text>

    <rect x="378" y="62" width="150" height="108" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
    <text x="453" y="92" font-size="16" fill="#15803d">3. Insertion</text>
    <text x="453" y="118" font-size="13" font-weight="normal" fill="#1e293b">Add new record</text>
    <text x="453" y="138" font-size="13" font-weight="normal" fill="#1e293b">(watch overflow)</text>
    <text x="453" y="158" font-size="13" fill="#0369a1">O(1) to O(n)</text>

    <rect x="546" y="62" width="150" height="108" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="1.8"/>
    <text x="621" y="92" font-size="16" fill="#c41414">4. Deletion</text>
    <text x="621" y="118" font-size="13" font-weight="normal" fill="#1e293b">Remove item</text>
    <text x="621" y="138" font-size="13" font-weight="normal" fill="#1e293b">(watch underflow)</text>
    <text x="621" y="158" font-size="13" fill="#c41414">O(1) to O(n)</text>

    <rect x="714" y="62" width="150" height="108" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
    <text x="789" y="92" font-size="16" fill="#b45309">5. Sorting</text>
    <text x="789" y="118" font-size="13" font-weight="normal" fill="#1e293b">Arrange A→Z or</text>
    <text x="789" y="138" font-size="13" font-weight="normal" fill="#1e293b">ascending order</text>
    <text x="789" y="158" font-size="13" fill="#b45309">O(n log n) / O(n²)</text>

    <rect x="882" y="62" width="156" height="108" rx="10" fill="#ede9fe" stroke="#6d28d9" stroke-width="1.8"/>
    <text x="960" y="92" font-size="16" fill="#6d28d9">6. Merging</text>
    <text x="960" y="118" font-size="13" font-weight="normal" fill="#1e293b">Combine two sorted</text>
    <text x="960" y="138" font-size="13" font-weight="normal" fill="#1e293b">files into one</text>
    <text x="960" y="158" font-size="13" fill="#6d28d9">O(n + m)</text>
  </g>
  <rect x="20" y="210" width="510" height="130" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="240" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Static Memory Allocation (Arrays)</text>
  <text x="275" y="270" text-anchor="middle" font-size="15" fill="#1e293b">Fixed at compile-time: int a[100]; → Stack / Data</text>
  <text x="275" y="298" text-anchor="middle" font-size="15" fill="#c41414" font-weight="bold">Risk: Overflow (too small) or Wasted RAM</text>
  <text x="275" y="324" text-anchor="middle" font-size="14" fill="#15803d" font-weight="bold">Example: Booked 50-seat exam hall (fixed chairs)</text>

  <rect x="550" y="210" width="510" height="130" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>
  <text x="805" y="240" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">Dynamic Memory Allocation (Linked / Trees)</text>
  <text x="805" y="270" text-anchor="middle" font-size="15" fill="#1e293b">Grows at runtime: malloc() / calloc() → Heap RAM</text>
  <text x="805" y="298" text-anchor="middle" font-size="15" fill="#0d7377" font-weight="bold">Benefit: Exact memory used + free() when done</text>
  <text x="805" y="324" text-anchor="middle" font-size="14" fill="#0369a1" font-weight="bold">Example: Modular train coaches attached on demand</text>
"""))

    svgs.append(("m2_insert_delete_flow", 1080, 360, """
  <rect x="20" y="14" width="505" height="332" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="272" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">1D Array Insertion at pos (Backward Shift!)</text>
  <text x="272" y="72" text-anchor="middle" font-size="14" fill="#1e293b">Before (n=4, insert 25 at pos=2):</text>
  <text x="272" y="98" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[ 10 ]   [ 20 ]   [ 30 ]   [ 40 ]   [ __ ]</text>
  <path d="M 350 110 C 375 135 390 135 415 110" fill="none" stroke="#c41414" stroke-width="2" marker-end="url(#arrR)"/>
  <path d="M 280 110 C 305 135 320 135 345 110" fill="none" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <text x="272" y="155" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Loop i from n-1 down to pos:  a[i+1] = a[i];</text>
  <text x="272" y="185" text-anchor="middle" font-size="14" fill="#334155">Why backward? Forward loop overwrites &amp; loses 40!</text>
  <rect x="55" y="206" width="435" height="58" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="1.8"/>
  <text x="272" y="232" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[ 10 ]   [ 20 ]   [ <tspan fill="#15803d">25*</tspan> ]   [ 30 ]   [ 40 ]</text>
  <text x="272" y="254" text-anchor="middle" font-size="13" fill="#15803d" font-weight="bold">a[pos] = 25;   n++;</text>
  <text x="272" y="305" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Best (end): O(1)  |  Worst (start): O(n) shifts</text>
  <text x="272" y="330" text-anchor="middle" font-size="14" fill="#64748b">Analogy: Standing in middle of a cinema row — people shift right!</text>

  <rect x="555" y="14" width="505" height="332" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="807" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">1D Array Deletion at pos (Forward Shift!)</text>
  <text x="807" y="72" text-anchor="middle" font-size="14" fill="#1e293b">Before (n=5, delete pos=1 value 20):</text>
  <text x="807" y="98" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[ 10 ]   [ <tspan fill="#c41414">20✕</tspan> ]   [ 25 ]   [ 30 ]   [ 40 ]</text>
  <path d="M 800 110 C 775 135 760 135 735 110" fill="none" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <path d="M 870 110 C 845 135 830 135 805 110" fill="none" stroke="#0369a1" stroke-width="2" marker-end="url(#arrB)"/>
  <text x="807" y="155" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Loop i from pos up to n-2:  a[i] = a[i+1];</text>
  <text x="807" y="185" text-anchor="middle" font-size="14" fill="#334155">Each right neighbor slides left to close the gap.</text>
  <rect x="590" y="206" width="435" height="58" rx="8" fill="#ffffff" stroke="#c41414" stroke-width="1.8"/>
  <text x="807" y="232" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[ 10 ]   [ 25 ]   [ 30 ]   [ 40 ]   <tspan fill="#94a3b8">(unused)</tspan></text>
  <text x="807" y="254" text-anchor="middle" font-size="13" fill="#c41414" font-weight="bold">n--;   (Physical slot stays reserved in RAM)</text>
  <text x="807" y="305" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Best (end): O(1)  |  Worst (start): O(n) shifts</text>
  <text x="807" y="330" text-anchor="middle" font-size="14" fill="#64748b">Analogy: Person leaves ticket queue → everyone behind steps forward!</text>
"""))

    svgs.append(("m3_sort_visual", 1080, 360, """
  <rect x="20" y="16" width="335" height="328" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="187" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">1. Bubble Sort (Pass 1)</text>
  <text x="187" y="74" text-anchor="middle" font-size="15" fill="#1e293b">Compare adjacent pairs &amp; swap</text>
  <text x="187" y="114" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[<tspan fill="#c41414">64, 34</tspan>, 25, 12] → [34, 64, 25, 12]</text>
  <text x="187" y="152" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[34, <tspan fill="#c41414">64, 25</tspan>, 12] → [34, 25, 64, 12]</text>
  <text x="187" y="190" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[34, 25, <tspan fill="#c41414">64, 12</tspan>] → [34, 25, 12, <tspan fill="#15803d">64</tspan>]</text>
  <rect x="42" y="220" width="290" height="96" rx="8" fill="#ffffff" stroke="#0369a1"/>
  <text x="187" y="250" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">64 "bubbles" to last slot!</text>
  <text x="187" y="276" text-anchor="middle" font-size="14" fill="#334155">Stable  |  Best O(n) with swapped flag</text>
  <text x="187" y="300" text-anchor="middle" font-size="14" fill="#c41414" font-weight="bold">Worst: O(n²) comparisons &amp; swaps</text>

  <rect x="372" y="16" width="335" height="328" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="539" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">2. Selection Sort (Pass 1)</text>
  <text x="539" y="74" text-anchor="middle" font-size="15" fill="#1e293b">Find global minimum, swap ONCE</text>
  <text x="539" y="114" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Scan [64, 34, 25, <tspan fill="#c41414">12*</tspan>]</text>
  <text x="539" y="152" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Smallest found = 12 (at index 3)</text>
  <text x="539" y="190" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Swap(64,12) → [<tspan fill="#15803d">12</tspan>, 34, 25, 64]</text>
  <rect x="394" y="220" width="290" height="96" rx="8" fill="#ffffff" stroke="#15803d"/>
  <text x="539" y="250" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">At most (n - 1) total swaps!</text>
  <text x="539" y="276" text-anchor="middle" font-size="14" fill="#c41414" font-weight="bold">Unstable  |  Best &amp; Worst: O(n²)</text>
  <text x="539" y="300" text-anchor="middle" font-size="14" fill="#334155">Great when Flash/EEPROM writes hurt</text>

  <rect x="724" y="16" width="335" height="328" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="891" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">3. Insertion Sort (Cards)</text>
  <text x="891" y="74" text-anchor="middle" font-size="15" fill="#1e293b">Insert next key into sorted left hand</text>
  <text x="891" y="114" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[<tspan fill="#15803d">12</tspan> | 11, 13, 5] → pick key = 11</text>
  <text x="891" y="152" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Shift 12 right → place 11 before 12</text>
  <text x="891" y="190" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[<tspan fill="#15803d">11, 12</tspan> | 13, 5] → next key = 13</text>
  <rect x="746" y="220" width="290" height="96" rx="8" fill="#ffffff" stroke="#b45309"/>
  <text x="891" y="250" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Fastest on Nearly Sorted Data!</text>
  <text x="891" y="276" text-anchor="middle" font-size="14" fill="#15803d" font-weight="bold">Stable &amp; Adaptive  |  Best: O(n)</text>
  <text x="891" y="300" text-anchor="middle" font-size="14" fill="#334155">Used inside Timsort / Introsort</text>
"""))

    svgs.append(("m4_infix_postfix", 1080, 365, """
  <rect x="20" y="14" width="510" height="336" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Infix → Postfix Stack Rule: A * B - (C + D)</text>
  <text x="275" y="76" text-anchor="middle" font-size="15" fill="#1e293b">Operands go directly to Output; Operators wait on Stack!</text>
  <g font-size="14" font-weight="bold">
    <rect x="42" y="94" width="465" height="34" rx="6" fill="#0f294a"/><text x="120" y="116" fill="#fff">Token</text><text x="260" y="116" fill="#5eead4">Stack</text><text x="410" y="116" fill="#fde68a">Postfix Out</text>
    <rect x="42" y="132" width="465" height="32" fill="#fff" stroke="#cbd5e1"/><text x="120" y="153" fill="#0f294a">A , * , B</text><text x="260" y="153" fill="#0369a1">[ * ]</text><text x="410" y="153" fill="#15803d">A B</text>
    <rect x="42" y="164" width="465" height="32" fill="#f8fafc" stroke="#cbd5e1"/><text x="120" y="185" fill="#c41414">- (pops *)</text><text x="260" y="185" fill="#0369a1">[ - ]</text><text x="410" y="185" fill="#15803d">A B *</text>
    <rect x="42" y="196" width="465" height="32" fill="#fff" stroke="#cbd5e1"/><text x="120" y="217" fill="#0f294a">( , C , + , D</text><text x="260" y="217" fill="#0369a1">[ - , ( , + ]</text><text x="410" y="217" fill="#15803d">A B * C D</text>
    <rect x="42" y="228" width="465" height="32" fill="#f8fafc" stroke="#cbd5e1"/><text x="120" y="249" fill="#c41414">) (pops +)</text><text x="260" y="249" fill="#0369a1">[ - ]</text><text x="410" y="249" fill="#15803d">A B * C D +</text>
    <rect x="42" y="260" width="465" height="34" fill="#dcfce7" stroke="#15803d"/><text x="120" y="282" fill="#15803d">End Pop</text><text x="260" y="282" fill="#64748b">[ empty ]</text><text x="410" y="282" fill="#c41414">A B * C D + -</text>
  </g>
  <text x="275" y="328" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Prefix Equivalent:  - * A B + C D   (No Parentheses Needed!)</text>

  <rect x="550" y="14" width="510" height="336" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Postfix Evaluation Stack Trace: 2 3 * 5 4 * + 9 -</text>
  <g text-anchor="middle" font-weight="bold" font-size="15">
    <rect x="575" y="68" width="140" height="58" rx="8" fill="#fff" stroke="#0369a1"/>
    <text x="645" y="92" fill="#0369a1">Read 2, 3, *</text><text x="645" y="114" fill="#15803d">Push 2*3 = 6</text>
    <line x1="715" y1="97" x2="740" y2="97" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="745" y="68" width="140" height="58" rx="8" fill="#fff" stroke="#0369a1"/>
    <text x="815" y="92" fill="#0369a1">Read 5, 4, *</text><text x="815" y="114" fill="#15803d">Stack: [6, 20]</text>
    <line x1="885" y1="97" x2="910" y2="97" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="915" y="68" width="125" height="58" rx="8" fill="#fff" stroke="#15803d"/>
    <text x="977" y="92" fill="#c41414">Read +</text><text x="977" y="114" fill="#15803d">6+20 = 26</text>
  </g>
  <rect x="580" y="152" width="450" height="90" rx="10" fill="#0f294a"/>
  <text x="805" y="185" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">Final Step: Push 9, Read '-' → Pop B=9, Pop A=26</text>
  <text x="805" y="218" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Compute A − B = 26 − 9 = 17  (Watch Operand Order!)</text>
  <text x="805" y="280" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Crucial Bug Trap: Pop 1st into B (right operand),</text>
  <text x="805" y="308" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Pop 2nd into A (left operand) so A − B and A / B are exact!</text>
"""))

    svgs.append(("m4_queue_variants", 1080, 355, """
  <rect x="20" y="16" width="510" height="156" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="275" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#c41414">1. Linear Queue False Overflow Problem</text>
  <text x="275" y="80" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">[ free ]  [ free ]  [ 30 ]  [ 40 ]  [ 50 ]</text>
  <text x="275" y="108" text-anchor="middle" font-size="14" fill="#0369a1" font-weight="bold">front = 2                         rear = MAX-1</text>
  <text x="275" y="142" text-anchor="middle" font-size="14" fill="#c41414" font-weight="bold">Blocks insert even with 2 empty slots! → Fix: Circular Modulo</text>

  <rect x="550" y="16" width="510" height="156" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="805" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">2. Priority Queue (Highest Urgency Dequeued First)</text>
  <text x="805" y="82" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">[ P1: ICU ]  →  [ P2: Fracture ]  →  [ P5: Fever ]</text>
  <text x="805" y="114" text-anchor="middle" font-size="14" fill="#15803d" font-weight="bold">Implemented via Binary Heap: Insert O(log n), Extract O(log n)</text>
  <text x="805" y="142" text-anchor="middle" font-size="14" fill="#334155">Used in Dijkstra, Prim MST, Huffman &amp; OS CPU Scheduling</text>

  <rect x="20" y="190" width="1040" height="150" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="540" y="220" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">3. Deque (Double-Ended Queue) — Insert &amp; Delete at BOTH Ends</text>
  <text x="160" y="268" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">insertFront ⇄ deleteFront</text>
  <rect x="295" y="242" width="490" height="44" rx="8" fill="#ffffff" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="270" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">[ 12 ]  |  [ 24 ]  |  [ 36 ]  |  [ 48 ]</text>
  <text x="920" y="268" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">insertRear ⇄ deleteRear</text>
  <text x="540" y="318" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">Input-Restricted: Insert only Rear, Delete both ends  |  Output-Restricted: Insert both ends, Delete only Front</text>
"""))

    svgs.append(("m5_malloc_heap", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">C Dynamic Memory Functions (stdlib.h Heap)</text>
  <g font-size="14">
    <rect x="40" y="64" width="470" height="58" rx="8" fill="#fff" stroke="#0369a1"/>
    <text x="55" y="88" font-weight="bold" fill="#0369a1">malloc(sz):</text>
    <text x="155" y="88" fill="#1e293b">1 uninitialized block → contains GARBAGE values</text>
    <text x="55" y="110" fill="#64748b">Node *p = (Node*)malloc(sizeof(Node));</text>

    <rect x="40" y="132" width="470" height="58" rx="8" fill="#dcfce7" stroke="#15803d"/>
    <text x="55" y="156" font-weight="bold" fill="#15803d">calloc(n, sz):</text>
    <text x="165" y="156" fill="#1e293b">n blocks, EVERY byte initialized cleanly to 0</text>
    <text x="55" y="178" fill="#15803d">Safer for counters, flags &amp; arrays</text>

    <rect x="40" y="200" width="470" height="58" rx="8" fill="#fef3c7" stroke="#b45309"/>
    <text x="55" y="224" font-weight="bold" fill="#b45309">realloc(p, sz):</text>
    <text x="175" y="224" fill="#1e293b">Grows/shrinks Heap block; preserves old bytes</text>
    <text x="55" y="246" fill="#c41414" font-weight="bold">Always check != NULL before overwriting p!</text>

    <rect x="40" y="268" width="470" height="56" rx="8" fill="#fee2e2" stroke="#c41414"/>
    <text x="55" y="292" font-weight="bold" fill="#c41414">free(p); p=NULL;</text>
    <text x="200" y="292" fill="#1e293b">Returns RAM to OS; prevents Memory Leaks</text>
    <text x="55" y="314" fill="#c41414">Setting p = NULL prevents Dangling Pointer bugs!</text>
  </g>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Doubly Linked List 4-Pointer Insertion</text>
  <rect x="575" y="148" width="120" height="50" rx="8" fill="#fff" stroke="#0f294a" stroke-width="2"/>
  <text x="635" y="179" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">10 (cur)</text>
  <rect x="745" y="72" width="120" height="50" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="805" y="103" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">25 (new)</text>
  <rect x="915" y="148" width="120" height="50" rx="8" fill="#fff" stroke="#0f294a" stroke-width="2"/>
  <text x="975" y="179" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">30 (nxt)</text>

  <path d="M 745 97 L 665 145" fill="none" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <path d="M 865 97 L 945 145" fill="none" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <text x="805" y="238" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Exact Safe Order (Wire New Node FIRST):</text>
  <text x="805" y="264" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">1. nw-&gt;next = cur-&gt;next;   2. nw-&gt;prev = cur;</text>
  <text x="805" y="290" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">3. if(cur-&gt;next) cur-&gt;next-&gt;prev = nw;</text>
  <text x="805" y="316" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">4. cur-&gt;next = nw;   (0 lost links!)</text>
"""))

    svgs.append(("m7_tree_types", 1080, 360, """
  <rect x="20" y="14" width="600" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="320" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Binary Tree Structural Types</text>
  <rect x="38" y="58" width="175" height="270" rx="8" fill="#eff6ff" stroke="#0369a1"/>
  <text x="125" y="82" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">Full / Strict BT</text>
  <text x="125" y="102" text-anchor="middle" font-size="13" fill="#334155">0 or 2 children only</text>
  <line x1="125" y1="135" x2="85" y2="185" stroke="#0369a1" stroke-width="2"/><line x1="125" y1="135" x2="165" y2="185" stroke="#0369a1" stroke-width="2"/>
  <line x1="85" y1="185" x2="60" y2="235" stroke="#0369a1" stroke-width="2"/><line x1="85" y1="185" x2="110" y2="235" stroke="#0369a1" stroke-width="2"/>
  <circle cx="125" cy="135" r="14" fill="#0f294a"/><circle cx="85" cy="185" r="14" fill="#0369a1"/><circle cx="165" cy="185" r="14" fill="#0369a1"/>
  <circle cx="60" cy="235" r="14" fill="#15803d"/><circle cx="110" cy="235" r="14" fill="#15803d"/>
  <text x="125" y="285" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">No node has 1 child!</text>

  <rect x="230" y="58" width="175" height="270" rx="8" fill="#f0fdf4" stroke="#15803d"/>
  <text x="317" y="82" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Complete BT</text>
  <text x="317" y="102" text-anchor="middle" font-size="13" fill="#334155">Filled left → right</text>
  <line x1="317" y1="135" x2="277" y2="185" stroke="#15803d" stroke-width="2"/><line x1="317" y1="135" x2="357" y2="185" stroke="#15803d" stroke-width="2"/>
  <line x1="277" y1="185" x2="255" y2="235" stroke="#15803d" stroke-width="2"/>
  <circle cx="317" cy="135" r="14" fill="#0f294a"/><circle cx="277" cy="185" r="14" fill="#15803d"/><circle cx="357" cy="185" r="14" fill="#15803d"/>
  <circle cx="255" cy="235" r="14" fill="#0d7377"/>
  <text x="317" y="285" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Foundation of Heaps!</text>

  <rect x="422" y="58" width="180" height="270" rx="8" fill="#fff1f2" stroke="#c41414"/>
  <text x="512" y="82" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Skewed / Degenerate</text>
  <text x="512" y="102" text-anchor="middle" font-size="13" fill="#334155">Height h = n-1 (bad)</text>
  <line x1="470" y1="135" x2="505" y2="175" stroke="#c41414" stroke-width="2"/><line x1="505" y1="175" x2="540" y2="215" stroke="#c41414" stroke-width="2"/>
  <line x1="540" y1="215" x2="568" y2="250" stroke="#c41414" stroke-width="2"/>
  <circle cx="470" cy="135" r="13" fill="#c41414"/><circle cx="505" cy="175" r="13" fill="#c41414"/><circle cx="540" cy="215" r="13" fill="#c41414"/><circle cx="568" cy="250" r="13" fill="#c41414"/>
  <text x="512" y="285" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Degrades Search to O(n)!</text>

  <rect x="640" y="14" width="420" height="332" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="850" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">General Tree → Binary Tree</text>
  <text x="850" y="66" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Left Child - Right Sibling Rule</text>
  <circle cx="720" cy="120" r="18" fill="#0f294a"/><text x="720" y="126" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">A</text>
  <line x1="720" y1="138" x2="675" y2="185" stroke="#0369a1" stroke-width="2"/>
  <line x1="720" y1="138" x2="720" y2="185" stroke="#0369a1" stroke-width="2"/>
  <line x1="720" y1="138" x2="765" y2="185" stroke="#0369a1" stroke-width="2"/>
  <circle cx="675" cy="195" r="15" fill="#0369a1"/><text x="675" y="200" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">B</text>
  <circle cx="720" cy="195" r="15" fill="#0369a1"/><text x="720" y="200" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">C</text>
  <circle cx="765" cy="195" r="15" fill="#0369a1"/><text x="765" y="200" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">D</text>

  <line x1="788" y1="160" x2="835" y2="160" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>

  <circle cx="885" cy="115" r="18" fill="#0f294a"/><text x="885" y="121" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">A</text>
  <line x1="885" y1="133" x2="855" y2="175" stroke="#15803d" stroke-width="2.5"/>
  <circle cx="855" cy="185" r="15" fill="#15803d"/><text x="855" y="190" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">B</text>
  <line x1="868" y1="196" x2="902" y2="225" stroke="#c41414" stroke-width="2.5"/>
  <circle cx="912" cy="233" r="15" fill="#15803d"/><text x="912" y="238" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">C</text>
  <line x1="925" y1="244" x2="958" y2="270" stroke="#c41414" stroke-width="2.5"/>
  <circle cx="968" cy="278" r="15" fill="#15803d"/><text x="968" y="283" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">D</text>
  <text x="850" y="325" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">Left Ptr = First Child  |  Right Ptr = Next Sibling</text>
"""))

    svgs.append(("m7_bst_delete_heap", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="275" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">Three Cases of BST Node Deletion</text>
  <rect x="42" y="64" width="465" height="72" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="1.5"/>
  <text x="58" y="88" font-size="15" font-weight="bold" fill="#15803d">Case 1 — Leaf Node (0 children): e.g., delete(20)</text>
  <text x="58" y="116" font-size="14" fill="#1e293b">Simply free(node) and return NULL to parent pointer.</text>

  <rect x="42" y="150" width="465" height="72" rx="8" fill="#ffffff" stroke="#0369a1" stroke-width="1.5"/>
  <text x="58" y="174" font-size="15" font-weight="bold" fill="#0369a1">Case 2 — One Child (L or R): e.g., delete(30) with child 40</text>
  <text x="58" y="202" font-size="14" fill="#1e293b">Bypass node: replace it directly with its only child &amp; free(node).</text>

  <rect x="42" y="236" width="465" height="84" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
  <text x="58" y="260" font-size="15" font-weight="bold" fill="#c41414">Case 3 — Two Children (Hardest): e.g., delete(50)</text>
  <text x="58" y="286" font-size="14" fill="#0f294a">1. Find Inorder Successor (smallest key in Right Subtree = 60).</text>
  <text x="58" y="308" font-size="14" fill="#0f294a">2. Copy 60 into node(50), then recursively delete duplicate 60!</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Max-Heap (Complete BT ↔ 1D Array Index Map)</text>
  <line x1="805" y1="86" x2="710" y2="145" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="805" y1="86" x2="900" y2="145" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="710" y1="145" x2="650" y2="205" stroke="#0369a1" stroke-width="2.5"/>
  <line x1="710" y1="145" x2="770" y2="205" stroke="#0369a1" stroke-width="2.5"/>
  <g font-size="16" font-weight="bold" fill="#fff" text-anchor="middle">
    <circle cx="805" cy="86" r="24" fill="#0f294a"/><text x="805" y="92">90</text>
    <circle cx="710" cy="145" r="22" fill="#0369a1"/><text x="710" y="151">70</text>
    <circle cx="900" cy="145" r="22" fill="#0d7377"/><text x="900" y="151">50</text>
    <circle cx="650" cy="205" r="20" fill="#15803d"/><text x="650" y="211">40</text>
    <circle cx="770" cy="205" r="20" fill="#15803d"/><text x="770" y="211">30</text>
  </g>
  <rect x="575" y="246" width="460" height="38" rx="6" fill="#fff" stroke="#0369a1"/>
  <text x="805" y="271" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Array:  [0]=90  |  [1]=70  |  [2]=50  |  [3]=40  |  [4]=30</text>
  <text x="805" y="314" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Left = 2i + 1   |   Right = 2i + 2   |   Parent = (i - 1) / 2</text>
"""))

    svgs.append(("m7_dijkstra", 1040, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="265" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Weighted Graph (Source = Vertex 0)</text>
  <line x1="95" y1="180" x2="225" y2="105" stroke="#15803d" stroke-width="4"/><text x="148" y="128" font-size="16" font-weight="bold" fill="#15803d">4</text>
  <line x1="95" y1="180" x2="225" y2="255" stroke="#15803d" stroke-width="4"/><text x="148" y="238" font-size="16" font-weight="bold" fill="#15803d">8</text>
  <line x1="225" y1="105" x2="225" y2="255" stroke="#94a3b8" stroke-width="2"/><text x="236" y="185" font-size="15" font-weight="bold" fill="#64748b">11</text>
  <line x1="225" y1="105" x2="395" y2="105" stroke="#94a3b8" stroke-width="2"/><text x="310" y="92" font-size="15" font-weight="bold" fill="#64748b">9</text>
  <line x1="225" y1="255" x2="395" y2="255" stroke="#15803d" stroke-width="4"/><text x="310" y="278" font-size="16" font-weight="bold" fill="#15803d">2</text>
  <line x1="395" y1="255" x2="395" y2="105" stroke="#15803d" stroke-width="4"/><text x="412" y="185" font-size="16" font-weight="bold" fill="#15803d">1</text>
  <line x1="225" y1="255" x2="395" y2="105" stroke="#0369a1" stroke-width="2.5"/><text x="296" y="175" font-size="15" font-weight="bold" fill="#0369a1">7</text>

  <g font-size="18" font-weight="bold" fill="#fff" text-anchor="middle">
    <circle cx="95" cy="180" r="24" fill="#c41414"/><text x="95" y="186">0</text>
    <circle cx="225" cy="105" r="22" fill="#0f294a"/><text x="225" y="111">1</text>
    <circle cx="225" cy="255" r="22" fill="#0369a1"/><text x="225" y="261">2</text>
    <circle cx="395" cy="255" r="22" fill="#0d7377"/><text x="395" y="261">3</text>
    <circle cx="395" cy="105" r="22" fill="#15803d"/><text x="395" y="111">4</text>
  </g>
  <text x="265" y="318" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Requires NON-NEGATIVE edge weights (w ≥ 0)!</text>

  <rect x="530" y="14" width="490" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="775" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Dijkstra Greedy Relaxation Trace</text>
  <g font-size="14" font-weight="bold">
    <rect x="550" y="66" width="450" height="34" rx="6" fill="#0f294a"/>
    <text x="595" y="88" fill="#fff">Pick</text><text x="795" y="88" text-anchor="middle" fill="#5eead4">dist[0..4] Vector</text>
    <rect x="550" y="104" width="450" height="34" fill="#fff" stroke="#cbd5e1"/><text x="572" y="126" fill="#c41414">0 (d=0)</text><text x="805" y="126" text-anchor="middle" fill="#0f294a">[ 0, 4, 8, INF, INF ]</text>
    <rect x="550" y="138" width="450" height="34" fill="#f8fafc" stroke="#cbd5e1"/><text x="572" y="160" fill="#0369a1">1 (d=4)</text><text x="805" y="160" text-anchor="middle" fill="#0f294a">[ 0, 4, 8, INF, 13 ]  (4+9=13)</text>
    <rect x="550" y="172" width="450" height="34" fill="#fff" stroke="#cbd5e1"/><text x="572" y="194" fill="#0369a1">2 (d=8)</text><text x="805" y="194" text-anchor="middle" fill="#0f294a">[ 0, 4, 8, 10, 13 ]   (8+2=10)</text>
    <rect x="550" y="206" width="450" height="34" fill="#f8fafc" stroke="#cbd5e1"/><text x="572" y="228" fill="#0d7377">3 (d=10)</text><text x="805" y="228" text-anchor="middle" fill="#15803d">[ 0, 4, 8, 10, 11* ]  (relax 13→11)</text>
  </g>
  <rect x="550" y="258" width="450" height="62" rx="8" fill="#0f294a"/>
  <text x="775" y="284" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Edge Relaxation Check: if (dist[u] + w &lt; dist[v])</text>
  <text x="775" y="308" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">Final Distances: 0:0, 1:4, 2:8, 3:10, 4:11</text>
"""))

    svgs.append(("m8_hash_methods", 1080, 355, """
  <rect x="20" y="14" width="248" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="144" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">1. Division Method</text>
  <text x="144" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">h(k) = k mod m</text>
  <text x="144" y="122" text-anchor="middle" font-size="14" fill="#1e293b">Rule: Pick m as a</text>
  <text x="144" y="144" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">PRIME number</text>
  <text x="144" y="166" text-anchor="middle" font-size="14" fill="#1e293b">not near powers of 2.</text>
  <rect x="38" y="200" width="212" height="114" rx="8" fill="#fff" stroke="#0369a1"/>
  <text x="144" y="230" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">k = 123, m = 11</text>
  <text x="144" y="260" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">123 mod 11 = 2</text>
  <text x="144" y="294" text-anchor="middle" font-size="13" fill="#64748b">Fastest in C/CPU!</text>

  <rect x="284" y="14" width="248" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="408" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">2. Mid-Square</text>
  <text x="408" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">Square k → Mid Digits</text>
  <text x="408" y="122" text-anchor="middle" font-size="14" fill="#1e293b">Uses ALL digits of k</text>
  <text x="408" y="144" text-anchor="middle" font-size="14" fill="#1e293b">so minor key differences</text>
  <text x="408" y="166" text-anchor="middle" font-size="14" fill="#1e293b">scatter widely.</text>
  <rect x="302" y="200" width="212" height="114" rx="8" fill="#fff" stroke="#0d7377"/>
  <text x="408" y="230" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">k = 60 → k² = 3600</text>
  <text x="408" y="260" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Pick mid digits = 60</text>
  <text x="408" y="294" text-anchor="middle" font-size="13" fill="#64748b">Great for integer IDs</text>

  <rect x="548" y="14" width="248" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="672" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">3. Folding Method</text>
  <text x="672" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">Split k → Sum Parts</text>
  <text x="672" y="122" text-anchor="middle" font-size="14" fill="#1e293b">Break long IDs (Aadhaar/</text>
  <text x="672" y="144" text-anchor="middle" font-size="14" fill="#1e293b">Roll#) into chunks of 2-3</text>
  <text x="672" y="166" text-anchor="middle" font-size="14" fill="#1e293b">digits &amp; add them.</text>
  <rect x="566" y="200" width="212" height="114" rx="8" fill="#fff" stroke="#b45309"/>
  <text x="672" y="230" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">k = 12 34 56 (m=100)</text>
  <text x="672" y="260" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">12+34+56 = 102 → 02</text>
  <text x="672" y="294" text-anchor="middle" font-size="13" fill="#64748b">Shift vs Boundary fold</text>

  <rect x="812" y="14" width="248" height="326" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="936" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">4. Load Factor α</text>
  <text x="936" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">α = n / m  (Items/Slots)</text>
  <text x="936" y="122" text-anchor="middle" font-size="14" fill="#1e293b">As α grows near 1.0,</text>
  <text x="936" y="144" text-anchor="middle" font-size="14" fill="#c41414" font-weight="bold">Collisions skyrocket!</text>
  <text x="936" y="166" text-anchor="middle" font-size="14" fill="#1e293b">Open Addr: α ≤ 0.70</text>
  <rect x="830" y="200" width="212" height="114" rx="8" fill="#0f294a"/>
  <text x="936" y="232" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Rehashing Trigger:</text>
  <text x="936" y="262" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">Double m (next prime)</text>
  <text x="936" y="292" text-anchor="middle" font-size="13" fill="#ffffff">&amp; re-insert all n keys</text>
"""))

    svgs.append(("m9_multiway_dst_splay", 1080, 360, """
  <rect x="20" y="14" width="335" height="332" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="187" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">1. 2-3 / 2-3-4 Node Split</text>
  <rect x="52" y="72" width="270" height="44" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="187" y="100" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">Full 4-Node: [ 10 | 20 | 30 ]</text>
  <line x1="187" y1="116" x2="187" y2="148" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arrB)"/>
  <text x="242" y="138" font-size="13" font-weight="bold" fill="#0369a1">Promote 20!</text>
  <rect x="137" y="152" width="100" height="40" rx="8" fill="#0f294a"/><text x="187" y="178" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">[ 20 ]</text>
  <line x1="162" y1="192" x2="105" y2="232" stroke="#0369a1" stroke-width="2"/><line x1="212" y1="192" x2="270" y2="232" stroke="#0369a1" stroke-width="2"/>
  <rect x="52" y="234" width="105" height="40" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="104" y="260" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">[ 10 ]</text>
  <rect x="218" y="234" width="105" height="40" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="270" y="260" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">[ 30 ]</text>
  <text x="187" y="314" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Isomorphic to Red-Black Tree!</text>

  <rect x="372" y="14" width="335" height="332" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="539" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">2. Splay Tree (Move-to-Root Cache)</text>
  <text x="539" y="74" text-anchor="middle" font-size="14" fill="#1e293b">Every search/insert splays x up to Root</text>
  <rect x="398" y="96" width="283" height="54" rx="8" fill="#fff" stroke="#0d7377"/>
  <text x="539" y="120" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Zig (depth 1): Single L/R rotation</text>
  <text x="539" y="140" text-anchor="middle" font-size="13" fill="#334155">When x is direct child of Root</text>

  <rect x="398" y="162" width="283" height="54" rx="8" fill="#fff" stroke="#15803d"/>
  <text x="539" y="186" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Zig-Zig (same side): Rotate GP then P</text>
  <text x="539" y="206" text-anchor="middle" font-size="13" fill="#334155">Halves tree path lengths cleanly</text>

  <rect x="398" y="228" width="283" height="54" rx="8" fill="#fff" stroke="#c41414"/>
  <text x="539" y="252" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Zig-Zag (opposite): Double LR/RL</text>
  <text x="539" y="272" text-anchor="middle" font-size="13" fill="#334155">Zero balance flags needed!</text>
  <text x="539" y="314" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Amortized O(log n) for Hot Keys</text>

  <rect x="724" y="14" width="335" height="332" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="891" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">3. Digital Search Tree (Bit Branching)</text>
  <text x="891" y="70" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Insert Order: 4(100), 1(001), 5(101), 6(110)</text>
  <line x1="891" y1="115" x2="800" y2="185" stroke="#0369a1" stroke-width="2.5"/>
  <text x="814" y="142" font-size="13" font-weight="bold" fill="#0369a1">bit₀=0</text>
  <line x1="891" y1="115" x2="965" y2="185" stroke="#c41414" stroke-width="2.5"/>
  <text x="952" y="142" font-size="13" font-weight="bold" fill="#c41414">bit₀=1</text>
  <line x1="965" y1="185" x2="995" y2="255" stroke="#15803d" stroke-width="2.5"/>
  <text x="1004" y="222" font-size="13" font-weight="bold" fill="#15803d">bit₁=1</text>
  <g font-size="12" font-weight="bold" fill="#fff" text-anchor="middle">
    <circle cx="891" cy="112" r="24" fill="#0f294a"/><text x="891" y="117">4 (100)</text>
    <circle cx="800" cy="188" r="24" fill="#0369a1"/><text x="800" y="193">1 (001)</text>
    <circle cx="965" cy="188" r="24" fill="#0d7377"/><text x="965" y="193">5 (101)</text>
    <circle cx="995" cy="260" r="24" fill="#15803d"/><text x="995" y="265">6 (110)</text>
  </g>
  <text x="891" y="314" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Depth ≤ Key Bit Width w (32 bits)</text>
"""))

    return svgs


def build_all_svgs() -> dict[str, str]:
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    out_dir = os.path.join(root, "temp", "ds_svgs")
    tmp_dir = os.path.join(root, "temp")
    return render_svg_batch(get_all_svg_specs(), out_dir, tmp_dir)


if __name__ == "__main__":
    p = build_all_svgs()
    print(f"Rendered {len(p)} Cambria SVG PNGs cleanly -> {os.path.dirname(next(iter(p.values())))}")
