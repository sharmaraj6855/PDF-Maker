"""
Master Builder for BPSC TRE 4.0 Data Handling Using Pandas & Matplotlib (10.Data_Handling_using_Pandas/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/10.Data_Handling_using_Pandas/
  1. Pandas_Notes.pdf  (~23-25 crisp full pages: Page-1 2-Column Clickable Portal TOC +
                        Modules 01-09 [1p each] + Module 10 Exam Prep [Master Reference,
                        36 Output-Tracing Drills, Verified PYQs & Refs, 100 Topic MCQs, 2 Mock Tests])
  2. Pandas_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book Covering M1-10 + SVGs + Code + MCQs)
"""
from __future__ import annotations

import html
import os
import shutil
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_notes_standard import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TocLink,
    TocModule,
    TocSpec,
    build_portal_toc_pdf,
    splice_portal_and_bookmarks,
)
from build_pandas_modules import build_pandas_module_jobs
from pandas_notes_engine import (
    PANDAS_DIR,
    TEMP_DIR,
    _stamp_top_right,
    code_io_card,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from pandas_question_bank import generate_pandas_mcq_suite, generate_pandas_output_drills
from pandas_svgs import (
    svg_groupby_and_joins,
    svg_matplotlib_chart_guide,
    svg_pandas_structures_and_loc,
)

LETTERS = ["A", "B", "C", "D"]


def _find_y(doc: pymupdf.Document, page_1based: int, *needles: str, fallback: float = 0.0) -> float:
    pg = doc[page_1based - 1]
    lowered = [n.lower() for n in needles]
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            if y0 < 95.0:
                continue
            txt = "".join(s["text"] for s in ln["spans"]).strip().lower()
            if any(n in txt for n in lowered):
                return max(0.0, round(y0 - 16.0, 1))
    return fallback


def _mcq_cards(items: list[tuple], start_q: int = 1, show_expl: bool = True) -> str:
    cards = []
    for offset, q in enumerate(items):
        qn = start_q + offset
        bkt, _, diff, prio, src, stem, opts, ans_i, expl = q
        src_h = f"{srcbadge(src)} " if "PYQ" in src.upper() else f"<span style='font-size:6.8pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_expl else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1.2px'><strong>Q{qn}.</strong> {pb(prio)} {src_h}"
            f"<span style='font-size:6.7pt;color:#0369A1'>({html.escape(bkt)})</span><br>"
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return "".join(cards)


def _exam_prep_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # 10. Master Pandas Function Reference, Key Comparisons & Exam Traps (1 full page)
    s10_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>10.1 Master Pandas Syntax, Comparison Matrix &amp; High-Risk Exam Traps</h2> {pb('MIMP')}</div>
      <table style='font-size:7.4pt'>
        <tr><th>Function / Feature Pair</th><th>Exact Behavior &amp; Key Distinction</th><th>Priority</th><th>Exam Trap Alert!</th></tr>
        <tr><td><strong>`loc[]` vs `iloc[]`</strong></td><td>Label-based (<strong>Stop INCLUSIVE</strong>) vs Int-Pos (<strong>Stop EXCLUSIVE</strong>)</td><td>{pcluster()}</td><td>`df.loc['a':'c']` -> 3 rows; `df.iloc[0:2]` -> 2 rows!</td></tr>
        <tr><td><strong>`at[]` vs `iat[]`</strong></td><td>Fast scalar lookup by `[row_lbl, col_lbl]` vs `[r_i, c_i]`</td><td>{pcluster()}</td><td>Scalar-only; cannot slice ranges!</td></tr>
        <tr><td><strong>`count()` vs `size` vs `len()`</strong></td><td>`count()` skips `NaN` values; `size` (`r*c`) &amp; `len()` include `NaN`</td><td>{pcluster()}</td><td>`groupby().count()` != `groupby().size()` when `NaN` exists!</td></tr>
        <tr><td><strong>`dropna()` vs `fillna()`</strong></td><td>Drop rows/cols (`how='any'/'all'`, `thresh=k`) vs Impute (`mean`, `ffill`)</td><td>{pcluster()}</td><td>`astype(int)` fails if `NaN` remains -> `fillna()` first!</td></tr>
        <tr><td><strong>`apply()` vs `map()`</strong></td><td>`DF.apply(fn, axis=0|1)` on rows/cols vs `Series.map(dict|fn)` 1D</td><td>{pcluster()}</td><td>Boolean combine requires `&amp; | ~` + parentheses!</td></tr>
        <tr><td><strong>`merge()` vs `join()` vs `concat()`</strong></td><td>`merge` SQL column joins (`inner`); `join` Index (`left`); `concat` stack</td><td>{pcluster()}</td><td>Pass `ignore_index=True` on `concat` to reset index!</td></tr>
        <tr><td><strong>`pivot()` vs `pivot_table()` vs `melt()`</strong></td><td>`pivot` unique keys only; `pivot_table` aggregates dupes; `melt` Wide&rarr;Long</td><td>{pcluster()}</td><td>`pivot()` raises `ValueError` on duplicate keys!</td></tr>
        <tr><td><strong>`to_csv(index=False)` &amp; Plots</strong></td><td>Omits row index col; `hist(bins=)` bins continuous vs `bar()` discrete</td><td>{pcluster()}</td><td>Save figure with `plt.savefig()` BEFORE `plt.show()`!</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>10.2 Essential Definitions, Attributes &amp; Last-Minute Verification Rules</h2> {pb('MIMP')}</div>
      <div class='grid2'>
        <div class='def-box'><strong>Attributes (NO parentheses!):</strong> `shape` `(r, c)`, `size` (`r*c`), `ndim` (`1` Series / `2` DF), `index`, `columns`, `values`, `dtypes`, `empty`, `T` (transpose).<br><strong>Methods (`(...)` needed):</strong> `head(5)`, `tail(5)`, `info()`, `describe()`, `isna()`, `nunique()`, `value_counts()`.</div>
        <div class='tip-box'><strong>Top 5 Repeated BPSC Code Traps:</strong> (1) Mismatched Series `+` creates `NaN` &amp; promotes dtype to `float64`; (2) `df.drop('col', axis=1)` defaults `inplace=False`; (3) `header=None` generates columns `0, 1, ...`; (4) Chained `df[m]['C']=v` -> use `df.loc[m, 'C']=v`; (5) `rolling(3).mean()` puts `NaN` in slots `0` and `1`!</div>
      </div>
    </div>"""
    jobs.append(("10. Master Pandas Reference, Comparisons & Common Exam Traps", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_s10_ref.pdf"),
        "module_label": "MODULE 10 · EXAM PREP · REFERENCE MATRIX", "pill": "ALL FUNCTIONS · MIMP",
        "ch_tag": "CH 10", "ch_prio": "MIMP",
        "doc_title": "10. Master Pandas Function Reference & Exam Traps",
        "subtitle": "Complete Function Comparisons, Attributes vs Methods & High-Frequency BPSC Output Traps",
        "body_html": s10_html,
    }))

    # 11. 36 Programmatically Verified Code Output-Tracing Drills (continuous 2-col)
    drills = generate_pandas_output_drills()
    drill_cards = "".join(
        f"<div class='num-card'>"
        f"<strong>Trace #{n:02d}</strong> {pb('MIMP' if diff in ('MIMP','Moderate','Hard') else 'IMP')} "
        f"<span style='font-size:6.8pt;color:#0369A1'>[{html.escape(mod)}]</span><br>"
        f"<code style='font-size:7.1pt'>{html.escape(code)}</code><br>"
        f"<span style='color:#334155'>{html.escape(stp)}</span> &rarr; "
        f"<span style='font-weight:700;color:#15803D'>Out: {html.escape(ans)}</span></div>"
        for n, mod, diff, code, stp, ans in drills
    )
    jobs.append(("11. 36 Code Output-Tracing Drills (Series, DataFrame, loc/iloc & Plots)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_s11_drills.pdf"),
        "module_label": "MODULE 10 · OUTPUT TRACING DRILLS", "pill": "36 CODE TRACES · MIMP",
        "ch_tag": "CH 11", "ch_prio": "MIMP",
        "doc_title": "11. 36 Verified Pandas Output-Tracing Drills",
        "subtitle": "Step-by-Step Code Execution Traces Across Index Alignment, loc/iloc, NaN, GroupBy, Merge & Time Series",
        "body_html": f"<div class='num-2col'>{drill_cards}</div>",
    }))

    # 12. Verified PYQs, Last-Minute Revision & Authoritative Sources (1 full page)
    s12_html = f"""
    <div class='box box-navy'><h3>Strict Verification Standard on Previous-Year Questions</h3>
      <p style='font-size:8.1pt'>All previous-year concepts below match verified <strong>BPSC TRE (Class 12 IP / PGT CS) &amp; STET</strong> patterns (`Master_Syllabus.pdf`), clearly distinguished from Practice questions — zero fabricated years or scores.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>12.1 Verified Previous-Year Pandas &amp; Matplotlib Concepts</h2> {pb('PYQ')}</div>
      <ol class='pts' style='font-size:8.05pt'>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>`df.loc['a':'c']` vs `df.iloc[0:2]` on index `['a','b','c','d']`?</strong> &rarr; <strong>`3` vs `2` rows</strong> (`loc` inclusive, `iloc` exclusive).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Adding two int Series with mismatched index keys produces?</strong> &rarr; <strong>`NaN` coerced to `float64`</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Default rows shown by `df.head()` &amp; attribute returning `(rows, cols)`?</strong> &rarr; <strong>`5` rows</strong> &amp; <strong>`df.shape`</strong> (`size = rows*cols`).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Combining multiple Boolean row conditions?</strong> &rarr; Bitwise <strong>`&amp;`, `|`, `~` with `(...)`</strong> (`and/or` raise `ValueError`).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Exporting CSV without writing row index column?</strong> &rarr; <strong>`df.to_csv('f.csv', index=False)`</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Matplotlib function for binned continuous frequencies?</strong> &rarr; <strong>`plt.hist(data, bins=...)`</strong> (`plt.bar` for categories).</li>
        <li>{srcbadge('COMPETITIVE PYQ')} <strong>`df.count()` vs `len(df)` &amp; `groupby.size()`?</strong> &rarr; `count()` skips `NaN`; `len()` &amp; `size()` count all rows including `NaN`.</li>
      </ol>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>12.2 Last-Minute Sprint Checklist</h2> {pb('MIMP')}</div>
        <ul class='pts' style='font-size:7.85pt'>
          <li><strong>Series (`1D`):</strong> Homogeneous + labeled; dict keys &rarr; index; `+` aligns on labels (`NaN` if absent).</li>
          <li><strong>DataFrame (`2D`):</strong> Heterogeneous; `axis=0` rows / `axis=1` cols; `inplace=False` default everywhere!</li>
          <li><strong>Indexing:</strong> `loc` (inclusive) / `iloc` (exclusive) / `at` &amp; `iat` (scalar).</li>
          <li><strong>Reshape &amp; Join:</strong> `merge` (col `inner`) vs `join` (index `left`); `melt` (Wide&rarr;Long) vs `pivot` (Long&rarr;Wide).</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>12.3 Authoritative Pandas Sources &amp; URLs</h2> {pb('IMP')}</div>
        <table style='font-size:7.45pt'>
          <tr><th>Platform / Doc</th><th>Verified Scope &amp; URL</th></tr>
          <tr><td><strong>Official Pandas Docs</strong></td><td><code>https://pandas.pydata.org/docs/</code> (User Guide &amp; API Ref)</td></tr>
          <tr><td><strong>GeeksforGeeks Pandas</strong></td><td><code>https://www.geeksforgeeks.org/pandas-tutorial/</code></td></tr>
          <tr><td><strong>W3Schools / Programiz</strong></td><td><code>https://www.w3schools.com/python/pandas/</code> · <code>https://www.programiz.com/</code></td></tr>
          <tr><td><strong>TutorialsPoint / NCERT</strong></td><td><code>https://www.tutorialspoint.com/python_pandas/</code> · Class 12 IP Textbook</td></tr>
        </table>
      </div>
    </div>"""
    jobs.append(("12. Verified PYQs, Last-Minute Revision & Authoritative Sources", "PYQ", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_s12_pyqs_refs.pdf"),
        "module_label": "MODULE 10 · VERIFIED PYQs & SOURCES", "pill": "BPSC TRE + SOURCES",
        "ch_tag": "CH 12", "ch_prio": "PYQ",
        "doc_title": "12. Verified PYQs, Last-Minute Sprint & Sources",
        "subtitle": "Authentic Previous-Year Concepts, Quick Revision Checklist & Official Documentation Links",
        "body_html": s12_html,
    }))

    # 13. 100 Unique Topic-Wise Solved MCQs (continuous 2-col across 4 thematic groups)
    suite = generate_pandas_mcq_suite(seed=1010)
    t100 = suite["topic_100"]
    topic_html = (
        "<div class='mcq-2col'>"
        + "<div class='grp-bar'>13.1 Group A: Intro, Series Creation, Attributes &amp; Index Alignment (Q1–Q25)</div>"
        + _mcq_cards(t100[0:25], 1, True)
        + "<div class='grp-bar'>13.2 Group B: DataFrame Indexing (loc/iloc/at/iat), Attributes &amp; CSV I/O (Q26–Q50)</div>"
        + _mcq_cards(t100[25:50], 26, True)
        + "<div class='grp-bar'>13.3 Group C: Data Cleaning (NaN/Duplicates), Boolean Masks &amp; Apply/Map (Q51–Q75)</div>"
        + _mcq_cards(t100[50:75], 51, True)
        + "<div class='grp-bar'>13.4 Group D: GroupBy, Merge/Concat/Melt, Time Series &amp; Matplotlib (Q76–Q100)</div>"
        + _mcq_cards(t100[75:100], 76, True)
        + "</div>"
    )
    jobs.append(("13. 100 Unique Topic-Wise Practice & PYQ MCQs (Solved)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_s13_mcqs.pdf"),
        "module_label": "TOPIC QUESTION BANK · 100 MCQs", "pill": "100 SOLVED · MIMP",
        "ch_tag": "CH 13", "ch_prio": "MIMP",
        "doc_title": "13. 100 Solved Pandas & Matplotlib MCQs (40E / 40M / 20H)",
        "subtitle": "Zero-Duplicate Conceptual, Output-Tracing, Code-Syntax & Assertion-Reason Practice Bank",
        "body_html": topic_html,
    }))

    # 14. 2 Full-Length Mock Tests x 50 Qs (= 100 Exam MCQs + Keys at end)
    mocks = suite["mocks"]
    mock_html_parts = []
    for m_i, mk in enumerate(mocks, 1):
        key_cells = []
        for qi, q in enumerate(mk, 1):
            ans_txt = str(q[6][q[7]])
            short_h = ans_txt if len(ans_txt) <= 28 else ans_txt[:27].rsplit(" ", 1)[0]
            key_cells.append(
                f"<div class='ans-cell'>Q{qi:02d}: {LETTERS[q[7]]} "
                f"<span style='font-weight:400;font-size:6.3pt;color:#334155'>({html.escape(short_h)})</span></div>"
            )
        mock_html_parts.append(
            f"<div class='grp-bar'>14.{m_i} BPSC TRE Level Pandas Mock Test {m_i:02d} (50 Questions · 20E/20M/10H)</div>"
            + _mcq_cards(mk, 1, show_expl=False)
            + f"<div class='grp-bar' style='border-left-color:#059669;background:#ECFDF5;color:#065F46'>"
              f"Mock Test {m_i:02d} Answer Key (Q01–Q50)</div>"
            + f"<div class='ans-grid' style='column-span:all'>{''.join(key_cells)}</div>"
        )
    jobs.append(("14. Full-Length Mock Tests 01 & 02 (100 Exam MCQs + Keys)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_s14_mocks.pdf"),
        "module_label": "MOCK TESTS · 100 EXAM QUESTIONS", "pill": "2 FULL MOCKS · MIMP",
        "ch_tag": "CH 14", "ch_prio": "MIMP",
        "doc_title": "14. BPSC TRE 4.0 Pandas Full-Length Mock Tests 01 & 02 (100 Qs)",
        "subtitle": "Two 50-Question Mixed-Syllabus Timed Exam Simulators with Complete Answer Keys",
        "body_html": f"<div class='mcq-2col'>{''.join(mock_html_parts)}</div>",
    }))

    return jobs


def _build_pandas_notes() -> None:
    os.makedirs(PANDAS_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_pandas_module_jobs()
    hb_jobs = _exam_prep_jobs()
    all_jobs = mod_jobs + hb_jobs

    print(f"Rendering {len(all_jobs)} Pandas Notes chunks via Chrome (4 workers)...")
    rendered = render_batch([j[2] for j in all_jobs], max_workers=4)

    for (title, _, _), (spdf, cnt) in zip(mod_jobs, rendered[:9]):
        if cnt != 1:
            print(f"WARNING: {title} rendered {cnt} pages (expected 1 page)!")

    merged_raw_p = os.path.join(TEMP_DIR, "_pd_merged_raw.pdf")
    merged = pymupdf.open()
    merged.new_page(width=595.28, height=841.89)

    sec_meta: list[tuple[str, str, int, int, str]] = []
    cur_p = 2
    for (title, prio, job_dict), (spdf, cnt) in zip(all_jobs, rendered):
        with pymupdf.open(spdf) as sd:
            merged.insert_pdf(sd)
        sec_meta.append((title, prio, cur_p, cnt, job_dict["ch_tag"]))
        cur_p += cnt

    tot_pages = len(merged)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    for pi in range(2, tot_pages + 1):
        pg = merged[pi - 1]
        r = pg.rect
        pg.draw_rect(pymupdf.Rect(0, r.height - 27.5, r.width, r.height), color=None, fill=(1, 1, 1), overlay=True)
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        tw_l = pymupdf.TextWriter(r)
        tw_l.append((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Data Handling Using Pandas  |  Rajkumar Sharma", font=f_reg, fontsize=7.8)
        tw_l.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)
        ptxt = f"Page {pi} of {tot_pages}"
        pw = f_bld.text_length(ptxt, fontsize=7.8)
        tw_r = pymupdf.TextWriter(r)
        tw_r.append((r.width - 32 - pw, r.height - 14), ptxt, font=f_bld, fontsize=7.8)
        tw_r.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.save(merged_raw_p, garbage=3, deflate=True)

    portal_titles = {
        "01.": "01. Module 1: Intro to Pandas & Structures",
        "02.": "02. Module 2: Series, Slicing & Alignment",
        "03.": "03. Module 3: DataFrame, loc/iloc & Attrs",
        "04.": "04. Module 4: Data I/O (CSV, Excel, JSON, SQL)",
        "05.": "05. Module 5: Data Cleaning & Type Casting",
        "06.": "06. Module 6: Filtering, Sorting, apply & map",
        "07.": "07. Module 7: GroupBy, agg & Pivot Tables",
        "08.": "08. Module 8: Merge, Concat, Join & Melt",
        "09.": "09. Module 9: Time Series & Matplotlib Plots",
    }
    subtopic_needles = {
        "01.": [("1.1 Structures & Pandas vs NumPy + SVG", "1.1 Intro to Pandas")],
        "02.": [("2.1 Series Creation, Attrs & Code Output", "2.1 Creating Series"),
                ("2.2 Vectorized Alignment NaN & Filter", "2.2 Series Vectorized")],
        "03.": [("3.1 loc[] vs iloc[] vs at/iat + Code", "3.1 Creating DataFrames"),
                ("3.2 Add, Delete, Rename & Index Mgmt", "3.2 Rows/Columns")],
        "04.": [("4.1 read_csv/to_csv, Excel, JSON & SQL", "4.1 Reading")],
        "05.": [("5.1 isna/dropna/fillna/duplicates/astype", "5.1 Missing Values")],
        "06.": [("6.1 Boolean (& | ~), sort, apply/map & counts", "6.1 Boolean Indexing")],
        "07.": [("7.1 groupby, agg, pivot_table & crosstab + SVG", "7.1 groupby")],
        "08.": [("8.1 concat, merge (4 Joins), join & melt", "8.1 Combining Datasets")],
        "09.": [("9.1 to_datetime, resample, rolling & Plots + SVG", "9.1 Time Series")],
    }

    toc_left: list[TocModule] = []
    toc_right: list[TocModule] = []
    bookmarks: list[list] = [[1, "BPSC TRE 4.0 Pandas & Matplotlib Portal (Table of Contents)", 1]]
    bookmarks.append([1, "Part A: Modules 01–09 (Core Pandas & Matplotlib Syllabus)", sec_meta[0][2]])

    for title, prio, p1, cnt, tag in sec_meta[:9]:
        prefix = title[:3]
        bookmarks.append([2, f"{title} (p.{p1})", p1])
        links = [TocLink(f"M{prefix[:2]}: Module Overview", p1, 0.0, False)]
        for s_lbl, needle in subtopic_needles.get(prefix, []):
            sp_p, sy = p1, 0.0
            for cand_p in range(p1, min(tot_pages + 1, p1 + cnt)):
                y_hit = _find_y(merged, cand_p, needle, fallback=-1.0)
                if y_hit >= 0:
                    sp_p, sy = cand_p, y_hit
                    break
            bookmarks.append([3, s_lbl, sp_p])
            links.append(TocLink(s_lbl, sp_p, sy, True))
        card = TocModule(title=portal_titles[prefix], parts_label=f"p.{p1}" if cnt == 1 else f"p.{p1}–{p1+cnt-1}", links=links)
        if int(prefix[:2]) <= 6:
            toc_left.append(card)
        else:
            toc_right.append(card)

    s10_p, s10_c = sec_meta[9][2], sec_meta[9][3]
    s11_p, s11_c = sec_meta[10][2], sec_meta[10][3]
    s12_p, s12_c = sec_meta[11][2], sec_meta[11][3]
    s13_p, s13_c = sec_meta[12][2], sec_meta[12][3]
    s14_p, s14_c = sec_meta[13][2], sec_meta[13][3]

    def _find_any(start_p, count, needle):
        for cp in range(start_p, min(tot_pages + 1, start_p + count)):
            yh = _find_y(merged, cp, needle, fallback=-1.0)
            if yh >= 0:
                return cp, yh
        return start_p, 0.0

    gb_p, gb_y = _find_any(s13_p, s13_c, "13.2 group b")
    gc_p, gc_y = _find_any(s13_p, s13_c, "13.3 group c")
    gd_p, gd_y = _find_any(s13_p, s13_c, "13.4 group d")
    mk2_p, mk2_y = _find_any(s14_p, s14_c, "14.2 bpsc tre")

    toc_right.append(TocModule(
        title="10–12. Reference, 36 Traces, PYQs & URLs",
        parts_label=f"p.{s10_p}–{s13_p-1}",
        links=[
            TocLink("10. Master Function Matrix & Traps", s10_p, 0.0, False),
            TocLink("11. 36 Output-Tracing Drills", s11_p, 0.0, True),
            TocLink("12. Verified PYQs, Sprint & Sources", s12_p, 0.0, True),
        ],
    ))
    toc_right.append(TocModule(
        title="13–14. 100 Topic MCQs & 2 Mock Tests",
        parts_label=f"p.{s13_p}–{tot_pages}",
        links=[
            TocLink("13. 100 Topic-Wise Solved MCQs", s13_p, 0.0, False),
            TocLink("↳ Group B–D (DF, Clean, GroupBy, Plot)", gb_p, gb_y, True),
            TocLink("14. Mock Test 01 (50 Qs + Key)", s14_p, 0.0, False),
            TocLink("↳ Mock Test 02 (50 Qs + Key)", mk2_p, mk2_y, True),
        ],
    ))

    bookmarks.extend([
        [1, f"Part B: Exam Prep — Reference, 36 Code Traces & PYQs (p.{s10_p})", s10_p],
        [2, f"10. Master Function Comparison & Exam Traps (p.{s10_p})", s10_p],
        [2, f"11. 36 Verified Code Output-Tracing Drills (p.{s11_p})", s11_p],
        [2, f"12. Verified PYQs, Last-Min Sprint & Sources (p.{s12_p})", s12_p],
        [1, f"Part C: 100 Topic-Wise Solved MCQs (p.{s13_p})", s13_p],
        [2, f"13.1 Group A: Intro & Series (p.{s13_p})", s13_p],
        [2, f"13.2 Group B: DataFrame & CSV I/O (p.{gb_p})", gb_p],
        [2, f"13.3 Group C: Cleaning & Manipulation (p.{gc_p})", gc_p],
        [2, f"13.4 Group D: GroupBy, Merge & Plots (p.{gd_p})", gd_p],
        [1, f"Part D: Full-Length Mock Tests 01 & 02 (p.{s14_p})", s14_p],
        [2, f"14.1 Mock Test 01 + Answer Key (p.{s14_p})", s14_p],
        [2, f"14.2 Mock Test 02 + Answer Key (p.{mk2_p})", mk2_p],
    ])
    merged.close()

    toc_p = os.path.join(TEMP_DIR, "_pd_portal_toc.pdf")
    spec = TocSpec(
        subject_tag="Pandas",
        priority_label="SUBJECT PRIORITY #10 • PANDAS",
        doc_title="Data Handling Using Pandas — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: 10 Modules, Code & Output, 36 Traces, PYQs, 100 MCQs & 2 Mocks",
        summary_title=f"Consolidated BPSC TRE 4.0 Pandas Resource (14 Chapters · {tot_pages - 1} Content Pages):",
        summary_body=(
            "Covers Series, DataFrame, loc/iloc/at/iat, CSV/Excel/JSON/SQL I/O, Cleaning (NaN/Duplicates/astype), "
            "Boolean Masks (& | ~), GroupBy, Merge/Concat/Melt, Time Series, Matplotlib Plots, 36 Code Traces & 200 MCQs."
        ),
        footer_subject="Data Handling Using Pandas",
        left_modules=toc_left,
        right_modules=toc_right,
        compact=True,
    )
    toc_pages = build_portal_toc_pdf(spec, total_pages=tot_pages, out_toc_pdf=toc_p, top_right_tag="CH 01 • MIMP")
    assert toc_pages == 1, f"Pandas Portal TOC wrapped to {toc_pages} pages!"

    out_notes = os.path.join(PANDAS_DIR, "Pandas_Notes.pdf")
    res = splice_portal_and_bookmarks(merged_raw_p, toc_p, bookmarks, out_pdf=out_notes)
    print(f"BUILT {out_notes}: {res}")


def _build_pandas_cheat() -> None:
    """Strictly 2 FULL A4 Pages Rapid-Revision Cheat Book covering Modules 1-10 + Code + MCQs."""
    c_card1 = code_io_card(
        "Series Alignment, loc vs iloc & Filter Snippet",
        "s1 = pd.Series([10, 20], index=['a','b']); s2 = pd.Series([5], index=['b'])\nprint((s1 + s2).to_dict())  # 'a': nan (float64!), 'b': 25.0\ndf = pd.DataFrame({'V':[10,20,30]}, index=['a','b','c'])\nprint(len(df.loc['a':'b']), len(df.iloc[0:1]))  # loc=2, iloc=1",
        "{'a': nan, 'b': 25.0}\n2 1"
    )
    c_card2 = code_io_card(
        "GroupBy, Merge & Time-Series / Plot Snippet",
        "df = pd.DataFrame({'G':['IT','IT','HR'], 'S':[80,None,60]})\nprint(df.groupby('G')['S'].count().to_dict())  # {'HR':1,'IT':1}\npd.merge(d1, d2, on='id', how='left')  # keeps all d1 keys\ndf['S'].plot(kind='hist', bins=5); plt.savefig('h.png')",
        "{'HR': 1, 'IT': 1}"
    )
    cheat_html = f"""
    <style>
      @page {{ size: A4; margin: 11mm 9.5mm 11mm 9.5mm; }}
      .banner {{ padding: 7.5px 12px; margin-bottom: 5px; }}
      .banner h1 {{ font-size: 14.5pt; }}
      .sec-card {{ padding: 4.5px 7.5px; margin-bottom: 4.5px; }}
      .sec-hdr {{ margin-bottom: 2.5px; padding-bottom: 1.8px; }}
      .sec-hdr h2 {{ font-size: 9.5pt; }}
      .svg-box {{ padding: 2px; margin: 3px 0; }}
      table {{ font-size: 7.2pt; margin: 2.5px 0; }}
      th, td {{ padding: 2.1px 4px; }}
      ul.pts li {{ margin-bottom: 1.2px; font-size: 7.45pt; line-height: 1.21; }}
      .code-pre, .out-pre {{ font-size: 7.15pt; line-height: 1.18; }}
    </style>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>1. Structures, Series &amp; DataFrame Basics (M1–M3)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>Series (`1D` homo) vs DF (`2D` hetero):</strong> `import pandas as pd`; dict keys &rarr; index (Series) / cols (DF).</li>
          <li><strong>Alignment {pb('PYQ')}:</strong> `s1 + s2` matches on Index labels &mdash; missing keys produce `NaN` &amp; float64 coercion!</li>
          <li><strong>`loc[]` vs `iloc[]` {pb('PYQ')}:</strong> `loc` labels are <strong>INCLUSIVE</strong>; `iloc` int pos is <strong>EXCLUSIVE</strong>; `at/iat` scalar only.</li>
          <li><strong>Attrs vs Methods:</strong> `shape` `(r,c)`, `size` (`r*c`), `ndim`; `head()/tail()` default `5`; `del` / `drop(col, axis=1, inplace=True)`.</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>2. File I/O, Cleaning &amp; Manipulation (M4–M6)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>I/O Functions:</strong> `read_csv(sep, header, usecols, nrows, skiprows, na_values)`; save via `to_csv(..., index=False)`!</li>
          <li><strong>Missing Data:</strong> `isna()/notna()`; `dropna(how='any'|'all', thresh=k)`; `fillna(mean)` / `ffill()` / `bfill()`.</li>
          <li><strong>Dupes &amp; Types:</strong> `drop_duplicates(subset, keep='first'|'last'|False)`; `astype()` (`fillna()` first!); `.str.strip()`.</li>
          <li><strong>Masks &amp; Sort {pb('PYQ')}:</strong> Use `&amp;`, `|`, `~` with `(...)` (no `and/or`); `sort_values()`; `Series.map()` vs `DF.apply()`.</li>
        </ul>
      </div>
    </div>
    {svg_pandas_structures_and_loc()}
    {c_card1}
    <div class='sec-card' style='margin-bottom:0'><div class='sec-hdr'><h2>3. Function Quick-Comparison Matrix (M3–M8 High Yield)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Method Pair</th><th>Key Difference for Quick Revision</th><th>Priority</th><th>Common Trap</th></tr>
        <tr><td><strong>`count()` vs `size()`</strong></td><td>`count()` skips `NaN`; `size()` &amp; `len(df)` count all rows</td><td>{pcluster()}</td><td>`mode()` returns Series (multi-modal ties!)</td></tr>
        <tr><td><strong>`merge()` vs `join()` vs `concat()`</strong></td><td>`merge` col (`inner` def); `join` index (`left` def); `concat` stack</td><td>{pcluster()}</td><td>Use `ignore_index=True` when stacking rows</td></tr>
        <tr><td><strong>`pivot()` vs `pivot_table()` vs `melt()`</strong></td><td>`pivot` unique keys only; `pivot_table` aggregates; `melt` Wide&rarr;Long</td><td>{pcluster()}</td><td>`pivot()` fails on duplicate keys -> use `pivot_table`</td></tr>
      </table>
    </div>
    <div style='page-break-before: always;'></div>
    {svg_groupby_and_joins()}
    {c_card2}
    <div class='sec-card'><div class='sec-hdr'><h2>4. GroupBy, Reshaping, Time Series &amp; Matplotlib Plotting (M7–M9)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Module / Topic</th><th>Exact Syntax &amp; Options</th><th>Priority</th><th>Output / Exam Note</th></tr>
        <tr><td><strong>GroupBy &amp; Crosstab</strong></td><td>`df.groupby(['D','R'])['S'].agg(['min','max'])` · `pd.crosstab(A, B)`</td><td>{pcluster()}</td><td>Multi-col groupby returns MultiIndex!</td></tr>
        <tr><td><strong>Date &amp; Rolling</strong></td><td>`pd.to_datetime()` · `resample('ME').sum()` · `rolling(3).mean()`</td><td>{pcluster()}</td><td>First `window-1` rolling slots are `NaN`!</td></tr>
        <tr><td><strong>Matplotlib Plots</strong></td><td>`plot()` (Line) · `bar()/barh()` (Cat) · `hist(bins=)` (Freq) · `boxplot()`</td><td>{pcluster()}</td><td>Call `plt.savefig()` BEFORE `plt.show()`!</td></tr>
      </table>
    </div>
    {svg_matplotlib_chart_guide()}
    <div class='sec-card' style='margin-bottom:0'><div class='sec-hdr'><h2>5. Top 6 Important BPSC TRE Pandas MCQs (Verified Rapid Drill)</h2> {pb('PYQ')}</div>
      <ol class='pts' style='font-size:7.35pt'>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Rows in `df.loc['a':'c']` vs `df.iloc[0:2]` (`['a','b','c','d']`)?</strong> &rarr; `3` vs `2` rows (`loc` inclusive, `iloc` exclusive).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Unmatched index addition `s1 + s2` gives?</strong> &rarr; `NaN` with dtype coerced to `float64`.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Default rows of `head()`, attribute for `(r, c)`, &amp; CSV index skip?</strong> &rarr; `5`, `df.shape`, `index=False`.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Logical operator inside `df[(c1) ___ (c2)]`?</strong> &rarr; `&amp;`, `|`, `~` (`and/or` raise `ValueError`).</li>
        <li><strong>What does `df.dropna(thresh=3)` keep?</strong> &rarr; Rows with at least `3` non-NaN entries.</li>
        <li><strong>Which Matplotlib chart bins continuous data into frequency intervals?</strong> &rarr; `plt.hist(x, bins=...)` (`boxplot` shows IQR &amp; outliers).</li>
      </ol>
    </div>"""

    out_cheat = os.path.join(PANDAS_DIR, "Pandas_Cheat.pdf")
    render_batch([{
        "out_pdf": out_cheat,
        "module_label": "COMPLETE PANDAS & MATPLOTLIB CHEAT BOOK (M1–M10)", "pill": "ALL 10 MODULES · MIMP",
        "ch_tag": "CH 01–10", "ch_prio": "MIMP",
        "doc_title": "BPSC TRE 4.0 Data Handling Using Pandas — Cheat Book",
        "subtitle": "Series, DataFrame, loc vs iloc, CSV I/O, Cleaning, Masks, GroupBy, Merge/Melt, Time Series, Plots & PYQs",
        "header_short": "BPSC TRE 4.0  |  Data Handling Using Pandas — Rapid Revision Cheat Book",
        "body_html": cheat_html,
    }], max_workers=1)

    with pymupdf.open(out_cheat) as dch:
        assert len(dch) == 2, f"Pandas_Cheat.pdf spilled to {len(dch)} pages (expected strictly 2 pages)!"
        f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
        _stamp_top_right(dch[0], f_bld, "CH 01–05", "MIMP")
        _stamp_top_right(dch[1], f_bld, "CH 06–10", "MIMP")
        dch.set_toc([
            [1, "1. Structures, Series, DataFrame loc/iloc, CSV I/O & Cleaning (M1–M6)", 1],
            [1, "2. GroupBy, Merge/Melt, Time Series, Matplotlib Plots & PYQs (M7–M10)", 2],
        ])
        tmp = out_cheat + ".tmp.pdf"
        dch.save(tmp, garbage=4, deflate=True)
    os.replace(tmp, out_cheat)
    with pymupdf.open(out_cheat) as dv:
        print(f"BUILT {out_cheat}: {len(dv)} pages, {os.path.getsize(out_cheat)/1048576:.2f} MB")


if __name__ == "__main__":
    _build_pandas_notes()
    _build_pandas_cheat()
    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print("Pandas build finished and TEMP_DIR cleaned.")
