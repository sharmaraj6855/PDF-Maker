"""
Upgrades the 9 code examples inside AI MOD-01/02 and NNDL MOD-01/02 to be interactive
with user inputs, meaningful comments, clean alignment, clear outputs, and strict
Cambria readability (eliminating tiny 6-7pt blank-line runs) while preserving original layouts.
"""
from __future__ import annotations

import os
import sys

from PIL import ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sece4221_prac1 import render_syntax_code, set_theme_and_masters_cambria

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
F_REG = r"C:\Windows\Fonts\cambria.ttc"


def _fit_dark_pt(lines: list[str], w_in: float, h_in: float, min_pt: float = 12.2, max_pt: float = 14.2) -> float:
    if not os.path.exists(F_REG):
        return 13.5
    max_w_px = w_in * 72.0 - 8.0
    max_h_pt = h_in * 72.0 - 6.0
    for cand in (14.4, 14.0, 13.5, 13.0, 12.5, 12.0):
        if cand > max_pt:
            continue
        f = ImageFont.truetype(F_REG, int(round(cand)), index=0)
        widest = max((f.getlength(ln) for ln in lines if ln.strip()), default=0.0)
        est_h = sum((cand * 0.60 if not ln.strip() else cand * 1.18 + 1.8) for ln in lines)
        if widest <= max_w_px and est_h <= max_h_pt:
            return max(min_pt, cand)
    return min_pt


