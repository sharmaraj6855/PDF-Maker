"""
Builds comprehensive, concise, exam-oriented Prog_OOP_Cheat.pdf inside:
  f:/PDF Maker/BPSC TRE 4.0/1.Programming_and_OOP/Prog_OOP_Cheat.pdf
Covers 100% of topics & subtopics from Prog_OOP_Notes.pdf: Problem Solving/Flowcharts,
Python Tokens/Types/Precedence/Loops, Strings/Lists/Tuples/Sets/Dicts, math/random/statistics,
Functions/LEGB/Mutable Default, Text/Binary/CSV File I/O, Full C++/Python OOP, Exceptions,
All 14 Comparisons, Core Syntax & BPSC TRE PYQ Traps with IMP tags and 6 Cambria SVG diagrams.
Exclusively Cambria typography; footer uses 'Rajkumar Sharma' (zero 'RKS', zero 'Complete Notes').
"""
from __future__ import annotations

import os
import subprocess
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(__file__))
import dsa_notes_engine as eng
import prog_oop_svgs as svgs
from build_prog_oop_notes import highlight_py

OUT_CHEAT = os.path.join(eng.ROOT, "BPSC TRE 4.0", "1.Programming_and_OOP", "Prog_OOP_Cheat.pdf")
TMP_DIR = os.path.join(eng.ROOT, "temp", "prog_oop_cheat")

CHEAT_CSS = eng.DSA_CSS + """
  @page { size: A4; margin: 11mm 10mm 13mm 10mm; }
  body { font-size: 8.1pt; line-height: 1.32; }
  .banner {
    background: linear-gradient(125deg, #7C2D12 0%, #B45309 50%, #1E3A8A 125%);
    padding: 9px 14px; margin-bottom: 7px; border-bottom: 3px solid #FDE047;
  }
  .banner h1 { font-size: 14.5pt; }
  .banner p { font-size: 8.2pt; }
  .ch-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-top: 2.8px solid #B45309;
    border-radius: 7px; padding: 6px 9px; margin-bottom: 6.5px;
    break-inside: avoid; page-break-inside: avoid;
  }
  .ch-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.2px solid #FDE68A; padding-bottom: 2.5px; margin-bottom: 4px;
    break-after: avoid; page-break-after: avoid;
  }
  .ch-hdr h2 { margin: 0; font-size: 10.2pt; color: #0F172A; }
  .ch-hdr .subtag { font-size: 7.4pt; color: #92400E; font-weight: 700; }
  ul.cpts { margin: 2px 0 2px 13px; padding: 0; }
  ul.cpts li { margin-bottom: 1.8px; }
  table.ctbl { width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 7.6pt; }
  table.ctbl th { background: #1E3A8A; color: #FFFFFF; padding: 3px 5px; border: 1px solid #1E3A8A; }
  table.ctbl td { padding: 2.5px 5px; border: 1px solid #CBD5E1; }
  table.ctbl tr:nth-child(even) td { background: #F8FAFC; }
  code { font-size: 7.5pt; padding: 0 2.5px; }
  pre.code { font-size: 7.4pt; padding: 4px 7px; margin: 3px 0; line-height: 1.25; }
  .svg-box { margin: 3.5px 0; padding: 3px; }
  .svg-box svg { max-width: 98%; max-height: 112px; width: auto; height: auto; }
  .mini-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; align-items: start; }
  .trap-mini {
    background: #FFF1F2; border-left: 3.5px solid #DC2626; padding: 4px 7px;
    border-radius: 4px; font-size: 7.6pt; margin-top: 2px;
  }
"""


def _card(title: str, lvl: str, subtag: str, body_html: str) -> str:
    return (
        f"<div class='ch-card'><div class='ch-hdr'><div><h2>{title}</h2>"
        f"{f'<span class=\"subtag\">{subtag}</span>' if subtag else ''}</div>"
        f"{eng.pbadge(lvl)}</div>{body_html}</div>"
    )


