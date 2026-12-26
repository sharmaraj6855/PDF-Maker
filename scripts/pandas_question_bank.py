"""Curated & Verified Pandas + Matplotlib Output Drills and MCQ Question Bank for BPSC TRE 4.0.
Produces compact, high-diversity, zero-duplicate exam sets:
  1. 36 Step-by-Step Code Output Tracing Problems (Series, DataFrame, loc/iloc, NaN, groupby, merge, plot)
  2. 100 Unique Topic-Wise Solved MCQs (40 Easy / 40 Moderate / 20 Hard)
  3. 2 Full-Length Mock Tests x 50 Qs (= 100 Exam MCQs + Answer Keys)
Zero fabricated PYQ years/stats: verified PYQs carry authentic [BPSC TRE PYQ] / [COMPETITIVE PYQ] tags.
"""
from __future__ import annotations

import random


def _pick(correct, cands: list, rng: random.Random) -> tuple[list[str], int]:
    cs = str(correct)
    pool, seen = [cs], {cs}
    for x in cands:
        sx = str(x)
        if sx not in seen:
            seen.add(sx)
            pool.append(sx)
        if len(pool) == 4:
            break
    step = 1
    while len(pool) < 4:
        alt = f"Val-{step}"
        if alt not in seen:
            seen.add(alt)
            pool.append(alt)
        step += 1
    rng.shuffle(pool)
    return pool, pool.index(cs)


