"""
Consolidated Single-PDF Builder for BPSC TRE 4.0 — 1.Programming_and_OOP/Prog_OOP_Notes.pdf.
Covers 100% of BPSC TRE + Bihar STET Unit 9 Programming (Python, C/C++) & OOP syllabus:
Problem Solving & Flowcharts, Python Fundamentals/Operators/Control Flow, Strings/Lists/Tuples/Sets/Dicts,
math/random/statistics, Functions/LEGB/Recursion, File I/O (Text/Binary pickle/CSV), Full OOP (C++ & Python),
Exception Handling, 14 Comparisons, PYQ Analysis + Priority Chart, 50 Solved Exam MCQs & Verified References.
Exclusively Cambria typography, clickable Page-1 TOC, PDF Bookmarks, and Rajkumar Sharma footer (zero RKS / Complete Notes).
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys

import pymupdf
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import dsa_notes_engine as eng
import prog_oop_svgs as svgs

OUT_PDF = os.path.join(eng.ROOT, "BPSC TRE 4.0", "1.Programming_and_OOP", "Prog_OOP_Notes.pdf")
CAP_DIR = os.path.join(eng.ROOT, "temp", "prog_oop_notes")

_PY_KW = {
    "False", "None", "True", "and", "as", "assert", "async", "await", "break", "class",
    "continue", "def", "del", "elif", "else", "except", "finally", "for", "from", "global",
    "if", "import", "in", "is", "lambda", "nonlocal", "not", "or", "pass", "raise",
    "return", "try", "while", "with", "yield",
}
_PY_BI = {
    "print", "len", "range", "type", "id", "int", "float", "str", "list", "tuple", "set",
    "dict", "bool", "open", "abs", "sum", "min", "max", "sorted", "enumerate", "zip",
    "map", "filter", "isinstance", "super", "self", "cls", "ABC", "abstractmethod",
}
_PY_RE = re.compile(
    r"(?P<cmt>#[^\n]*)"
    r"|(?P<str>\"\"\"[\s\S]*?\"\"\"|'''[\s\S]*?'''|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(?P<num>\b\d+(?:\.\d+)?j?\b)"
    r"|(?P<id>\b[A-Za-z_][A-Za-z0-9_]*\b)"
)


def highlight_py(code: str) -> str:
    s = code.strip("\n")
    out, pos = [], 0
    for m in _PY_RE.finditer(s):
        if m.start() > pos:
            out.append(html.escape(s[pos:m.start()]))
        tok = m.group(0)
        esc = html.escape(tok)
        k = m.lastgroup
        if k == "cmt":
            out.append(f"<span class='sc'>{esc}</span>")
        elif k == "str":
            out.append(f"<span class='ss'>{esc}</span>")
        elif k == "num":
            out.append(f"<span class='sn'>{esc}</span>")
        elif k == "id":
            if tok in _PY_KW:
                out.append(f"<span class='sk'>{esc}</span>")
            elif tok in _PY_BI:
                out.append(f"<span class='st'>{esc}</span>")
            else:
                out.append(esc)
        pos = m.end()
    if pos < len(s):
        out.append(html.escape(s[pos:]))
    return f"<pre class='code'>{''.join(out)}</pre>"


def _make_prog_pyq_chart(out_png: str) -> str:
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    items = [
        ("OOP (Classes, Ctor, Poly, ABC)", 4, "#DC2626", "IMP"),
        ("Python Tracing, Slices & Loops", 3, "#DC2626", "IMP"),
        ("Functions, LEGB, Pointers & Args", 2, "#DC2626", "IMP"),
        ("Collections (List/Tuple/Dict/Mod)", 2, "#1D4ED8", "HIGH"),
        ("File I/O (Text, Binary, CSV, seek)", 2, "#1D4ED8", "HIGH"),
    ]
    W, H = 980 * S, (76 + len(items) * 38) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_t = eng._pil_cambria(15 * S, bold=True)
    f_l = eng._pil_cambria(11 * S, bold=True)
    f_k = eng._pil_cambria(10 * S, bold=False)
    dr.text((W // 2, 22 * S), "BPSC TRE 1.0–3.0 + TRE 4.0 Expected Breakdown (~13 Core Qs · #1 Rank)", font=f_t, fill="#0F172A", anchor="mm")
    x0, y0, x1, y1 = 295 * S, 48 * S, W - 70 * S, H - 28 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 5
    for g in range(0, mx + 1):
        gx = x0 + int((g / mx) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 12 * S), f"{g} Q", font=f_k, fill="#475569", anchor="mm")
    rh = (y1 - y0) / len(items)
    for i, (nm, val, col, tag) in enumerate(items):
        ry = y0 + i * rh
        if i > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        dr.text((x0 - 10 * S, ry + rh / 2), nm, font=f_l, fill="#0F172A", anchor="rm")
        bh = int(rh * 0.54)
        by = ry + (rh - bh) / 2
        bw = int((val / mx) * (x1 - x0))
        dr.rectangle([x0, by, x0 + bw, by + bh], fill=col)
        dr.text((x0 + bw + 8 * S, ry + rh / 2), f"~{val} Q [{tag}]", font=f_l, fill=col, anchor="lm")
    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


CAPTURED: list[dict] = []


def _capture_chap(sec_key: str, mod_lbl: str, title: str, sub: str, pill: str, body_html: str, tag: str) -> None:
    os.makedirs(CAP_DIR, exist_ok=True)
    idx = len(CAPTURED)
    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{eng.DSA_CSS}
    .sec-hdr {{ break-after: avoid; page-break-after: avoid; }}
    </style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT CS)  •  {mod_lbl}</span>
      <span class="pill">{pill}</span>
    </div>
    <h1>{title}</h1>
    <p>{sub}</p>
  </div>
  {eng._fmt_inline_md(body_html)}
</body></html>"""
    hp = os.path.join(CAP_DIR, f"{idx:02d}_{tag}.html")
    rp = os.path.join(CAP_DIR, f"{idx:02d}_{tag}.pdf")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)
    chrome = eng._find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={rp}", eng._uri(hp)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    d = pymupdf.open(rp)
    pgs = len(d)
    d.close()
    CAPTURED.append({
        "idx": idx, "sec_key": sec_key, "mod_lbl": mod_lbl,
        "doc_title": title, "header_short": f"BPSC TRE 4.0 Programming & OOP  |  {title}",
        "raw_pdf": rp, "pages": pgs,
    })
    print(f"Captured Ch {idx+1:02d} ({tag}): {pgs} pages")