UPDATES: dict[str, dict[int, tuple[list[str], str]]] = {
    os.path.join(ROOT, "output", "SECE4221_Artificial_Intelligence", "Lecture", "Slides",
                 "MOD-01 - Introduction to Artificial Intelligence - Slides.pptx"): {
        25: (
            [
                "magic = [8, 1, 6, 3, 5, 7, 4, 9, 2]  # Magic square rows sum to 15",
                "def find_winning_move(owned, free):",
                "    for i in range(len(owned)):",
                "        for j in range(i + 1, len(owned)):",
                "            need = 15 - (owned[i] + owned[j])",
                "            if need in free: return need",
                "    return None",
                "",
                "# Interactive square check from user moves",
                "x_moves = [int(v) for v in input('X squares (e.g. 8 5): ').split()]",
                "o_moves = [int(v) for v in input('O squares (e.g. 1 3): ').split()]",
                "free = [m for m in magic if m not in x_moves + o_moves]",
                "print('Next WIN Move for X ->', find_winning_move(x_moves, free))",
            ],
            "X squares: 8 5 | O squares: 1 3\nNext WIN Move for X -> 2",
        ),
    },
    os.path.join(ROOT, "output", "SECE4221_Artificial_Intelligence", "Lecture", "Slides",
                 "MOD-02 - State Space Search  Heuristic Search Techniques - Slides.pptx"): {
        9: (
            [
                "from collections import deque",
                "def water_jug(c1, c2, goal):",
                "    q, seen = deque([((0, 0), [(0, 0)])]), {(0, 0)}",
                "    while q:",
                "        (x, y), path = q.popleft()",
                "        if x == goal or y == goal: return path",
                "        nxt = [(c1,y),(x,c2),(0,y),(x,0),",
                "               (x-min(x,c2-y), y+min(x,c2-y)),",
                "               (x+min(y,c1-x), y-min(y,c1-x))]",
                "        for st in nxt:",
                "            if st not in seen:",
                "                seen.add(st); q.append((st, path + [st]))",
                "    return []",
                "c1 = int(input('Jug 1 cap (4): ') or 4)",
                "c2 = int(input('Jug 2 cap (3): ') or 3)",
                "g  = int(input('Goal vol (2): ') or 2)",
                "print('BFS Solution:', water_jug(c1, c2, g))",
            ],
            "BFS Solution (4L, 3L -> 2L):\n[(0,0), (0,3), (3,0), (3,3), (4,2)]",
        ),
        19: (
            [
                "from collections import deque",
                "tree = {'A':['B','C'], 'B':['D','E'], 'C':['F','G'],",
                "        'D':[], 'E':[], 'F':[], 'G':[]}",
                "def bfs(start, goal):",
                "    q, seen, order = deque([start]), {start}, []",
                "    while q:",
                "        node = q.popleft(); order.append(node)",
                "        if node == goal: return order",
                "        for nxt in tree[node]:",
                "            if nxt not in seen:",
                "                seen.add(nxt); q.append(nxt)",
                "    return order",
                "tgt = input('Target node (e.g. G): ').strip().upper() or 'G'",
                "print('BFS Traversal Order:', bfs('A', tgt))",
            ],
            "Target node: G\nBFS Order: ['A','B','C','D','E','F','G']",
        ),
        23: (
            [
                "tree = {'A':['B','C'], 'B':['D','E'], 'C':['F','G'],",
                "        'D':[], 'E':[], 'F':[], 'G':[]}",
                "def dfs(node, goal, seen=None, order=None):",
                "    if seen is None: seen, order = set(), []",
                "    seen.add(node); order.append(node)",
                "    if node == goal: return order         # Stop on match!",
                "    for nxt in tree[node]:",
                "        if nxt not in seen:",
                "            res = dfs(nxt, goal, seen, order)",
                "            if res: return res",
                "    return None",
                "tgt = input('Target node (e.g. G): ').strip().upper() or 'G'",
                "print('DFS Traversal Order:', dfs('A', tgt))",
            ],
            "Target node: G\nDFS Order: ['A','B','D','E','C','F','G']",
        ),
        36: (
            [
                "import heapq",
                "graph = {'S':[('A',2),('B',4)], 'A':[('C',3),('D',7)],",
                "         'B':[('D',1)], 'C':[('G',6)], 'D':[('G',2)], 'G':[]}",
                "h = {'S':6, 'A':6, 'B':3, 'C':5, 'D':2, 'G':0}",
                "def astar(start, goal):",
                "    pq, best = [(h[start], 0, start, [start])], {start: 0}",
                "    while pq:",
                "        f, g, u, path = heapq.heappop(pq)",
                "        if u == goal: return path, g      # Optimal cost!",
                "        for v, w in graph[u]:",
                "            if g + w < best.get(v, 9999):",
                "                best[v] = g + w",
                "                heapq.heappush(pq, (g+w+h[v], g+w, v, path+[v]))",
                "    return None, -1",
                "s = input('Start (S): ').upper() or 'S'; g = input('Goal (G): ').upper() or 'G'",
                "print('Optimal A* Path & Cost:', astar(s, g))",
            ],
            "Start: S | Goal: G\nOptimal Path: (['S','B','D','G'], 7)",
        ),
    },
    os.path.join(ROOT, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides",
                 "MOD-01 - Introduction to Neural Networks - Slides.pptx"): {
        33: (
            [
                "# Interactive Perceptron Trainer (AND / OR Gate)",
                "def step(z): return 1 if z >= 0 else 0",
                "gate = input('Gate (AND/OR): ').strip().upper() or 'AND'",
                "data = [((0,0),0),((0,1),0),((1,0),0),((1,1),1)] if gate=='AND' else \\",
                "       [((0,0),0),((0,1),1),((1,0),1),((1,1),1)]",
                "w1 = w2 = b = 0.0; lr = float(input('LR (0.1): ') or 0.1)",
                "for ep in range(1, 15):",
                "    errs = 0",
                "    for (x1, x2), y in data:",
                "        pred = step(w1*x1 + w2*x2 + b)",
                "        if (e := y - pred) != 0:",
                "            w1 += lr*e*x1; w2 += lr*e*x2; b += lr*e; errs += 1",
                "    if errs == 0: break",
                "print(f'{gate} converged @ Ep {ep}: w=({w1:.1f},{w2:.1f}) b={b:.1f}')",
            ],
            "Gate: AND | LR: 0.1\nAND converged @ Ep 4: w=(0.2,0.1) b=-0.2",
        ),
        52: (
            [
                "import math",
                "def sigmoid(z): return 1 / (1 + math.exp(-z))",
                "def tanh(z):    return math.tanh(z)",
                "def relu(z):    return max(0.0, z)",
                "",
                "# Interactive Forward Check for 2-Input Neuron",
                "x1 = float(input('Input x1 (e.g. 1.0): ') or 1.0)",
                "x2 = float(input('Input x2 (e.g. 0.5): ') or 0.5)",
                "z = 0.6 * x1 + 0.4 * x2 - 0.2             # Weighted sum",
                "print(f'z={z:.2f} | Sigmoid={sigmoid(z):.3f} | Tanh={tanh(z):.3f} | ReLU={relu(z):.2f}')",
            ],
            "Inputs: 1.0, 0.5 -> z=0.60\nSigmoid=0.646 | Tanh=0.537 | ReLU=0.60",
        ),
    },
    os.path.join(ROOT, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Lecture", "Slides",
                 "MOD-02 - Mathematics of Neural Networks - Slides.pptx"): {
        33: (
            [
                "import math",
                "def sig(z): return 1 / (1 + math.exp(-z))",
                "",
                "# Interactive 1-Neuron Backpropagation Step",
                "x  = float(input('Input x (1.5): ') or 1.5)",
                "lr = float(input('Learn rate lr (0.5): ') or 0.5)",
                "w, b, t = 0.8, -0.2, 1.0",
                "y = sig(w * x + b)                        # Forward pass",
                "loss_before = 0.5 * (t - y) ** 2",
                "delta = (y - t) * y * (1 - y)             # Chain rule delta",
                "w -= lr * delta * x; b -= lr * delta      # Weight update",
                "loss_after = 0.5 * (t - sig(w*x+b)) ** 2",
                "print(f'w={w:.3f}, b={b:.3f} | Loss: {loss_before:.3f} -> {loss_after:.3f}')",
            ],
            "x=1.5 | lr=0.5\nw=0.840, b=-0.174 | Loss: 0.036 -> 0.032",
        ),
        46: (
            [
                "import tensorflow as tf",
                "from tensorflow.keras import layers, regularizers, callbacks",
                "(x, y), (xt, yt) = tf.keras.datasets.mnist.load_data()",
                "x, xt = x.reshape(-1, 784) / 255.0, xt.reshape(-1, 784) / 255.0",
                "",
                "drop = float(input('Dropout rate (e.g. 0.3): ') or 0.3)",
                "l2 = regularizers.l2(1e-4)",
                "model = tf.keras.Sequential([",
                "    layers.Dense(128, 'relu', kernel_regularizer=l2),",
                "    layers.Dropout(drop),",
                "    layers.Dense(10, 'softmax')",
                "])",
                "model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['acc'])",
                "es = callbacks.EarlyStopping(patience=3, restore_best_weights=True)",
                "# model.fit(x, y, validation_split=0.1, epochs=15, callbacks=[es])",
            ],
            "Try live with Dropout=0.3:\nPlots smooth val_loss & prevents overfitting!",
        ),
    },
}