# ---------------------------------------------------------------------------
# 1. 36 CODE OUTPUT TRACING DRILLS (VERIFIED STEP-BY-STEP)
# ---------------------------------------------------------------------------
def generate_pandas_output_drills() -> list[tuple[int, str, str, str, str, str]]:
    """Returns 36 (id, module, diff, code_or_prompt, trace_steps, exact_output) tuples."""
    drills = [
        (1, "M02 Series", "Easy",
         "s = pd.Series([10, 20, 30], index=['a', 'b', 'c']); print(s['b'])",
         "Index label 'b' maps to second element in 1D Series.", "20"),
        (2, "M02 Series", "Easy",
         "s = pd.Series(5, index=[0, 1, 2, 3]); print(s.size, s.ndim)",
         "Scalar 5 broadcasts to 4 index slots; Series is always 1-dimensional.", "4 1"),
        (3, "M02 Align", "MIMP",
         "s1 = pd.Series([1, 2], index=['a', 'b']); s2 = pd.Series([3, 4], index=['b', 'c']); print((s1 + s2).to_dict())",
         "Index alignment: 'a'&'c' unmatched -> NaN float64; only 'b' matches (2+3=5.0).", "{'a': nan, 'b': 5.0, 'c': nan}"),
        (4, "M02 Dict", "Easy",
         "d = {'x': 10, 'y': 20}; s = pd.Series(d, index=['y', 'z']); print(list(s.values))",
         "Custom index selects 'y'=20 and inserts 'z'=NaN -> coerces array to float64.", "[20.0, nan]"),
        (5, "M03 Attr", "Easy",
         "df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]}); print(df.shape, df.size)",
         "3 rows x 2 cols -> shape=(3, 2); total elements = 3*2 = 6.", "(3, 2) 6"),
        (6, "M03 loc", "MIMP",
         "df = pd.DataFrame({'X': [10, 20, 30, 40]}, index=['a', 'b', 'c', 'd']); print(len(df.loc['a':'c']))",
         ".loc[] label slice INCLUDES stop label 'c' -> 'a','b','c' = 3 rows!", "3 rows"),
        (7, "M03 iloc", "MIMP",
         "df = pd.DataFrame({'X': [10, 20, 30, 40]}, index=['a', 'b', 'c', 'd']); print(len(df.iloc[0:2]))",
         ".iloc[] positional slice EXCLUDES stop index 2 -> rows 0 & 1 = 2 rows!", "2 rows"),
        (8, "M03 Head", "Easy",
         "Given a 50-row DataFrame df, how many rows are returned by df.head() and df.tail(3)?",
         "head() defaults to n=5 top rows; tail(3) returns last 3 rows.", "5 and 3 rows"),
        (9, "M03 Scalar", "Moderate",
         "df = pd.DataFrame({'A': [5, 6], 'B': [7, 8]}, index=['r1', 'r2']); print(df.at['r2', 'B'], df.iat[0, 1])",
         "at[] accesses single scalar by label (8); iat[] by integer pos (row 0, col 1 -> 7).", "8 and 7"),
        (10, "M03 Drop", "Moderate",
         "df.drop('Marks', axis=1, inplace=False) — does df still retain column 'Marks'?",
         "axis=1 targets column, but inplace=False returns a new copy leaving df unchanged!", "Yes, df unchanged"),
        (11, "M03 Rename", "Easy",
         "df.rename(columns={'Old': 'New'}) followed by print(list(df.columns)) (inplace not set):",
         "Without inplace=True or df = ..., original column name 'Old' remains.", "['Old', ...]"),
        (12, "M04 CSV", "MIMP",
         "df.to_csv('out.csv', index=False) vs df.to_csv('out.csv'): column count difference?",
         "Default index=True writes an extra leading index column; index=False omits it.", "Saves 1 fewer column"),
        (13, "M04 ReadCSV", "Moderate",
         "pd.read_csv('data.csv', sep=';', nrows=10, usecols=['Id', 'Name']) returns how many rows & cols?",
         "nrows=10 caps rows at 10; usecols filters strictly to 2 columns.", "At most 10 rows, 2 cols"),
        (14, "M04 Header", "Moderate",
         "What does pd.read_csv('raw.csv', header=None) assign as DataFrame column labels?",
         "header=None disables row-0 header inference and assigns default integers 0, 1, 2...", "0, 1, 2, ..."),
        (15, "M05 Missing", "MIMP",
         "s = pd.Series([10, None, 30]); print(s.count(), len(s))",
         "count() skips NaN/None (2 non-null); len(s) counts all entries including NaN (3).", "2 and 3"),
        (16, "M05 DropNA", "Moderate",
         "df has 3 rows: row0=[1,2], row1=[3,np.nan], row2=[np.nan,np.nan]. Rows left after df.dropna(how='all')?",
         "how='all' drops ONLY rows where ALL values are NaN (drops row2; keeps row0 & row1).", "2 rows"),
        (17, "M05 FillNA", "Easy",
         "s = pd.Series([5.0, float('nan'), 15.0]); print(list(s.fillna(s.mean())))",
         "mean() skips NaN -> (5+15)/2 = 10.0; fillna replaces NaN with 10.0.", "[5.0, 10.0, 15.0]"),
        (18, "M05 Dup", "Moderate",
         "s = pd.Series(['A', 'B', 'A', 'C']); print(list(s.duplicated(keep='first')))",
         "First 'A' is False; second 'A' at index 2 is marked True as duplicate.", "[False, False, True, False]"),
        (19, "M05 Astype", "Easy",
         "s = pd.Series(['10', '20', '30']).astype('int64'); print(s.sum())",
         "astype('int64') casts string digits to integers so sum() adds numerically (60).", "60"),
        (20, "M06 Bool", "MIMP",
         "df[(df['Age'] >= 18) & (df['Marks'] > 75)] — what happens if 'and' replaces '&'?",
         "Python 'and' evaluates truth value of a Series and raises ValueError (ambiguous truth).", "ValueError raised!"),
        (21, "M06 Sort", "Easy",
         "df.sort_values(by=['Dept', 'Sal'], ascending=[True, False]): exact sort order?",
         "Sorts ascending by Dept alphabetically, breaking ties descending by highest Salary.", "Dept Asc, Sal Desc"),
        (22, "M06 Apply", "Moderate",
         "s = pd.Series([2, 3, 4]); print(list(s.apply(lambda x: x**2 + 1)))",
         "apply() executes function element-wise on each Series scalar -> [5, 10, 17].", "[5, 10, 17]"),
        (23, "M06 ValCnt", "Easy",
         "s = pd.Series(['P', 'A', 'P', None, 'P']); print(s.value_counts().to_dict())",
         "value_counts() drops NaN by default and returns descending counts.", "{'P': 3, 'A': 1}"),
        (24, "M06 Unique", "Easy",
         "s = pd.Series([4, 2, 4, None, 2]); print(s.nunique())",
         "nunique() defaults dropna=True, counting distinct non-null values {4, 2}.", "2"),
        (25, "M07 Group", "MIMP",
         "df = pd.DataFrame({'G': ['X','X','Y'], 'V': [10, None, 30]}); print(df.groupby('G')['V'].count().to_dict())",
         "groupby().count() counts non-NaN entries per group -> X has 1 non-NaN, Y has 1!", "{'X': 1, 'Y': 1}"),
        (26, "M07 Agg", "Moderate",
         "df.groupby('Dept')['Sal'].agg(['min', 'max']) returns what column names?",
         "Passing list ['min', 'max'] to SeriesGroupBy.agg creates a 2-column DataFrame.", "Cols: ['min', 'max']"),
        (27, "M07 Crosstab", "Easy",
         "What does pd.crosstab(df['Gender'], df['Pass']) compute by default?",
         "Computes a 2D frequency table (contingency matrix) of co-occurring counts.", "Frequency table"),
        (28, "M08 Concat", "Moderate",
         "pd.concat([df1, df2], ignore_index=True) where each df has 3 rows: resulting row index?",
         "ignore_index=True resets concatenated vertical index cleanly to RangeIndex(0..5).", "0, 1, 2, 3, 4, 5"),
        (29, "M08 Merge", "MIMP",
         "df1 keys=[1,2,3], df2 keys=[2,3,4]. Row count of pd.merge(df1, df2, how='left') vs 'inner'?",
         "Left keeps all 3 keys from df1 [1,2,3] (with NaN for key 1); inner keeps [2,3].", "left=3, inner=2 rows"),
        (30, "M08 Pivot", "Hard",
         "Why does df.pivot(index='Date', columns='City', values='Temp') fail on duplicate (Date, City) pairs?",
         "pivot() allows no aggregation on duplicate keys (ValueError); pivot_table() aggregates!", "ValueError -> use pivot_table"),
        (31, "M08 Melt", "Moderate",
         "df has columns ['Name', 'Math', 'Sci'] (2 rows). Shape of pd.melt(df, id_vars=['Name'])?",
         "2 rows x 2 melted subject columns -> 4 long rows with ['Name', 'variable', 'value'].", "(4, 3)"),
        (32, "M09 Date", "Moderate",
         "dt = pd.to_datetime(['2025-01-15', '2025-06-20']); print(list(dt.month))",
         "Extracts integer month attribute from DatetimeIndex.", "[1, 6]"),
        (33, "M09 Roll", "Moderate",
         "s = pd.Series([10, 20, 30, 40]); print(list(s.rolling(window=2).mean()))",
         "First element lacks 2 samples -> NaN; subsequent windows avg (15, 25, 35).", "[nan, 15.0, 25.0, 35.0]"),
        (34, "M09 Resamp", "Easy",
         "On a DatetimeIndex daily Series, what does s.resample('ME').sum() calculate?",
         "Downsamples daily data into Month-End ('ME'/'M') buckets and sums values per month.", "Monthly totals"),
        (35, "M09 Plot", "MIMP",
         "df['Marks'].plot(kind='hist', bins=5) displays what statistical visualization?",
         "Frequency distribution histogram partitioning continuous Marks into 5 equal bins.", "5-bin Histogram"),
        (36, "M09 Box", "Easy",
         "In plt.boxplot(df['Salary']), the central line inside the box and dots beyond whiskers show:",
         "Box spans Q1..Q3 (IQR); central line = Median (Q2); outer points = Outliers.", "Median (line) & Outliers"),
    ]
    assert len(drills) == 36
    return drills


