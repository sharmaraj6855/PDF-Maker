"""Generate crisp 2x supersampled Cambria visual diagrams for DS Modules 1-9 & Practicals 1-11."""
import os
import math
from PIL import Image, ImageDraw, ImageFont

NAVY = "#0F294A"
TEAL = "#0D7377"
BLUE = "#0369A1"
GREEN = "#15803D"
RED = "#C41414"
AMBER = "#B45309"
VIOLET = "#6D28D9"
SLATE = "#334155"
BORDER = "#CBD5E1"
BG = "#F8FAFC"


def _f(pt: int, bold: bool = True):
    p = r"C:\Windows\Fonts\cambriab.ttf" if bold else r"C:\Windows\Fonts\cambria.ttc"
    if os.path.exists(p):
        return ImageFont.truetype(p, pt, index=0) if p.endswith(".ttc") else ImageFont.truetype(p, pt)
    return ImageFont.load_default()


def _new(w: int, h: int, bg: str = BG):
    S = 2
    im = Image.new("RGB", (w * S, h * S), bg)
    return im, ImageDraw.Draw(im), S


def _save(im: Image.Image, path: str, w: int, h: int):
    im.resize((w, h), Image.Resampling.LANCZOS).save(path)
    return path


def _rgb(hx: str) -> tuple[int, int, int]:
    h = hx.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _mix_rgb(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return (
        max(0, min(255, round(c1[0] + (c2[0] - c1[0]) * t))),
        max(0, min(255, round(c1[1] + (c2[1] - c1[1]) * t))),
        max(0, min(255, round(c1[2] + (c2[2] - c1[2]) * t))),
    )


def _box(dr, x0, y0, x1, y1, S, fill="#FFFFFF", outline=NAVY, lw=2, r=12):
    # Soft 3D offset ground shadow
    sh_off = max(3, int(3.5 * S))
    dr.rounded_rectangle(
        [x0 * S + sh_off, y0 * S + sh_off, x1 * S + sh_off, y1 * S + sh_off],
        radius=r * S, fill="#CBD5E1",
    )
    dr.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], radius=r*S, fill=fill, outline=outline, width=lw*S)
    # 3D inner specular top highlight bar on dark or colored boxes
    base = _rgb(fill if isinstance(fill, str) and fill.startswith("#") else "#FFFFFF")
    lum = (0.299 * base[0] + 0.587 * base[1] + 0.114 * base[2]) / 255.0
    bw = (x1 - x0) * S
    bh = (y1 - y0) * S
    if bw >= 36 * S and bh >= 20 * S and lum < 0.96:
        hi = _mix_rgb(base, (255, 255, 255), 0.30 if lum < 0.5 else 0.45)
        gh = max(4, min(int(10 * S), int(bh * 0.28)))
        pad = max(2, lw * S)
        dr.rounded_rectangle(
            [x0 * S + pad, y0 * S + pad, x1 * S - pad, y0 * S + pad + gh],
            radius=max(2, int(r * S * 0.6)), fill=hi,
        )