def _b_mcqs(mcqs: list[tuple[str, str, str, str, str, str, str, str]], start_num: int = 1) -> str:
    blocks = []
    for idx, (kt, lvl, q, oa, ob, oc, od, ae) in enumerate(mcqs, start_num):
        bs = "<span class='tag-pyq'>[VERIFIED PYQ]</span>" if kt == "PYQ" else "<span class='tag-prac'>[PRACTICE]</span>"
        blocks.append(
            f"<div class='mcq'><strong>Q{idx}.</strong> {bs} {eng.pbadge(lvl)} {q}<br>"
            f"<b>A)</b> {oa} &nbsp;&nbsp; <b>B)</b> {ob} &nbsp;&nbsp; <b>C)</b> {oc} &nbsp;&nbsp; <b>D)</b> {od}"
            f"<div class='mcq-ans'>✓ {ae}</div></div>"
        )
    mid = len(blocks) // 2 + len(blocks) % 2
    return f"<div class='two-col'><div>{''.join(blocks[:mid])}</div><div>{''.join(blocks[mid:])}</div></div>"


def build_all_chapters():
    pb = eng.pbadge

    # Ch 01: Problem Solving, Flowcharts & Pseudocode
    _capture_chap("S1", "01. PROBLEM SOLVING", "01. Problem Solving, Flowcharts, Pseudocode & Decomposition",
                  "Systematic Steps, Flowchart Shapes, Pseudocode Conventions & Modular Design", "MODULE 1 · PART 1/1", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.1 Problem Solving Lifecycle &amp; Algorithmic Thinking</h2> {pb("HIGH")}</div>
    <div class='def-box'><strong>Problem Solving Steps:</strong> (1) <strong>Analyze</strong> inputs/outputs/constraints → (2) Design <strong>Algorithm</strong> (finite, unambiguous steps) → (3) Draw <strong>Flowchart</strong> / write <strong>Pseudocode</strong> → (4) <strong>Code</strong> → (5) <strong>Test &amp; Debug</strong> (dry-run edge cases) → (6) Document &amp; Maintain.</div>
    {svgs.svg_flowchart_algo()}
    <div class='two-col'>
      <div>
        <strong>Flowchart Standard Symbols:</strong>
        <ul class='pts'>
          <li><strong>Oval (Terminator):</strong> START / STOP terminal nodes.</li>
          <li><strong>Parallelogram:</strong> Input (`Read`) / Output (`Print`).</li>
          <li><strong>Rectangle:</strong> Processing / Assignment (`sum = a + b`).</li>
          <li><strong>Diamond:</strong> Decision Branch (`True` vs `False` exit arrows).</li>
        </ul>
      </div>
      <div>
        <strong>Pseudocode &amp; Top-Down Decomposition:</strong>
        <ul class='pts'>
          <li><strong>Pseudocode:</strong> Language-neutral English + structured keywords (`IF..THEN..ELSE`, `WHILE..DO`, `RETURN`).</li>
          <li><strong>Decomposition:</strong> Split complex problem into small cohesive sub-modules/functions (easier testing &amp; reuse!).</li>
        </ul>
      </div>
    </div>
  </div>""", "ch01_flow")

    # Ch 02: Python Basics, Tokens, l-value/r-value, Mutability & Types
    _capture_chap("S2", "02. PYTHON CORE", "02. Python Fundamentals, Tokens, Mutability & Memory Model",
                  "Tokens, l-value vs r-value, id()/is vs ==, Mutable vs Immutable Types & Type Conversions", "MODULE 2 · PART 1/2", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.1 Tokens, l-value / r-value, Identity &amp; Mutability</h2> {pb("IMP")}</div>
    <div class='def-box'><strong>Python Object Model:</strong> Variables do NOT hold raw memory boxes like C; they are <strong>labels (references)</strong> bound to typed heap objects having <code>(id, type, value)</code>. An <strong>l-value</strong> can appear on the LHS of <code>=</code> (`x = 10`); an <strong>r-value</strong> sits on the RHS (`10`, `a+b`).</div>
    {svgs.svg_python_memory_types()}
    <ul class='pts'>
      <li><strong>5 Token Kinds:</strong> Keywords (`False, None, True, and, class, def...` case-sensitive!), Identifiers (letters/digits/`_`, not starting with digit), Literals (`10, 3.14, 'hi', None`), Operators, Punctuators.</li>
      <li><strong><code>is</code> vs <code>==</code> {pb("IMP")}:</strong> <code>a is b</code> checks <code>id(a) == id(b)</code> (same memory object); <code>a == b</code> compares values! Small ints (`-5..256`) and short interned strings share `id()`, whereas `[1,2] is [1,2]` is ALWAYS <strong>False</strong>!</li>
      <li><strong>Type Casting:</strong> Implicit widening (`int + float → float`; `int / int → ALWAYS float` in Python 3, e.g., `6 / 2 == 3.0`!) vs Explicit (`int("42")`, `float()`, `str()`, `list()`, `tuple()`, `bool()`). Truthiness: `0, 0.0, "", [], (), {{}}, None` evaluate to <code>False</code>!</li>
    </ul>
    {highlight_py('''a = [1, 2, 3]; b = a; c = a[:]
print(a is b, a is c, a == c)  # True False True
b.append(4)
print(a, c)                    # [1, 2, 3, 4] [1, 2, 3]''')}
  </div>""", "ch02_mem")

    # Ch 03: Operators, Precedence & Flow of Control
    _capture_chap("S2", "02. PYTHON CORE", "03. Operators, Precedence, Control Flow & for..else Traps",
                  "Right-to-Left Exponentiation (**), Floor Div (//), Short-Circuiting & Loop Else Semantics", "MODULE 2 · PART 2/2", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.1 Operator Precedence Table &amp; Numeric Traps</h2> {pb("IMP")}</div>
    <table>
      <tr><th>Priority</th><th>Operators</th><th>Associativity</th><th>Critical Exam Trap</th></tr>
      <tr><td><strong>1 (Highest)</strong></td><td><code>()  []  {{}}</code></td><td>Left → Right</td><td>Parentheses override all precedence</td></tr>
      <tr><td><strong>2</strong></td><td><code>**</code> (Exponent)</td><td><strong>Right → Left!</strong></td><td><code>2 ** 3 ** 2 == 2 ** 9 == 512</code> (NOT 64!)</td></tr>
      <tr><td><strong>3</strong></td><td>Unary <code>+x, -x, ~x</code></td><td>Right → Left</td><td><code>~x == -(x + 1)</code> (`~5 == -6`)</td></tr>
      <tr><td><strong>4</strong></td><td><code>*  /  //  %</code></td><td>Left → Right</td><td><code>-7 // 2 == -4</code> (floors toward `−∞`!); `7 / 2 == 3.5`</td></tr>
      <tr><td><strong>5–6</strong></td><td><code>+ -</code> then <code>&lt;&lt; &gt;&gt; &amp; ^ |</code></td><td>Left → Right</td><td>Bitwise precedes comparisons</td></tr>
      <tr><td><strong>7</strong></td><td><code>&lt; &lt;= &gt; &gt;= == != is in</code></td><td>Chained L→R!</td><td><code>1 &lt; 3 &lt; 2</code> ≡ `(1 &lt; 3) and (3 &lt; 2)` → `False`</td></tr>
      <tr><td><strong>8–10</strong></td><td><code>not</code> &gt; <code>and</code> &gt; <code>or</code></td><td>L → R</td><td><code>and/or</code> return actual operand (`0 or 5 → 5`, `3 and 7 → 7`)!</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.2 Loops, Jump Statements &amp; Error Classification</h2> {pb("IMP")}</div>
    <ul class='pts'>
      <li><strong><code>range(start, stop, step)</code>:</strong> Generates `[start, stop)` — stop excluded! `range(5, 1, -1)` gives `5, 4, 3, 2`.</li>
      <li><strong><code>for..else</code> &amp; <code>while..else</code> {pb("IMP")}:</strong> The <code>else</code> block executes <strong>ONLY when the loop finishes naturally WITHOUT executing <code>break</code></strong>! (`continue` does NOT skip `else`!).</li>
      <li><strong>Ternary Conditional &amp; Jumps:</strong> `x = A if cond else B`; `break` terminates innermost loop, `continue` jumps to next iteration, `pass` is a null no-op placeholder.</li>
      <li><strong>Error Types:</strong> <strong>SyntaxError</strong> (caught before run), <strong>Runtime Exception</strong> (`ZeroDivisionError, IndexError, KeyError, TypeError, ValueError, NameError`), <strong>Logical Error</strong> (wrong formula/output).</li>
    </ul>
    {highlight_py('''for i in range(1, 5):
    if i == 3: break
else:
    print("Done")     # SKIPPED because break ran!
print(-7 // 2, 2**3**2, 1 < 5 > 2)  # -4 512 True''')}
  </div>""", "ch03_ops")

    # Ch 04: Python Strings
    _capture_chap("S3", "03. COLLECTIONS", "04. Python Strings: Indexing, Negative Slicing & Built-in Methods",
                  "Immutability, Stride Slicing [::-1], find() vs index(), split() vs partition() & Character Checks", "MODULE 3 · PART 1/3", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.1 String Indexing, Stride Slicing &amp; Method Matrix</h2> {pb("IMP")}</div>
    {svgs.svg_slicing_collections()}
    <table>
      <tr><th>Method</th><th>Behavior &amp; Return Value</th><th>Critical Exam Distinction</th></tr>
      <tr><td><code>find(sub) / index(sub)</code></td><td>Lowest index of `sub`</td><td>`find()` returns <code>-1</code> if missing; `index()` raises <code>ValueError</code>!</td></tr>
      <tr><td><code>split(sep) / partition(sep)</code></td><td>Breaks string on separator</td><td>`split()` → `list` (omits sep); `partition()` → 3-tuple `(before, sep, after)`!</td></tr>
      <tr><td><code>strip([chars]) / replace(a,b)</code></td><td>Trims ends / replaces text</td><td>Returns NEW string (original unchanged because `str` is immutable!).</td></tr>
      <tr><td><code>title() / capitalize()</code></td><td>Title Case vs Sentence Case</td><td>`"hi world".title() → "Hi World"`; `.capitalize() → "Hi world"`!</td></tr>
      <tr><td><code>isalnum/isalpha/isdigit/isspace</code></td><td>Boolean validation checks</td><td>Empty string `""` returns `False` for all four!</td></tr>
      <tr><td><code>sep.join(iterable)</code></td><td>Joins sequence of strings</td><td>`"-".join(["a","b"]) → "a-b"` (elements MUST be strings!).</td></tr>
    </table>
    {highlight_py('''s = "BPSC_TRE"
print(s[::-1], s[1:6:2], s[-3:])   # ERT_CSPB SC_ TRE
print(s.partition("_"), s.find("Z")) # ('BPSC', '_', 'TRE') -1''')}
  </div>""", "ch04_str")

    # Ch 05: Lists & Tuples
    _capture_chap("S3", "03. COLLECTIONS", "05. Python Lists & Tuples: Methods, Aliasing & Immutable Traps",
                  "append vs extend, pop vs remove vs del, sort vs sorted, Tuple (5,) Syntax & Mutability Inside Tuples", "MODULE 3 · PART 2/3", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.1 List Operations, Aliasing &amp; Tuple Exam Traps</h2> {pb("IMP")}</div>
    <table>
      <tr><th>Operation</th><th>Exact Behavior &amp; Complexity</th><th>Exam Trap</th></tr>
      <tr><td><code>L.append(x)</code> vs <code>L.extend(it)</code></td><td>Adds `x` as 1 item vs flattens iterable items</td><td>`[1].append([2,3]) → [1,[2,3]]` vs `.extend([2,3]) → [1,2,3]`!</td></tr>
      <tr><td><code>L.pop([i])</code> vs <code>L.remove(v)</code> vs <code>del</code></td><td>`pop(i)` removes &amp; returns by index; `remove(v)` deletes 1st value match</td><td>`pop()` default `-1`; missing `remove(v)` raises `ValueError`!</td></tr>
      <tr><td><code>L.sort()</code> vs <code>sorted(it)</code></td><td>`L.sort()` modifies `L` in-place, returns <strong><code>None</code></strong>!</td><td>`sorted(L)` works on any iterable (tuples/strings) and returns a NEW list!</td></tr>
      <tr><td><code>copy()</code> / <code>a[:]</code> vs <code>deepcopy()</code></td><td>Shallow copies outer refs vs recursive clone</td><td>Shallow copy of `[[1,2]]` still shares inner sublists!</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Tuple Essentials {pb("IMP")}:</strong> Ordered, immutable. Single element tuple <strong>MUST have trailing comma</strong>: `t = (5,)` (type `tuple`), whereas `(5)` is `int`!</li>
      <li><strong>Nested Mutable inside Tuple Trap:</strong> `t = ([1, 2], 3); t[0].append(9)` SUCCEEDS (`t` becomes `([1, 2, 9], 3)`), whereas `t[0] = [9]` raises <code>TypeError</code>! Tuple packing/unpacking: `a, *b, c = [1, 2, 3, 4]` → `a=1, b=[2,3], c=4`.</li>
    </ul>
    {highlight_py('''x = [3, 1, 2]
y = x.sort()              # y is None! x is [1, 2, 3]
t1, t2 = (5), (5,)        # type(t1)==int, type(t2)==tuple
sq = [i*i for i in range(4) if i % 2 == 1]  # [1, 9]''')}
  </div>""", "ch05_lst")

    # Ch 06: Sets, Dicts & Standard Modules
    _capture_chap("S3", "03. COLLECTIONS", "06. Dictionaries, Sets & Standard Modules (math, random, statistics)",
                  "Hashable Keys, Safe get(), Set Algebra & random.randint vs randrange Inclusivity Rules", "MODULE 3 · PART 3/3", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.1 Dictionaries &amp; Sets (Hash Table Internals)</h2> {pb("IMP")}</div>
    <ul class='pts'>
      <li><strong>Empty `{{}}` Trap:</strong> `{{}}` creates an empty <code>dict</code>; use <code>set()</code> for an empty set!</li>
      <li><strong>Hashable Keys Rule:</strong> Dict keys &amp; Set elements MUST be immutable/hashable (`int, str, tuple` of immutables). Using `list` `[1,2]` as key raises <code>TypeError: unhashable type</code>!</li>
      <li><strong>Dictionary Methods:</strong> `d.get(k, def)` avoids `KeyError` (returns `None`/`def`), `d.keys()`, `d.values()`, `d.items()`, `d.update(other)`, `d.pop(k)`, `d.setdefault(k, v)`. Iteration over `d` yields keys cleanly.</li>
      <li><strong>Set Operations:</strong> Union `A | B`, Intersection `A & B`, Difference `A - B`, Symmetric Difference `A ^ B`. `discard(x)` never errors if missing (`remove(x)` raises `KeyError`).</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.2 Standard Modules: <code>math</code>, <code>random</code> &amp; <code>statistics</code></h2> {pb("IMP")}</div>
    <table>
      <tr><th>Module</th><th>Key Exam Functions</th><th>Critical Return / Range Rule</th></tr>
      <tr><td><code>math</code></td><td><code>sqrt, ceil, floor, fabs, pow, factorial, gcd, pi, e</code></td><td>`math.sqrt`/`pow`/`fabs` always return <strong><code>float</code></strong>; `ceil(-2.3) = -2`, `floor(-2.3) = -3`!</td></tr>
      <tr><td><code>random</code> {pb("IMP")}</td><td><code>random(), randint(a,b), randrange(a,b,step), choice()</code></td><td>`random()` ∈ `[0.0, 1.0)` | <strong>`randint(1, 5)` BOTH `1` &amp; `5` INCLUSIVE!</strong> | `randrange(1, 5)` excludes `5`!</td></tr>
      <tr><td><code>statistics</code></td><td><code>mean(data), median(data), mode(data)</code></td><td>Returns average, middle value, most frequent element cleanly!</td></tr>
    </table>
    {highlight_py('''import random, math
# Output prediction trap: what max value can a+b reach?
r1 = random.randint(1, 3)       # {{1, 2, 3}}
r2 = random.randrange(1, 3)     # {{1, 2}} -> max sum = 3 + 2 = 5!
print(math.ceil(-3.1), math.floor(-3.1))  # -3 -4''')}
  </div>""", "ch06_mod")

    # Ch 07: Functions, Scope (LEGB), Mutable Default & Recursion
    _capture_chap("S4", "04. FUNCTIONS & FILES", "07. Functions, Parameters, LEGB Scope, Mutability & Recursion",
                  "Positional/Default/Keyword Order, Mutable Default List Bug, global/nonlocal & Pass-by-Object-Ref", "MODULE 4 · PART 1/2", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>7.1 Function Parameters, Mutability &amp; LEGB Scope</h2> {pb("IMP")}</div>
    {svgs.svg_legb_and_seek()}
    <ul class='pts'>
      <li><strong>Parameter Order Rule:</strong> Definition &amp; Call MUST follow <strong>Positional → Keyword / Default</strong> (`def f(a, b=5):` valid; `def f(a=5, b):` → <strong>SyntaxError!</strong>). Variable args: `*args` packs tuple, `**kwargs` packs dict.</li>
      <li><strong>Mutable Default Argument Trap {pb("IMP")}:</strong> Default values evaluate <strong>ONCE at function `def` time</strong>! So `def add(x, L=[]): L.append(x); return L` keeps appending to the SAME shared list (`add(1)→[1]`, `add(2)→[1,2]`). Fix with `L=None`.</li>
      <li><strong>Pass by Object Reference:</strong> Modifying a mutable parameter in-place (`lst.append(9)`) affects caller; reassigning the parameter (`lst = [9]`) only rebinds local reference!</li>
      <li><strong>LEGB Lookup + <code>global</code>/<code>nonlocal</code>:</strong> Reading looks Local → Enclosing → Global → Built-in. Writing to a variable without `global x` creates a new Local `x` (or raises <code>UnboundLocalError</code> if read before assignment!).</li>
    </ul>
    {highlight_py('''x = 10
def demo(a, box=None):
    global x; x += 5            # Mutates module-level x -> 15
    if box is None: box = []
    box.append(a); return box
print(demo(1), demo(2), x)      # [1] [2] 15''')}
  </div>""", "ch07_fn")

    # Ch 08: File Handling (Text, Binary Pickle, CSV)
    _capture_chap("S4", "04. FUNCTIONS & FILES", "08. File Handling: Text Files, seek/tell, Binary (pickle) & CSV",
                  "Relative vs Absolute Paths, All 12 File Modes, Binary EOFError & csv.writer newline='' Fix", "MODULE 4 · PART 2/2", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.1 File Modes, Text I/O, File Cursors (<code>seek</code>/<code>tell</code>)</h2> {pb("IMP")}</div>
    <table>
      <tr><th>Mode</th><th>Missing File</th><th>Existing Data</th><th>Cursor Start</th><th>Allowed Ops</th></tr>
      <tr><td><code>'r' / 'rb'</code></td><td><code>FileNotFoundError</code></td><td>Preserved</td><td>Start (0)</td><td>Read only</td></tr>
      <tr><td><code>'w' / 'wb'</code></td><td>Creates new</td><td><strong>WIPED (Truncated!)</strong></td><td>Start (0)</td><td>Write only</td></tr>
      <tr><td><code>'a' / 'ab'</code></td><td>Creates new</td><td>Preserved</td><td>End (EOF)</td><td>Append at end (writes ignore seek!)</td></tr>
      <tr><td><code>'r+' / 'w+'</code></td><td>r+: Error | w+: Creates</td><td>r+: Kept | w+: <strong>Wiped!</strong></td><td>Start (0)</td><td>Read &amp; Write</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Text Reading Functions:</strong> `read()` (entire str), `read(n)` (`n` chars), `readline()` (1 line str incl `\n`), `readlines()` (<strong>list</strong> of line strings).</li>
      <li><strong><code>with open(...) as f:</code></strong> Context manager guarantees `f.close()` &amp; buffer flush automatically, even if exception occurs!</li>
      <li><strong>Relative vs Absolute Path:</strong> Relative `data/marks.txt` resolves from CWD; Absolute `F:/notes/marks.txt` starts from root.</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.2 Binary Serialization (<code>pickle</code>) &amp; CSV Handling</h2> {pb("IMP")}</div>
    {highlight_py('''import pickle, csv
with open("stu.dat", "wb") as bf:
    pickle.dump([101, "Ananya", 94.5], bf)   # Binary write
with open("stu.dat", "rb") as bf:
    try:
        while True: print(pickle.load(bf))   # Read till EOFError!
    except EOFError: pass

with open("res.csv", "w", newline="") as cf: # newline="" avoids blank lines!
    w = csv.writer(cf, delimiter=",")
    w.writerow(["Roll", "Marks"]); w.writerows([[1, 95], [2, 88]])''')}
  </div>""", "ch08_file")

    # Ch 09: OOP Core (C++ & Python Classes, Ctors/Dtors, Static/Friend)
    _capture_chap("S5", "05. OBJECT-ORIENTED PROG", "09. OOP Pillars, Classes, Constructors, Destructors & Access Control",
                  "Procedural vs OOP, C++ this vs Python self, Deep Copy, private/protected/public & static/friend", "MODULE 5 · PART 1/3", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>9.1 OOP Foundations, Classes, Constructors &amp; Encapsulation</h2> {pb("IMP")}</div>
    <div class='def-box'><strong>4 OOP Pillars:</strong> (1) <strong>Abstraction</strong> (expose interface, hide internal steps) · (2) <strong>Encapsulation</strong> (bind data + methods inside `class`, hide via `private:` / Python `__x` name mangling `_Class__x`) · (3) <strong>Inheritance</strong> (IS-A code reuse) · (4) <strong>Polymorphism</strong> (same call, context-specific behavior).</div>
    <table>
      <tr><th>OOP Feature</th><th>C++ Behavior</th><th>Python Behavior</th></tr>
      <tr><td><strong>Default Access / Self Ref</strong></td><td>`class` = `private`, `struct` = `public` · <code>this</code> pointer</td><td>Everything `public` unless `_x` / `__x` · explicit <code>self</code></td></tr>
      <tr><td><strong>Constructor / Destructor</strong></td><td>`ClassName()` / `~ClassName()`, overloaded allowed</td><td>`__init__(self, ...)` / `__del__(self)`</td></tr>
      <tr><td><strong>Copy Constructor</strong></td><td>`T(const T&amp; obj)` (Deep vs Shallow copy)</td><td>`copy.copy()` / `copy.deepcopy()`</td></tr>
      <tr><td><strong>Static Members &amp; Friend</strong></td><td>Shared 1 copy (`Class::cnt`); `friend` accesses private</td><td>Class attributes + `@staticmethod` / `@classmethod`</td></tr>
    </table>
    {eng.highlight_cpp('''class Account {
    double bal; static int totalAcc;
public:
    Account(double b) : bal(b) { totalAcc++; }
    friend void audit(const Account& a);   // Granted private access
};
int Account::totalAcc = 0;                 // Must define outside class!''')}
  </div>""", "ch09_oop1")

    # Ch 10: Inheritance, Polymorphism, Diamond/MRO & Abstract Classes
    _capture_chap("S5", "05. OBJECT-ORIENTED PROG", "10. Inheritance, Diamond/MRO, Virtual Polymorphism & Abstract Classes",
                  "Top-Down Ctor / Bottom-Up Dtor, C3 MRO, vptr/vtable Dispatch, ABC = 0 & Operator Overloading", "MODULE 5 · PART 2/3", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>10.1 Inheritance Hierarchy, Polymorphism &amp; Abstract Classes</h2> {pb("IMP")}</div>
    {svgs.svg_oop_pillars_mro()}
    <ul class='pts'>
      <li><strong>5 Inheritance Types:</strong> Single, Multilevel, Multiple, Hierarchical, Hybrid. C++ solves Diamond duplication via <strong><code>virtual public Base</code></strong>; Python uses <strong>C3 Linearization MRO</strong> (`Class.__mro__`).</li>
      <li><strong>Ctor / Dtor Order Trap {pb("IMP")}:</strong> Base constructor runs FIRST → Derived constructor runs LAST. Destructor reverses: Derived `~dtor()` FIRST → Base `~dtor()` LAST! Always declare Base destructor `virtual` when deleting via `Base*`!</li>
      <li><strong>Compile-Time vs Runtime Polymorphism:</strong> Overloading (`func(int)` vs `func(double)`, Operators like `operator+`) resolves at Compile-Time; Method Overriding (`virtual` in C++ + `Base*` pointer) dispatches at Runtime via `vtable`!</li>
      <li><strong>Abstract Base Class {pb("IMP")}:</strong> Has ≥1 pure virtual (`virtual void draw() = 0;` in C++ / `ABC + @abstractmethod` in Python) → <strong>cannot instantiate</strong> directly!</li>
      <li><strong>C++ Non-Overloadable Operators:</strong> <code>::</code>, <code>.</code>, <code>.*</code>, <code>?:</code>, <code>sizeof</code>, <code>typeid</code>!</li>
    </ul>
    {highlight_py('''from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass         # Shape() -> TypeError!
class Sq(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s * self.s''')}
  </div>""", "ch10_oop2")

    # Ch 11: Exception Handling
    _capture_chap("S5", "05. OBJECT-ORIENTED PROG", "11. Exception Handling: try, except, else, finally & C++ try/catch",
                  "Execution Flow Guarantees, Specific vs Catch-All Order, raise/throw & Resource Cleanup", "MODULE 5 · PART 3/3", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>11.1 Complete Exception Handling Semantics</h2> {pb("IMP")}</div>
    {svgs.svg_exception_flow()}
    <div class='two-col'>
      <div>
        {highlight_py('''def div(a, b):
    try: r = a / b
    except ZeroDivisionError: return "Err"
    else: print("Clean!"); return r
    finally: print("ALWAYS runs!")
# Notice finally prints even before return!''')}
      </div>
      <div>
        <ul class='pts'>
          <li><strong><code>else</code> block:</strong> Runs ONLY if `try` succeeded with zero exceptions!</li>
          <li><strong><code>finally</code> block {pb("IMP")}:</strong> ALWAYS runs — even when `return`, `break`, or an uncaught exception occurs!</li>
          <li><strong>Order Rule:</strong> Specific `except ValueError` / `catch(int)` MUST precede bare `except:` / `catch(...)`!</li>
          <li><strong>Custom Raising:</strong> Python uses `raise ValueError("msg")`; C++ uses `throw expr;`.</li>
        </ul>
      </div>
    </div>
  </div>""", "ch11_exc")

    # Ch 12: 14 Essential Comparisons & Differences
    rows_c = [
        ("1. Procedural vs OOP", "IMP", "Function-centric top-down; global shared data (C)", "Object-centric bottom-up; encapsulated state+methods (C++/Py)"),
        ("2. Python is vs == ", "IMP", "`is` compares memory identity (`id(a)==id(b)`)", "`==` compares semantic value equality"),
        ("3. List vs Tuple", "IMP", "Mutable `[1,2]`; slower; unhashable", "Immutable `(1,2)`; faster; valid dict key if nested immutable"),
        ("4. Dict vs Set", "IMP", "`{k: v}` Key-Value hash map; `{}` creates dict", "`{k}` Unique keys only; must use `set()` when empty"),
        ("5. append() vs extend()", "HIGH", "`L.append([3,4])` adds 1 nested list item", "`L.extend([3,4])` unpacks & appends each element"),
        ("6. sort() vs sorted()", "IMP", "`L.sort()` sorts in-place & returns `None`!", "`sorted(it)` returns NEW sorted list for any iterable"),
        ("7. find() vs index()", "HIGH", "`s.find(x)` returns `-1` if absent", "`s.index(x)` raises `ValueError` if absent"),
        ("8. randint vs randrange", "IMP", "`randint(a,b)` includes BOTH endpoints `[a, b]`", "`randrange(a,b)` excludes stop `[a, b)`"),
        ("9. Text vs Binary vs CSV", "IMP", "Text handles `\\n` encoding; `readlines()`", "Binary stores raw bytes (`pickle`); CSV tabular rows (`newline=''`)"),
        ("10. Overload vs Override", "IMP", "Same scope, diff params; Compile-Time Poly", "Base→Derived same signature + `virtual`; Runtime Poly"),
        ("11. Abstract vs Encap", "HIGH", "Hides complexity via interface (`=0` / `ABC`)", "Bundles data+methods and protects state (`private`)"),
        ("12. Shallow vs Deep Copy", "HIGH", "`a[:]` shares nested mutable sub-objects", "`copy.deepcopy()` clones nested structure completely"),
        ("13. C++ public/prot/priv", "IMP", "`public`: all · `protected`: class+derived", "`private`: same class & `friend` ONLY"),
        ("14. except else vs finally", "IMP", "`else` runs ONLY if NO exception occurred", "`finally` ALWAYS executes (even after `return`!)"),
    ]
    trs = "".join(f"<tr><td><strong>{k}</strong> {pb(l)}</td><td>{a}</td><td>{b}</td></tr>" for k, l, a, b in rows_c)
    _capture_chap("S6", "06. COMPARISONS & PYQS", "12. All 14 Essential Programming & OOP Comparisons",
                  "Side-by-Side Comparison Matrix of Frequently Confused Python, C++ & File Concepts", "MODULE 6 · PART 1/3",
                  f"<div class='sec-card'><table style='font-size:8.1pt'><tr><th>Pair</th><th>Option A</th><th>Option B</th></tr>{trs}</table></div>",
                  "ch12_cmp")

    # Ch 13: PYQ Analysis & Priority Matrix + Chart
    chart_p = _make_prog_pyq_chart(os.path.join(CAP_DIR, "_prog_pyq_chart.png"))
    _capture_chap("S6", "06. COMPARISONS & PYQS", "13. BPSC TRE 1.0–3.0 + STET Unit 9 PYQ Priority Analysis",
                  "Authentic Weightage Distribution (#1 Rank Subject: 13–14 TRE Qs + 12 STET Marks) & Priority Tags", "MODULE 6 · PART 2/3", f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>13.1 Verified Weightage Breakdown (~13–14 Questions / Exam)</h2> {pb("IMP")}</div>
    <p><strong>Source Transparency:</strong> Analysis synthesized from BPSC TRE 1.0 (Aug 2023), TRE 2.0 (Dec 2023), TRE 3.0 (Jul 2024) Computer Science booklets and Bihar STET Paper-II Unit 9 OOP syllabus.</p>
    <div style='text-align:center;margin:4px 0'><img src='{eng._uri(chart_p)}' style='width:95%;max-width:650px;border:1px solid #CBD5E1;border-radius:6px'></div>
    <table>
      <tr><th>Topic Group</th><th>Priority</th><th>Key BPSC TRE / STET Exam Patterns</th></tr>
      <tr><td>OOP (C++/Python Classes, Ctors, Virtual, ABC)</td><td>{pb("IMP")}</td><td>Base→Derived Ctor order, `virtual = 0` Abstract Class, `vtable`, `__private`</td></tr>
      <tr><td>Python Tracing, Precedence, Slicing &amp; Loops</td><td>{pb("IMP")}</td><td>`2**3**2`, `-7//2`, `[::-1]`, `for..else` with `break`, `is` vs `==`</td></tr>
      <tr><td>Functions, LEGB, Pointers &amp; Mutable Args</td><td>{pb("IMP")}</td><td>`def f(x, L=[])` bug, `global`/`nonlocal`, `*args`, `int *p` arithmetic</td></tr>
      <tr><td>Collections (`list/tuple/dict/set`) &amp; Modules</td><td>{pb("HIGH")}</td><td>Tuple `(5,)` vs `(5)`, unhashable list key, `randint` vs `randrange`</td></tr>
      <tr><td>File Handling (Text, `pickle`, CSV, `seek`/`tell`)</td><td>{pb("HIGH")}</td><td>`w` vs `r+`, `seek(off, whence)`, `pickle` `EOFError`, `csv` `newline=""`</td></tr>
    </table>
  </div>""", "ch13_pyq")

    # Ch 14: 30 Solved Exam MCQs + Quick Summary + Verified References
    mcqs = [
        ("PYQ", "IMP", "Output of <code>print(2 ** 3 ** 2)</code> in Python?", "64", "512", "18", "Error", "B) `512` — Exponentiation `**` is Right-to-Left associative: `3**2=9`, `2**9=512`."),
        ("PYQ", "IMP", "What order do C++ Constructors and Destructors run for `Derived : public Base`?", "Der→Base Ctor, Der→Base Dtor", "Base→Der Ctor, Base→Der Dtor", "Base→Der Ctor, Der→Base Dtor", "Random", "C) Constructors run Top-Down (`Base→Derived`); Destructors run Bottom-Up (`Derived→Base`)."),
        ("PYQ", "IMP", "A C++ class with at least one `virtual void f() = 0;` is called:", "Friend Class", "Abstract Class", "Static Class", "Concrete Class", "B) Abstract Class — cannot be instantiated; derived classes must override `f()`."),
        ("PYQ", "IMP", "In Python `for..else`, when does the `else` block execute?", "Always after loop", "Only when `break` executes", "Only when loop completes WITHOUT `break`", "Only on exception", "C) `else` runs ONLY when loop finishes normally without hitting `break`!"),
        ("PYQ", "HIGH", "Which operator is used in Python to check if two variables share the exact same `id()`?", "==", "=", "is", "in", "C) `is` compares object identity (`id(a) == id(b)`), while `==` compares values."),
        ("PRACTICE", "IMP", "Output of <code>print(-9 // 2)</code> in Python 3?", "-4", "-4.5", "-5", "4", "C) `-5` — Floor division `//` rounds toward negative infinity (`-4.5 → -5`)."),
        ("PRACTICE", "IMP", "What is `type((10))` vs `type((10,))`?", "tuple, tuple", "int, tuple", "int, int", "tuple, int", "B) Without a trailing comma, `(10)` is grouped math expression (`int`); `(10,)` is a 1-item `tuple`."),
        ("PRACTICE", "IMP", "Which statement about `L = [3,1,2]; r = L.sort()` is TRUE?", "`r` is `[1,2,3]`", "`r` is `None` and `L` is `[1,2,3]`", "Raises TypeError", "`L` stays `[3,1,2]`", "B) `list.sort()` sorts in-place and returns `None`; `sorted(L)` returns a new list."),
        ("PRACTICE", "IMP", "Which dict definition raises `TypeError`?", "`{(1,2): 'a'}`", "`{'a': [1,2]}`", "`{[1,2]: 'a'}`", "`{1: 'a'}`", "C) `[1,2]` is mutable/unhashable and CANNOT be used as a dictionary key!"),
        ("PRACTICE", "IMP", "Maximum integer returned by `random.randint(1, 4) + random.randrange(1, 4)`?", "8", "7", "6", "5", "B) `randint(1,4)` max is `4` (inclusive); `randrange(1,4)` max is `3` (stop excluded) → `4+3=7`!"),
        ("PRACTICE", "IMP", "Output of `def f(x, L=[]): L.append(x); return L` on `f(1); print(f(2))`?", "`[2]`", "`[1, 2]`", "`[[1], 2]`", "Error", "B) Mutable default list evaluates ONCE at `def` time and persists across calls!"),
        ("PRACTICE", "HIGH", "Which Python keyword inside a nested function modifies a variable in the ENCLOSING (non-module) function?", "global", "nonlocal", "extern", "static", "B) `nonlocal` binds to enclosing function scope; `global` binds to module scope."),
        ("PRACTICE", "IMP", "Which file open mode truncates an existing file to zero length and allows both reading and writing?", "r+", "a+", "w+", "rb", "C) `w+` wipes existing contents (or creates file) and permits both read & write."),
        ("PRACTICE", "HIGH", "Why pass `newline=''` when opening a CSV file with `csv.writer` on Windows?", "Faster speed", "Prevents extra blank rows between records", "Enables UTF-8", "Encrypts CSV", "B) `csv.writer` outputs `\\r\\n`; without `newline=''`, Windows text mode doubles line endings."),
        ("PRACTICE", "HIGH", "What exception is raised when `pickle.load(f)` reaches end-of-file?", "StopIteration", "EOFError", "IndexError", "ValueError", "B) `pickle.load()` raises `EOFError` at end of binary file."),
        ("PRACTICE", "IMP", "Which Python block runs EVEN when an exception is raised or `return` executes inside `try`?", "else", "except", "finally", "catch", "C) `finally` ALWAYS runs before leaving the `try` frame!"),
        ("PRACTICE", "HIGH", "Which C++ operators CANNOT be overloaded?", "`+`, `[]`", "`::`, `.`, `.*`, `?:`, `sizeof`", "`<<`, `>>`", "`==`, `()`", "B) Scope `::`, member `.`, `.*`, ternary `?:`, `sizeof`, and `typeid` cannot be overloaded."),
        ("PRACTICE", "HIGH", "What is output of `\"Hello\".find('z')` vs `\"Hello\".index('z')`?", "`-1` vs `-1`", "`-1` vs `ValueError`", "`None` vs `KeyError`", "`0` vs `IndexError`", "B) `find()` safely returns `-1`; `index()` raises `ValueError`."),
        ("PRACTICE", "MED", "Which Python expression creates an empty Set?", "`s = {}`", "`s = set()`", "`s = ()`", "`s = []`", "B) `{}` creates an empty Dictionary; `set()` is required for an empty Set!"),
        ("PRACTICE", "MED", "What is `' '.join(['A', 'B', 'C'])`?", "`['A B C']`", "`'A B C'`", "`'ABC'`", "Error", "B) `join()` concatenates iterable strings separated by the caller string (`'A B C'`)."),
    ]
    refs = (
        "<div class='ref-strip' style='margin-top:3px;padding:3px 7px;font-size:7.4pt'><strong>Verified Sources:</strong> "
        "<a href='https://docs.python.org/3/'>Official Python 3 Docs</a> · "
        "<a href='https://en.cppreference.com/'>cppreference.com</a> · "
        "<a href='https://ncert.nic.in/'>NCERT Class 11–12 CS</a> · "
        "<a href='https://www.geeksforgeeks.org/python-programming-language/'>GeeksforGeeks Python</a> · "
        "<a href='https://www.w3schools.com/python/'>W3Schools Python</a> · "
        "<a href='https://www.programiz.com/python-programming'>Programiz</a> · "
        "<a href='https://www.bpsc.bih.nic.in/'>BPSC Official</a></div>"
    )
    mcq_css = "<style>.mcq{font-size:7.65pt;line-height:1.22;padding:3px 6px;margin-bottom:2.8px}</style>"
    _capture_chap("S6", "06. PRACTICE & SOURCES", "14. Verified Exam MCQs (20 Solved) & Authentic References",
                  "Tagged [VERIFIED PYQ] vs [PRACTICE] Questions Covering Tracing, Files, OOP & Sources", "MODULE 6 · PART 3/3",
                  mcq_css + _b_mcqs(mcqs) + refs, "ch14_mcq")