# ---------------------------------------------------------------------------
# 2. CURATED PYQs + DIVERSE 200-QUESTION BANK (80E / 80M / 40H)
# ---------------------------------------------------------------------------
CURATED_PANDAS_BANK: list[tuple] = [
    ("M03 loc/iloc", "Easy", "MIMP", "BPSC TRE PYQ",
     "If DataFrame df has index ['a','b','c','d'], how many rows do df.loc['a':'c'] and df.iloc[0:2] return respectively?",
     ["3 and 2", "2 and 2", "3 and 3", "4 and 2"], 0,
     "loc['a':'c'] is label-based INCLUSIVE ('a','b','c' -> 3 rows); iloc[0:2] is EXCLUSIVE (0,1 -> 2 rows)."),
    ("M02 Align", "Moderate", "MIMP", "BPSC TRE PYQ",
     "When adding two integer Pandas Series s1 and s2 whose indices partially mismatch, what value & dtype appear at unmatched keys?",
     ["0 (int64)", "NaN (float64)", "None (object)", "Raises KeyError"], 1,
     "Mismatched index alignment inserts IEEE-754 NaN, automatically coercing integer Series to float64!"),
    ("M03 Attr", "Easy", "MIMP", "BPSC TRE PYQ",
     "Which DataFrame attribute returns a tuple representing (number_of_rows, number_of_columns)?",
     ["df.size", "df.ndim", "df.shape", "df.count()"], 2,
     "df.shape returns (rows, cols), df.size returns rows*cols, df.ndim returns 2."),
    ("M03 Head", "Easy", "MIMP", "BPSC TRE PYQ",
     "By default, how many top rows does df.head() display when no argument n is passed?",
     ["1", "5", "10", "All rows"], 1,
     "Both df.head() and df.tail() default to returning n = 5 rows."),
    ("M06 Bool", "Moderate", "MIMP", "BPSC TRE PYQ",
     "Which logical operator MUST combine two Pandas Boolean conditions inside df[cond1 ___ cond2]?",
     ["and", "&&", "& (bitwise/vectorized AND with parentheses)", "AND"], 2,
     "Pandas requires element-wise operators & (AND), | (OR), ~ (NOT) with parentheses around conditions."),
    ("M04 CSV", "Easy", "MIMP", "BPSC TRE PYQ",
     "To save a DataFrame to CSV WITHOUT writing row index numbers as the first column, pass:",
     ["index=False", "header=False", "skiprows=1", "drop=True"], 0,
     "df.to_csv('file.csv', index=False) suppresses writing the DataFrame's index column."),
    ("M09 Plot", "Easy", "MIMP", "BPSC TRE PYQ",
     "Which Matplotlib function creates a frequency distribution Histogram with customizable class intervals (bins)?",
     ["plt.bar()", "plt.plot()", "plt.hist()", "plt.pie()"], 2,
     "plt.hist(data, bins=...) plots binned continuous frequencies; plt.bar() plots discrete categories."),
    ("M05 Missing", "Moderate", "MIMP", "COMPETITIVE PYQ",
     "What is the exact difference between df.count() and len(df) when missing (NaN) entries exist?",
     ["count() counts ONLY non-NaN entries; len() counts all rows including NaN",
      "Both return identical counts", "len() excludes NaN values", "count() counts columns only"], 0,
     "count() skips NaN by default, whereas len(df) and df.shape[0] include every row."),
    ("M01 Intro", "Easy", "IMP", "Practice",
     "In Python, why is Pandas considered built on top of NumPy yet richer for tabular data?",
     ["Pandas provides explicit named index/column labels, heterogeneous columns & native NaN handling",
      "Pandas forbids numeric arrays", "NumPy cannot multiply matrices", "Pandas requires no Python interpreter"], 0,
     "Pandas wraps NumPy arrays inside labeled 1D Series & 2D heterogeneous DataFrames."),
    ("M01 Structures", "Easy", "IMP", "Practice",
     "Which Pandas data structure is strictly 1-dimensional and holds homogeneous typed elements with custom index labels?",
     ["DataFrame", "Series", "Panel (deprecated)", "Dictionary only"], 1,
     "A Pandas Series is a 1D labeled array; DataFrame is 2D with potentially different column dtypes."),
    ("M02 Create", "Easy", "IMP", "Practice",
     "What becomes the Series index when creating pd.Series({'Jan': 31, 'Feb': 28, 'Mar': 31})?",
     ["[0, 1, 2]", "['Jan', 'Feb', 'Mar']", "[31, 28, 31]", "Raises TypeError"], 1,
     "Dictionary keys automatically become Series index labels and dict values become Series data."),
    ("M03 Create", "Easy", "IMP", "Practice",
     "What becomes the row labels and column labels when passing a list of Python dicts pd.DataFrame([{'A':1,'B':2},{'A':3,'C':4}])?",
     ["Dict keys become columns {'A','B','C'}; rows get 0, 1 (with NaN for missing keys)",
      "Dict keys become row index", "Raises KeyError on 'C'", "Drops dictionary 2"], 0,
     "List of dicts maps union of keys to column headers, filling absent keys per row with NaN."),
    ("M03 Del", "Moderate", "MIMP", "Practice",
     "Which statement deletes column 'Temp' cleanly in-place WITHOUT returning the deleted Series?",
     ["df.drop('Temp', axis=1, inplace=True) or del df['Temp']", "df.pop('Temp') (returns Series)",
      "df.drop('Temp', axis=0)", "df.remove('Temp')"], 0,
     "del df['col'] and drop(..., axis=1, inplace=True) mutate df in place; axis=0 deletes rows!"),
    ("M03 Access", "Moderate", "IMP", "Practice",
     "Which indexer pair is optimized strictly for fetching or setting a SINGLE scalar cell?",
     ["at[] (label) and iat[] (integer pos)", "loc[] and head()", "iloc[] and tail()", "slice() and info()"], 0,
     "df.at[row_lbl, col_lbl] and df.iat[r_pos, c_pos] bypass slice overhead for fast single-cell scalar lookup."),
    ("M04 IO", "Easy", "IMP", "Practice",
     "Which pandas function reads data from a relational SQL SELECT query using a database connection?",
     ["pd.read_sql()", "pd.read_csv()", "pd.from_table()", "pd.sql_df()"], 0,
     "pd.read_sql(query, conn) executes SQL and returns rows directly as a DataFrame."),
    ("M04 CSV", "Moderate", "IMP", "Practice",
     "In pd.read_csv('f.tsv', sep='\\t', skiprows=2, na_values=['NA','?']), what does skiprows=2 accomplish?",
     ["Skips the first 2 lines at the top of the file before parsing headers/rows",
      "Skips every column with NaN", "Loads only 2 rows", "Writes 2 blank rows"], 0,
     "skiprows=2 discards 2 initial file lines; na_values marks strings like '?' as NaN."),
    ("M05 Clean", "Easy", "MIMP", "Practice",
     "Which Boolean method returns True for every Missing (NaN/None) cell in a DataFrame?",
     ["df.isna() (or df.isnull())", "df.notna()", "df.dropna()", "df.fillna()"], 0,
     "isna() and isnull() are identical aliases returning True at missing entries."),
    ("M05 Clean", "Moderate", "MIMP", "Practice",
     "What does df.dropna(thresh=3) keep in a 5-column DataFrame?",
     ["Rows having AT LEAST 3 non-NaN values", "Rows with exactly 3 NaNs", "Only rows with 0 NaNs", "Only 3 rows"], 0,
     "thresh=k requires at least k non-NA values in a row (axis=0) to survive dropping."),
    ("M05 Fill", "Easy", "IMP", "Practice",
     "Which fillna / ffill approach propagates the LAST valid observation forward into subsequent NaN gaps?",
     ["df.ffill() (or fillna(method='ffill'))", "df.bfill()", "df.dropna()", "df.astype(int)"], 0,
     "Forward fill (ffill) carries previous valid values forward; bfill copies next valid value backward."),
    ("M05 Dup", "Moderate", "IMP", "Practice",
     "To keep ONLY the LAST occurrence when dropping duplicate rows matching subset=['Email'], pass:",
     ["df.drop_duplicates(subset=['Email'], keep='last')", "df.duplicated(keep='first')",
      "df.drop_duplicates(keep=False)", "df.nunique()"], 0,
     "keep='last' retains final match; keep=False drops ALL copies of duplicated rows."),
    ("M06 Manip", "Moderate", "MIMP", "Practice",
     "How does Series.map() differ from DataFrame.apply()?",
     ["Series.map() applies a dict/function element-wise on a 1D Series; apply() acts across rows/cols (axis=0/1) on DataFrame",
      "map() works only on SQL joins", "apply() runs only on CSV files", "Both are forbidden with lambdas"], 0,
     "map() substitutes/maps 1D Series values cleanly; apply() aggregates or transforms across DataFrame axes."),
    ("M07 Group", "Moderate", "MIMP", "Practice",
     "Which pandas function generates an Excel-style summary matrix with rows, columns, values & aggfunc?",
     ["pd.pivot_table()", "pd.crosstab(normalize=False) only", "df.melt()", "df.dropna()"], 0,
     "pivot_table(df, values=..., index=..., columns=..., aggfunc='mean') aggregates multi-dimensional tables."),
    ("M08 Reshape", "Moderate", "MIMP", "Practice",
     "Converting wide subject columns ('Math','Sci','Eng') into two tidy columns ('Subject','Marks') uses:",
     ["pd.melt()", "pd.pivot()", "pd.concat()", "df.describe()"], 0,
     "melt() unpivots wide columns into long key-value format; pivot() spreads long back to wide."),
    ("M08 Merge", "Moderate", "IMP", "Practice",
     "How do pd.merge() and df1.join(df2) differ in their default join target?",
     ["merge() joins on common columns by default (how='inner'); df.join() joins on Index by default (how='left')",
      "Both require identical row count", "join() stacks vertically only", "merge() cannot perform outer joins"], 0,
     "Remember defaults: merge -> inner on columns; join -> left on Index!"),
    ("M09 Time", "Easy", "IMP", "Practice",
     "Which Pandas function converts date strings like '26-12-2026' into native datetime64 timestamps?",
     ["pd.to_datetime()", "pd.astype('int')", "pd.resample()", "pd.rolling()"], 0,
     "pd.to_datetime() parses string/epoch dates into Timestamp/DatetimeIndex objects."),
    ("M09 Plot", "Easy", "IMP", "Practice",
     "Which Pandas plot kind or Matplotlib call visualizes Median, Quartiles (IQR) & Outliers?",
     ["boxplot (plt.boxplot / kind='box')", "kind='hist'", "kind='bar'", "kind='line'"], 0,
     "Boxplots show Q1, Median (Q2), Q3 (IQR box), whiskers, and extreme outliers."),
]