def build_body() -> str:
    b = eng.pbadge

    s1 = _card(
        "1. Problem Solving, Python Tokens, Identity (is vs ==), Precedence & Loops",
        "IMP",
        "Topics: Flowcharts/Pseudocode, Tokens, l/r-value, Mutability, Casts, Precedence, for..else & Errors",
        f"""
        <ul class='cpts'>
          <li><strong>Problem Solving &amp; Flowcharts {b('HIGH')}:</strong> Steps: Analyze → Algorithm → Flowchart/Pseudocode → Code → Debug → Maintain. Shapes: Oval (`Start/Stop`), Parallelogram (`I/O`), Rectangle (`Process`), Diamond (`Decision`), Top-Down decomposition.</li>
          <li><strong>l-value/r-value, Identity &amp; Mutability {b('IMP')}:</strong> `l-value` is assignable LHS (`x = 5`), `r-value` is RHS expression. `is` compares `id()`, `==` compares value! <strong>Immutable:</strong> `int, float, complex, bool, str, tuple, frozenset, None` (new obj on edit); <strong>Mutable:</strong> `list, dict, set` (in-place edit). Python 3 `int/int → ALWAYS float` (`6/2==3.0`).</li>
          <li><strong>Operator Precedence &amp; Traps {b('IMP')}:</strong> `()` &gt; `**` (<strong>Right→Left!</strong> `2**3**2 == 512`) &gt; Unary `+,-,~` (`~x = -(x+1)`) &gt; `* / // %` (`-7//2 == -4` toward `−∞`) &gt; `+ -` &gt; `&lt;&lt; &gt;&gt; &amp; ^ |` &gt; Comparisons (chained: `1&lt;3&lt;2` False) &gt; `is, in` &gt; `not` &gt; `and` &gt; `or` (`0 or 5 → 5`, `3 and 7 → 7`).</li>
          <li><strong>Control Flow, `range()` &amp; Errors {b('IMP')}:</strong> `range(start, stop, step)` excludes `stop`. `for..else` / `while..else`: <strong>`else` runs ONLY if loop completes WITHOUT `break`!</strong> Errors: SyntaxError (pre-run), Runtime (`ZeroDivisionError, IndexError, KeyError, TypeError, ValueError, NameError`), Logical.</li>
        </ul>
        {svgs.svg_flowchart_algo()}
        {svgs.svg_python_memory_types()}"""
    )

    s2 = _card(
        "2. Strings, Lists, Tuples, Sets, Dictionaries & Modules (math, random, statistics)",
        "IMP",
        "Topics: Slicing, Methods, Aliasing, Immutable Tuple Trap, Hashable Keys, math/random/statistics",
        f"""
        <ul class='cpts'>
          <li><strong>Strings (`str`) {b('IMP')}:</strong> Immutable; `[start:stop:step]` (`stop` excluded, out-of-range slice safe, `[::-1]` reverses). `find(x)` returns `-1` if missing vs `index(x)` raises `ValueError`; `split()` returns list vs `partition(sep)` returns 3-tuple; `title()` vs `capitalize()`; `sep.join(list_of_strs)`.</li>
          <li><strong>Lists &amp; Aliasing {b('IMP')}:</strong> `b=a` aliases same `id`; `a[:]` / `copy()` creates shallow copy vs `copy.deepcopy()`. `append([2,3])` adds nested list vs `extend([2,3])` unpacks! `L.sort()` mutates in-place &amp; returns <strong>`None`</strong> vs `sorted(L)` returns NEW list! `pop(i)` returns removed vs `remove(val)` deletes first match.</li>
          <li><strong>Tuples, Sets &amp; Dictionaries {b('IMP')}:</strong> Single-element tuple needs comma: `t = (5,)` (`(5)` is `int`!). `t = ([1,2], 3); t[0].append(9)` succeeds (`t[0]=[9]` → `TypeError`). `{{}}` is empty <strong>dict</strong> (`set()` for empty set!). Dict keys &amp; Set elements MUST be hashable (`tuple` OK, `list` raises `TypeError`!). `d.get(k, def)` avoids `KeyError`. Sets: `| &amp; - ^`.</li>
          <li><strong>Standard Modules {b('HIGH')}:</strong> `math`: `sqrt/pow/fabs` return `float`; `ceil(-2.3)=-2, floor(-2.3)=-3, gcd, factorial`. `random`: `random() ∈ [0.0,1.0)`, <strong>`randint(a,b)` BOTH INCLUSIVE</strong> vs <strong>`randrange(a,b)` `b` EXCLUDED!</strong> `statistics`: `mean, median, mode`.</li>
        </ul>
        {svgs.svg_slicing_collections()}"""
    )

    s3 = _card(
        "3. Functions, Scope (LEGB), Mutable Default Trap & File I/O (Text, Binary, CSV)",
        "IMP",
        "Topics: Param Order, Default List Trap, Pass-by-Obj-Ref, LEGB, global/nonlocal, Modes, seek/tell, pickle, csv",
        f"""
        <ul class='cpts'>
          <li><strong>Parameters, Defaults &amp; Recursion {b('IMP')}:</strong> Positional → Default/Keyword (`def f(a=1, b)` → `SyntaxError`!). `*args` (tuple), `**kwargs` (dict). <strong>Mutable Default Trap:</strong> `def f(x, L=[]): L.append(x)` shares ONE list across calls (`L=None` fixes!). Python recursion default limit ~1000 (`sys.getrecursionlimit()`).</li>
          <li><strong>LEGB Scope &amp; Mutability {b('IMP')}:</strong> Lookup order: <strong>L</strong>ocal → <strong>E</strong>nclosing → <strong>G</strong>lobal → <strong>B</strong>uilt-in. Use `global x` (module) or `nonlocal x` (enclosing) before writing outer var (`UnboundLocalError` otherwise!).</li>
          <li><strong>File Modes, Paths &amp; Cursors (`seek`/`tell`) {b('IMP')}:</strong> Modes: `'r'` (read, err if missing), `'w'` (creates/truncates!), `'a'` (appends end), `'r+'` (R+W keep), `'w+'` (R+W wipe), binary `'rb'/'wb'/'ab'`. Always use `with open(...) as f:`. `tell()` returns byte pos; `seek(off, 0|1|2)`: text mode only allows `off=0` for `whence=1,2`; binary allows `seek(-5, 2)`!</li>
          <li><strong>Binary (`pickle`) &amp; CSV (`csv`) {b('IMP')}:</strong> `pickle.dump(obj, f)` / `pickle.load(f)` loop catching <strong>`EOFError`</strong>! CSV: `open("a.csv", "w", newline="")` fixes extra Windows blank lines; `csv.reader`, `csv.writer`, `writerows()`, `delimiter`.</li>
        </ul>
        {svgs.svg_legb_and_seek()}"""
    )

    s4 = _card(
        "4. Object-Oriented Programming (C++ & Python Unified) & Exception Handling",
        "IMP",
        "Topics: 4 Pillars, Ctor/Dtor Order, Diamond/MRO, Virtual/ABC, Static/Friend, Operators, try/except/else/finally",
        f"""
        <ul class='cpts'>
          <li><strong>4 OOP Pillars {b('IMP')}:</strong> <strong>Abstraction</strong> (hide complexity, show API) · <strong>Encapsulation</strong> (`private:` in C++ / `__x → _Class__x` in Python) · <strong>Inheritance</strong> (5 types: Single, Multilevel, Multiple, Hierarchical, Hybrid) · <strong>Polymorphism</strong> (Overloading compile-time vs Overriding runtime).</li>
          <li><strong>C++ vs Python OOP Mechanics {b('IMP')}:</strong> C++ uses hidden `this` (empty class `1B`), `static` 1 shared copy, `friend` bypasses private; Python uses explicit `self`, `@staticmethod`/`@classmethod`. C++ Constructors run <strong>Base→Derived</strong>; Destructors run <strong>Derived→Base</strong> (`virtual ~Base()` prevents leaks!). Diamond Fix: C++ `virtual public Base`, Python <strong>C3 MRO</strong> (`__mro__`).</li>
          <li><strong>Virtual Functions, ABC &amp; Operators {b('IMP')}:</strong> Runtime dispatch via `vptr → vtable`. Abstract Class has `virtual void f() = 0;` (C++) or `ABC + @abstractmethod` (Python) → <strong>cannot instantiate</strong>! C++ non-overloadable operators: `::  .  .*  ?:  sizeof  typeid`.</li>
          <li><strong>Exception Handling (`try / except / else / finally` &amp; C++ `try/catch`) {b('IMP')}:</strong> Specific handlers BEFORE bare `except:` / `catch(...)`. <code>else</code> runs ONLY if zero exceptions; <strong><code>finally</code> ALWAYS executes</strong> (even on `return`!). Raising: Python `raise`, C++ `throw`.</li>
        </ul>
        {svgs.svg_oop_pillars_mro()}
        {svgs.svg_exception_flow()}"""
    )

    s5_syntax = _card(
        "5. Core Exam Syntax Idioms & Rapid Output-Tracing Patterns (Python & C++)",
        "HIGH",
        "High-Frequency File I/O, Mutable Trap, C++ Polymorphism & Python ABC Patterns",
        f"""
        <div class='mini-grid'>
          <div>
            {highlight_py('''# 1. Pickle EOF + CSV Clean Write + Exception
with open("s.dat", "rb") as f:
    try:
        while True: rec = pickle.load(f)
    except EOFError: pass
with open("a.csv", "w", newline="") as c:
    csv.writer(c).writerows([[1, "A"], [2, "B"]])
def f(x, L=None):
    L = [] if L is None else L; L.append(x); return L''')}
          </div>
          <div>
            {eng.highlight_cpp('''// 2. C++ Abstract Base, Virtual Destructor & Exception
class Base { public:
  virtual void show() = 0;     // Pure virtual (ABC!)
  virtual ~Base() {}           // Prevents leak on delete
};
class Der : public Base { public:
  void show() override { cout << "Der\\n"; }
};
try { throw 10; } catch(int e) {} catch(...) {}''')}
          </div>
        </div>"""
    )

    rows_c = [
        ("1. Procedural vs OOP", "IMP", "Top-down functions + global data (C)", "Bottom-up objects + encapsulated state (C++/Py)"),
        ("2. Python is vs == ", "IMP", "`is`: memory identity `id(a)==id(b)`", "`==`: value equality"),
        ("3. List vs Tuple", "IMP", "Mutable `[1,2]`, unhashable", "Immutable `(1,2)`, trailing comma `(5,)`, dict key OK"),
        ("4. Dict vs Set", "IMP", "`{k:v}` hash map; `{}` creates dict", "`{k}` unique hashable keys; use `set()` for empty"),
        ("5. append() vs extend()", "HIGH", "Adds single object (`[[2,3]]`)", "Unpacks iterable elements (`[1,2,3]`)"),
        ("6. sort() vs sorted()", "IMP", "Sorts list in-place & returns `None`!", "Returns NEW sorted list for any iterable"),
        ("7. find() vs index()", "HIGH", "Returns `-1` when missing", "Raises `ValueError` when missing"),
        ("8. randint vs randrange", "IMP", "`randint(a,b)` includes `a` & `b` `[a, b]`", "`randrange(a,b)` excludes `b` `[a, b)`"),
        ("9. Text vs Binary vs CSV", "IMP", "Translates `\\n`, `read/readline`", "Raw bytes (`pickle` `EOFError`), CSV `newline=''`"),
        ("10. Overload vs Override", "IMP", "Compile-time Poly (diff params)", "Runtime Poly (same sig + `virtual`/MRO)"),
        ("11. Abstract vs Encap", "HIGH", "Hides complexity via interface (`=0`/`ABC`)", "Bundles + hides internal state (`private`/`__x`)"),
        ("12. Shallow vs Deep Copy", "HIGH", "`a[:]` shares inner mutable sublists", "`copy.deepcopy()` clones recursively"),
        ("13. C++ public/prot/priv", "IMP", "`public`: all · `protected`: class+derived", "`private`: same class & `friend` ONLY"),
        ("14. except else vs finally", "IMP", "`else` runs ONLY if ZERO errors", "`finally` ALWAYS runs (even after `return`!)"),
    ]
    trs = "".join(f"<tr><td><strong>{k}</strong> {b(l)}</td><td>{c1}</td><td>{c2}</td></tr>" for k, l, c1, c2 in rows_c)
    s6_cmp = _card(
        "6. All 14 Important Comparisons Matrix & BPSC TRE Top PYQ Traps",
        "IMP",
        "100% Exam Comparison & Rapid Verification Matrix",
        f"""
        <table class='ctbl'><tr><th style='width:26%'>Pair</th><th style='width:37%'>Option A</th><th style='width:37%'>Option B</th></tr>{trs}</table>
        <div class='trap-mini'><strong>Top Exam One-Liners {b('IMP')}:</strong>
          `2**3**2 = 512` (`**` R→L) · `-7//2 = -4` (`//` toward `−∞`) · `type((5))` is `int` vs `type((5,))` is `tuple` · `for..else` runs `else` ONLY when `break` does NOT fire · C++ Constructor runs Base→Derived, Destructor runs Derived→Base · `seek(-5, 2)` works ONLY in Binary mode!
        </div>"""
    )

    s7_ref = _card(
        "7. File Open Modes, String/List Method & Precedence Master Quick Table",
        "IMP",
        "Last-Minute Verification Before Exam",
        """
        <table class='ctbl'>
          <tr><th>Topic Area</th><th>Rule / Mode / Method</th><th>Key Exam Behavior / Output</th></tr>
          <tr><td><strong>File Open Modes</strong></td><td><code>'r'</code> / <code>'w'</code> / <code>'a'</code> / <code>'r+'</code> / <code>'w+'</code></td><td><code>'r'</code> err if missing · <code>'w'</code> truncates · <code>'a'</code> appends end · <code>'rb'/'wb'</code> for <code>pickle</code></td></tr>
          <tr><td><strong>Operator Precedence</strong></td><td><code>() &gt; ** (R→L) &gt; +,-,~ &gt; *,/,//,% &gt; +,- &gt; cmp &gt; not &gt; and &gt; or</code></td><td><code>2**3**2 = 512</code> · <code>-9//2 = -5</code> · <code>0 or 5 = 5</code> · <code>1 &lt; 3 &lt; 2 = False</code></td></tr>
          <tr><td><strong>Strings &amp; Lists</strong></td><td><code>find/index · split/partition · append/extend · sort/sorted</code></td><td><code>find → -1</code> · <code>partition → 3-tuple</code> · <code>L.sort() → None</code> (mutates in-place!)</td></tr>
          <tr><td><strong>Modules (math/random)</strong></td><td><code>ceil/floor/sqrt · random() · randint(a,b) · randrange(a,b)</code></td><td><code>ceil(-2.3) = -2</code> · <code>randint(1,5)</code> includes 5 · <code>randrange(1,5)</code> excludes 5</td></tr>
          <tr><td><strong>OOP &amp; Exceptions</strong></td><td>C++ Ctor/Dtor · <code>virtual = 0</code> · <code>try/except/else/finally</code></td><td>Base→Der Ctor; Der→Base Dtor · <code>else</code> runs iff zero err · <code>finally</code> ALWAYS runs</td></tr>
        </table>"""
    )

    return s1 + s2 + s3 + s4 + s5_syntax + s6_cmp + s7_ref