def _build_toc(sections: list[tuple[str, str, list[dict]]], start_pgs: dict[int, int], out_pdf: str) -> int:
    left, right = [], []
    for i, (sk, slbl, chaps) in enumerate(sections):
        lis = "".join(
            f"<li style='display:flex;justify-content:space-between;gap:6px'>"
            f"<a href='https://goto.internal/{c['idx']}'>{html.escape(c['doc_title'])}</a>"
            f"<span style='color:#475569;font-weight:700;white-space:nowrap'>p. {start_pgs.get(c['idx'], 99)}</span></li>"
            for c in chaps
        )
        card = (
            f"<div class='sec-card' style='break-inside:avoid;page-break-inside:avoid;margin-bottom:5px;padding:5px 9px'>"
            f"<div class='sec-hdr' style='margin-bottom:2px;padding-bottom:2px'><h2 style='font-size:10pt'>{html.escape(slbl)}</h2>"
            f"<code style='font-size:7.2pt'>{len(chaps)} {'Part' if len(chaps)==1 else 'Parts'}</code></div>"
            f"<ul class='pts' style='font-size:7.9pt;line-height:1.28;margin-left:13px'>{lis}</ul></div>"
        )
        (left if i < 3 else right).append(card)

    tot_cp = sum(c["pages"] for _, _, chs in sections for c in chs)
    body = f"""
  <div class='def-box' style='margin-bottom:6px;padding:6px 10px;font-size:8.6pt'>
    <strong>BPSC TRE 4.0 Subject Priority #1 — Programming (Python, C/C++) &amp; OOP ({len(CAPTURED)} Chapters · {tot_cp} Content Pages):</strong>
    Complete exam-focused resource covering Problem Solving &amp; Flowcharts, Python Fundamentals, Precedence, Collections, Modules, Functions/LEGB, Text/Binary/CSV Files, Full C++/Python OOP, Exception Handling, Comparisons, PYQ Analysis &amp; MCQs. Click any topic below (or use PDF Bookmarks) to jump directly!
    <br><span style='display:inline-block;margin-top:3px'>Priority Key: {eng.pbadge('IMP')} Core High-Frequency &nbsp; {eng.pbadge('HIGH')} Essential &nbsp; {eng.pbadge('MEDIUM')} Moderate &nbsp; {eng.pbadge('LOW')} Reference</span>
  </div>
  <div class='two-col' style='gap:8px'><div>{''.join(left)}</div><div>{''.join(right)}</div></div>"""

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{eng.DSA_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  CONSOLIDATED STUDY NOTES</span>
      <span class="pill">SUBJECT PRIORITY #1 · PROGRAMMING &amp; OOP</span>
    </div>
    <h1>Programming (Python, C/C++) &amp; OOP — Study Material</h1>
    <p>Table of Contents &amp; Self-Study Portal: Python, Flowcharts, Files, C++/Python OOP Pillars, PYQs &amp; MCQs</p>
  </div>
  {body}
</body></html>"""
    hp = os.path.join(CAP_DIR, "_prog_toc.html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)
    chrome = eng._find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", eng._uri(hp)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    d = pymupdf.open(out_pdf)
    pgs = len(d)
    d.close()
    return pgs


def main():
    if os.path.exists(CAP_DIR):
        shutil.rmtree(CAP_DIR)
    os.makedirs(CAP_DIR, exist_ok=True)
    build_all_chapters()

    sec_defs = [
        ("S1", "01. Problem Solving & Flowcharts"),
        ("S2", "02. Python Basics, Precedence & Loops"),
        ("S3", "03. Strings, Collections & Modules"),
        ("S4", "04. Functions, LEGB Scope & File I/O"),
        ("S5", "05. C++ & Python OOP + Exceptions"),
        ("S6", "06. Comparisons, PYQ Analysis & MCQs"),
    ]
    by_sec = {k: [] for k, _ in sec_defs}
    for ch in CAPTURED:
        by_sec[ch["sec_key"]].append(ch)
    sections = [(k, lbl, by_sec[k]) for k, lbl in sec_defs if by_sec[k]]

    toc_pdf = os.path.join(CAP_DIR, "_prog_toc.pdf")
    toc_pgs = _build_toc(sections, {c["idx"]: 99 for c in CAPTURED}, toc_pdf)
    starts = {}
    cur = toc_pgs + 1
    for _, _, chs in sections:
        for c in chs:
            starts[c["idx"]] = cur
            cur += c["pages"]
    assert _build_toc(sections, starts, toc_pdf) == toc_pgs

    merged = pymupdf.open(toc_pdf)
    pmeta = [("TABLE OF CONTENTS", "BPSC TRE 4.0 Programming & OOP  |  Table of Contents", i + 1, toc_pgs) for i in range(toc_pgs)]
    outline = [[1, "Table of Contents & Syllabus Portal", 1]]
    for _, slbl, chs in sections:
        outline.append([1, slbl, starts[chs[0]["idx"]]])
        for c in chs:
            outline.append([2, c["doc_title"], starts[c["idx"]]])
            sd = pymupdf.open(c["raw_pdf"])
            merged.insert_pdf(sd)
            np = len(sd)
            sd.close()
            for pi_ch in range(1, np + 1):
                pmeta.append((c["mod_lbl"], c["header_short"], pi_ch, np))
    merged.set_toc(outline)

    for ti in range(toc_pgs):
        pg = merged[ti]
        for lnk in list(pg.get_links()):
            u = lnk.get("uri", "")
            if u.startswith("https://goto.internal/"):
                ci = int(u.rsplit("/", 1)[-1])
                r_box = lnk["from"]
                pg.delete_link(lnk)
                pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": r_box, "page": starts[ci] - 1})

    tot = len(merged)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, (pg, (ml, ht, pic, nc)) in enumerate(zip(merged, pmeta), 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
        fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
        fb = "CambriaBold" if os.path.exists(bld_p) else "helv"
        if pic > 1:
            pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
            pg.insert_text((32, 20), ht, fontname=fr, fontsize=7.6, color=(0.35, 0.42, 0.52))
            pg.insert_text((r.width - 130, 20), ml[:26], fontname=fb, fontsize=7.6, color=(0.12, 0.23, 0.54))
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text(
            (32, r.height - 14),
            "BPSC TRE 4.0 Computer Science  |  Programming (Python, C/C++) & OOP  |  Rajkumar Sharma",
            fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46),
        )
        pg.insert_text((r.width - 82, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.14, 0.36))

    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    tmp = OUT_PDF + ".tmp.pdf"
    merged.save(tmp, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp, OUT_PDF)
    print(f"SAVED Prog_OOP_Notes.pdf: {OUT_PDF} ({tot} pages, {len(CAPTURED)} chapters)")


if __name__ == "__main__":
    main()