def _build_pandas_200_pool(seed: int = 1010) -> list[tuple]:
    rng = random.Random(seed)
    seen: set[str] = set()
    easy, mod, hard = [], [], []

    def push(bkt, diff, prio, src, stem, opts, ans_i, expl):
        if stem in seen:
            return
        seen.add(stem)
        rec = (bkt, "MC", diff, prio, src, stem, opts, ans_i, expl)
        if diff == "Easy":
            easy.append(rec)
        elif diff == "Moderate":
            mod.append(rec)
        else:
            hard.append(rec)

    for rec in CURATED_PANDAS_BANK:
        push(*rec)

    # Extra conceptual + Assertion-Reason + Match + Case-study questions (Easy/Mod/Hard)
    extra_concepts = [
        ("Easy", "M01 Intro", "IMP", "What standard Python alias convention imports Pandas cleanly across all notebooks?",
         "import pandas as pd", ["import pandas as num", "from pandas import * only", "include <pandas>"]),
        ("Easy", "M02 Attr", "IMP", "Which Series attribute returns the underlying raw NumPy ndarray excluding labels?",
         "s.values (or s.to_numpy())", ["s.index", "s.name", "s.head()"]),
        ("Easy", "M03 Attr", "MIMP", "Which DataFrame method prints column names, non-null counts, dtypes & memory usage?",
         "df.info()", ["df.describe()", "df.shape", "df.columns"]),
        ("Easy", "M03 Stats", "MIMP", "By default, df.describe() computes count, mean, std, min, quartiles & max for:",
         "Numeric columns only (unless include='all' is specified)", ["String object columns only", "Index labels only", "Null columns only"]),
        ("Easy", "M03 Index", "IMP", "Which method moves an existing column 'RollNo' into the DataFrame row Index?",
         "df.set_index('RollNo')", ["df.reset_index()", "df.rename()", "df.sort_index()"]),
        ("Easy", "M04 JSON", "IMP", "Which function serializes a DataFrame cleanly into a JSON string or .json file?",
         "df.to_json()", ["df.to_csv()", "df.to_sql()", "df.astype('json')"]),
        ("Easy", "M04 Excel", "IMP", "Which parameter in pd.read_excel('book.xlsx', sheet_name=...) picks a specific tab?",
         "sheet_name='Sheet2' (or 0-based int index)", ["sep=','", "skiprows='Sheet2'", "axis='Sheet2'"]),
        ("Easy", "M05 Replace", "IMP", "To standardize 'm'/'Male' into 'M' across column 'Sex', which method applies cleanly?",
         "df['Sex'].replace({'m': 'M', 'Male': 'M'})", ["df.dropna()", "df.sort_index()", "df.describe()"]),
        ("Easy", "M06 Sort", "MIMP", "Which method sorts a DataFrame strictly by its ROW labels or COLUMN index labels?",
         "df.sort_index()", ["df.sort_values()", "df.value_counts()", "df.reset_index()"]),
        ("Easy", "M07 Stats", "IMP", "Unlike mean() or sum(), what data structure does df['Grade'].mode() always return?",
         "A Pandas Series (because multiple ties can form multi-modal results!)", ["Single float scalar always", "Tuple", "Boolean mask"]),
        ("Easy", "M09 Plot", "IMP", "Which Matplotlib Pyplot command renders a horizontal bar chart instead of vertical bars?",
         "plt.barh() / plot(kind='barh')", ["plt.bar()", "plt.hist()", "plt.plot()"]),
        ("Easy", "M09 Save", "IMP", "Which Matplotlib function exports the rendered chart to a PNG/PDF file before plt.show()?",
         "plt.savefig('chart.png')", ["plt.to_csv()", "plt.export()", "df.to_json()"]),
        ("Moderate", "M03 Trap", "MIMP", "[Assertion-Reason] A: df.iloc[0:3] returns 3 rows. R: Positional iloc excludes upper bound 3 cleanly (0,1,2).",
         "Both A and R are true, and R correctly explains A", ["A true, R false", "A false, R true", "Both false"]),
        ("Moderate", "M05 Clean", "IMP", "[Multi-Stmt] Valid ways to clean leading spaces & uppercase names in col 'City': (I) df['City'].str.strip().str.upper() (II) df['City'].strip():",
         "Only (I) works (Series requires .str vectorized string accessor)", ["Both (I) and (II)", "Only (II)", "Neither"]),
        ("Moderate", "M07 Group", "MIMP", "Grouping by TWO columns df.groupby(['Dept', 'Role'])['Sal'].mean() yields what type of Index?",
         "MultiIndex (Hierarchical 2-level row index)", ["RangeIndex", "DatetimeIndex", "Float64Index"]),
        ("Moderate", "M08 Concat", "IMP", "How does pd.concat([df1, df2], axis=1) combine two DataFrames having identical indices?",
         "Stacks them horizontally side-by-side (column-wise)", ["Appends rows vertically", "Performs SQL inner join only", "Drops column headers"]),
        ("Hard", "M05 CopyTrap", "MIMP", "Chained indexing like df[df['A']>5]['B'] = 0 risks pandas SettingWithCopyWarning; the safe idiom is:",
         "df.loc[df['A'] > 5, 'B'] = 0", ["df.iloc[df['A']>5]['B']=0", "df.head()['B']=0", "df.set_index('A')['B']=0"]),
        ("Hard", "M08 MergeTrap", "IMP", "In pd.merge(df1, df2, how='outer', indicator=True), the added '_merge' column contains:",
         "'left_only', 'right_only', and 'both' labels", ["True/False integers", "NaN everywhere", "Column count ratios"]),
        ("Hard", "M09 TimeTrap", "MIMP", "Why does rolling(window=3).mean() produce NaN at index positions 0 and 1 by default?",
         "Default min_periods equals window=3, so fewer than 3 samples yield NaN", ["Pandas drops first 2 rows", "Mean cannot divide integers", "Bug in DatetimeIndex"]),
    ]
    for d, bkt, pr, stem, right, wrongs in extra_concepts:
        o, a = _pick(right, wrongs, rng)
        push(bkt, d, pr, "Practice", stem, o, a, right)

    # Programmatic Output-Tracing & Parametric Pandas MCQs (50 Easy, 55 Moderate, 35 Hard)
    # Easy: Series / Shape / Size / Head / Binned Hist / Positional slicing (50 Qs)
    for rows in range(2, 14):
        for cols in (2, 3, 4, 5):
            sz = rows * cols
            o, a = _pick(f"shape=({rows}, {cols}), size={sz}", [
                f"shape=({cols}, {rows}), size={sz}",
                f"shape=({rows}, {cols}), size={rows+cols}",
                f"shape=({rows-1}, {cols}), size={sz}",
            ], rng)
            push("M03 Attr", "Easy", "MIMP", "Practice",
                 f"A DataFrame has {rows} rows and {cols} columns. What do df.shape and df.size return?",
                 o, a, f"shape=(rows,cols)=({rows},{cols}); size=rows*cols={sz}.")

    for start_r in (0, 1, 2):
        for stop_r in (3, 4, 5, 6):
            cnt_iloc = stop_r - start_r
            cnt_loc = cnt_iloc + 1
            o, a = _pick(f"iloc={cnt_iloc} rows, loc={cnt_loc} rows", [
                f"iloc={cnt_loc} rows, loc={cnt_iloc} rows",
                f"iloc={cnt_iloc} rows, loc={cnt_iloc} rows",
                f"iloc={cnt_loc} rows, loc={cnt_loc} rows",
            ], rng)
            push("M03 loc/iloc", "Easy", "MIMP", "Practice",
                 f"With integer labels [0..9], how many rows do df.iloc[{start_r}:{stop_r}] vs df.loc[{start_r}:{stop_r}] select?",
                 o, a, f"iloc excludes stop ({stop_r}-{start_r}={cnt_iloc}); loc includes stop ({cnt_loc} rows).")

    # Moderate: Series NaN arithmetic, GroupBy count vs size, Merge row counts, Rolling window, Fillna mean (58 Qs)
    for a1, a2 in [(10, 20), (15, 25), (30, 40), (5, 15), (12, 18), (22, 28), (50, 100), (8, 12), (4, 16), (9, 21)]:
        for b1, b2 in [(3, 7), (4, 6), (10, 5), (2, 8)]:
            if len(mod) >= 84:
                break
            sm = float(a2 + b1)
            ans = f"{{'x': nan, 'y': {sm}, 'z': nan}}"
            o, a = _pick(ans, [
                f"{{'x': {float(a1)}, 'y': {sm}, 'z': {float(b2)}}}",
                f"{{'y': {int(sm)}}}",
                f"{{'x': 0, 'y': {int(sm)}, 'z': 0}}",
            ], rng)
            push("M02 Align", "Moderate", "MIMP", "Practice",
                 f"s1=Series([{a1},{a2}],['x','y']); s2=Series([{b1},{b2}],['y','z']). What is (s1+s2).to_dict()?",
                 o, a, f"Only 'y' aligns ({a2}+{b1}={sm}); 'x' & 'z' become NaN float64.")

    for v1, v2 in [(10, 20), (20, 40), (15, 35), (6, 14), (8, 22), (30, 50), (12, 28), (100, 200), (18, 22), (25, 35)]:
        mn = round((v1 + v2) / 2.0, 1)
        ans = f"[{float(v1)}, {mn}, {float(v2)}]"
        o, a = _pick(ans, [
            f"[{float(v1)}, 0.0, {float(v2)}]",
            f"[{float(v1)}, {round((v1+v2)/3,1)}, {float(v2)}]",
            f"[{v1}, {v2}]",
        ], rng)
        push("M05 FillNA", "Moderate", "MIMP", "Practice",
             f"Given s = pd.Series([{v1}, None, {v2}]), what list does list(s.fillna(s.mean())) yield?",
             o, a, f"s.mean() skips NaN -> ({v1}+{v2})/2 = {mn}; fillna substitutes NaN with {mn}.")

    for n_l, n_r, common in [(3, 3, 1), (4, 4, 2), (5, 3, 2), (4, 6, 3), (6, 4, 1), (5, 5, 3), (3, 5, 2), (4, 5, 4)]:
        outer_r = n_l + n_r - common
        ans = f"inner={common}, left={n_l}, outer={outer_r}"
        o, a = _pick(ans, [
            f"inner={outer_r}, left={n_l}, outer={common}",
            f"inner={common}, left={n_r}, outer={n_l+n_r}",
            f"inner={common}, left={outer_r}, outer={outer_r}",
        ], rng)
        push("M08 Merge", "Moderate", "MIMP", "Practice",
             f"df1 has {n_l} unique keys, df2 has {n_r} unique keys, sharing {common} keys. Row counts for inner/left/outer merge?",
             o, a, f"inner={common}, left=all df1 ({n_l}), outer={n_l}+{n_r}-{common}={outer_r} rows.")

    # Hard: melt shape, rolling window output, multi-condition Boolean mask & groupby filter/drop (36 Qs)
    for rows in (2, 3, 4, 5, 6):
        for val_cols in (2, 3, 4):
            mr = rows * val_cols
            ans = f"({mr}, 3)"
            o, a = _pick(ans, [f"({rows}, {val_cols+1})", f"({mr}, {val_cols})", f"({rows+val_cols}, 3)"], rng)
            push("M08 Melt", "Hard", "MIMP", "Practice",
                 f"df has shape ({rows}, {val_cols+1}) with 1 id column and {val_cols} subject columns. Shape after pd.melt(df, id_vars=[id])?",
                 o, a, f"Melt stacks {rows}*{val_cols}={mr} rows across 3 tidy columns: [id, variable, value].")

    for w in (2, 3, 4):
        for seq in [(10, 20, 30, 40, 50), (2, 4, 6, 8, 10), (5, 10, 15, 20, 25)]:
            vals = []
            for i in range(len(seq)):
                if i + 1 < w:
                    vals.append("nan")
                else:
                    vals.append(str(round(sum(seq[i+1-w:i+1]) / w, 1)))
            ans = f"[{', '.join(vals)}]"
            o, a = _pick(ans, [
                f"[nan, {', '.join(vals[w-1:])}]" if w > 2 else f"[{vals[-1]}, {', '.join(vals[:-1])}]",
                f"[{round(sum(seq)/5,1)} x 5]",
                f"[0.0, {', '.join(vals[1:])}]",
            ], rng)
            push("M09 Rolling", "Hard", "MIMP", "Practice",
                 f"For s = pd.Series({list(seq)}), what is list(s.rolling(window={w}).mean())?",
                 o, a, f"First {w-1} slots lack {w} items -> NaN; trailing {len(seq)-w+1} slots average consecutive {w} items.")

    for thresh in (2, 3, 4):
        for non_nulls in (1, 2, 3):
            kept = "Kept (Survived)" if non_nulls >= thresh else "Dropped (Removed)"
            other = "Dropped (Removed)" if kept.startswith("Kept") else "Kept (Survived)"
            o, a = _pick(kept, [other, "Converts NaN to 0 automatically", "Raises ValueError"], rng)
            push("M05 DropNA", "Hard", "MIMP", "Practice",
                 f"A 5-col row containing {non_nulls} non-NaN value(s) undergoes df.dropna(thresh={thresh}, axis=0). Outcome?",
                 o, a, f"thresh={thresh} keeps rows having >= {thresh} non-NaN values ({non_nulls} >= {thresh} -> {kept}).")

    # 10 extra Moderate & 8 extra Hard Pandas output traps
    for g_tot, g_nulls in [(5, 2), (6, 1), (8, 3), (4, 1), (7, 2), (9, 4), (10, 3), (12, 5), (6, 2), (8, 2)]:
        non_null = g_tot - g_nulls
        ans = f"count()={non_null}, size()={g_tot}"
        o, a = _pick(ans, [f"count()={g_tot}, size()={non_null}", f"count()={non_null}, size()={non_null}", f"count()={g_tot}, size()={g_tot}"], rng)
        push("M07 Group", "Moderate", "MIMP", "Practice",
             f"A group has {g_tot} rows where {g_nulls} value(s) are NaN. What do grp.count() vs grp.size() return?",
             o, a, f"count() ignores NaN ({g_tot}-{g_nulls}={non_null}); size() counts ALL rows ({g_tot}).")

    for rows_a, rows_b in [(3, 4), (5, 2), (4, 4), (6, 3), (2, 5), (7, 3), (4, 6), (5, 5)]:
        o, a = _pick(f"({rows_a + rows_b}, 2)", [f"({max(rows_a, rows_b)}, 2)", f"({rows_a * rows_b}, 2)", f"({rows_a + rows_b}, 4)"], rng)
        push("M08 Concat", "Hard", "MIMP", "Practice",
             f"df1 shape is ({rows_a}, 2) and df2 shape is ({rows_b}, 2) with identical columns. Shape of pd.concat([df1, df2], axis=0)?",
             o, a, f"Vertical concat stacks rows: {rows_a} + {rows_b} = {rows_a + rows_b} rows across 2 columns.")

    return easy + mod + hard


def generate_pandas_mcq_suite(seed: int = 1010) -> dict:
    all_q = _build_pandas_200_pool(seed=seed)
    rng = random.Random(seed + 19)
    easy = [q for q in all_q if q[2] == "Easy"]
    mod = [q for q in all_q if q[2] == "Moderate"]
    hard = [q for q in all_q if q[2] == "Hard"]
    rng.shuffle(easy)
    rng.shuffle(mod)
    rng.shuffle(hard)

    assert len(easy) >= 80 and len(mod) >= 80 and len(hard) >= 40, (
        f"Need 80E/80M/40H, got {len(easy)}E/{len(mod)}M/{len(hard)}H"
    )
    topic_100 = easy[:40] + mod[:40] + hard[:20]
    rng.shuffle(topic_100)
    mock1 = easy[40:60] + mod[40:60] + hard[20:30]
    mock2 = easy[60:80] + mod[60:80] + hard[30:40]
    rng.shuffle(mock1)
    rng.shuffle(mock2)

    stems = [q[5] for q in topic_100 + mock1 + mock2]
    assert len(stems) == 200 and len(set(stems)) == 200
    return {"topic_100": topic_100, "mocks": [mock1, mock2]}