def main():
    os.makedirs(TMP_DIR, exist_ok=True)
    hp = os.path.join(TMP_DIR, "_prog_cheat.html")
    rp = os.path.join(TMP_DIR, "_prog_cheat_raw.pdf")
    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CHEAT_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  ALL-IN-ONE REVISION CHEAT BOOK</span>
      <span class="pill">PRIORITY #1 · 100% SYLLABUS + SVGs</span>
    </div>
    <h1>Programming (Python, C/C++) &amp; OOP — Quick Revision Cheat Sheet</h1>
    <p>Concise Definitions, Precedence, Collections, LEGB, File I/O, OOP Pillars, Exceptions, All 14 Comparisons &amp; Traps</p>
  </div>
  {eng._fmt_inline_md(build_body())}
</body></html>"""
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)
    chrome = eng._find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={rp}", eng._uri(hp)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    doc = pymupdf.open(rp)
    tot = len(doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
        fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
        fb = "CambriaBold" if os.path.exists(bld_p) else "helv"
        if pi > 1:
            pg.draw_line((28, 22), (r.width - 28, 22), color=(0.82, 0.86, 0.92), width=0.6)
            pg.insert_text((28, 17), "BPSC TRE 4.0  |  Programming (Python, C/C++) & OOP Quick Revision Cheat Sheet", fontname=fr, fontsize=7.5, color=(0.35, 0.42, 0.52))
            pg.insert_text((r.width - 110, 17), "CHEAT SHEET · IMP", fontname=fb, fontsize=7.5, color=(0.70, 0.33, 0.04))
        pg.draw_line((28, r.height - 24), (r.width - 28, r.height - 24), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text(
            (28, r.height - 13),
            "BPSC TRE 4.0 Computer Science  |  Programming & OOP Quick Revision Cheat Sheet  |  Rajkumar Sharma",
            fontname=fr, fontsize=7.7, color=(0.30, 0.36, 0.46),
        )
        pg.insert_text((r.width - 78, r.height - 13), f"Page {pi} of {tot}", fontname=fb, fontsize=7.7, color=(0.06, 0.14, 0.36))

    toc = [[1, "Programming & OOP Quick Revision Cheat Sheet", 1]]
    for title in [
        "1. Problem Solving, Python Tokens & Loops",
        "2. Strings, Lists, Tuples, Sets, Dicts & Modules",
        "3. Functions, LEGB Scope & File I/O",
        "4. OOP (C++/Python) & Exception Handling",
        "5. Core Exam Syntax Idioms",
        "6. All 14 Comparisons & PYQ Traps",
    ]:
        pref = title.split(" ", 1)[0]
        fpg = 1
        for pi, pg in enumerate(doc, 1):
            if pref in pg.get_text("text"):
                fpg = pi
                break
        toc.append([2, title, fpg])
    doc.set_toc(toc)

    os.makedirs(os.path.dirname(OUT_CHEAT), exist_ok=True)
    tmp = OUT_CHEAT + ".tmp.pdf"
    doc.save(tmp, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp, OUT_CHEAT)
    print(f"BUILT Prog_OOP_Cheat.pdf cleanly: {OUT_CHEAT} ({tot} pages)")


if __name__ == "__main__":
    main()