def main():
    for fp, slide_map in UPDATES.items():
        prs = Presentation(fp)
        set_theme_and_masters_cambria(prs)
        for s_num, (code_lines, out_txt) in slide_map.items():
            sl = prs.slides[s_num - 1]
            # Locate the main code textbox (large textbox on left side) and output textbox on bottom-right
            code_tbs = [
                sh for sh in sl.shapes
                if sh.has_text_frame and sh.left / 914400.0 < 2.0 and sh.width / 914400.0 >= 6.5 and sh.height / 914400.0 >= 3.5
            ]
            out_tbs = [
                sh for sh in sl.shapes
                if sh.has_text_frame and sh.left / 914400.0 > 7.5 and sh.top / 914400.0 > 4.8 and sh.height / 914400.0 >= 1.0
            ]
            if code_tbs:
                tb = code_tbs[0]
                for p in list(tb.text_frame.paragraphs)[1:]:
                    p._p.getparent().remove(p._p)
                tb.text_frame.paragraphs[0].text = ""
                fs = _fit_dark_pt(code_lines, tb.width / 914400.0, tb.height / 914400.0)
                render_syntax_code(tb, code_lines, code_size_pt=fs)
            if out_tbs:
                otb = out_tbs[0]
                for p in list(otb.text_frame.paragraphs)[1:]:
                    p._p.getparent().remove(p._p)
                p0 = otb.text_frame.paragraphs[0]
                p0.text = ""
                r = p0.add_run()
                r.text = out_txt
                r.font.name = "Cambria"
                r.font.size = Pt(14.0)
                r.font.bold = True
                r.font.color.rgb = RGBColor(204, 251, 241)
        prs.save(fp)
        print(f"Updated Module 1-2 Code -> {os.path.basename(fp)} ({len(slide_map)} slides)")


if __name__ == "__main__":
    main()
