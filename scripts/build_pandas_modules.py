"""
Builds Modules 01-09 for BPSC TRE 4.0 Data Handling Using Pandas & Matplotlib (1 full A4 page each):
Covers 100% of every syllabus topic with:
  - Simple beginner-friendly definitions & real-life examples
  - Syntax + verified Python/Pandas side-by-side Code & Output cards
  - Cambria vector SVGs (Series/DF/loc-iloc, GroupBy/Merge, Matplotlib Chart Guide)
  - Centered comparison tables with MIMP / IMP / PYQ priority badges
"""
from __future__ import annotations

import os
from pandas_notes_engine import (
    TEMP_DIR,
    code_io_card,
    pbadge as pb,
    pcluster,
    syn_badge,
)
from pandas_svgs import (
    svg_groupby_and_joins,
    svg_matplotlib_chart_guide,
    svg_pandas_structures_and_loc,
)


def build_pandas_module_jobs() -> list[tuple[str, str, dict]]:
    os.makedirs(TEMP_DIR, exist_ok=True)
    jobs: list[tuple[str, str, dict]] = []

    # =========================================================================
    # MODULE 01: INTRODUCTION TO PANDAS
    # =========================================================================
    m1_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>1.1 Intro to Pandas, Features, Installation &amp; Data Structures</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Definition:</strong> <strong>Pandas</strong> (<em>Panel Data</em>, created by Wes McKinney) is Python's premier open-source library for fast, labeled data cleaning, analysis &amp; CSV/SQL tabular processing built atop NumPy. BPSC TRE Part III weightage: <strong>~4/80 Qs</strong> &amp; STET ~3 Marks.</div>
      <div class='anl-box'><strong>Real-Life Example &amp; Setup:</strong> Think of NumPy as raw numbered grid cells in a calculator, whereas Pandas adds named Excel column headers (`Name, Marks`) and student Roll Numbers as Index! Install via <code>pip install pandas</code> and import idiomatically as <code>import pandas as pd</code>.</div>
      {svg_pandas_structures_and_loc()}
      <table>
        <tr><th>Feature</th><th>NumPy (ndarray)</th><th>Pandas (Series / DataFrame)</th><th>Priority</th></tr>
        <tr><td><strong>Data Homogeneity &amp; Labels</strong></td><td>Strictly homogeneous dtype; integer indices only</td><td>Heterogeneous table columns; <strong>Explicit custom Index labels</strong></td><td>{pcluster()}</td></tr>
        <tr><td><strong>Missing Data &amp; I/O</strong></td><td>Weak string/NaN handling; binary `.npy` focus</td><td>Built-in `NaN/isna/dropna/fillna` + CSV/Excel/SQL/JSON I/O</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Primary Structures</strong></td><td>1D/2D/nD arrays (`ndarray`)</td><td><strong>Series (1D labeled)</strong> &amp; <strong>DataFrame (2D mutable table)</strong></td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Exam Tip (Module 1):</strong> Classic Pandas `Panel` (3D) was deprecated/removed — modern Pandas relies on <strong>1D Series</strong> &amp; <strong>2D DataFrame</strong> (with MultiIndex for higher dimensions). Every DataFrame column is a 1D Series!</div>
    </div>"""
    jobs.append(("01. Introduction to Pandas, Installation & NumPy vs Pandas", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m01.pdf"),
        "module_label": "MODULE 01 · INTRODUCTION TO PANDAS", "pill": "SERIES & DATAFRAME · MIMP",
        "ch_tag": "CH 01", "ch_prio": "MIMP",
        "doc_title": "01. Introduction to Pandas & Data Structures",
        "subtitle": "Pandas Features, Applications, pip install / import pandas as pd, Pandas vs NumPy & Data Structures",
        "body_html": m1_html,
    }))

    # =========================================================================
    # MODULE 02: PANDAS SERIES
    # =========================================================================
    m2_code = code_io_card(
        "Series Creation, Slicing & NaN Index Alignment (PYQ!)",
        "import pandas as pd\ns1 = pd.Series([10, 20], index=['a', 'b'])\ns2 = pd.Series({'b': 5, 'c': 8})\nprint(s1['b'], s1[['a','b']].tolist())\nprint((s1 + s2).to_dict())\nprint(s1[s1 > 12].to_dict())",
        "20 [10, 20]\n{'a': nan, 'b': 25.0, 'c': nan}\n{'b': 20}"
    )
    m2_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>2.1 Creating Series (Lists, Dicts, ndarrays, Scalar), Attributes &amp; Indexing</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>1D Labeled Vector:</strong> `pd.Series(data, index=..., dtype=...)` stores values with explicit labels. Creation: (1) <strong>List/ndarray</strong> -> auto RangeIndex `0..n-1`; (2) <strong>Python Dict</strong> -> keys automatically become index labels; (3) <strong>Scalar</strong> -> broadcasts value across every passed index label!</div>
      {m2_code}
      <table>
        <tr><th>Series Attribute / Op</th><th>Return Meaning &amp; Exam Fact</th><th>Priority</th></tr>
        <tr><td>`s.index` / `s.values`</td><td>Returns Index object / underlying 1D NumPy ndarray</td><td>{pcluster()}</td></tr>
        <tr><td>`s.dtype` / `s.shape` / `s.size` / `s.ndim`</td><td>Element type / `(n,)` tuple / total count / always `1` (`s.empty` checks zero-len)</td><td>{pcluster()}</td></tr>
        <tr><td>`s.head(n)` / `s.tail(n)` / `s.count()`</td><td>Top/Bottom `n` items (default `5`); `count()` skips `NaN` vs `len(s)`!</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>2.2 Series Vectorized Arithmetic, Alignment Traps &amp; Boolean Filtering</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='ex-box'><strong>Arithmetic &amp; Filtering:</strong> Arithmetic ops (`s1 + s2`, `s * 2`) align values strictly by matching <strong>Index labels</strong> (NOT position!). Any unmatched label yields <strong>`NaN`</strong> and converts integer Series cleanly to <strong>`float64`</strong>! Workaround: `s1.add(s2, fill_value=0)`. Filtering `s[s &gt; 15]` returns matched labels+values cleanly.</div>
      <div class='trap-box'><strong>BPSC PYQ Trap:</strong> Slicing a Series by explicit string label `s['a':'c']` is <strong>INCLUSIVE</strong> (`a, b, c`), whereas integer position slicing `s[0:2]` is <strong>EXCLUSIVE</strong> (`0, 1`)!</div>
    </div>"""
    jobs.append(("02. Pandas Series: Creation, Indexing, Attributes & Arithmetic", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m02.pdf"),
        "module_label": "MODULE 02 · PANDAS SERIES", "pill": "ALIGNMENT · SLICING · MIMP",
        "ch_tag": "CH 02", "ch_prio": "MIMP",
        "doc_title": "02. Pandas Series, Attributes & Vectorized Arithmetic",
        "subtitle": "Series from Lists/Dicts/Arrays, Slicing, Attributes, Index Alignment NaN Coercion & Filtering",
        "body_html": m2_html,
    }))

    # =========================================================================
    # MODULE 03: PANDAS DATAFRAME
    # =========================================================================
    m3_code = code_io_card(
        "DataFrame Indexing: loc[] vs iloc[] & Add/Drop Columns",
        "df = pd.DataFrame({'Name':['Asha','Benu','Chetan'],\n  'Marks':[85,92,78]}, index=['p','q','r'])\ndf['Pass'] = df['Marks'] >= 80\nprint(df.shape, len(df.loc['p':'q']), len(df.iloc[0:2]))\nprint(df.at['q','Marks'], df.iat[2,1])\ndf2 = df.rename(columns={'Marks':'Score'}).drop('Pass', axis=1)",
        "(3, 3) 2 2\n92 78"
    )
    m3_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>3.1 Creating DataFrames, Inspection &amp; Core Attributes</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>2D Heterogeneous Table:</strong> Built from Dict of Lists/Series, List of Dicts (`union of keys = columns`, missing filled with `NaN`), or 2D ndarrays. Inspect quickly via `df.head()` (top 5), `df.tail()` (bottom 5), `df.info()` (non-null counts &amp; dtypes), and `df.describe()` (numeric summary stats).</div>
      {m3_code}
      <table>
        <tr><th>Method / Indexer</th><th>Access Basis &amp; Slice Bound Rule {pb('PYQ')}</th><th>Speed / Usage</th><th>Priority</th></tr>
        <tr><td><strong>`df.loc[row, col]`</strong></td><td>Explicit Labels · <strong>Stop Label INCLUSIVE</strong> (`'p':'q'` gives 2!)</td><td>General label subset &amp; assign</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`df.iloc[r_i, c_i]`</strong></td><td>0-Based Integer Pos · <strong>Stop Pos EXCLUSIVE</strong> (`0:2` gives 2!)</td><td>Positional slicing</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`df.at` / `df.iat`</strong></td><td>Single Scalar by Label (`at`) or Integer Pos (`iat`)</td><td>Fastest 1-cell scalar read/write</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>3.2 Rows/Columns Add, Delete, Rename &amp; Index Management</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <ul class='pts' style='font-size:7.9pt'>
        <li><strong>Attributes:</strong> `df.shape` (`(rows, cols)`), `df.size` (`rows*cols`), `df.ndim` (`2`), `df.columns`, `df.index`, `df.dtypes`, `df.T` (transpose).</li>
        <li><strong>Add / Delete:</strong> Add col via `df['New'] = ...` or row via `df.loc['s'] = [...]`. Delete col via `del df['col']`, `df.pop('col')` (returns popped Series), or `df.drop('col', axis=1, inplace=True)` (`axis=0` drops rows!).</li>
        <li><strong>Rename &amp; Index:</strong> `df.rename(columns={{'Old':'New'}}, index={{...}})` · `df.set_index('Id')` promotes column to Index; `df.reset_index(drop=False)` restores integer `0..n-1` index.</li>
      </ul>
    </div>"""
    jobs.append(("03. Pandas DataFrame: loc, iloc, at, iat, Attributes & Mutation", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m03.pdf"),
        "module_label": "MODULE 03 · PANDAS DATAFRAME", "pill": "MOST TESTED · LOC/ILOC",
        "ch_tag": "CH 03", "ch_prio": "MIMP",
        "doc_title": "03. Pandas DataFrame, Indexing & Management",
        "subtitle": "Creation, head/tail/info/describe, loc/iloc/at/iat, Add/Drop/Rename & set_index/reset_index",
        "body_html": m3_html,
    }))

    # =========================================================================
    # MODULE 04: DATA INPUT AND OUTPUT (CSV, EXCEL, JSON, SQL)
    # =========================================================================
    m4_code = code_io_card(
        "CSV, Excel, JSON & SQL Read/Write Patterns",
        "df = pd.read_csv('students.csv', sep=',', header=0,\n     usecols=['Roll', 'Name', 'Marks'], nrows=50,\n     skiprows=1, na_values=['NA', '?'])\ndf.to_csv('clean.csv', index=False, header=True)\ndf.to_json('clean.json', orient='records')",
        "Loads <=50 rows of 3 cols replacing '?' with NaN;\nWrites CSV cleanly WITHOUT leading 0..N index column!"
    )
    m4_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>4.1 Reading &amp; Writing CSV, Excel, JSON &amp; SQL Integrations</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>External I/O Ecosystem:</strong> Pandas reads and writes flat files (`CSV, TSV, JSON`), spreadsheets (`Excel .xlsx` via `openpyxl`), and relational DB tables (`SQLite/MySQL/PostgreSQL` via `sqlite3` or `SQLAlchemy`) into DataFrames with 1-line calls.</div>
      {m4_code}
      <table>
        <tr><th>Format / Function</th><th>Key Syntax &amp; Critical Exam Options</th><th>Priority</th></tr>
        <tr><td><strong>CSV (`read_csv / to_csv`)</strong></td><td>`sep=','` (or `'\\t'`), `header=None` (assigns `0,1..` cols), `names=[...]`, `index=False` on save!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Excel (`read_excel / to_excel`)</strong></td><td>`sheet_name='Sheet2'` (or `0` / `None` dict), `index=False` when exporting `.xlsx`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>JSON (`read_json / to_json`)</strong></td><td>`orient='records' | 'columns' | 'split'`, `lines=True` for NDJSON streams</td><td>{pcluster()}</td></tr>
        <tr><td><strong>SQL (`read_sql / to_sql`)</strong></td><td>`pd.read_sql('SELECT * FROM emp', conn)` · `df.to_sql('emp', engine, if_exists='replace')`</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Important Exam Traps (Module 4):</strong> Forgetting `index=False` in `df.to_csv()` adds an unwanted `"Unnamed: 0"` column when re-imported! Passing `header=None` prevents row 0 from becoming column names, assigning integer headers `0, 1, 2...`.</div>
    </div>"""
    jobs.append(("04. Data Input & Output: CSV, Excel, JSON & SQL Integration", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m04.pdf"),
        "module_label": "MODULE 04 · DATA INPUT & OUTPUT", "pill": "READ_CSV · TO_CSV · SQL",
        "ch_tag": "CH 04", "ch_prio": "MIMP",
        "doc_title": "04. Data Input & Output (CSV, Excel, JSON & SQL)",
        "subtitle": "read_csv/to_csv Parameters, Headers/Delimiters, Excel Sheets, JSON Orientations & read_sql",
        "body_html": m4_html,
    }))

    # =========================================================================
    # MODULE 05: DATA CLEANING (MISSING VALUES, DUPLICATES & DTYPES)
    # =========================================================================
    m5_code = code_io_card(
        "Missing NaN Handling, Duplicates & Type Conversion",
        "df = pd.DataFrame({'Id':[1,1,2], 'Val':['10', None, '30']})\nprint(df['Val'].isna().tolist())\ndf['Val'] = df['Val'].astype(float).fillna(20.0)\ndf_clean = df.drop_duplicates(subset=['Id'], keep='first')\nprint(df_clean.shape, df_clean['Val'].tolist())",
        "[False, True, False]\n(2, 2) [10.0, 30.0]"
    )
    m5_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>5.1 Missing Values (`NaN`): `isna()`, `notna()`, `dropna()` &amp; `fillna()`</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Missing Data in Pandas:</strong> `NaN` (IEEE-754 floating missing marker) or `None`. Note: never check `x == np.nan` (`False` always!) — use `df.isna()` (alias `isnull()`) and `df.notna()`.</div>
      {m5_code}
      <table>
        <tr><th>Cleaning Function</th><th>Exact Behavior &amp; Crucial Parameters</th><th>Priority</th></tr>
        <tr><td><strong>`df.dropna()`</strong></td><td>`axis=0` (rows) / `1` (cols); `how='any'` (default) vs `'all'`; `thresh=k` keeps `&gt;=k` non-NA; `subset=[...]`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`df.fillna()`</strong></td><td>Replace `NaN` with scalar `0`, col mean `df['C'].mean()`, or `df.ffill()` / `df.bfill()`!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`duplicated / drop_duplicates`</strong></td><td>`duplicated()` returns Bool mask; `drop_duplicates(keep='first'|'last'|False, subset=[...])`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`replace() / astype() / .str`</strong></td><td>`replace({{'m':'M'}})` fixes inconsistent labels; `astype('int64')` casts dtype; `.str.strip().str.lower()`!</td><td>{pcluster()}</td></tr>
      </table>
      <div class='trap-box'><strong>Common Traps:</strong> `astype(int)` crashes with `IntCastingNaNError` if column still has `NaN` — always `fillna()` FIRST! All cleaning calls return NEW copies unless `inplace=True` or reassigned (`df = ...`).</div>
    </div>"""
    jobs.append(("05. Data Cleaning: Missing Values (NaN), Duplicates & Data Types", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m05.pdf"),
        "module_label": "MODULE 05 · DATA CLEANING", "pill": "DROPNA · FILLNA · ASTYPE",
        "ch_tag": "CH 05", "ch_prio": "MIMP",
        "doc_title": "05. Data Cleaning, Missing Values & Type Casting",
        "subtitle": "isna/notna, dropna(how/thresh), fillna(ffill/bfill), duplicated, drop_duplicates, replace & astype",
        "body_html": m5_html,
    }))

    # =========================================================================
    # MODULE 06: DATA MANIPULATION (FILTERING, SORTING, APPLY & MAP)
    # =========================================================================
    m6_code = code_io_card(
        "Boolean Masks (& | ~), sort_values, apply, map & value_counts",
        "df = pd.DataFrame({'City':['NY','LA','NY'], 'Sal':[90,60,80]})\nmask = (df['City'] == 'NY') & (df['Sal'] > 82)\ndf['Bonus'] = df['Sal'].apply(lambda x: x * 0.1)\ndf['Code']  = df['City'].map({'NY': 1, 'LA': 2})\nprint(df[mask]['City'].tolist(), df['City'].value_counts().to_dict())",
        "['NY'] {'NY': 2, 'LA': 1}"
    )
    m6_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>6.1 Boolean Indexing, Sorting (`sort_values / sort_index`) &amp; Unique Counts</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Boolean &amp; Conditional Selection {pb('PYQ')}:</strong> Filter rows via `df[cond]`. Combine multiple masks strictly with bitwise-vectorized <strong>`&amp;` (AND), `|` (OR), `~` (NOT)</strong> wrapped in parentheses `(...)` — Python keywords `and/or/not` raise `ValueError`!</div>
      {m6_code}
      <table>
        <tr><th>Method</th><th>Target Scope &amp; Exam Fact</th><th>Priority</th></tr>
        <tr><td><strong>`df.sort_values(by, ascending)`</strong></td><td>Sorts by 1 or list of column values (`ascending=[True, False]`, `na_position='last'`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`df.sort_index(axis=0)`</strong></td><td>Sorts rows (`axis=0`) or column headers (`axis=1`) lexicographically</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`apply()` vs `map()`</strong></td><td>`Series.map()` substitutes dict/fn per 1D item; `DF.apply(fn, axis=0|1)` runs across cols/rows!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`value_counts() / unique() / nunique()`</strong></td><td>`value_counts()` sorted freq descending (`drops NaN`); `unique()` ndarray; `nunique()` count!</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Safe Conditional Assignment:</strong> Use `df.loc[df['Sal'] &gt;= 80, 'Grade'] = 'A'` instead of chained `df[df['Sal']&gt;=80]['Grade']='A'` to avoid `SettingWithCopyWarning`!</div>
    </div>"""
    jobs.append(("06. Data Manipulation: Boolean Indexing, Sorting, apply, map & Counts", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m06.pdf"),
        "module_label": "MODULE 06 · DATA MANIPULATION", "pill": "MASKS · SORT · APPLY/MAP",
        "ch_tag": "CH 06", "ch_prio": "MIMP",
        "doc_title": "06. Data Manipulation, Sorting & Vector Transformations",
        "subtitle": "Boolean Indexing (& | ~), sort_values, sort_index, apply vs map, value_counts & unique/nunique",
        "body_html": m6_html,
    }))

    # =========================================================================
    # MODULE 07: DATA AGGREGATION & GROUPING
    # =========================================================================
    m7_code = code_io_card(
        "groupby Split-Apply-Combine, Multi-Agg, Pivot Table & Crosstab",
        "df = pd.DataFrame({'Dept':['IT','IT','HR'], 'Sal':[80,100,60]})\nprint(df.groupby('Dept')['Sal'].agg(['min','max','mean']).to_dict())\npv = pd.pivot_table(df, values='Sal', index='Dept', aggfunc='sum')\nprint(pv['Sal'].to_dict())",
        "{'min': {'HR': 60, 'IT': 80}, 'max': {'HR': 60, 'IT': 100}, 'mean': {'HR': 60.0, 'IT': 90.0}}\n{'HR': 60, 'IT': 180}"
    )
    m7_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>7.1 `groupby()`, Summary Statistics, `agg()`, Pivot Tables &amp; Crosstab</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Split-Apply-Combine:</strong> `df.groupby(key)` splits rows into independent groups, applies aggregation (`sum, mean, median, mode, min, max, count, std, var`), and combines summaries neatly. Passing `['Dept', 'Role']` builds a hierarchical MultiIndex!</div>
      {svg_groupby_and_joins()}
      {m7_code}
      <table>
        <tr><th>Function / Metric</th><th>Key Mathematical / Exam Distinction</th><th>Priority</th></tr>
        <tr><td><strong>`count()` vs `size()`</strong></td><td>`groupby.count()` skips `NaN` values per col; `size()` returns total group length including `NaN`!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`agg()` &amp; `std/var`</strong></td><td>`agg({{'Sal':['mean','max'], 'Age':'min'}})` applies mixed functions; `std/var` use `ddof=1` sample!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`pivot_table()` vs `crosstab()`</strong></td><td>`pivot_table` summarizes numeric DataFrames (`aggfunc='mean'`); `crosstab(A, B)` builds 2D frequency tables!</td><td>{pcluster()}</td></tr>
      </table>
    </div>"""
    jobs.append(("07. Data Aggregation & Grouping: groupby, agg, pivot_table & crosstab", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m07.pdf"),
        "module_label": "MODULE 07 · AGGREGATION & GROUPBY", "pill": "GROUPBY · PIVOT_TABLE",
        "ch_tag": "CH 07", "ch_prio": "MIMP",
        "doc_title": "07. Data Aggregation, GroupBy & Cross Tabulation",
        "subtitle": "Split-Apply-Combine, sum/mean/median/mode/std/var, multi-column groupby, agg(), pivot_table & crosstab",
        "body_html": m7_html,
    }))

    # =========================================================================
    # MODULE 08: COMBINING & RESHAPING DATA
    # =========================================================================
    m8_code = code_io_card(
        "concat, merge Joins & Wide-to-Long melt / pivot",
        "d1 = pd.DataFrame({'id':[1,2], 'Name':['A','B']})\nd2 = pd.DataFrame({'id':[2,3], 'Marks':[90,85]})\nprint(len(pd.merge(d1,d2,on='id',how='inner')), len(pd.merge(d1,d2,on='id',how='outer')))\nw = pd.DataFrame({'Name':['A'], 'Math':[90], 'Sci':[95]})\nprint(pd.melt(w, id_vars=['Name'], var_name='Sub', value_name='Score').shape)",
        "1 3\n(2, 3)"
    )
    m8_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>8.1 Combining Datasets: `concat()`, `merge()` (4 Joins) &amp; `join()`</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Combining DataFrames:</strong> Use <strong>`pd.concat([df1, df2], axis=0|1, ignore_index=True)`</strong> to glue tables stack-wise (rows `axis=0`) or side-by-side (`axis=1`), and <strong>`pd.merge()` / `df.join()`</strong> for relational SQL-style key matching!</div>
      {m8_code}
      <table>
        <tr><th>Method / Parameter</th><th>Exact Behavior &amp; Defaults</th><th>Priority</th></tr>
        <tr><td><strong>`pd.merge(how=...)`</strong></td><td>Joins on matching columns (`left_on/right_on`); `how`: `'inner'` (default), `'left'`, `'right'`, `'outer'`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`df1.join(df2)`</strong></td><td>Shortcut joining strictly on <strong>Index labels</strong> by default (`how='left'`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`pivot()` vs `pivot_table()`</strong></td><td><strong>`pivot()`</strong> reshapes long&rarr;wide with unique keys ONLY (`ValueError` on dupes!); `pivot_table` aggregates dupes</td><td>{pcluster()}</td></tr>
        <tr><td><strong>`pd.melt()` &amp; `stack/unstack`</strong></td><td><strong>`melt(id_vars=...)`</strong> unpivots Wide columns into Long `[id, variable, value]` tidy format!</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Quick Memory Rule (Module 8):</strong> `melt()` shrinks column count &amp; grows rows (Wide &rarr; Long); `pivot()` spreads unique keys into columns (Long &rarr; Wide)! Always watch duplicate index resets (`ignore_index=True`) in `concat()`.</div>
    </div>"""
    jobs.append(("08. Combining & Reshaping Data: concat, merge, join, pivot & melt", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m08.pdf"),
        "module_label": "MODULE 08 · COMBINING & RESHAPING", "pill": "MERGE · CONCAT · MELT",
        "ch_tag": "CH 08", "ch_prio": "MIMP",
        "doc_title": "08. Combining, Joining & Reshaping DataFrames",
        "subtitle": "pd.concat(), pd.merge() (inner/outer/left/right), join(), pivot() vs pivot_table() & melt()",
        "body_html": m8_html,
    }))

    # =========================================================================
    # MODULE 09: TIME SERIES & MATPLOTLIB VISUALIZATION
    # =========================================================================
    m9_code = code_io_card(
        "Datetime Parsing, Resampling, Rolling & Matplotlib Plotting",
        "import pandas as pd; import matplotlib.pyplot as plt\ndf = pd.DataFrame({'dt':['2025-01-01','2025-01-02','2025-02-01'], 'v':[10,20,30]})\ndf['dt'] = pd.to_datetime(df['dt']); df = df.set_index('dt')\nprint(df.resample('ME')['v'].sum().tolist(), df['v'].rolling(2).mean().tolist())\n# df['v'].plot(kind='line', title='Sales'); plt.savefig('out.png')",
        "[30, 30] [nan, 15.0, 25.0]"
    )
    m9_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>9.1 Time Series (`to_datetime`, `resample`, `rolling`) &amp; Matplotlib Plots</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Time Series &amp; Visualization:</strong> `pd.to_datetime()` converts strings to nanosecond `datetime64` enabling `.dt.year/.month` accessors, `DatetimeIndex` slicing (`df.loc['2025-01']`), time-bucket <strong>`resample()`</strong> (frequency conversion), and moving-window <strong>`rolling(window=k).mean()`</strong>!</div>
      {svg_matplotlib_chart_guide()}
      {m9_code}
      <table>
        <tr><th>Plot Type &amp; Command</th><th>Matplotlib / Pandas Call &amp; Purpose</th><th>Priority</th></tr>
        <tr><td><strong>Line Chart (`kind='line'`)</strong></td><td>`plt.plot(x, y)` / `df.plot()` — continuous time-series trends (`xlabel, ylabel, title, legend`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Bar Chart (`kind='bar'/'barh'`)</strong></td><td>`plt.bar(cats, vals)` — discrete categorical value comparisons (`barh` horizontal)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Histogram (`kind='hist'`)</strong> {pb('PYQ')}</td><td>`plt.hist(data, bins=5)` — continuous frequency distribution grouped into class intervals</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Box Plot (`kind='box'`)</strong></td><td>`plt.boxplot(data)` — displays `Q1..Q3` (IQR box), Median (`Q2` line), whiskers &amp; Outliers</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Exam Trap:</strong> `plt.savefig('fig.png')` MUST execute <em>before</em> `plt.show()` (calling `show()` clears the figure canvas!). In `rolling(window=k)`, the first `k - 1` rows always evaluate to `NaN`!</div>
    </div>"""
    jobs.append(("09. Time Series (to_datetime, resample, rolling) & Matplotlib Plots", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "pd_m09.pdf"),
        "module_label": "MODULE 09 · TIME SERIES & PLOTTING", "pill": "DATETIME · HIST · BOXPLOT",
        "ch_tag": "CH 09", "ch_prio": "MIMP",
        "doc_title": "09. Time Series Operations & Matplotlib Visualization",
        "subtitle": "to_datetime(), Date Indexing, resample(), rolling(), Line, Bar, Histogram & Boxplot Charts",
        "body_html": m9_html,
    }))

    return jobs