def _node(dr, cx, cy, r, S, text, fill=NAVY, outline="#FFFFFF", tcol="#FFFFFF", fnt=None):
    sh_off = max(3, int(4 * S))
    dr.ellipse([(cx-r)*S + sh_off, (cy-r)*S + sh_off, (cx+r)*S + sh_off, (cy+r)*S + sh_off], fill="#94A3B8")
    base = _rgb(fill if isinstance(fill, str) and fill.startswith("#") else "#0F294A")
    dark = _mix_rgb(base, (2, 6, 23), 0.38)
    mid = base
    hi = _mix_rgb(base, (255, 255, 255), 0.52)
    # Layered concentric 3D sphere shading offset top-left
    dr.ellipse([(cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S], fill=dark, outline=outline, width=2*S)
    dr.ellipse([(cx-r*0.90)*S, (cy-r*0.90)*S, (cx+r*0.76)*S, (cy+r*0.76)*S], fill=mid)
    dr.ellipse([(cx-r*0.58)*S, (cy-r*0.62)*S, (cx+r*0.18)*S, (cy+r*0.14)*S], fill=hi)
    dr.text((cx*S, cy*S), str(text), font=fnt or _f(20*S), fill=tcol, anchor="mm")


def _arrow(dr, x1, y1, x2, y2, S, col=NAVY, w=3, head=True):
    dr.line([(x1*S, y1*S), (x2*S, y2*S)], fill=col, width=w*S)
    if head:
        ang = math.atan2(y2-y1, x2-x1)
        ah = 11 * S
        p1 = (x2*S - ah*math.cos(ang - 0.45), y2*S - ah*math.sin(ang - 0.45))
        p2 = (x2*S - ah*math.cos(ang + 0.45), y2*S - ah*math.sin(ang + 0.45))
        dr.polygon([(x2*S, y2*S), p1, p2], fill=col)


def generate_all_ds_diagrams(out_dir: str) -> dict[str, str]:
    os.makedirs(out_dir, exist_ok=True)
    paths = {}

    # 1. Mod 1: Classification Hierarchy
    W, H = 1120, 430
    im, dr, S = _new(W, H)
    fT, fB, fS = _f(21*S), _f(18*S), _f(16*S, False)
    _box(dr, 380, 18, 740, 74, S, fill=NAVY, outline=NAVY)
    dr.text((560*S, 46*S), "Data Structures Classification", font=fT, fill="#FFFFFF", anchor="mm")
    _arrow(dr, 470, 74, 260, 128, S, NAVY)
    _arrow(dr, 650, 74, 790, 128, S, TEAL)
    _box(dr, 70, 130, 450, 188, S, fill="#EFF6FF", outline=BLUE)
    dr.text((260*S, 159*S), "Primitive Data Structures", font=fB, fill=BLUE, anchor="mm")
    _box(dr, 540, 130, 1040, 188, S, fill="#ECFDF5", outline=TEAL)
    dr.text((790*S, 159*S), "Non-Primitive Data Structures", font=fB, fill=TEAL, anchor="mm")
    _box(dr, 70, 225, 450, 390, S, fill="#FFFFFF", outline=BORDER)
    dr.multiline_text((260*S, 308*S), "Built-in Atomic Types:\n• int (4 bytes)   • float (4 bytes)\n• char (1 byte)  • double / bool\n• pointer (address)", font=fS, fill=SLATE, anchor="mm", align="center", spacing=8*S)
    _arrow(dr, 690, 188, 630, 240, S, GREEN)
    _arrow(dr, 890, 188, 940, 240, S, RED)
    _box(dr, 480, 242, 775, 405, S, fill="#F0FDF4", outline=GREEN)
    dr.text((628*S, 268*S), "Linear (Sequential)", font=fB, fill=GREEN, anchor="mm")
    dr.multiline_text((628*S, 338*S), "• Array (Fixed, O(1) index)\n• Linked List (Dynamic nodes)\n• Stack (LIFO)  • Queue (FIFO)", font=fS, fill=SLATE, anchor="mm", align="center", spacing=7*S)
    _box(dr, 800, 242, 1090, 405, S, fill="#FEF2F2", outline=RED)
    dr.text((945*S, 268*S), "Non-Linear (Hierarchical)", font=fB, fill=RED, anchor="mm")
    dr.multiline_text((945*S, 338*S), "• Trees (BT, BST, AVL, Heap)\n• Graphs (Directed/Weighted)\n• Tries & Hash Tables", font=fS, fill=SLATE, anchor="mm", align="center", spacing=7*S)
    paths["m1_classify"] = _save(im, os.path.join(out_dir, "m1_classify.png"), W, H)

    # 2. Mod 2: Row-Major vs Column-Major & Sparse Triplet
    W, H = 1120, 410
    im, dr, S = _new(W, H)
    _box(dr, 24, 20, 540, 390, S, fill="#FFFFFF", outline=NAVY)
    dr.text((282*S, 48*S), "2×2 Matrix Memory Order (C vs Fortran)", font=_f(19*S), fill=NAVY, anchor="mm")
    # 2x2 matrix grid
    vals = [["1", "2"], ["3", "4"]]
    for r in range(2):
        for c in range(2):
            x0, y0 = 182 + c*96, 78 + r*54
            _box(dr, x0, y0, x0+90, y0+48, S, fill="#E0F2FE", outline=BLUE, r=6)
            dr.text(((x0+45)*S, (y0+24)*S), vals[r][c], font=_f(20*S), fill=NAVY, anchor="mm")
    dr.text((282*S, 212*S), "Row-Major (C Language) — Row by Row:", font=_f(16*S), fill=TEAL, anchor="mm")
    for idx, v in enumerate(["1", "2", "3", "4"]):
        x0 = 100 + idx*92
        _box(dr, x0, 232, x0+82, 272, S, fill="#CCFBF1", outline=TEAL, r=6)
        dr.text(((x0+41)*S, 252*S), v, font=_f(18*S), fill=NAVY, anchor="mm")
    dr.text((282*S, 304*S), "Column-Major (Fortran/MATLAB) — Col by Col:", font=_f(16*S), fill=RED, anchor="mm")
    for idx, v in enumerate(["1", "3", "2", "4"]):
        x0 = 100 + idx*92
        _box(dr, x0, 324, x0+82, 364, S, fill="#FEE2E2", outline=RED, r=6)
        dr.text(((x0+41)*S, 344*S), v, font=_f(18*S), fill=RED, anchor="mm")

    _box(dr, 570, 20, 1096, 390, S, fill="#FFFFFF", outline=TEAL)
    dr.text((833*S, 48*S), "Sparse Matrix (3×4) → Triplet Compression", font=_f(19*S), fill=TEAL, anchor="mm")
    sp = [[0,0,0,5],[0,8,0,0],[0,0,0,0]]
    for r in range(3):
        for c in range(4):
            x0, y0 = 610 + c*64, 82 + r*46
            nz = sp[r][c] != 0
            _box(dr, x0, y0, x0+58, y0+40, S, fill="#DCFCE7" if nz else "#F1F5F9", outline=GREEN if nz else BORDER, r=4)
            dr.text(((x0+29)*S, (y0+20)*S), str(sp[r][c]), font=_f(17*S), fill=GREEN if nz else "#64748B", anchor="mm")
    _arrow(dr, 882, 152, 922, 152, S, TEAL)
    trp = [("Row","Col","Val"),("0","3","5"),("1","1","8")]
    for ri, row in enumerate(trp):
        for ci, val in enumerate(row):
            x0, y0 = 928 + ci*50, 88 + ri*44
            _box(dr, x0, y0, x0+48, y0+40, S, fill=NAVY if ri==0 else "#ECFDF5", outline=NAVY, r=3)
            dr.text(((x0+24)*S, (y0+20)*S), val, font=_f(15*S), fill="#FFFFFF" if ri==0 else NAVY, anchor="mm")
    dr.multiline_text((833*S, 306*S), "Only 2 non-zero entries stored instead of 12 cells!\nSaves Memory & Speeds Up Matrix Operations", font=_f(16*S), fill=NAVY, anchor="mm", align="center", spacing=8*S)
    paths["m2_sparse"] = _save(im, os.path.join(out_dir, "m2_sparse.png"), W, H)

    # 3. Mod 3: Binary Search Trace
    W, H = 1100, 390
    im, dr, S = _new(W, H)
    arr = [10, 20, 30, 50, 60, 80, 110]
    dr.text((550*S, 28*S), "Binary Search Trace for Key = 80  |  O(log n) = 2 Steps", font=_f(21*S), fill=NAVY, anchor="mm")
    for step_i, (lbl, lo, hi, mid, col) in enumerate([
        ("Step 1: mid = (0+6)/2 = 3 -> arr[3]=50 < 80 -> low = 4", 0, 6, 3, BLUE),
        ("Step 2: mid = (4+6)/2 = 5 -> arr[5]=80 == 80 -> FOUND @ Index 5!", 4, 6, 5, GREEN),
    ]):
        sy = 78 + step_i*148
        _box(dr, 40, sy, 1060, sy+126, S, fill="#FFFFFF", outline=col)
        dr.text((550*S, (sy+26)*S), lbl, font=_f(17*S), fill=col, anchor="mm")
        for idx, val in enumerate(arr):
            x0 = 135 + idx*122
            in_rng = lo <= idx <= hi
            is_mid = idx == mid
            fill = "#DCFCE7" if (is_mid and step_i==1) else ("#DBEAFE" if is_mid else ("#F8FAFC" if in_rng else "#E2E8F0"))
            bdr = GREEN if (is_mid and step_i==1) else (BLUE if is_mid else BORDER)
            _box(dr, x0, sy+48, x0+104, sy+96, S, fill=fill, outline=bdr, r=6)
            dr.text(((x0+52)*S, (sy+72)*S), str(val), font=_f(19*S), fill=NAVY if in_rng else "#94A3B8", anchor="mm")
            dr.text(((x0+52)*S, (sy+110)*S), f"[{idx}]" + (" mid" if is_mid else ""), font=_f(13*S, False), fill=col if is_mid else SLATE, anchor="mm")
    paths["m3_search"] = _save(im, os.path.join(out_dir, "m3_search.png"), W, H)

    # 4. Mod 4: LIFO Stack & Circular Queue
    W, H = 1120, 410
    im, dr, S = _new(W, H)
    _box(dr, 24, 20, 540, 390, S, fill="#FFFFFF", outline=NAVY)
    dr.text((282*S, 48*S), "LIFO Stack (push / pop via Top)", font=_f(19*S), fill=NAVY, anchor="mm")
    for idx, val in enumerate(["30 (Top)", "20", "10 (Bottom)"]):
        y0 = 130 + idx*68
        _box(dr, 165, y0, 395, y0+54, S, fill="#DBEAFE" if idx==0 else "#F1F5F9", outline=BLUE if idx==0 else NAVY, r=6)
        dr.text((280*S, (y0+27)*S), val, font=_f(17*S), fill=NAVY, anchor="mm")
    _arrow(dr, 120, 96, 175, 130, S, GREEN)
    dr.text((112*S, 84*S), "PUSH(30)", font=_f(15*S), fill=GREEN, anchor="mm")
    _arrow(dr, 385, 130, 440, 96, S, RED)
    dr.text((448*S, 84*S), "POP()=30", font=_f(15*S), fill=RED, anchor="mm")
    dr.text((282*S, 355*S), "Empty: top == -1   |   Full: top == MAX - 1", font=_f(15*S), fill=TEAL, anchor="mm")

    _box(dr, 570, 20, 1096, 390, S, fill="#FFFFFF", outline=TEAL)
    dr.text((833*S, 48*S), "Circular Queue (Wrap-Around Modulo Ring)", font=_f(19*S), fill=TEAL, anchor="mm")
    cx, cy, R = 833, 210, 102
    dr.ellipse([(cx-R)*S, (cy-R)*S, (cx+R)*S, (cy+R)*S], outline=BORDER, width=3*S)
    slots = [(0,"10 F",GREEN), (1,"20",BLUE), (2,"30",BLUE), (3,"40 R",RED), (4,"free",BORDER), (5,"free",BORDER)]
    for si, txt, col in slots:
        ang = -math.pi/2 + si * (2*math.pi/6)
        nx, ny = cx + R*math.cos(ang), cy + R*math.sin(ang)
        _node(dr, nx, ny, 31, S, txt, fill=col if col != BORDER else "#E2E8F0", outline=NAVY, tcol="#FFFFFF" if col != BORDER else SLATE, fnt=_f(13*S))
    dr.text((833*S, 355*S), "rear = (rear + 1) % MAX   |   No Wasted Empty Slots!", font=_f(15*S), fill=NAVY, anchor="mm")
    paths["m4_stack_queue"] = _save(im, os.path.join(out_dir, "m4_stack_queue.png"), W, H)

    # 5. Mod 5 & Prac 09: SLL, DLL, CLL Pointer Chains
    W, H = 1120, 420
    im, dr, S = _new(W, H)
    # Row 1: SLL
    dr.text((150*S, 68*S), "Singly Linked List\n(1-Way Next)", font=_f(17*S), fill=NAVY, anchor="mm")
    for i, v in enumerate(["10", "20", "30"]):
        x0 = 310 + i*235
        _box(dr, x0, 42, x0+155, 96, S, fill="#EFF6FF", outline=BLUE, r=6)
        dr.line([((x0+85)*S, 42*S), ((x0+85)*S, 96*S)], fill=BLUE, width=2*S)
        dr.text(((x0+42)*S, 69*S), v, font=_f(18*S), fill=NAVY, anchor="mm")
        dr.text(((x0+120)*S, 69*S), "next", font=_f(14*S), fill=BLUE, anchor="mm")
        _arrow(dr, x0+155, 69, x0+232, 69, S, NAVY)
    dr.text((1035*S, 69*S), "NULL", font=_f(17*S), fill=RED, anchor="mm")

    # Row 2: DLL
    dr.text((150*S, 205*S), "Doubly Linked List\n(Prev & Next)", font=_f(17*S), fill=TEAL, anchor="mm")
    dr.text((285*S, 205*S), "NULL", font=_f(15*S), fill=RED, anchor="mm")
    for i, v in enumerate(["10", "20", "30"]):
        x0 = 335 + i*235
        _box(dr, x0, 178, x0+165, 232, S, fill="#ECFDF5", outline=TEAL, r=6)
        dr.line([((x0+50)*S, 178*S), ((x0+50)*S, 232*S)], fill=TEAL, width=2*S)
        dr.line([((x0+115)*S, 178*S), ((x0+115)*S, 232*S)], fill=TEAL, width=2*S)
        dr.text(((x0+25)*S, 205*S), "prev", font=_f(12*S), fill=TEAL, anchor="mm")
        dr.text(((x0+82)*S, 205*S), v, font=_f(18*S), fill=NAVY, anchor="mm")
        dr.text(((x0+140)*S, 205*S), "next", font=_f(12*S), fill=TEAL, anchor="mm")
        if i < 2:
            _arrow(dr, x0+165, 195, x0+233, 195, S, TEAL)
            _arrow(dr, x0+233, 218, x0+165, 218, S, BLUE)
    dr.text((1045*S, 205*S), "NULL", font=_f(15*S), fill=RED, anchor="mm")

    # Row 3: CLL
    dr.text((150*S, 335*S), "Circular Linked List\n(Loops Back!)", font=_f(17*S), fill=GREEN, anchor="mm")
    for i, v in enumerate(["10", "20", "30"]):
        x0 = 310 + i*235
        _box(dr, x0, 305, x0+155, 358, S, fill="#DCFCE7", outline=GREEN, r=6)
        dr.line([((x0+85)*S, 305*S), ((x0+85)*S, 358*S)], fill=GREEN, width=2*S)
        dr.text(((x0+42)*S, 331*S), v, font=_f(18*S), fill=NAVY, anchor="mm")
        dr.text(((x0+120)*S, 331*S), "next", font=_f(14*S), fill=GREEN, anchor="mm")
        if i < 2:
            _arrow(dr, x0+155, 331, x0+232, 331, S, GREEN)
    # Loop-back arc lines bottom
    dr.line([(935*S, 331*S), (975*S, 331*S), (975*S, 392*S), (387*S, 392*S), (387*S, 360*S)], fill=GREEN, width=3*S)
    _arrow(dr, 387, 372, 387, 360, S, GREEN)
    paths["m5_linked_lists"] = _save(im, os.path.join(out_dir, "m5_linked_lists.png"), W, H)

    # 6. Mod 7 & Prac 10: Binary Search Tree (50, 30, 70, 20, 40, 60, 80)
    W, H = 1040, 410
    im, dr, S = _new(W, H)
    pos = {50:(520,78), 30:(290,190), 70:(750,190), 20:(175,305), 40:(405,305), 60:(635,305), 80:(865,305)}
    edges = [(50,30),(50,70),(30,20),(30,40),(70,60),(70,80)]
    for u, v in edges:
        dr.line([(pos[u][0]*S, pos[u][1]*S), (pos[v][0]*S, pos[v][1]*S)], fill=NAVY, width=3*S)
    for k, (x, y) in pos.items():
        col = NAVY if k==50 else (BLUE if k<50 else TEAL)
        _node(dr, x, y, 34, S, k, fill=col, outline="#FFFFFF", fnt=_f(21*S))
    dr.text((520*S, 378*S), "Inorder (Sorted): 20 30 40 50 60 70 80   |   Preorder: 50 30 20 40 70 60 80   |   Postorder: 20 40 30 60 80 70 50", font=_f(16*S), fill=GREEN, anchor="mm")
    paths["m7_bst"] = _save(im, os.path.join(out_dir, "m7_bst.png"), W, H)

    # 7. Mod 7: Huffman Coding Tree {a:5, b:9, c:12, d:13, e:16, f:45}
    W, H = 1060, 440
    im, dr, S = _new(W, H)
    hpos = {"100":(530,52), "f:45":(230,150), "55":(740,150), "25":(540,248), "30":(900,248),
            "c:12":(440,360), "d:13":(640,360), "14":(810,335), "e:16":(985,335), "a:5":(755,412), "b:9":(875,412)}
    hedges = [("100","f:45","0"),("100","55","1"),("55","25","0"),("55","30","1"),
              ("25","c:12","0"),("25","d:13","1"),("30","14","0"),("30","e:16","1"),("14","a:5","0"),("14","b:9","1")]
    for u, v, bit in hedges:
        x1, y1 = hpos[u]; x2, y2 = hpos[v]
        dr.line([(x1*S, y1*S), (x2*S, y2*S)], fill=TEAL if bit=="0" else RED, width=3*S)
        dr.text((((x1+x2)/2 - (18 if bit=="0" else -18))*S, ((y1+y2)/2 - 12)*S), bit, font=_f(17*S), fill=TEAL if bit=="0" else RED, anchor="mm")
    for k, (x, y) in hpos.items():
        is_leaf = ":" in k
        _node(dr, x, y, 29, S, k, fill=GREEN if is_leaf else NAVY, outline="#FFFFFF", fnt=_f(14*S))
    dr.text((220*S, 300*S), "Prefix Codes:\nf = 0 (1 bit)\nc = 100  |  d = 101\ne = 111  |  a = 1100  |  b = 1101", font=_f(16*S), fill=NAVY, anchor="mm")
    paths["m7_huffman"] = _save(im, os.path.join(out_dir, "m7_huffman.png"), W, H)

    # 8. Mod 7 & Prac 11: Graph (5 nodes 0..4) for BFS & DFS
    W, H = 1040, 390
    im, dr, S = _new(W, H)
    gpos = {0:(220,190), 1:(430,90), 2:(430,290), 3:(670,70), 4:(670,220)}
    for u, v in [(0,1),(0,2),(1,3),(1,4),(2,4)]:
        dr.line([(gpos[u][0]*S, gpos[u][1]*S), (gpos[v][0]*S, gpos[v][1]*S)], fill=NAVY, width=3*S)
    for k, (x, y) in gpos.items():
        _node(dr, x, y, 32, S, k, fill=GREEN if k==0 else BLUE, fnt=_f(21*S))
    _box(dr, 750, 65, 1015, 315, S, fill="#FFFFFF", outline=TEAL)
    dr.multiline_text((882*S, 190*S), "Start Node: 0\n\nBFS (Queue):\n0 → 1 → 2 → 3 → 4\n\nDFS (Stack):\n0 → 1 → 3 → 4 → 2", font=_f(17*S), fill=NAVY, anchor="mm", align="center", spacing=7*S)
    paths["m7_graph"] = _save(im, os.path.join(out_dir, "m7_graph.png"), W, H)

    # 9. Mod 8: Hashing — Separate Chaining vs Linear Probing
    W, H = 1120, 410
    im, dr, S = _new(W, H)
    _box(dr, 24, 20, 540, 390, S, fill="#FFFFFF", outline=BLUE)
    dr.text((282*S, 48*S), "Separate Chaining (h(k) = k % 5)", font=_f(18*S), fill=BLUE, anchor="mm")
    chains = [(0, ["15","25"]), (1, []), (2, ["12","22","37"]), (3, []), (4, [])]
    for si, items in chains:
        y0 = 84 + si*56
        _box(dr, 65, y0, 145, y0+42, S, fill="#EFF6FF", outline=BLUE, r=5)
        dr.text((105*S, (y0+21)*S), f"[{si}]", font=_f(16*S), fill=NAVY, anchor="mm")
        if not items:
            _arrow(dr, 145, y0+21, 200, y0+21, S, BORDER)
            dr.text((232*S, (y0+21)*S), "NULL", font=_f(14*S), fill=RED, anchor="mm")
        else:
            cx0 = 145
            for item in items:
                _arrow(dr, cx0, y0+21, cx0+40, y0+21, S, TEAL)
                _box(dr, cx0+42, y0+3, cx0+112, y0+39, S, fill="#DCFCE7", outline=GREEN, r=5)
                dr.text(((cx0+77)*S, (y0+21)*S), item, font=_f(16*S), fill=NAVY, anchor="mm")
                cx0 += 112

    _box(dr, 570, 20, 1096, 390, S, fill="#FFFFFF", outline=TEAL)
    dr.text((833*S, 48*S), "Linear Probing (Size=7: 50,700,76,85,92,73)", font=_f(18*S), fill=TEAL, anchor="mm")
    lp = [("0","700",GREEN),("1","50",GREEN),("2","85 (+1!)",AMBER),("3","92 (+2!)",AMBER),("4","73 (+1!)",AMBER),("5","EMPTY",BORDER),("6","76",GREEN)]
    for si, (idx_s, val_s, col) in enumerate(lp):
        y0 = 80 + si*42
        _box(dr, 635, y0, 725, y0+34, S, fill=NAVY, outline=NAVY, r=4)
        dr.text((680*S, (y0+17)*S), f"Slot {idx_s}", font=_f(14*S), fill="#FFFFFF", anchor="mm")
        _box(dr, 735, y0, 1030, y0+34, S, fill="#FEF3C7" if col==AMBER else ("#F1F5F9" if col==BORDER else "#ECFDF5"), outline=col, r=4)
        dr.text((882*S, (y0+17)*S), val_s, font=_f(15*S), fill=NAVY if col != BORDER else "#64748B", anchor="mm")
    paths["m8_hashing"] = _save(im, os.path.join(out_dir, "m8_hashing.png"), W, H)

    # 10. Mod 9: Trie Prefix Tree ("and", "ant", "dad")
    W, H = 1040, 390
    im, dr, S = _new(W, H)
    tpos = {"root":(520,52), "a":(340,148), "d1":(700,148), "n":(340,242), "a2":(700,242), "d*":(240,336), "t*":(440,336), "d2*":(700,336)}
    tedges = [("root","a"),("root","d1"),("a","n"),("n","d*"),("n","t*"),("d1","a2"),("a2","d2*")]
    for u, v in tedges:
        dr.line([(tpos[u][0]*S, tpos[u][1]*S), (tpos[v][0]*S, tpos[v][1]*S)], fill=NAVY, width=3*S)
    for k, (x, y) in tpos.items():
        lbl = k.replace("1","").replace("2","")
        is_end = "*" in k
        _node(dr, x, y, 30, S, lbl, fill=GREEN if is_end else (NAVY if k=="root" else BLUE), fnt=_f(17*S))
    dr.text((170*S, 145*S), "Shared Prefix:\n\"and\", \"ant\"\nO(L) Lookup!", font=_f(17*S), fill=TEAL, anchor="mm")
    dr.text((885*S, 145*S), "Green * =\nwordEnd = 1\nPrefix \"da\" -> True!", font=_f(17*S), fill=GREEN, anchor="mm")
    paths["m9_trie"] = _save(im, os.path.join(out_dir, "m9_trie.png"), W, H)

    # 11. Mod 7: Kruskal's MST Graph (Cost = 53, from UNIT-7)
    W, H = 1080, 400
    im, dr, S = _new(W, H)
    kpos = {"A":(150,105), "B":(400,82), "C":(685,105), "D":(445,205), "E":(685,325), "F":(415,325), "G":(150,310)}
    non_mst = [("A","G",15), ("C","D",17), ("D","E",22), ("C","G",25)]
    mst_edges = [("B","D",5), ("A","B",6), ("C","F",9), ("F","E",10), ("B","C",11), ("G","F",12)]
    for u, v, w in non_mst:
        x1, y1 = kpos[u]; x2, y2 = kpos[v]
        dr.line([(x1*S, y1*S), (x2*S, y2*S)], fill="#CBD5E1", width=2*S)
        dr.text((((x1+x2)/2)*S, ((y1+y2)/2 - 10)*S), str(w), font=_f(14*S, False), fill="#64748B", anchor="mm")
    for u, v, w in mst_edges:
        x1, y1 = kpos[u]; x2, y2 = kpos[v]
        dr.line([(x1*S, y1*S), (x2*S, y2*S)], fill=GREEN, width=4*S)
        dr.text((((x1+x2)/2)*S, ((y1+y2)/2 - 12)*S), str(w), font=_f(17*S), fill=RED, anchor="mm")
    for k, (x, y) in kpos.items():
        _node(dr, x, y, 28, S, k, fill=NAVY, fnt=_f(18*S))
    _box(dr, 780, 50, 1055, 345, S, fill="#F0FDF4", outline=GREEN)
    dr.multiline_text((918*S, 198*S), "Kruskal MST Order:\n1. B-D = 5\n2. A-B = 6\n3. C-F = 9\n4. F-E = 10\n5. B-C = 11\n6. G-F = 12\nTotal Cost = 53!", font=_f(16*S), fill=NAVY, anchor="mm", align="center", spacing=6*S)
    paths["m7_mst"] = _save(im, os.path.join(out_dir, "m7_mst.png"), W, H)

    # 12. Mod 9: AVL 4 Rotation Cases
    W, H = 1120, 400
    im, dr, S = _new(W, H)
    rots = [
        ("LL (Clockwise Right)", "A(+2)→B(+1)→C", "B Root (A, C)", BLUE, 20),
        ("RR (Anti-Clockwise Left)", "A(-2)→B(-1)→C", "B Root (A, C)", TEAL, 295),
        ("LR (Left then Right)", "C(+2)→A(-1)→B", "B Root (A, C)", GREEN, 570),
        ("RL (Right then Left)", "A(-2)→C(+1)→B", "B Root (A, C)", RED, 845),
    ]
    for ttl, before, after, col, rx0 in rots:
        _box(dr, rx0, 24, rx0+255, 376, S, fill="#FFFFFF", outline=col)
        dr.text(((rx0+127)*S, 54*S), ttl, font=_f(17*S), fill=col, anchor="mm")
        _box(dr, rx0+24, 92, rx0+231, 165, S, fill="#FEF2F2", outline=RED, r=8)
        dr.text(((rx0+127)*S, 128*S), "Imbalanced:\n" + before, font=_f(15*S, False), fill=NAVY, anchor="mm")
        _arrow(dr, rx0+127, 172, rx0+127, 224, S, col)
        _box(dr, rx0+24, 232, rx0+231, 336, S, fill="#F0FDF4", outline=GREEN, r=8)
        dr.multiline_text(((rx0+127)*S, 284*S), "Balanced (BF in {-1,0,+1}):\n" + after, font=_f(15*S), fill=GREEN, anchor="mm", align="center", spacing=6*S)
    paths["m9_avl"] = _save(im, os.path.join(out_dir, "m9_avl.png"), W, H)

    return paths


if __name__ == "__main__":
    p = generate_all_ds_diagrams(r"f:\PDF Maker\temp\ds_diagrams")
    for k, v in p.items():
        print(f"Generated {k} -> {v}")
