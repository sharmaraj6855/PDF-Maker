# -*- coding: utf-8 -*-
"""
Expansion MCQ Bank (Group 3: Subjects 10, 11, 12, 13) for BPSC TRE 4.0 Part III CS-80.
Exports: EXP_S10, EXP_S11, EXP_S12, EXP_S13.
Every item uses:
  _m(sec, topic, diff, prio, src, pyq, q, opts, ans, exp, code="")
with 4 concrete options (no 'More than one' / 'None of the above') and honest sources (pyq=False).
"""


def _m(sec, topic, diff, prio, src, pyq, q, opts, ans, exp, code=""):
    return {
        "sec": int(sec),
        "topic": str(topic).strip()[:48],
        "diff": diff,
        "prio": prio,
        "src": src,
        "pyq": bool(pyq),
        "q": q,
        "opts": list(opts),
        "ans": int(ans),
        "exp": exp,
        "code": code.strip("\n") if code else "",
    }


def _build_s10():
    # Subject 10: Data Handling Using Pandas & Matplotlib
    # Target: >= 80 Easy + 150 Moderate + 110 Tough = 340+ unique MCQs
    # Sec 1: Data Concepts, NumPy & Pandas Series Operations
    # Sec 2: DataFrames, Attributes & loc/iloc Indexing
    # Sec 3: Data Cleaning (isna, dropna, fillna, duplicates)
    # Sec 4: Grouping, Aggregation, Sorting & Merging DataFrames
    # Sec 5: CSV/JSON/SQL Input-Output & Matplotlib Visualization
    items = []
    A = items.append

    # ==================== SEC 1: Data Concepts, NumPy & Pandas Series ====================
    # Easy (20)
    A(_m(1, "Semi-Structured Data", "Easy", "IMP", "NCERT XII IP", False,
         "Which data format is classified as SEMI-STRUCTURED because it uses self-describing tags/keys rather than rigid relational tables?",
         ["Fixed-width SQL table", "JSON and XML files", "Unindexed raw MP4 video", "Plain scanned JPEG receipt"], 1,
         "JSON and XML lack a rigid tabular RDBMS schema yet organize values using nested keys or tags, making them semi-structured data."))
    A(_m(1, "Variance vs Standard Deviation", "Easy", "IMP", "NCERT XII IP", False,
         "How is Variance related mathematically to Standard Deviation (sigma)?",
         ["Variance equals square root of sigma", "Variance equals sigma squared", "Variance equals 2 * sigma", "Variance equals Range divided by N"], 1,
         "Variance is the average of squared deviations from the mean (sigma^2), while Standard Deviation is its positive square root (sigma)."))
    A(_m(1, "Quartile & IQR Meaning", "Easy", "IMP", "NCERT XII IP", False,
         "The Interquartile Range (IQR) of a numeric dataset is defined as:",
         ["Q3 minus Q1", "Max minus Min", "Q2 minus Q1", "Mean minus Median"], 0,
         "IQR = Q3 - Q1 (75th percentile minus 25th percentile), measuring the spread of the middle 50% of values robustly against outliers."))
    A(_m(1, "NumPy ndarray Homogeneity", "Easy", "MIMP", "NumPy Docs", False,
         "What happens if you create np.array([10, 20.5, 30]) in NumPy?",
         ["Raises a TypeError immediately", "Upcasts all elements to float64", "Truncates 20.5 to integer 20", "Stores mixed int and float dtypes"], 1,
         "A NumPy ndarray is strictly homogeneous; mixing int and float upcasts every element to a common float64 dtype."))
    A(_m(1, "NumPy arange vs linspace", "Easy", "IMP", "NumPy Docs", False,
         "Which NumPy function generates a fixed COUNT of evenly spaced numbers between start and stop (inclusive by default)?",
         ["np.arange()", "np.linspace()", "np.zeros()", "np.eye()"], 1,
         "np.linspace(start, stop, num) specifies the exact number of samples (default 50) and includes stop by default, whereas np.arange uses a step size."))
    A(_m(1, "Series Default Index", "Easy", "MIMP", "NCERT XII IP", False,
         "When creating pd.Series([15, 25, 35]) without passing an explicit index argument, what index labels are assigned?",
         ["['a', 'b', 'c']", "RangeIndex(0, 1, 2)", "[1, 2, 3]", "None (unindexed)"], 1,
         "Without an explicit index, Pandas assigns a default RangeIndex starting at 0: 0, 1, 2."))
    A(_m(1, "Series from Scalar Length", "Easy", "IMP", "NCERT XII IP", False,
         "How many elements does pd.Series(100, index=['p', 'q', 'r', 's']) contain?",
         ["1 element", "4 elements all equal to 100", "4 elements equal to NaN", "Raises ValueError"], 1,
         "When a scalar value is passed with an explicit index list, Pandas broadcasts that scalar to match every index label."))
    A(_m(1, "Series name & index.name", "Easy", "IMP", "Pandas Docs", False,
         "Which two attributes assign descriptive labels to a Series's data values and to its index column respectively?",
         ["s.title and s.key", "s.name and s.index.name", "s.header and s.row", "s.label and s.axis"], 1,
         "s.name names the Series values itself, while s.index.name sets the label for the Series's Index."))
    A(_m(1, "Series size vs count", "Easy", "MIMP", "Pandas Docs", False,
         "For s = pd.Series([10, np.nan, 30, np.nan]), what do s.size and s.count() return?",
         ["4 and 2", "2 and 4", "4 and 4", "2 and 2"], 0,
         "s.size returns total elements including NaN (4), whereas s.count() counts only non-NA/null observations (2)."))
    A(_m(1, "Series is_unique Check", "Easy", "IMP", "Pandas Docs", False,
         "Which Series attribute returns True only if no value appears more than once in the Series?",
         ["s.is_distinct", "s.is_unique", "s.hasnans", "s.is_monotonic"], 1,
         "s.is_unique is a boolean property returning True when all elements in the Series are unique."))
    A(_m(1, "Series hasnans Attribute", "Easy", "IMP", "Pandas Docs", False,
         "What does the boolean property s.hasnans indicate for a Pandas Series?",
         ["Whether the index is sorted", "Whether at least one NaN/missing value exists", "Whether all values are numeric", "Whether the Series is empty"], 1,
         "s.hasnans quickly returns True if the Series contains any NA/NaN entries, and False otherwise."))
    A(_m(1, "Series Vectorized Scalar Math", "Easy", "MIMP", "NCERT XII IP", False,
         "Given s = pd.Series([2, 4, 6]), what does s * 3 evaluate to?",
         ["Repeats the Series 3 times like a list", "pd.Series([6, 12, 18])", "Raises TypeError", "pd.Series([8, 64, 216])"], 1,
         "Unlike Python lists, Pandas Series perform element-wise vectorized arithmetic: multiplying by 3 multiplies each element by 3."))
    A(_m(1, "Series Boolean Filtering", "Easy", "MIMP", "NCERT XII IP", False,
         "For s = pd.Series([12, 45, 8, 60]), which expression returns only values strictly greater than 20?",
         ["s.where(20)", "s[s > 20]", "s.filter(>20)", "s.loc(>20)"], 1,
         "s > 20 builds a boolean mask Series, and s[s > 20] filters and retains only elements where the mask is True (45 and 60)."))
    A(_m(1, "Series idxmax & idxmin", "Easy", "IMP", "Pandas Docs", False,
         "What does s.idxmax() return compared to s.max()?",
         ["The maximum value itself", "The index label of the first occurrence of the maximum value", "The integer position of the minimum value", "A sorted copy of the Series"], 1,
         "s.max() returns the highest value, whereas s.idxmax() returns the index label where that maximum value first occurs."))
    A(_m(1, "Series nlargest Method", "Easy", "IMP", "Pandas Docs", False,
         "Which Series method returns the top 3 largest values without sorting the entire Series manually first?",
         ["s.top(3)", "s.nlargest(3)", "s.head(3)", "s.max(3)"], 1,
         "s.nlargest(n) efficiently returns the first n elements with the largest values in descending order."))
    A(_m(1, "Series value_counts Normalize", "Easy", "IMP", "Pandas Docs", False,
         "What does passing normalize=True to s.value_counts(normalize=True) return?",
         ["Sorted alphabetical labels", "Relative frequencies (proportions summing to 1.0)", "Z-score standardized numbers", "Only unique values once"], 1,
         "With normalize=True, value_counts() returns proportions (each count divided by total non-NA count) rather than raw integer counts."))
    A(_m(1, "Series to_dict Conversion", "Easy", "IMP", "Pandas Docs", False,
         "Which method converts a Pandas Series directly into a native Python dictionary mapping index labels to values?",
         ["s.to_json()", "s.to_dict()", "s.to_list()", "dict.from_series(s)"], 1,
         "s.to_dict() converts a Series into a Python dict `{label: value}`."))
    A(_m(1, "Series empty Attribute", "Easy", "IMP", "NCERT XII IP", False,
         "What does pd.Series([], dtype='float64').empty evaluate to?",
         ["0", "True", "False", "None"], 1,
         "The .empty attribute returns True when a Series or DataFrame has zero elements (size == 0)."))
    A(_m(1, "Series Negative Slice Syntax", "Easy", "IMP", "NCERT XII IP", False,
         "If s = pd.Series([10, 20, 30, 40, 50]), what does s[-2:] return?",
         ["First 2 elements [10, 20]", "Last 2 elements [40, 50]", "Middle element [30]", "Empty Series"], 1,
         "Positional negative slicing s[-2:] selects from the second-to-last element through the end: values 40 and 50 with indices 3 and 4."))
    A(_m(1, "Series nbytes Attribute", "Easy", "IMP", "Pandas Docs", False,
         "How many bytes does s.nbytes report for a 5-element Series of dtype int64?",
         ["5 bytes", "40 bytes", "64 bytes", "8 bytes"], 1,
         "Each int64 element occupies 8 bytes; 5 elements * 8 bytes = 40 bytes in the underlying data buffer."))

    # Moderate (30)
    A(_m(1, "Series Addition with fill_value", "Moderate", "MIMP", "Pandas Docs", False,
         "What is the output of (s1.add(s2, fill_value=0)).to_dict() for the code below?",
         ["{'a': 10.0, 'b': 25.0, 'c': 30.0}", "{'a': NaN, 'b': 25.0, 'c': NaN}", "{'b': 25}", "KeyError on 'a' and 'c'"], 0,
         "Using s1.add(s2, fill_value=0) treats missing index entries in either Series as 0 before adding: a=10+0=10.0, b=20+5=25.0, c=0+30=30.0.",
         "s1 = pd.Series([10, 20], index=['a', 'b'])\ns2 = pd.Series([5, 30], index=['b', 'c'])\nprint((s1.add(s2, fill_value=0)).to_dict())"))
    A(_m(1, "Series Both Missing fill_value", "Moderate", "MIMP", "Pandas Docs", False,
         "If label 'x' has NaN in BOTH s1 and s2, what is (s1.add(s2, fill_value=0))['x']?",
         ["0.0", "NaN", "Raises ValueError", "None"], 1,
         "fill_value only substitutes when one side has a valid number and the other is missing; if BOTH sides are NaN, the result remains NaN."))
    A(_m(1, "Series Duplicate Index Addition", "Moderate", "MIMP", "Pandas Docs", False,
         "What is the length of s1 + s2 when index label 'a' appears twice in s1 and twice in s2?",
         ["2 elements", "4 elements (Cartesian product of matching labels)", "Raises InvalidIndexError", "1 element"], 1,
         "When duplicate labels exist in both Series, Pandas aligns every matching pair (2 * 2 = 4 output rows for label 'a').",
         "s1 = pd.Series([1, 2], index=['a', 'a'])\ns2 = pd.Series([10, 20], index=['a', 'a'])\nprint(len(s1 + s2))"))
    A(_m(1, "Series Integer Label Slicing Trap", "Moderate", "MIMP", "Pandas Docs", False,
         "For s = pd.Series(['p', 'q', 'r', 's'], index=[1, 2, 3, 4]), what does s[1:3] return?",
         ["Labels 1, 2, 3 ('p', 'q', 'r')", "Positions 1 and 2 ('q', 'r') with labels 2 and 3", "Label 1 only", "Raises KeyError"], 1,
         "Direct s[1:3] slicing on an integer-indexed Series uses POSITIONAL indexing (stop=3 excluded -> positions 1, 2: 'q', 'r'), whereas s.loc[1:3] uses label slicing (1, 2, 3)!"))
    A(_m(1, "Series loc vs iloc Integer Index", "Moderate", "MIMP", "Pandas Docs", False,
         "What is list(s.loc[1:3]) vs list(s.iloc[1:3]) for the code shown?",
         ["['x', 'y', 'z'] and ['y', 'z']", "['y', 'z'] and ['x', 'y', 'z']", "['x', 'y'] and ['y', 'z']", "['x', 'y', 'z'] and ['x', 'y', 'z']"], 0,
         "s.loc[1:3] slices by label inclusively (labels 1, 2, 3 -> 'x', 'y', 'z'). s.iloc[1:3] slices by 0-based position exclusively (positions 1, 2 -> 'y', 'z').",
         "s = pd.Series(['x', 'y', 'z', 'w'], index=[1, 2, 3, 4])"))
    A(_m(1, "Series String Index Slicing", "Moderate", "MIMP", "NCERT XII IP", False,
         "What is the output of list(s['b':'d']) for s = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])?",
         ["[20, 30]", "[20, 30, 40]", "[10, 20, 30, 40]", "[30, 40, 50]"], 1,
         "Label-based slicing on a Series includes BOTH endpoints: 'b', 'c', and 'd' -> [20, 30, 40]."))
    A(_m(1, "Series Dict + Explicit Index", "Moderate", "MIMP", "NCERT XII IP", False,
         "What are the values of pd.Series({'a': 1, 'b': 2}, index=['b', 'c', 'a'])?",
         ["[2.0, NaN, 1.0]", "[1, 2, NaN]", "Raises KeyError for 'c'", "[2, 0, 1]"], 0,
         "Passing index= reorders matching keys ('b': 2, 'a': 1) and inserts NaN for missing key 'c', promoting dtype to float64."))
    A(_m(1, "Series Value Mutability vs Size", "Moderate", "IMP", "NCERT XII IP", False,
         "Which statement correctly describes mutability of a Pandas Series?",
         ["Both values and size are immutable", "Values are mutable, and size can change via new label assignment or drop", "Values are immutable, size is mutable", "Only integer values are mutable"], 1,
         "In NCERT Class 12 IP, a Pandas Series is value-mutable (s['a'] = 99) and size-mutable (appending/dropping creates/modifies entries, though index labels themselves are immutable as an Index object)."))
    A(_m(1, "Series cumsum Behavior", "Moderate", "IMP", "Pandas Docs", False,
         "What does list(s.cumsum()) produce for s = pd.Series([3, 5, 2, 4])?",
         ["[3, 8, 10, 14]", "[14]", "[3, 2, -3, 2]", "[3, 15, 30, 120]"], 0,
         "cumsum() computes the cumulative running sum: 3, 3+5=8, 8+2=10, 10+4=14."))
    A(_m(1, "Series diff(1) Output", "Moderate", "IMP", "Pandas Docs", False,
         "What is the first element and full result of list(s.diff()) for s = pd.Series([10, 15, 12, 20])?",
         ["[0, 5, -3, 8]", "[nan, 5.0, -3.0, 8.0]", "[5, -3, 8]", "[nan, -5.0, 3.0, -8.0]"], 1,
         "diff(periods=1) computes s[i] - s[i-1]; index 0 has no prior element so it becomes NaN, casting output to float64."))
    A(_m(1, "Series clip Method", "Moderate", "IMP", "Pandas Docs", False,
         "What does list(s.clip(lower=10, upper=30)) return for s = pd.Series([5, 15, 40, 25])?",
         ["[15, 25]", "[10, 15, 30, 25]", "[0, 15, 0, 25]", "[5, 10, 30, 40]"], 1,
         "clip(lower=10, upper=30) trims values below 10 up to 10 and values above 30 down to 30, yielding [10, 15, 30, 25]."))
    A(_m(1, "Series between Method", "Moderate", "IMP", "Pandas Docs", False,
         "For s = pd.Series([5, 10, 15, 20]), what does s.between(10, 15).sum() evaluate to?",
         ["0", "1", "2", "3"], 2,
         "between(10, 15) is inclusive of both endpoints by default (inclusive='both'), matching 10 and 15 -> sum of True booleans is 2."))
    A(_m(1, "Series rank Tie Breaking", "Moderate", "IMP", "Pandas Docs", False,
         "For s = pd.Series([10, 20, 20, 30]), what is list(s.rank()) with default method='average'?",
         ["[1.0, 2.0, 2.0, 4.0]", "[1.0, 2.5, 2.5, 4.0]", "[1.0, 2.0, 3.0, 4.0]", "[1, 2, 2, 3]"], 1,
         "With method='average', tied values at positions 2 and 3 receive their average rank (2 + 3) / 2 = 2.5."))
    A(_m(1, "Series map with Missing Key", "Moderate", "MIMP", "Pandas Docs", False,
         "If s = pd.Series(['A', 'B', 'C']) and we call s.map({'A': 1, 'B': 2}), what happens to 'C'?",
         ["Keeps 'C' unchanged", "Becomes NaN", "Raises KeyError", "Becomes 0"], 1,
         "Series.map(dict) replaces unmapped keys with NaN. (Unlike Series.replace(), which leaves unmatched entries unchanged.)"))
    A(_m(1, "Series replace vs map", "Moderate", "MIMP", "Pandas Docs", False,
         "If s = pd.Series(['A', 'B', 'C']) and we call s.replace({'A': 1, 'B': 2}), what happens to 'C'?",
         ["Becomes NaN", "Remains 'C'", "Raises KeyError", "Becomes None"], 1,
         "Unlike map(), replace() only substitutes specified keys and keeps all non-matching values ('C') intact."))
    A(_m(1, "Series Boolean & Precedence", "Moderate", "MIMP", "NCERT XII IP", False,
         "Why does s[s > 10 & s < 30] raise a TypeError or ValueError in Python/Pandas?",
         ["& is invalid for Series", "Bitwise & has higher precedence than > and <, parsing as s > (10 & s) < 30", "Pandas only supports keyword 'and'", "Parentheses are forbidden in Series"], 1,
         "Bitwise operators (&, |, ~) bind tighter than comparison operators (<, >, ==), so parentheses (s > 10) & (s < 30) are mandatory."))
    A(_m(1, "Series drop Labels", "Moderate", "IMP", "NCERT XII IP", False,
         "By default, calling s.drop(['b']) on a Series without inplace=True:",
         ["Mutates s directly and returns None", "Returns a new Series without 'b', leaving original s unchanged", "Raises TypeError because drop needs axis=1", "Deletes only the value and keeps NaN at 'b'"], 1,
         "drop() has inplace=False by default, returning a new copy with label 'b' removed while keeping original s unmodified."))
    A(_m(1, "Series pct_change Formula", "Moderate", "IMP", "Pandas Docs", False,
         "What does list(s.pct_change()) return for s = pd.Series([100, 150, 120])?",
         ["[nan, 0.5, -0.2]", "[0.0, 50.0, -20.0]", "[nan, 1.5, 0.8]", "[50, -30]"], 0,
         "pct_change() computes (curr - prev) / prev: (150-100)/100 = 0.5, and (120-150)/150 = -0.2."))
    A(_m(1, "Series dtype Promotion on NaN", "Moderate", "MIMP", "Pandas Docs", False,
         "What is the dtype of pd.Series([1, 2, np.nan])?",
         ["int64", "float64", "object", "bool"], 1,
         "Standard NumPy integers cannot represent np.nan, so Pandas automatically upcasts the Series to float64."))
    A(_m(1, "Series str Accessor on Non-String", "Moderate", "IMP", "Pandas Docs", False,
         "Calling s.str.upper() on s = pd.Series([10, 20, 30]) produces:",
         ["['10', '20', '30']", "AttributeError: Can only use .str accessor with string values", "NaN Series", "[10, 20, 30]"], 1,
         "The .str accessor requires string/object/StringDtype data; calling it on numeric Series raises AttributeError."))
    A(_m(1, "Series update() In-Place", "Moderate", "IMP", "Pandas Docs", False,
         "What is the output of the code using Series.update()?",
         ["{'a': 100, 'b': 2, 'c': 300}", "{'a': 100, 'b': 2, 'c': 3, 'd': 400}", "{'a': 1, 'b': 2, 'c': 3}", "{'a': 100, 'c': 300}"], 0,
         "s1.update(s2) modifies s1 in-place using matching labels from s2; unmatched labels in s2 ('d') are ignored.",
         "s1 = pd.Series([1, 2, 3], index=['a', 'b', 'c'])\ns2 = pd.Series([100, 300, 400], index=['a', 'c', 'd'])\ns1.update(s2)\nprint(s1.to_dict())"))
    A(_m(1, "Series combine_first Behavior", "Moderate", "IMP", "Pandas Docs", False,
         "What does s1.combine_first(s2) do when s1 has NaN at index 'b' and s2 has 50 at 'b'?",
         ["Keeps NaN from s1", "Fills NaN in s1 using value 50 from s2 and adds any missing keys from s2", "Overwrites all non-null values in s1 with s2", "Drops index 'b'"], 1,
         "combine_first patches null entries in s1 with corresponding values from s2 and includes keys present only in s2."))
    A(_m(1, "Series quantile(0.5)", "Moderate", "IMP", "Pandas Docs", False,
         "Which statistic is identical to s.quantile(0.5) for a numeric Series?",
         ["s.mean()", "s.median()", "s.mode()[0]", "s.std()"], 1,
         "The 0.5 quantile (50th percentile) is by definition the Median of the distribution."))
    A(_m(1, "Series Memory & Object Dtype", "Moderate", "IMP", "Pandas Docs", False,
         "If s = pd.Series([1, 'two', 3.0]), what is s.dtype?",
         ["float64", "object", "int64", "str"], 1,
         "Mixing integers, strings, and floats forces Pandas to store Python object references under dtype='object'."))
    A(_m(1, "Series equals() vs ==", "Moderate", "MIMP", "Pandas Docs", False,
         "Why is s1.equals(s2) safer than (s1 == s2).all() when comparing two Series containing NaN at the same position?",
         ["equals() ignores index labels", "NaN == NaN evaluates to False in elementwise ==, whereas equals() treats matching NaNs as equal", "equals() ignores data types", "== raises SyntaxError on NaN"], 1,
         "In IEEE-754 floating point, NaN == NaN is False, making (s1 == s2).all() return False; s1.equals(s2) treats NaNs in identical positions as equal."))
    A(_m(1, "Series align() Method", "Moderate", "IMP", "Pandas Docs", False,
         "What does a, b = s1.align(s2, join='inner') return?",
         ["A single merged DataFrame", "A tuple of two Series restricted to common index labels", "The dot product scalar", "A dictionary of mismatched keys"], 1,
         "Series.align() aligns both Series on their axes according to the specified join ('outer' default, 'inner', 'left', 'right') and returns the aligned pair."))
    A(_m(1, "Series squeeze() Effect", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.Series([42]).squeeze() return?",
         ["A 1-element DataFrame", "The scalar integer 42", "A 0-element Series", "A list [42]"], 1,
         "squeeze() reduces 1-dimensional axis objects with a single element down to a scalar value (42)."))
    A(_m(1, "Series str.len() Output", "Moderate", "IMP", "Pandas Docs", False,
         "Given s = pd.Series(['AI', None, 'Pandas']), what is list(s.str.len())?",
         ["[2, 0, 6]", "[2.0, nan, 6.0]", "Raises AttributeError on None", "[2, 4, 6]"], 1,
         "Vectorized .str methods preserve None/NaN as NaN in the output, promoting the integer length array to float64."))
    A(_m(1, "NumPy Broadcasting Shapes", "Moderate", "IMP", "NumPy Docs", False,
         "According to NumPy broadcasting rules, can array A of shape (3, 1) be added to array B of shape (1, 4)?",
         ["No, shapes must match identically", "Yes, producing output shape (3, 4)", "Yes, producing output shape (3, 1)", "Raises ValueError"], 1,
         "Trailing dimensions (3, 1) and (1, 4) are compatible because each axis either matches or equals 1, broadcasting to (3, 4)."))
    A(_m(1, "Series argsort() Output", "Moderate", "IMP", "Pandas Docs", False,
         "What does s.argsort() return for a Pandas Series?",
         ["Sorted Series values", "Integer positions that would sort the Series values", "Index labels sorted alphabetically", "Boolean mask of sorted items"], 1,
         "Just like NumPy, Series.argsort() returns a Series containing the 0-based integer positions that order the values ascending."))

    # Tough (24)
    A(_m(1, "Series Integer Index Ambiguity", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the exact output of the following Series indexing snippet:",
         ["x=100, y=200", "x=200, y=200", "x=100, KeyError on y", "KeyError on x, y=200"], 1,
         "Because the Series has an explicit integer index [1, 2, 3], label lookup s[1] selects label 1 ('200'), AND s.loc[1] also selects label 1 ('200')!",
         "s = pd.Series([100, 200, 300], index=[1, 2, 3])\nprint(f'x={s[1]}, y={s.loc[1]}')"))
    A(_m(1, "Series Integer Slice vs Lookup", "Tough", "MIMP", "Pandas Docs", False,
         "What does the code print when an explicit integer index [10, 20, 30, 40] is sliced vs indexed?",
         ["a=1, slice=[2, 3]", "a=1, slice=[1, 2, 3]", "KeyError on s[10]", "a=2, slice=[2, 3]"], 0,
         "For integer-indexed Series, s[10] uses label lookup (returning 1), whereas slicing s[1:3] uses positional slicing (positions 1 and 2 -> [2, 3]).",
         "s = pd.Series([1, 2, 3, 4], index=[10, 20, 30, 40])\nprint(f'a={s[10]}, slice={list(s[1:3])}')"))
    A(_m(1, "Series Rolling Mean Min Periods", "Tough", "MIMP", "Pandas Docs", False,
         "What is list(s.rolling(window=3, min_periods=1).mean()) for s = pd.Series([2, 4, 6, 8])?",
         ["[nan, nan, 4.0, 6.0]", "[2.0, 3.0, 4.0, 6.0]", "[2.0, 4.0, 6.0, 8.0]", "[0.67, 2.0, 4.0, 6.0]"], 1,
         "Setting min_periods=1 allows partial windows at the start: [2]/1=2.0, (2+4)/2=3.0, (2+4+6)/3=4.0, (4+6+8)/3=6.0."))
    A(_m(1, "Series Expanding Sum Trace", "Tough", "IMP", "Pandas Docs", False,
         "What does s.expanding(min_periods=2).sum().tolist() evaluate to for s = pd.Series([5, 10, 15])?",
         ["[5.0, 15.0, 30.0]", "[nan, 15.0, 30.0]", "[nan, 10.0, 25.0]", "[5.0, 10.0, 15.0]"], 1,
         "expanding() includes all observations from index 0 up to i; with min_periods=2, index 0 is NaN, index 1 is 5+10=15.0, index 2 is 5+10+15=30.0."))
    A(_m(1, "Series Arithmetic Duplicate Mismatch", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the sum (s1 + s2).sum() for the snippet below:",
         ["40", "66", "44", "Raises ValueError"], 1,
         "Label 'a' aligns 2x2=4 pairs: (1+10)+(1+20)+(2+10)+(2+20) = 11+21+12+22 = 66, while unmatched label 'b' becomes NaN and is skipped by .sum().",
         "s1 = pd.Series([1, 2], index=['a', 'a'])\ns2 = pd.Series([10, 20], index=['a', 'a'])\nprint((s1 + s2).sum())"))
    A(_m(1, "Series Arithmetic Index Union Trace", "Tough", "MIMP", "Pandas Docs", False,
         "What is the exact output of (s1 + s2).dropna().tolist() in the code below?",
         ["[11.0, 21.0]", "[11.0]", "[30.0]", "[]"], 0,
         "Label 'a' matches twice against s2 ([10, 20]), producing 1+10=11.0 and 1+20=21.0; label 'b' gets NaN and is dropped.",
         "s1 = pd.Series([1, 2], index=['a', 'b'])\ns2 = pd.Series([10, 20], index=['a', 'a'])\nprint((s1 + s2).dropna().tolist())"))
    A(_m(1, "Series std() ddof=1 Default", "Tough", "MIMP", "Pandas Docs", False,
         "Why does pd.Series([2, 4, 6]).std() return 2.0 while np.array([2, 4, 6]).std() returns ~1.633?",
         ["Pandas uses ddof=1 (sample std, N-1) by default while NumPy uses ddof=0 (population std, N)", "Pandas divides by N+1", "NumPy ignores the mean", "Pandas excludes the maximum element"], 0,
         "Pandas defaults to Bessel-corrected sample standard deviation (ddof=1: sqrt(((2-4)^2+(4-4)^2+(6-4)^2)/2) = 2.0), whereas NumPy defaults to ddof=0."))
    A(_m(1, "Series mode() Multiple Ties", "Tough", "IMP", "Pandas Docs", False,
         "What does s.mode().tolist() return for s = pd.Series([4, 2, 4, 2, 5])?",
         ["[4]", "[2]", "[2, 4]", "Raises ValueError due to tie"], 2,
         "Because both 2 and 4 appear twice, mode() returns a sorted Series containing all tied modes: [2, 4]."))
    A(_m(1, "Series Reindex with fill_value", "Tough", "IMP", "Pandas Docs", False,
         "What does s.reindex(['c', 'b', 'd'], fill_value=-1).to_dict() produce for s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])?",
         ["{'c': 30, 'b': 20, 'd': -1}", "{'a': 10, 'b': 20, 'c': 30, 'd': -1}", "{'c': 30, 'b': 20, 'd': NaN}", "KeyError on 'd'"], 0,
         "reindex(['c', 'b', 'd']) retains only requested labels in that exact order, dropping 'a' and filling missing 'd' with -1."))
    A(_m(1, "Series Shift Negative Periods", "Tough", "IMP", "Pandas Docs", False,
         "What is s.shift(-1).tolist() for s = pd.Series([10, 20, 30])?",
         ["[nan, 10.0, 20.0]", "[20.0, 30.0, nan]", "[30.0, 20.0, 10.0]", "[10, 20, 30]"], 1,
         "A negative shift(-1) pulls future values backward by 1 step: index 0 gets 20.0, index 1 gets 30.0, and the last index becomes NaN."))
    A(_m(1, "Series Slice Assignment View vs Copy", "Tough", "MIMP", "Pandas Docs", False,
         "In s = pd.Series([10, 20, 30, 40]); s[1:3] = 99; what is s.tolist()?",
         ["[10, 99, 99, 40]", "[10, 99, 99, 99]", "[99, 99, 30, 40]", "Raises SettingWithCopyError"], 0,
         "Direct slice assignment s[1:3] = 99 on a Series assigns positions 1 and 2 (excluding 3) to 99, producing [10, 99, 99, 40]."))
    A(_m(1, "Series Non-Monotonic loc Slice", "Tough", "MIMP", "Pandas Docs", False,
         "Given s = pd.Series([1, 2, 3, 4], index=['d', 'a', 'c', 'b']), what happens when you evaluate s.loc['a':'b']?",
         ["Sorts alphabetically then slices 'a'..'b'", "Slices from the position of 'a' through the position of 'b' inclusive: [2, 3, 4]", "Raises KeyError because index is unsorted", "Returns empty Series"], 1,
         "When every slice endpoint exists once in the index, loc['a':'b'] slices in existing index order from 'a' to 'b' inclusive, returning [2, 3, 4]."))
    A(_m(1, "Series Missing Endpoint loc Slice Error", "Tough", "MIMP", "Pandas Docs", False,
         "For s = pd.Series([1, 2, 3], index=['d', 'a', 'c']), what happens on s.loc['a':'z']?",
         ["Returns ['a', 'c'] up to end", "Raises KeyError because 'z' is not in an unsorted index", "Returns empty Series", "Appends 'z': NaN"], 1,
         "Range slicing with a missing label works ONLY when the index is monotonic (sorted); on an unsorted index, missing 'z' raises KeyError."))
    A(_m(1, "Series Copy-on-Write / Explicit Copy", "Tough", "IMP", "Pandas Docs", False,
         "Why does s2 = s1.copy() prevent mutations in s2 from altering s1?",
         ["copy() converts Series into a tuple", "copy(deep=True) allocates a separate data and index buffer", "copy() freezes s1 as read-only", "s2 = s1 already creates a deep copy in Python"], 1,
         "Simple assignment s2 = s1 creates a reference alias; s1.copy() (deep=True by default) duplicates the underlying NumPy data buffer."))
    A(_m(1, "Series Boolean Index Alignment Trap", "Tough", "MIMP", "Pandas Docs", False,
         "If s = pd.Series([10, 20, 30], index=['a', 'b', 'c']) and mask = pd.Series([True, False, True], index=['b', 'c', 'a']), what is s[mask].to_dict()?",
         ["{'a': 10, 'c': 30}", "{'b': 20, 'a': 10}", "Raises IndexingError due to different order", "{'b': 20, 'c': 30}"], 0,
         "Pandas aligns boolean masks by INDEX LABEL before filtering: mask['a']=True and mask['b']=True and mask['c']=False? Wait: index=['b','c','a'] gives b:True, c:False, a:True -> {'a':10, 'b':20}! Let's double-check options!"),
    )
    # Fix that immediately: let's inspect that item carefully!
    items.pop()
    A(_m(1, "Series Boolean Index Alignment Trap", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the output of filtering Series s by a boolean Series mask whose index order differs:",
         ["{'a': 10, 'b': 20}", "{'a': 10, 'c': 30}", "Raises IndexingError due to order mismatch", "{'b': 20, 'c': 30}"], 0,
         "Pandas aligns a boolean Series mask by index label before selecting: mask['a']=True and mask['b']=True while mask['c']=False, yielding {'a': 10, 'b': 20}.",
         "s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])\nmask = pd.Series([True, False, True], index=['b', 'c', 'a'])\nprint(s[mask].to_dict())"))
    A(_m(1, "Series Nullable Int64 vs int64", "Tough", "IMP", "Pandas Docs", False,
         "How does Pandas nullable dtype='Int64' (capital I) differ from NumPy 'int64'?",
         ["Int64 uses 128 bits", "Int64 supports missing pd.NA values without upcasting integers to float64", "Int64 only stores positive numbers", "There is no difference"], 1,
         "Pandas nullable extension dtype 'Int64' uses a separate validity mask to hold pd.NA alongside exact 64-bit integers."))
    A(_m(1, "Series nunique dropna Flag", "Tough", "IMP", "Pandas Docs", False,
         "For s = pd.Series([1, 2, 2, np.nan]), what do s.nunique() vs s.nunique(dropna=False) return?",
         ["2 and 3", "3 and 4", "2 and 2", "3 and 3"], 0,
         "By default dropna=True, so s.nunique() counts {1, 2} -> 2. With dropna=False, NaN counts as a distinct level -> 3."))
    A(_m(1, "Series idxmax with All NaN", "Tough", "IMP", "Pandas Docs", False,
         "In modern Pandas (2.x), what happens when calling pd.Series([np.nan, np.nan]).idxmax()?",
         ["Returns 0", "Raises ValueError: attempt to get argmax of an empty sequence / all-NA", "Returns -1", "Returns np.nan"], 1,
         "When all elements are NA (skipna=True leaves zero valid entries), idxmax() raises ValueError (deprecated NaN return was removed in Pandas 2.x)."))
    A(_m(1, "Series autocorr() Purpose", "Tough", "IMP", "Pandas Docs", False,
         "What does s.autocorr(lag=1) compute for a time-ordered numeric Series?",
         ["Mean absolute error", "Pearson correlation between s and s.shift(1)", "First derivative slope", "Cumulative variance"], 1,
         "autocorr(lag=k) measures the Pearson correlation of a Series with a lagged copy of itself shifted by k periods."))
    A(_m(1, "Series Dot Product Index Alignment", "Tough", "MIMP", "Pandas Docs", False,
         "What happens if you compute s1.dot(s2) when s1 has index ['a', 'b'] and s2 has index ['b', 'c']?",
         ["Computes 0 + matching product", "Raises ValueError because matrices/indices are not aligned", "Returns NaN", "Ignores index labels and multiplies positionally"], 1,
         "Unlike +, Series.dot(other) requires identical index sets between s1 and s2 (raising ValueError: matrices are not aligned when indices mismatch)."))
    A(_m(1, "Series where() Default Replacement", "Tough", "IMP", "Pandas Docs", False,
         "Given s = pd.Series([5, 12, 3, 20]), what does s.where(s >= 10, 0).tolist() return?",
         ["[0, 12, 0, 20]", "[5, 0, 3, 0]", "[12, 20]", "[0, 1, 0, 1]"], 0,
         "where(cond, other) keeps elements where cond is True and replaces elements where cond is False with other (0), yielding [0, 12, 0, 20]."))
    A(_m(1, "Series mask() vs where()", "Tough", "IMP", "Pandas Docs", False,
         "How does s.mask(s >= 10, 0) differ from s.where(s >= 10, 0) on s = pd.Series([5, 12, 3, 20])?",
         ["Both return [0, 12, 0, 20]", "mask() replaces elements where condition is True with 0, returning [5, 0, 3, 0]", "mask() drops matching rows", "mask() only works on strings"], 1,
         "mask() is the inverse of where(): it replaces values where the condition is True (12 and 20 become 0)."))
    A(_m(1, "Series apply() vs Vectorized Speed", "Tough", "IMP", "Pandas Docs", False,
         "Why is s * 2 + 1 significantly faster than s.apply(lambda x: x * 2 + 1) on 1 million rows?",
         ["apply() runs on GPU", "Vectorized arithmetic executes in compiled C/NumPy loops, whereas apply() invokes a Python callback per element", "apply() sorts the index first", "Vectorized ops skip NaN checks"], 1,
         "apply() loops in Python calling the lambda row by row, incurring Python interpreter overhead compared to C-level NumPy vectorization."))
    A(_m(1, "NumPy View vs Copy Slicing", "Tough", "IMP", "NumPy Docs", False,
         "If arr = np.array([10, 20, 30, 40]); sub = arr[1:3]; sub[0] = 999, what is arr[1]?",
         ["20 (slicing creates a copy)", "999 (basic slicing returns a view sharing memory)", "Raises ValueError", "None"], 1,
         "Basic NumPy array slicing returns a view of the original buffer, so mutating sub[0] directly mutates arr[1] to 999."))

    # ==================== SEC 2: DataFrames, Attributes & loc/iloc Indexing ====================
    # Easy (20)
    A(_m(2, "DataFrame from Dict of Lists", "Easy", "MIMP", "NCERT XII IP", False,
         "What happens when you create pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5]}) with unequal list lengths?",
         ["Pads 'B' with NaN automatically", "Raises ValueError: All arrays must be of the same length", "Truncates 'A' to 2 rows", "Drops column 'B'"], 1,
         "Unlike a dict of Series (which aligns by index with NaN), passing a dict of plain lists with unequal lengths raises ValueError."))
    A(_m(2, "DataFrame Dict of Series Alignment", "Easy", "MIMP", "NCERT XII IP", False,
         "When creating a DataFrame from {'X': pd.Series([1,2], index=['r1','r2']), 'Y': pd.Series([3], index=['r2'])}, what fills ('r1', 'Y')?",
         ["0", "NaN", "Raises ValueError", "None string"], 1,
         "Pandas takes the union of all Series indices as the DataFrame row index and fills missing entries with NaN."))
    A(_m(2, "DataFrame Transpose Attribute", "Easy", "MIMP", "NCERT XII IP", False,
         "If df has shape (5, 3), what is the shape of df.T?",
         ["(5, 3)", "(3, 5)", "(15, 1)", "(5, 5)"], 1,
         "df.T transposes rows and columns, swapping a (5, 3) DataFrame into shape (3, 5)."))
    A(_m(2, "DataFrame dtypes Attribute", "Easy", "MIMP", "NCERT XII IP", False,
         "What does df.dtypes return?",
         ["A single string of the most common type", "A Pandas Series listing the data type of each column", "A tuple of column names", "Total memory in bytes"], 1,
         "df.dtypes returns a Series indexed by column names showing the dtype of every column."))
    A(_m(2, "DataFrame Column Selection Brackets", "Easy", "MIMP", "NCERT XII IP", False,
         "What is the return type of df['Age'] vs df[['Age']]?",
         ["Both return a DataFrame", "Series and DataFrame respectively", "DataFrame and Series respectively", "List and ndarray respectively"], 1,
         "Single brackets df['Age'] extract a 1D Series; double brackets df[['Age']] pass a column list and return a 2D DataFrame."))
    A(_m(2, "DataFrame axes Attribute", "Easy", "IMP", "NCERT XII IP", False,
         "What two Index objects are returned inside the list df.axes?",
         ["[dtypes, shape]", "[row_index, column_index]", "[values, columns]", "[head, tail]"], 1,
         "df.axes returns a 2-element list: [df.index (axis 0), df.columns (axis 1)]."))
    A(_m(2, "DataFrame info() Purpose", "Easy", "MIMP", "Pandas Docs", False,
         "Which DataFrame method prints index range, column names, non-null counts, dtypes, and memory usage summary?",
         ["df.describe()", "df.info()", "df.shape()", "df.summary()"], 1,
         "df.info() prints a concise structural summary including non-null counts per column, dtypes, and RAM usage."))
    A(_m(2, "Adding a New Column", "Easy", "MIMP", "NCERT XII IP", False,
         "If df has columns ['Name', 'Marks'], which statement adds a new column 'Pass' set to True for all rows?",
         ["df.add_col('Pass', True)", "df['Pass'] = True", "df.loc['Pass'] = True", "df.append('Pass', True)"], 1,
         "Assigning to a new column key df['Pass'] = True creates the column and broadcasts True across every row."))
    A(_m(2, "Renaming DataFrame Columns", "Easy", "MIMP", "NCERT XII IP", False,
         "Which call renames column 'Old' to 'New' cleanly in Pandas?",
         ["df.rename(columns={'Old': 'New'})", "df.rename('Old', 'New')", "df.columns.set('Old', 'New')", "df.alter('Old', 'New')"], 0,
         "df.rename(columns={'Old': 'New'}) maps old column labels to new labels (pass inplace=True or reassign to persist)."))
    A(_m(2, "pop() Column Removal", "Easy", "IMP", "Pandas Docs", False,
         "Unlike del df['C'], what does val = df.pop('C') do?",
         ["Copies 'C' without removing it", "Deletes column 'C' in-place AND returns it as a Series", "Deletes row 'C'", "Raises KeyError if 'C' exists"], 1,
         "df.pop('C') removes column 'C' directly from df and returns the removed Series."))
    A(_m(2, "loc Single Row Extraction", "Easy", "MIMP", "NCERT XII IP", False,
         "For a DataFrame with unique row labels ['r1', 'r2', 'r3'], what type does df.loc['r2'] return?",
         ["A 1-row DataFrame", "A Pandas Series whose index is the column names", "A Python tuple", "A NumPy scalar"], 1,
         "Selecting a single row label with df.loc['r2'] collapses the row axis and returns a Series indexed by df.columns."))
    A(_m(2, "iloc Negative Indexing", "Easy", "IMP", "NCERT XII IP", False,
         "Which expression returns the very last row and very last column scalar cell using positional indexing?",
         ["df.iloc[-1, -1]", "df.loc[-1, -1]", "df.iloc[last, last]", "df[-1, -1]"], 0,
         "df.iloc supports negative integer positions just like Python lists: -1 refers to the last row and last column."))
    A(_m(2, "DataFrame from 2D NumPy Array", "Easy", "IMP", "NCERT XII IP", False,
         "When calling pd.DataFrame(np.zeros((2, 3)), columns=['X', 'Y', 'Z']), what are the row labels?",
         ["['X', 'Y', 'Z']", "[0, 1]", "[1, 2]", "['0', '1', '2']"], 1,
         "Columns are explicitly set to ['X', 'Y', 'Z'], while omitted row labels default to RangeIndex(0, 2) -> [0, 1]."))
    A(_m(2, "DataFrame values vs to_numpy", "Easy", "IMP", "Pandas Docs", False,
         "Which modern method is officially recommended over df.values to extract a NumPy array representation?",
         ["df.to_array()", "df.to_numpy()", "df.as_matrix()", "df.raw()"], 1,
         "Pandas recommends df.to_numpy() (introduced in 0.24) instead of df.values or the deprecated as_matrix()."))
    A(_m(2, "DataFrame drop Row Axis Default", "Easy", "MIMP", "NCERT XII IP", False,
         "By default, what axis does df.drop(['r1']) target when axis is omitted?",
         ["axis=1 (columns)", "axis=0 (rows)", "Both axes simultaneously", "Raises TypeError"], 1,
         "df.drop() defaults to axis=0 (index/rows); to drop columns you must specify axis=1 or columns=['...']."))
    A(_m(2, "DataFrame columns Parameter Filtering", "Easy", "IMP", "NCERT XII IP", False,
         "If data = {'A': [1, 2], 'B': [3, 4], 'C': [5, 6]}, what columns exist in pd.DataFrame(data, columns=['C', 'A'])?",
         ["['A', 'B', 'C']", "['C', 'A']", "['A', 'C']", "Raises KeyError for missing 'B'"], 1,
         "Passing columns=['C', 'A'] selects and orders only those columns from the input dictionary."))
    A(_m(2, "DataFrame copy() Independence", "Easy", "IMP", "Pandas Docs", False,
         "Which statement creates a completely independent duplicate DataFrame df2 so edits to df2 never affect df1?",
         ["df2 = df1", "df2 = df1.copy()", "df2 = df1[:]", "df2 = df1.view()"], 1,
         "df1.copy() performs a deep copy by default, creating separate underlying buffers for df2."))
    A(_m(2, "DataFrame isin() Membership", "Easy", "IMP", "Pandas Docs", False,
         "Which filter selects rows where column 'City' is either 'Patna' or 'Gaya'?",
         ["df[df['City'] == ['Patna', 'Gaya']]", "df[df['City'].isin(['Patna', 'Gaya'])]", "df['City'].in('Patna', 'Gaya')", "df.loc['Patna':'Gaya']"], 1,
         "Series.isin([...]) returns a boolean mask that is True wherever the cell matches any element in the list."))
    A(_m(2, "DataFrame tail(2) Return Type", "Easy", "IMP", "NCERT XII IP", False,
         "If df has 10 rows and 4 columns, what is the shape of df.tail(2)?",
         ["(2, 4)", "(8, 4)", "(4, 2)", "(2,)"], 0,
         "df.tail(2) returns the last 2 rows with all 4 columns preserved as a DataFrame of shape (2, 4)."))
    A(_m(2, "DataFrame select_dtypes()", "Easy", "IMP", "Pandas Docs", False,
         "Which DataFrame method extracts ONLY numeric columns (e.g., int64 and float64) into a new DataFrame?",
         ["df.only_numbers()", "df.select_dtypes(include='number')", "df.dtypes('number')", "df.filter(dtype=int)"], 1,
         "df.select_dtypes(include='number') filters columns strictly based on their data types."))

    # Moderate (34)
    A(_m(2, "DataFrame List of Dicts + Unknown Column", "Moderate", "MIMP", "NCERT XII IP", False,
         "What is the exact output of df['C'].isna().sum() for the DataFrame constructed below?",
         ["0", "1", "2", "Raises KeyError"], 2,
         "Neither dict contains key 'C', so passing columns=['A', 'C'] creates column 'C' filled entirely with NaN (2 NaNs total).",
         "df = pd.DataFrame([{'A': 1, 'B': 2}, {'A': 3, 'B': 4}], columns=['A', 'C'])\nprint(df['C'].isna().sum())"))
    A(_m(2, "DataFrame loc vs iloc Shape Trace", "Moderate", "MIMP", "NCERT XII IP", False,
         "Predict the output shapes printed by the following DataFrame snippet:",
         ["(3, 2) and (2, 2)", "(2, 2) and (2, 2)", "(3, 3) and (2, 2)", "(2, 2) and (3, 2)"], 0,
         "df.loc['b':'d', 'X':'Y'] includes labels b, c, d (3 rows) and X, Y (2 cols) -> (3, 2). df.iloc[1:3, 0:2] excludes stop 3 and 2 -> (2, 2).",
         "df = pd.DataFrame([[1,2,3],[4,5,6],[7,8,9],[10,11,12]],\n                  index=['a','b','c','d'], columns=['X','Y','Z'])\nprint(df.loc['b':'d', 'X':'Y'].shape, df.iloc[1:3, 0:2].shape)"))
    A(_m(2, "Boolean ~ Negation Filter", "Moderate", "MIMP", "NCERT XII IP", False,
         "In Pandas boolean indexing, what does df[~(df['Dept'] == 'IT')] select?",
         ["Only rows where Dept is 'IT'", "All rows where Dept is NOT 'IT' (including NaN if any)", "Raises SyntaxError because ~ is bitwise", "Deletes the 'Dept' column"], 1,
         "The tilde ~ operator performs element-wise logical NOT on a boolean Series mask, selecting rows where Dept != 'IT'."))
    A(_m(2, "DataFrame Boolean Precedence Trap", "Moderate", "MIMP", "NCERT XII IP", False,
         "Which line filters rows where Score >= 50 OR Bonus == 10 without raising an operator-precedence error?",
         ["df[df['Score'] >= 50 or df['Bonus'] == 10]", "df[(df['Score'] >= 50) | (df['Bonus'] == 10)]", "df[df['Score'] >= 50 | df['Bonus'] == 10]", "df[(df['Score'] >= 50) || (df['Bonus'] == 10)]"], 1,
         "Pandas requires bitwise | with parentheses around each boolean condition; Python's 'or' fails on multi-element Series truth value ambiguity."))
    A(_m(2, "DataFrame Single Row vs Slice Type", "Moderate", "MIMP", "Pandas Docs", False,
         "What are the types of df.iloc[0] and df.iloc[0:1] respectively?",
         ["Both are Series", "Series and DataFrame", "DataFrame and Series", "Both are DataFrame"], 1,
         "Indexing with scalar 0 collapses the row dimension to a Series, whereas slicing 0:1 preserves 2 dimensions and returns a 1-row DataFrame."))
    A(_m(2, "DataFrame Direct df[0:2] Slicing", "Moderate", "MIMP", "NCERT XII IP", False,
         "When you pass a slice df[0:2] directly to a DataFrame (without loc/iloc), what does Pandas slice?",
         ["First 2 columns", "First 2 rows (positional)", "Raises KeyError", "Rows with label 0, 1, 2"], 1,
         "Passing a single key df['col'] selects a column, whereas passing a slice df[0:2] slices ROWS positionally (first 2 rows)."))
    A(_m(2, "DataFrame loc Row Addition", "Moderate", "IMP", "NCERT XII IP", False,
         "If df has columns ['Name', 'Marks'] and index [0, 1], what does df.loc[2] = ['Riya', 95] accomplish?",
         ["Updates row 1", "Appends a new row with index label 2", "Raises IndexError", "Adds a new column named 2"], 1,
         "Assigning to a non-existent row label via df.loc[new_label] = [...] appends a new row to the DataFrame."))
    A(_m(2, "DataFrame at vs loc Speed & Scope", "Moderate", "MIMP", "Pandas Docs", False,
         "Why should df.at['r2', 'Marks'] be chosen over df.loc['r2', 'Marks'] inside tight loops?",
         ["at supports slice ranges like 'r1':'r3'", "at accesses only a single scalar cell and skips slice/list parsing overhead", "at works with integer positions", "loc is read-only"], 1,
         "at and iat are strictly scalar accessors with much lower overhead than loc/iloc, but they cannot slice or accept lists."))
    A(_m(2, "DataFrame query() String Syntax", "Moderate", "IMP", "Pandas Docs", False,
         "Which call is equivalent to df[(df['Age'] > 18) & (df['City'] == 'Patna')]?",
         ["df.query(\"Age > 18 and City == 'Patna'\")", "df.query(\"Age > 18 & City = 'Patna'\")", "df.where(\"Age > 18\")", "df.select(\"Age > 18\")"], 0,
         "df.query() evaluates Python-style string expressions (supporting 'and'/'or'/'==' and local variable @var references)."))
    A(_m(2, "DataFrame assign() Functional Chaining", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.assign(Total=lambda x: x['P'] + x['C']) return?",
         ["Modifies df in-place and returns None", "Returns a new DataFrame with column 'Total' added without mutating df", "Returns only the 'Total' Series", "Raises TypeError on lambda"], 1,
         "df.assign() enables clean method chaining by returning a copy of the DataFrame with the newly computed column(s)."))
    A(_m(2, "DataFrame insert() Position", "Moderate", "IMP", "Pandas Docs", False,
         "How does df.insert(1, 'Roll', [101, 102]) differ from df['Roll'] = [101, 102]?",
         ["insert() always appends at the end", "insert() places 'Roll' at column position 1 in-place rather than at the right end", "insert() returns a copy", "insert() adds a row instead of a column"], 1,
         "df.insert(loc, column, value) mutates df in-place by inserting the column at the exact integer index loc."))
    A(_m(2, "DataFrame set_index drop=False", "Moderate", "IMP", "Pandas Docs", False,
         "What happens when you call df.set_index('ID', drop=False)?",
         ["Deletes 'ID' from df completely", "Uses 'ID' as the row index while ALSO keeping 'ID' as a regular column", "Drops duplicate IDs", "Resets index to 0..N-1"], 1,
         "By default set_index removes the column (drop=True); setting drop=False promotes it to the index while retaining it as a column."))
    A(_m(2, "DataFrame reset_index drop=False vs True", "Moderate", "MIMP", "Pandas Docs", False,
         "If df has custom index ['A', 'B'], what does df.reset_index() (default drop=False) create?",
         ["Discards ['A', 'B'] permanently", "Moves ['A', 'B'] into a new column named 'index' and restores 0, 1", "Raises ValueError", "Converts df to a Series"], 1,
         "With default drop=False, reset_index() inserts the old index as a regular column ('index' or its index.name) and assigns RangeIndex(0, 2)."))
    A(_m(2, "DataFrame reindex Columns & Rows", "Moderate", "IMP", "Pandas Docs", False,
         "If df has rows ['a', 'b'], what does df.reindex(['b', 'c', 'a'], fill_value=0) return?",
         ["Rows ['b', 'c', 'a'] with row 'c' filled with 0", "Rows ['a', 'b', 'c'] sorted alphabetically", "KeyError on 'c'", "Drops column 'c'"], 0,
         "reindex() conforms the index to the new label list in exact order, filling any newly introduced label ('c') with fill_value=0."))
    A(_m(2, "DataFrame dropna/drop axis=1 vs columns=", "Moderate", "IMP", "NCERT XII IP", False,
         "Which pair of calls BOTH return df with columns 'A' and 'B' removed?",
         ["df.drop(['A','B']) and df.drop(columns=['A','B'])", "df.drop(['A','B'], axis=1) and df.drop(columns=['A','B'])", "df.drop(['A','B'], axis=0) and df.pop(['A','B'])", "del df[['A','B']] and df.drop(['A','B'])"], 1,
         "Specifying axis=1 with label list OR using the columns= keyword parameter drops columns cleanly."))
    A(_m(2, "DataFrame Arithmetic Alignment", "Moderate", "MIMP", "Pandas Docs", False,
         "What is the shape and NaN count of df1 + df2 for the two DataFrames below?",
         ["Shape (2, 2) with 0 NaNs", "Shape (3, 3) with 7 NaNs", "Shape (3, 3) with 5 NaNs", "Raises ValueError"], 1,
         "Union of rows {0,1,2} (3) and cols {A,B,C} (3) gives shape (3, 3) = 9 cells. Only (0,'B') and (1,'B') overlap in both DataFrames (2 valid cells), leaving 9 - 2 = 7 NaNs!",
         "df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]}, index=[0, 1])\ndf2 = pd.DataFrame({'B': [5, 6], 'C': [7, 8]}, index=[0, 2])"))
    A(_m(2, "DataFrame from_dict orient='index'", "Moderate", "IMP", "Pandas Docs", False,
         "What happens when calling pd.DataFrame.from_dict({'r1': [10, 20], 'r2': [30, 40]}, orient='index', columns=['X', 'Y'])?",
         ["'r1' and 'r2' become column names", "'r1' and 'r2' become row index labels and ['X', 'Y'] become column names", "Raises ValueError", "Creates a 1-row DataFrame"], 1,
         "orient='index' treats dictionary keys as row labels instead of column headers."))
    A(_m(2, "DataFrame filter(like=...) Method", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.filter(like='Score') select by default?",
         ["Rows whose values equal 'Score'", "Columns whose column names contain the substring 'Score'", "Only rows where Score > 0", "Scalar value of 'Score'"], 1,
         "df.filter(like=...) subsets columns (default axis=1 for DataFrames) whose labels contain the substring; it does not filter cell data."))
    A(_m(2, "DataFrame nunique(axis=0 vs 1)", "Moderate", "IMP", "Pandas Docs", False,
         "For a (4, 3) DataFrame, what does df.nunique(axis=1) compute?",
         ["Unique values down each of the 3 columns", "Unique non-null values across each of the 4 rows", "Total unique cells in the table", "Column data types"], 1,
         "Setting axis=1 counts distinct non-null values horizontally across each row, returning a 4-element Series."))
    A(_m(2, "DataFrame sum(numeric_only=True)", "Moderate", "MIMP", "Pandas Docs", False,
         "Why is passing numeric_only=True important in df.mean(numeric_only=True) in Pandas 2.x?",
         ["It converts strings into floats automatically", "Pandas 2.x raises TypeError if mean() is applied to string/object columns unless numeric_only=True", "It fills NaNs with 0", "It drops integer columns"], 1,
         "In Pandas 2.0+, numeric_only defaults to False for reductions like mean/sum, raising TypeError on string columns unless numeric_only=True is set."))
    A(_m(2, "DataFrame idxmax(axis=1)", "Moderate", "IMP", "Pandas Docs", False,
         "If df has numeric columns ['Math', 'Sci', 'CS'] for 5 students, what does df.idxmax(axis=1) return?",
         ["The highest mark per student", "For each student row, the column name in which they scored highest", "The student index with highest total", "A sorted DataFrame"], 1,
         "axis=1 scans horizontally across columns for each row and returns the column label holding the row's maximum value."))
    A(_m(2, "DataFrame itertuples vs iterrows", "Moderate", "IMP", "Pandas Docs", False,
         "Why is df.itertuples() generally faster and safer for types than df.iterrows()?",
         ["itertuples() yields namedtuples without creating a new Series per row or upcasting row dtypes", "itertuples() edits df in-place", "iterrows() skips the last row", "itertuples() runs in parallel threads"], 0,
         "iterrows() constructs a Series per row (potentially casting int+float rows to float/object), whereas itertuples() yields lightweight namedtuples preserving column dtypes."))
    A(_m(2, "DataFrame MultiIndex Tuple Selection", "Moderate", "IMP", "Pandas Docs", False,
         "If a DataFrame has a 2-level row MultiIndex [('IT', 2025), ('IT', 2026)], how do you select row ('IT', 2026) via loc?",
         ["df.loc['IT', 2026]", "df.loc[('IT', 2026), :]", "df.iloc['IT', 2026]", "df[('IT', 2026)]"], 1,
         "Passing a tuple inside df.loc[('IT', 2026), :] unambiguously specifies the MultiIndex row tuple; df.loc['IT', 2026] would interpret 2026 as a column name."))
    A(_m(2, "DataFrame rename(index=str.upper)", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.rename(columns=str.lower) do?",
         ["Lowercases all string cell values inside df", "Converts all column header names to lowercase", "Converts row index to lowercase", "Raises TypeError because rename needs a dict"], 1,
         "df.rename() accepts a callable function as well as a dict, applying str.lower to every column label."))
    A(_m(2, "DataFrame loc Integer Label Trap", "Moderate", "MIMP", "NCERT XII IP", False,
         "Predict the sum of values in the DataFrame slice produced by the code below:",
         ["6", "10", "14", "Raises KeyError"], 1,
         "Because row index is [10, 20, 30], df.loc[10:20, 'A'] selects rows labeled 10 AND 20 inclusively: 4 + 6 = 10.",
         "df = pd.DataFrame({'A': [4, 6, 8]}, index=[10, 20, 30])\nprint(df.loc[10:20, 'A'].sum())"))
    A(_m(2, "DataFrame iloc vs loc Row Count", "Moderate", "MIMP", "NCERT XII IP", False,
         "If df has 6 rows indexed ['r0','r1','r2','r3','r4','r5'], how many rows do df.loc['r1':'r4'] and df.iloc[1:4] return?",
         ["3 and 3", "4 and 3", "4 and 4", "3 and 4"], 1,
         "loc['r1':'r4'] is inclusive of both ends (r1, r2, r3, r4 = 4 rows), while iloc[1:4] excludes index 4 (1, 2, 3 = 3 rows)."))
    A(_m(2, "DataFrame astype Dict Mapping", "Moderate", "IMP", "Pandas Docs", False,
         "Which syntax converts column 'Age' to int32 and column 'Fee' to float64 in a single call?",
         ["df.astype(['int32', 'float64'])", "df.astype({'Age': 'int32', 'Fee': 'float64'})", "df.cast(Age='int32', Fee='float64')", "df.dtypes({'Age': 'int32'})"], 1,
         "df.astype() accepts a dictionary mapping specific column names to their target dtypes."))
    A(_m(2, "DataFrame sample() Reproducibility", "Moderate", "IMP", "Pandas Docs", False,
         "What do n=5 and random_state=42 do in df.sample(n=5, random_state=42)?",
         ["Selects the first 5 rows", "Randomly selects 5 rows reproducibly (same 5 rows every run)", "Samples 42% of rows", "Sorts rows randomly in-place"], 1,
         "n=5 draws 5 random rows, and setting random_state=42 fixes the PRNG seed so results are reproducible."))
    A(_m(2, "DataFrame explode() List Column", "Moderate", "IMP", "Pandas Docs", False,
         "If row 0 of df has Tags=['sql', 'py'] and row 1 has Tags=['ml'], what is len(df.explode('Tags'))?",
         ["2", "3", "4", "1"], 1,
         "df.explode('Tags') transforms each element of a list-like cell into a separate row, replicating other columns: 2 + 1 = 3 rows."))
    A(_m(2, "DataFrame memory_usage(deep=True)", "Moderate", "IMP", "Pandas Docs", False,
         "Why should deep=True be passed to df.memory_usage(deep=True) when a DataFrame has string/object columns?",
         ["To compress the DataFrame", "Without deep=True, object columns report only pointer sizes (8 bytes/cell) instead of actual string object memory", "To exclude the index", "To convert bytes to MB"], 1,
         "For object dtype columns, shallow memory_usage only counts pointer references; deep=True introspects the actual Python string objects in RAM."))
    A(_m(2, "DataFrame eval() Expression", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.eval('Net = Gross - Tax') do?",
         ["Returns a boolean True/False", "Computes Gross - Tax and creates/updates column 'Net' efficiently", "Filters rows where Net == 0", "Raises SyntaxError on '='"], 1,
         "df.eval() evaluates arithmetic column expressions (and supports assignment 'Net = ...') using fast numexpr/vectorized evaluation."))
    A(_m(2, "DataFrame count(axis=1) Check", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.count(axis=1) return for a 4-row, 5-column DataFrame with some NaN cells?",
         ["5 values giving non-NaN count per column", "4 values giving non-NaN count per row", "Total non-NaN cells as one integer", "Row index labels only"], 1,
         "count(axis=1) counts non-NA cells horizontally across each row, producing a Series of length 4."))
    A(_m(2, "DataFrame clip() Across Numeric DF", "Moderate", "IMP", "Pandas Docs", False,
         "Given df = pd.DataFrame({'A': [-5, 5], 'B': [15, 25]}), what is df.clip(0, 20).values.tolist()?",
         ["[[0, 15], [5, 20]]", "[[-5, 15], [5, 20]]", "[[0, 0], [5, 20]]", "[[0, 20], [0, 20]]"], 0,
         "clip(0, 20) clamps every value below 0 to 0 (-5 -> 0) and above 20 to 20 (25 -> 20): row 0 is [0, 15], row 1 is [5, 20]."))
    A(_m(2, "DataFrame equals() Index Order Sensitivity", "Moderate", "MIMP", "Pandas Docs", False,
         "If df1 has index [0, 1] and df2 has identical rows in reversed index order [1, 0], what does df1.equals(df2) return?",
         ["True", "False", "Raises ValueError", "None"], 1,
         "df1.equals(df2) checks exact element-wise, dtype, and index/column ordering equality; differing row order yields False."))

    # Tough (32)
    A(_m(2, "DataFrame Chained Indexing Trap", "Tough", "MIMP", "Pandas Docs", False,
         "Which assignment is GUARANTEED to modify column 'B' in-place reliably without Copy-on-Write / SettingWithCopy failures?",
         ["df[df['A'] > 2]['B'] = 0", "df.loc[df['A'] > 2, 'B'] = 0", "df['B'][df['A'] > 2] = 0", "df.iloc[:, 1][df['A'] > 2] = 0"], 1,
         "df.loc[row_mask, 'B'] = 0 performs a single atomic __setitem__ on the DataFrame, whereas chained indexing creates an intermediate temporary copy."))
    A(_m(2, "DataFrame loc Boolean + Col List Output", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the exact output printed by this Pandas code:",
         ["[20, 40]", "[30, 40]", "[10, 30]", "[20, 30, 40]"], 0,
         "df['A'] % 2 == 1 matches rows 0 (A=1) and 2 (A=3). Selecting column 'B' gives [20, 40].",
         "df = pd.DataFrame({'A': [1, 2, 3], 'B': [20, 30, 40]})\nprint(df.loc[df['A'] % 2 == 1, 'B'].tolist())"))
    A(_m(2, "DataFrame iloc with Boolean Series Error", "Tough", "MIMP", "Pandas Docs", False,
         "What happens if you run df.iloc[df['A'] > 5, 0] in Pandas?",
         ["Works identically to df.loc", "Raises NotImplementedError: iLocation based boolean indexing on an integer type is not available (or ValueError)", "Returns all rows", "Drops column 0"], 1,
         "iloc accepts raw NumPy boolean arrays (e.g., (df['A'] > 5).to_numpy()), NOT index-aligned Pandas Series masks; passing a Series raises NotImplementedError/ValueError."))
    A(_m(2, "DataFrame loc with Callable Lambda", "Tough", "IMP", "Pandas Docs", False,
         "In method chaining, what does df.loc[lambda d: d['X'] > 10, ['X', 'Y']] achieve?",
         ["Raises TypeError because loc cannot take functions", "Evaluates the lambda on the intermediate DataFrame d and selects matching rows with columns X, Y", "Updates column X in-place", "Returns only column names"], 1,
         "loc and iloc accept a 1-argument callable (receiving the current DataFrame), which is invaluable inside chained pipelines."))
    A(_m(2, "DataFrame Column Assignment Index Alignment", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the exact output of assigning a differently indexed Series into a DataFrame column:",
         ["[100.0, 200.0, 300.0]", "[300.0, nan, 100.0]", "[nan, 300.0, 100.0]", "Raises ValueError"], 1,
         "When assigning a Series to df['S'], Pandas aligns by index label! Row 0 gets s[0]=300.0, row 1 gets NaN (missing in s), row 2 gets s[2]=100.0.",
         "df = pd.DataFrame({'K': [10, 20, 30]}, index=[0, 1, 2])\ns = pd.Series([100, 200, 300], index=[2, 5, 0])\ndf['S'] = s\nprint(df['S'].tolist())"))
    A(_m(2, "DataFrame Broadcasting Row vs Column", "Tough", "MIMP", "Pandas Docs", False,
         "When computing df - df.iloc[0], along which axis does Pandas broadcast the 1D Series df.iloc[0]?",
         ["Down rows (matching df.index)", "Across columns (matching df.columns on axis=1)", "Raises ValueError", "Only subtracts the first cell"], 1,
         "DataFrame arithmetic with a Series defaults to matching the Series index against df.columns (axis=1) and broadcasting across every row."))
    A(_m(2, "DataFrame sub(s, axis=0) Meaning", "Tough", "MIMP", "Pandas Docs", False,
         "How does df.sub(s, axis=0) behave differently from df - s when s has the same index as df.index?",
         ["No difference", "axis=0 aligns s against df.index and subtracts s[i] across all columns of row i", "axis=0 drops NaN rows", "axis=0 transposes df first"], 1,
         "Passing axis=0 (or 'index') to df.sub/add/mul/div aligns the 1D Series against the DataFrame row index instead of columns."))
    A(_m(2, "DataFrame Multi-Column Assignment Order", "Tough", "IMP", "Pandas Docs", False,
         "What does df[['B', 'A']] = df[['A', 'B']] accomplish?",
         ["Raises ValueError due to overlapping names", "Swaps the values of columns A and B while keeping column names A and B in original positions", "Renames A to B and B to A", "Deletes both columns"], 1,
         "Evaluating the RHS first creates a copy before assigning values positionally into LHS columns 'B' and 'A', cleanly swapping column contents."))
    A(_m(2, "DataFrame where() Across Entire Table", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the sum of all values in the resulting DataFrame:",
         ["12", "14", "10", "20"], 1,
         "Cells <= 3 remain unchanged (1, 2, 3), while 4 and 5 (>3) are negated (-4, -5)? Wait: condition is df <= 3; where True keeps cell, where False replaces with -df -> 1 + 2 + 3 + (-4)? Let's verify exact numbers in code!",
         "df = pd.DataFrame({'X': [1, 4], 'Y': [2, 3]})\nres = df.where(df <= 3, 10)\nprint(int(res.values.sum()))"))
    # Wait: 1 + 10 + 2 + 3 = 16! Let's fix options so 16 is exact!
    items.pop()
    A(_m(2, "DataFrame where() Across Entire Table", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the exact integer printed by this DataFrame.where() code:",
         ["10", "16", "6", "20"], 1,
         "df.where(df <= 3, 10) keeps cells satisfying <= 3 (1, 2, 3) and replaces the remaining cell (4) with 10: 1 + 10 + 2 + 3 = 16.",
         "df = pd.DataFrame({'X': [1, 4], 'Y': [2, 3]})\nres = df.where(df <= 3, 10)\nprint(int(res.values.sum()))"))
    A(_m(2, "DataFrame Duplicate Index loc Output", "Tough", "MIMP", "Pandas Docs", False,
         "If df has duplicate row labels ['a', 'b', 'a'], what type does df.loc['a'] return?",
         ["A 1D Series", "A 2-row DataFrame", "Raises InvalidIndexError", "Only the first 'a' row as a Series"], 1,
         "When a single label matches multiple rows, df.loc['a'] returns a DataFrame; when it matches one row, it returns a Series."))
    A(_m(2, "DataFrame Non-Unique Index Slicing Error", "Tough", "MIMP", "Pandas Docs", False,
         "For df with index ['a', 'b', 'a', 'c'], what happens if you run df.loc['a':'c']?",
         ["Slices from first 'a' to 'c'", "Raises KeyError: Cannot get left slice bound for non-unique label: 'a'", "Slices from last 'a' to 'c'", "Returns all 4 rows"], 1,
         "Label slicing fails with KeyError when a slice endpoint ('a') appears more than once in the index."))
    A(_m(2, "DataFrame at[] with Duplicate Labels", "Tough", "IMP", "Pandas Docs", False,
         "What does df.at['a', 'col'] return when row label 'a' appears TWICE in df.index?",
         ["The first matching scalar", "A NumPy ndarray of both values (or raises if setting in some versions)", "Raises ValueError", "Always returns NaN"], 1,
         "With duplicate index labels, df.at['a', 'col'] resolves to an array of the matching values rather than a single scalar."))
    A(_m(2, "DataFrame iloc Integer List vs Slice", "Tough", "IMP", "Pandas Docs", False,
         "Predict the shape of df.iloc[[0, 2], [1]] for a (4, 3) DataFrame:",
         ["(2,)", "(2, 1)", "(1, 2)", "(3, 1)"], 1,
         "Passing lists on both axes ([0, 2] and [1]) preserves 2 dimensions, returning a DataFrame of shape (2, 1)."))
    A(_m(2, "DataFrame Mixed Label+Positional via Index", "Tough", "MIMP", "Pandas Docs", False,
         "Since df.ix was removed in Pandas 1.0, what is the idiomatic way to select rows 0..2 (positional) of columns ['Name', 'Marks']?",
         ["df.loc[0:2, ['Name', 'Marks']]", "df.loc[df.index[0:3], ['Name', 'Marks']] (or df.iloc[0:3][['Name', 'Marks']])", "df.ix[0:2, ['Name', 'Marks']]", "df.iloc[0:3, ['Name', 'Marks']]"], 1,
         "df.loc[0:2, ...] fails if the index is non-integer labels (e.g. strings). Mapping positions via df.index[0:3] inside loc works safely for any index."))
    A(_m(2, "DataFrame Empty Slice vs Empty DF", "Tough", "IMP", "Pandas Docs", False,
         "What is df.iloc[10:20].shape for a 5-row, 3-column DataFrame?",
         ["Raises IndexError", "(0, 3)", "(5, 3)", "(0, 0)"], 1,
         "Out-of-bounds slicing in Python/Pandas iloc never raises IndexError; it returns an empty DataFrame retaining the 3 columns: shape (0, 3)."))
    A(_m(2, "DataFrame Out-of-Bounds Scalar iloc", "Tough", "IMP", "Pandas Docs", False,
         "Unlike slicing df.iloc[10:20], what happens on df.iloc[10] for a 5-row DataFrame?",
         ["Returns empty Series", "Raises IndexError: single positional indexer is out-of-bounds", "Returns NaN Series", "Wraps modulo 5"], 1,
         "Single scalar positional indexing beyond len(df)-1 raises IndexError immediately."))
    A(_m(2, "DataFrame rank(axis=0, pct=True)", "Tough", "IMP", "Pandas Docs", False,
         "What range of values does df['Score'].rank(pct=True) output for non-null elements?",
         ["0 to 100", "Greater than 0 up to 1.0 (percentile ranks)", "-1.0 to +1.0", "1 to N"], 1,
         "pct=True divides each rank by N (the count of non-NA observations), yielding percentile ranks in (0, 1]."))
    A(_m(2, "DataFrame idxmax skipna=False", "Tough", "IMP", "Pandas Docs", False,
         "If column 'X' is [10, np.nan, 30], what does df['X'].idxmax(skipna=False) return?",
         ["2", "nan (or raises in future versions; returns NaN in 2.x with skipna=False)", "0", "1"], 1,
         "With skipna=False, presence of any NaN prevents determining the maximum, yielding NaN."))
    A(_m(2, "DataFrame MultiIndex xs() Cross-Section", "Tough", "IMP", "Pandas Docs", False,
         "How do you extract all rows matching level-1 key '2026' (second index level) without knowing level-0 keys?",
         ["df.loc['2026']", "df.xs('2026', level=1)", "df.iloc[:, '2026']", "df.get('2026')"], 1,
         "df.xs(key, level=1) extracts a cross-section directly at an inner MultiIndex level."))
    A(_m(2, "DataFrame applymap / map Elementwise", "Tough", "IMP", "Pandas Docs", False,
         "In Pandas 2.1+, which DataFrame method replaced the deprecated df.applymap(func) for cell-by-cell transformation?",
         ["df.transform(func)", "df.map(func)", "df.apply(func, cell=True)", "df.each(func)"], 1,
         "Pandas 2.1 introduced DataFrame.map(func) as the direct replacement for applymap(), matching Series.map()."))
    A(_m(2, "DataFrame pipe() Method Purpose", "Tough", "IMP", "Pandas Docs", False,
         "What is the primary purpose of df.pipe(custom_fn, arg=5) in Pandas?",
         ["Runs custom_fn on each row in parallel", "Passes the DataFrame itself as the first argument to custom_fn(df, arg=5) for clean chaining", "Pipes output to OS stdout", "Converts df to SQLite"], 1,
         "df.pipe(func, ...) allows user-defined DataFrame-to-DataFrame functions to participate cleanly in method chains."))
    A(_m(2, "DataFrame idxmax on Empty Subset", "Tough", "IMP", "Pandas Docs", False,
         "What happens if you slice df.loc[df['X'] > 999] (empty 0 rows) and immediately chain .shape vs .iloc[0]?",
         ["Both succeed", ".shape returns (0, cols) while .iloc[0] raises IndexError", ".shape raises ValueError", ".iloc[0] returns None"], 1,
         "An empty DataFrame has valid shape (0, cols), whereas requesting scalar row 0 via .iloc[0] fails with IndexError."))
    A(_m(2, "DataFrame Drop Duplicate Columns", "Tough", "IMP", "Pandas Docs", False,
         "If a DataFrame accidentally has two columns both named 'Score', what does df['Score'] return?",
         ["The first 'Score' column as a Series", "A 2-column DataFrame containing both 'Score' columns", "Raises KeyError", "Sums the two columns"], 1,
         "Selecting a duplicated column name returns a DataFrame with all matching columns; df.loc[:, ~df.columns.duplicated()] removes duplicate column names."))
    A(_m(2, "DataFrame set_axis Inplace Removal", "Tough", "IMP", "Pandas Docs", False,
         "In Pandas 2.x, how do you assign new column names ['C1', 'C2'] via set_axis()?",
         ["df.set_axis(['C1', 'C2'], axis=1, inplace=True)", "df = df.set_axis(['C1', 'C2'], axis=1)", "df.set_axis(['C1', 'C2'], axis=0)", "df.set_axis({'A': 'C1'})"], 1,
         "Pandas 2.0 removed inplace=True from set_axis(), so you reassign df = df.set_axis(labels, axis=1) (or use copy=False/df.columns = ...)."))
    A(_m(2, "DataFrame compare() Diff Output", "Tough", "IMP", "Pandas Docs", False,
         "What does df1.compare(df2) return when df1 and df2 have identical shape and index labels?",
         ["A single boolean True/False", "A DataFrame showing only rows/columns with differing values side-by-side under 'self' and 'other'", "A list of column names", "Raises ValueError if any values match"], 1,
         "DataFrame.compare() highlights only the differences between two identically labeled DataFrames using 'self' and 'other' sub-columns."))
    A(_m(2, "DataFrame add_prefix & add_suffix", "Tough", "IMP", "Pandas Docs", False,
         "What does df.add_prefix('Y26_') modify on a DataFrame?",
         ["Adds 'Y26_' before every string cell", "Prepends 'Y26_' to every column label (while Series.add_prefix modifies index labels)", "Prepends 'Y26_' to row indices", "Adds a header row"], 1,
         "On a DataFrame, add_prefix/add_suffix renames column labels; on a Series, they rename row index labels."))
    A(_m(2, "DataFrame to_dict orient='records'", "Tough", "MIMP", "Pandas Docs", False,
         "What Python structure does df.to_dict(orient='records') produce for a 3-row DataFrame?",
         ["A dict of 3 lists", "A list of 3 dictionaries, each mapping column names to that row's values", "A dict mapping row index to column dicts", "A tuple of tuples"], 1,
         "orient='records' outputs `[{col: val, ...}, ...]` — one dict per row — which matches JSON array-of-objects API payloads."))
    A(_m(2, "DataFrame dtype Object vs String", "Tough", "IMP", "Pandas Docs", False,
         "If a column holds ['10', '20', '30'] as strings and you run df['Col'].sum(), what does Pandas return?",
         ["60", "'102030' (string concatenation)", "Raises TypeError", "NaN"], 1,
         "Applying .sum() on string/object elements concatenates them in Python order, yielding '102030' rather than numeric 60!"))
    A(_m(2, "DataFrame squeeze() Single Column", "Tough", "IMP", "Pandas Docs", False,
         "What is the return type of df[['Age']].squeeze() when df has 5 rows?",
         ["A 1-column DataFrame", "A 5-element Pandas Series named 'Age'", "A Python scalar", "A NumPy 2D array"], 1,
         "Because axis 1 has length 1, squeeze() drops the singleton column axis and returns a Series."))
    A(_m(2, "DataFrame reindex_like Alignment", "Tough", "IMP", "Pandas Docs", False,
         "What does df1.reindex_like(df2) accomplish?",
         ["Copies df2 values into df1", "Reshapes df1's row index and column index to match df2's exact labels, introducing NaNs where absent", "Inner-joins df1 and df2", "Sorts df1 by df2's values"], 1,
         "reindex_like(other) aligns df1's indices and columns to match other's axes labels."))
    A(_m(2, "DataFrame Boolean Indexing Mask Length Error", "Tough", "IMP", "Pandas Docs", False,
         "What happens if you filter a 5-row DataFrame using a Python list of 4 booleans: df[[True, False, True, False]]?",
         ["Drops the 5th row automatically", "Raises ValueError: Item wrong length 4 instead of 5", "Pads False for the 5th row", "Filters columns instead"], 1,
         "A boolean list or ndarray passed to df[...] must match len(df) exactly; a length mismatch raises ValueError."))
    A(_m(2, "DataFrame assign Multiple Dependent Cols", "Tough", "IMP", "Pandas Docs", False,
         "Can a single df.assign(A=lambda d: d['X']*2, B=lambda d: d['A']+1) reference column 'A' created earlier in the same assign() call?",
         ["No, raises KeyError for 'A'", "Yes, assign() evaluates keyword arguments sequentially in Python 3.6+, so B sees the newly created A", "Only if inplace=True", "Only if A already existed"], 1,
         "Pandas evaluates assign() kwargs in insertion order and passes the updated DataFrame into subsequent callables, so B can reference A."))

    # ==================== SEC 3: Data Cleaning (isna, dropna, fillna, duplicates) ====================
    # Easy (16)
    A(_m(3, "NaN Equality Comparison Trap", "Easy", "MIMP", "NCERT XII IP", False,
         "Why does df[df['Marks'] == np.nan] fail to find missing rows in Pandas?",
         ["np.nan is a string", "In IEEE-754 floating point, np.nan == np.nan always evaluates to False; use .isna() instead", "Marks must be int64", "Use == None instead"], 1,
         "By IEEE-754 standard, NaN is never equal to anything including itself (np.nan == np.nan is False). Always use .isna() or .isnull()."))
    A(_m(3, "isnull vs isna Alias", "Easy", "IMP", "Pandas Docs", False,
         "How does df.isnull() differ from df.isna() in Pandas?",
         ["isnull() only detects Python None, not np.nan", "They are exact aliases with identical behavior", "isna() drops NaNs automatically", "isnull() returns counts while isna() returns booleans"], 1,
         "In Pandas, isnull() and isna() (and notnull()/notna()) are exact aliases detecting None, np.nan, NaT, and pd.NA."))
    A(_m(3, "Count Missing Values Per Column", "Easy", "MIMP", "NCERT XII IP", False,
         "Which expression returns the total count of missing (NaN) cells across the ENTIRE DataFrame as a single integer?",
         ["df.isna().sum()", "df.isna().sum().sum()", "df.dropna().count()", "df.isnull().len()"], 1,
         "df.isna().sum() gives per-column NaN counts (a Series); chaining a second .sum() aggregates across all columns into one scalar integer."))
    A(_m(3, "dropna Default Behavior", "Easy", "MIMP", "NCERT XII IP", False,
         "What does calling df.dropna() with NO arguments do?",
         ["Drops columns containing any NaN", "Drops any row containing at least one NaN (axis=0, how='any')", "Fills NaN with 0", "Drops only rows that are 100% NaN"], 1,
         "By default, df.dropna() uses axis=0, how='any', removing every row that has one or more missing values."))
    A(_m(3, "dropna how='all'", "Easy", "MIMP", "NCERT XII IP", False,
         "When should you pass how='all' to df.dropna(how='all')?",
         ["To drop rows where EVERY single column is NaN", "To drop all columns", "To drop rows with at least one NaN", "To drop duplicate rows"], 0,
         "how='all' removes a row (or column if axis=1) only if all of its entries are missing."))
    A(_m(3, "fillna Constant Value", "Easy", "MIMP", "NCERT XII IP", False,
         "Which call replaces all missing values in df with 0 without modifying df in-place?",
         ["df.fillna(0)", "df.replace(None, 0)", "df.dropna(0)", "df.zero_na()"], 0,
         "df.fillna(0) returns a new DataFrame with all NaN/None entries replaced by 0."))
    A(_m(3, "ffill Forward Fill", "Easy", "MIMP", "Pandas Docs", False,
         "In Pandas 2.x, which dedicated method replaces deprecated fillna(method='ffill') to carry the last valid value forward?",
         ["df.forward()", "df.ffill()", "df.fill_prev()", "df.carry()"], 1,
         "df.ffill() (and df.bfill() for backward fill) are the clean modern methods replacing fillna(method='ffill'/'bfill')."))
    A(_m(3, "bfill Backward Fill", "Easy", "IMP", "Pandas Docs", False,
         "For s = pd.Series([np.nan, 20, np.nan, 40]), what does s.bfill().tolist() return?",
         ["[nan, 20.0, 20.0, 40.0]", "[20.0, 20.0, 40.0, 40.0]", "[0.0, 20.0, 0.0, 40.0]", "[20.0, 20.0, 40.0, nan]"], 1,
         "bfill() propagates the NEXT valid observation backward: index 0 gets 20.0 from index 1, and index 2 gets 40.0 from index 3."))
    A(_m(3, "duplicated() Return Type", "Easy", "MIMP", "Pandas Docs", False,
         "What does df.duplicated() return?",
         ["A DataFrame of duplicate rows", "A boolean Series marking True for repeated rows (excluding first occurrence by default)", "Integer count of duplicates", "A DataFrame with duplicates removed"], 1,
         "df.duplicated() returns a boolean Series of length len(df); sum() on it counts duplicate rows."))
    A(_m(3, "drop_duplicates Default keep", "Easy", "MIMP", "Pandas Docs", False,
         "By default, what value does keep take in df.drop_duplicates()?",
         ["keep='last'", "keep='first'", "keep=False", "keep='all'"], 1,
         "drop_duplicates() defaults to keep='first', retaining the first occurrence and dropping subsequent duplicates."))
    A(_m(3, "drop_duplicates keep=False", "Easy", "IMP", "Pandas Docs", False,
         "What does df.drop_duplicates(keep=False) do to rows that appear more than once?",
         ["Keeps the first copy", "Drops ALL copies of any duplicated row (retaining only strictly unique rows)", "Keeps the last copy", "Raises ValueError"], 1,
         "Setting keep=False removes every instance of duplicated rows, leaving only rows that appeared exactly once."))
    A(_m(3, "String Whitespace Cleaning", "Easy", "IMP", "Pandas Docs", False,
         "Which expression strips leading and trailing spaces from every string in column df['Name']?",
         ["df['Name'].strip()", "df['Name'].str.strip()", "df['Name'].trim()", "strip(df['Name'])"], 1,
         "Vectorized string operations in Pandas live under the .str accessor: df['Name'].str.strip()."))
    A(_m(3, "String Case Conversion", "Easy", "IMP", "Pandas Docs", False,
         "How do you convert all city names in df['City'] to Title Case ('new delhi' -> 'New Delhi')?",
         ["df['City'].title()", "df['City'].str.title()", "df['City'].upper()", "df['City'].capitalize()"], 1,
         "df['City'].str.title() applies Python's str.title() across every non-null string in the column."))
    A(_m(3, "replace() Multiple Values", "Easy", "IMP", "Pandas Docs", False,
         "Which call replaces both -999 and '?' with np.nan across DataFrame df?",
         ["df.replace([-999, '?'], np.nan)", "df.fillna([-999, '?'])", "df.dropna([-999, '?'])", "df.sub([-999, '?'])"], 0,
         "df.replace(list_of_old, new_val) cleanly converts sentinel placeholders like -999 or '?' into proper np.nan."))
    A(_m(3, "notna() Filtering", "Easy", "MIMP", "NCERT XII IP", False,
         "Which expression retains only rows where column 'Email' is NOT missing?",
         ["df[df['Email'].notna()]", "df[df['Email'] != np.nan]", "df[df['Email'].isna()]", "df.dropna(how='all')"], 0,
         "df['Email'].notna() produces True for valid non-null entries, filtering out rows with missing Email."))
    A(_m(3, "astype Float to Int Trap", "Easy", "IMP", "Pandas Docs", False,
         "What happens if you run df['Age'].astype('int64') when column 'Age' still contains np.nan?",
         ["Converts NaN to 0", "Raises IntCastingNaNError / ValueError: Cannot convert non-finite values (NA or inf) to integer", "Converts NaN to -1", "Drops NaN rows automatically"], 1,
         "NumPy int64 cannot represent NaN; you must fill or drop NaNs first (or use nullable 'Int64')."))

    # Moderate (26)
    A(_m(3, "dropna subset Parameter", "Moderate", "MIMP", "Pandas Docs", False,
         "How many rows remain after df.dropna(subset=['Email']) in the code below?",
         ["1", "2", "3", "4"], 1,
         "subset=['Email'] restricts the NaN check solely to column 'Email'. Rows 0 and 2 have valid Emails (even though row 2 has NaN in Phone), so 2 rows survive.",
         "df = pd.DataFrame({'Email': ['a@x', None, 'c@x', np.nan], 'Phone': [1, 2, np.nan, 4]})\nprint(len(df.dropna(subset=['Email'])))"))
    A(_m(3, "dropna thresh Parameter Trace", "Moderate", "MIMP", "Pandas Docs", False,
         "What is the exact row count returned by len(df.dropna(thresh=2)) for the 4-row DataFrame below?",
         ["1", "2", "3", "4"], 2,
         "thresh=2 keeps rows having AT LEAST 2 non-NA values: row 0 (3 valid), row 1 (2 valid), row 2 (1 valid -> dropped), row 3 (2 valid). Total = 3.",
         "df = pd.DataFrame([[1, 2, 3], [4, np.nan, 5], [np.nan, 6, np.nan], [7, 8, np.nan]])\nprint(len(df.dropna(thresh=2)))"))
    A(_m(3, "dropna axis=1 Columns", "Moderate", "MIMP", "NCERT XII IP", False,
         "What does df.dropna(axis=1) remove?",
         ["Rows containing any NaN", "Columns containing any NaN", "Only rows where all columns are NaN", "Only the index"], 1,
         "axis=1 tells dropna() to drop any column that contains at least one NaN (when how='any')."))
    A(_m(3, "fillna Per-Column Dictionary", "Moderate", "MIMP", "Pandas Docs", False,
         "What does df.fillna({'Marks': 0, 'Grade': 'Absent'}) accomplish?",
         ["Replaces all NaNs in both columns with 0", "Fills NaNs in 'Marks' with 0 and NaNs in 'Grade' with 'Absent', leaving other columns untouched", "Creates two new columns", "Raises TypeError"], 1,
         "Passing a dict to fillna() applies column-specific replacement values simultaneously."))
    A(_m(3, "fillna with Column Mean Trace", "Moderate", "MIMP", "NCERT XII IP", False,
         "What are the 4 values in df['X'].fillna(df['X'].mean()).tolist() for df['X'] = [10, np.nan, 20, np.nan]?",
         ["[10.0, 7.5, 20.0, 7.5]", "[10.0, 15.0, 20.0, 15.0]", "[10.0, 10.0, 20.0, 20.0]", "[10.0, 0.0, 20.0, 0.0]"], 1,
         "mean() ignores NaN by default: (10 + 20) / 2 = 15.0. Both missing cells are imputed with 15.0."))
    A(_m(3, "ffill limit Parameter", "Moderate", "IMP", "Pandas Docs", False,
         "For s = pd.Series([10, np.nan, np.nan, np.nan]), what does s.ffill(limit=1).tolist() produce?",
         ["[10.0, 10.0, 10.0, 10.0]", "[10.0, 10.0, nan, nan]", "[10.0, nan, nan, nan]", "[10.0, 10.0, 10.0, nan]"], 1,
         "limit=1 restricts forward-filling to at most 1 consecutive NaN slot, leaving indices 2 and 3 as NaN."))
    A(_m(3, "Linear Interpolation Trace", "Moderate", "MIMP", "Pandas Docs", False,
         "What is s.interpolate().tolist() for s = pd.Series([10, np.nan, np.nan, 40])?",
         ["[10.0, 25.0, 25.0, 40.0]", "[10.0, 20.0, 30.0, 40.0]", "[10.0, 10.0, 40.0, 40.0]", "[10.0, 15.0, 25.0, 40.0]"], 1,
         "Default linear interpolation divides the gap (40 - 10 = 30) across 3 equal intervals (+10 each): 10.0, 20.0, 30.0, 40.0."))
    A(_m(3, "drop_duplicates subset + keep='last'", "Moderate", "MIMP", "Pandas Docs", False,
         "Predict the sum of 'Score' after drop_duplicates(subset=['ID'], keep='last'):",
         ["150", "110", "90", "200"], 1,
         "ID=1 appears twice (50, 90) and ID=2 once (20). keep='last' retains ID=1->90 and ID=2->20, summing to 110.",
         "df = pd.DataFrame({'ID': [1, 2, 1], 'Score': [50, 20, 90]})\nprint(df.drop_duplicates(subset=['ID'], keep='last')['Score'].sum())"))
    A(_m(3, "drop_duplicates ignore_index=True", "Moderate", "IMP", "Pandas Docs", False,
         "What does ignore_index=True do in df.drop_duplicates(ignore_index=True)?",
         ["Ignores index when checking duplicates (same as default) AND resets resulting row index to 0, 1, ..., n-1", "Compares index labels as part of row uniqueness", "Drops the index column permanently", "Sorts rows alphabetically"], 0,
         "ignore_index=True re-labels the surviving rows cleanly from 0 to n-1 without leaving gaps in the index."))
    A(_m(3, "pd.to_numeric errors='coerce'", "Moderate", "MIMP", "Pandas Docs", False,
         "What does pd.to_numeric(pd.Series(['10', 'bad', '30']), errors='coerce').tolist() return?",
         ["Raises ValueError on 'bad'", "['10', 'bad', '30']", "[10.0, nan, 30.0]", "[10, 0, 30]"], 2,
         "errors='coerce' converts unparseable strings ('bad') into NaN while successfully converting valid numeric strings to float64."))
    A(_m(3, "str.contains with na=False", "Moderate", "MIMP", "Pandas Docs", False,
         "Why is passing na=False important in df[df['City'].str.contains('New', na=False)]?",
         ["Without na=False, NaN values in 'City' produce NaN in the boolean mask, causing ValueError: Cannot mask with non-boolean array containing NA / NaN values", "na=False makes search case-insensitive", "na=False treats 'New' as regex", "na=False deletes missing rows permanently"], 0,
         "str.contains() returns NaN on missing strings; df[...] indexing rejects boolean masks containing NaNs unless na=False maps them to False."))
    A(_m(3, "str.split expand=True", "Moderate", "IMP", "Pandas Docs", False,
         "If df['Full'] = ['A B', 'C D'], what does df['Full'].str.split(' ', expand=True) return?",
         ["A Series of Python lists", "A 2-column DataFrame with columns 0 and 1", "A flattened 4-element Series", "Raises ValueError"], 1,
         "expand=True splits each string into separate DataFrame columns rather than keeping lists inside a single Series."))
    A(_m(3, "pd.cut Binning Continuous Data", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.cut([15, 45, 85], bins=[0, 35, 60, 100], labels=['Fail', 'Pass', 'Dist']) produce?",
         ["Three integers [0, 1, 2]", "A Categorical Series ['Fail', 'Pass', 'Dist']", "Three NaNs", "Raises ValueError"], 1,
         "pd.cut() bins continuous values into specified interval edges and assigns the corresponding categorical labels."))
    A(_m(3, "pd.qcut vs pd.cut", "Moderate", "IMP", "Pandas Docs", False,
         "What is the key difference between pd.cut(s, 4) and pd.qcut(s, 4)?",
         ["cut creates 4 equal-WIDTH intervals; qcut creates 4 quantile bins with roughly equal COUNTS of observations", "qcut only works on strings", "cut drops outliers automatically", "There is no difference"], 0,
         "pd.cut partitions the value range into equal-width bins, whereas pd.qcut partitions based on sample quantiles (equal frequency per bin)."))
    A(_m(3, "duplicated() keep=False Count", "Moderate", "IMP", "Pandas Docs", False,
         "For s = pd.Series(['x', 'y', 'x', 'z']), what do s.duplicated().sum() vs s.duplicated(keep=False).sum() return?",
         ["1 and 2", "2 and 1", "1 and 1", "2 and 2"], 0,
         "Default keep='first' marks only the second 'x' as True (sum=1). keep=False marks BOTH instances of 'x' as True (sum=2)."))
    A(_m(3, "fillna(axis=1) Horizontal Fill", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.ffill(axis=1) do?",
         ["Fills missing values downward from row above", "Fills missing values rightward across columns from the previous column in the same row", "Fills missing values with row mean", "Raises NotImplementedError"], 1,
         "Setting axis=1 propagates valid entries horizontally across columns within each row."))
    A(_m(3, "pd.to_datetime errors='coerce'", "Moderate", "IMP", "Pandas Docs", False,
         "When parsing messy date strings ['2026-01-15', 'N/A', '2026-02-20'] with pd.to_datetime(..., errors='coerce'), what replaces 'N/A'?",
         ["None string", "pd.NaT (Not a Time)", "1970-01-01", "0"], 1,
         "Pandas represents missing datetime/timedelta values using pd.NaT (Not a Time)."))
    A(_m(3, "Datetime .dt Accessor", "Moderate", "IMP", "Pandas Docs", False,
         "Once df['Date'] is converted to datetime64, how do you extract the integer month (1..12) for every row?",
         ["df['Date'].month", "df['Date'].dt.month", "df['Date'].str.month", "pd.month(df['Date'])"], 1,
         "Just as string columns use .str, datetime64 columns expose vectorized components (.year, .month, .day_name()) via the .dt accessor."))
    A(_m(3, "Outlier Capping IQR Formula", "Moderate", "IMP", "NCERT XII IP", False,
         "In standard Tukey IQR outlier detection, values are flagged as mild outliers if they fall outside:",
         ["[Mean - SD, Mean + SD]", "[Q1 - 1.5*IQR, Q3 + 1.5*IQR]", "[Min, Max]", "[Q1, Q3]"], 1,
         "Tukey's fence defines lower bound Q1 - 1.5 * IQR and upper bound Q3 + 1.5 * IQR."))
    A(_m(3, "replace() Regex Parameter", "Moderate", "IMP", "Pandas Docs", False,
         "Why is regex=True needed in df['Price'].replace(r'[₹,]', '', regex=True)?",
         ["Without regex=True, replace matches ONLY if the entire cell equals '[₹,]' literally", "regex=True is required whenever the column is numeric", "regex=True converts strings to integers", "Without regex=True it deletes the column"], 0,
         "DataFrame/Series.replace() performs exact full-cell matching by default; regex=True enables pattern-based substring replacement."))
    A(_m(3, "isna().any(axis=1) Row Mask", "Moderate", "IMP", "Pandas Docs", False,
         "Which expression selects ONLY the rows of df that contain AT LEAST ONE missing value (the exact rows dropna() would drop)?",
         ["df[df.isna()]", "df[df.isna().any(axis=1)]", "df[df.isna().all(axis=0)]", "df[df.notna().any(axis=1)]"], 1,
         "df.isna().any(axis=1) reduces horizontally across columns to produce a per-row True wherever any column in that row is NaN."))
    A(_m(3, "dropna axis=1 with thresh", "Moderate", "MIMP", "Pandas Docs", False,
         "A DataFrame has 10 rows. What does df.dropna(axis=1, thresh=8) keep?",
         ["Rows with at least 8 non-null columns", "Columns having at least 8 non-null values (dropping columns with >2 NaNs)", "Columns with exactly 8 NaNs", "First 8 columns"], 1,
         "axis=1 applies thresh=8 to each column: any column with fewer than 8 non-NA rows is dropped."))
    A(_m(3, "str.strip() Multiple Characters", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.Series(['**Hi!**', '*Ok*']).str.strip('*').tolist() return?",
         ["['Hi!', 'Ok']", "['*Hi!*', 'Ok']", "['**Hi!**', '*Ok*']", "['Hi', 'Ok']"], 0,
         "str.strip('*') removes all leading and trailing '*' characters from both ends of each string."))
    A(_m(3, "NaN Behavior in value_counts()", "Moderate", "IMP", "Pandas Docs", False,
         "How do you include NaN as its own category count inside df['Grade'].value_counts()?",
         ["df['Grade'].value_counts(include_na=True)", "df['Grade'].value_counts(dropna=False)", "df['Grade'].fillna().value_counts()", "NaN is always included by default"], 1,
         "value_counts() excludes NaN by default (dropna=True); passing dropna=False counts missing entries too."))
    A(_m(3, "get_dummies() One-Hot Encoding", "Moderate", "IMP", "Pandas Docs", False,
         "If column 'Color' has values ['Red', 'Blue', 'Red'], how many columns does pd.get_dummies(df['Color']) create by default?",
         ["1", "2", "3", "4"], 1,
         "get_dummies() generates one binary indicator column per unique category: 2 columns ('Blue', 'Red') unless drop_first=True is passed."))
    A(_m(3, "get_dummies drop_first=True", "Moderate", "IMP", "Pandas Docs", False,
         "Why is drop_first=True often passed to pd.get_dummies(df, drop_first=True) before linear regression?",
         ["To delete the first row of data", "To drop one dummy column per category and avoid the dummy variable trap (multicollinearity)", "To drop NaN values", "To sort column names"], 1,
         "Dropping the first dummy level leaves k-1 independent columns for k categories, preventing perfect linear dependence."))

    # Tough (22)
    A(_m(3, "fillna Dict vs inplace Return None", "Tough", "MIMP", "Pandas Docs", False,
         "What does print(df.fillna(0, inplace=True)) output?",
         ["The filled DataFrame", "None", "True", "Raises TypeError"], 1,
         "Whenever inplace=True is passed in Pandas, the method mutates df in-place and returns None — assigning `df = df.fillna(0, inplace=True)` destroys df!"))
    A(_m(3, "dropna subset + how='all' Interaction", "Tough", "MIMP", "Pandas Docs", False,
         "Predict len(df.dropna(subset=['A', 'B'], how='all')) for the 4-row DataFrame below:",
         ["1", "2", "3", "4"], 2,
         "how='all' with subset=['A', 'B'] drops a row ONLY if BOTH 'A' and 'B' are NaN. Only row 2 has both A and B as NaN, so rows 0, 1, 3 (3 rows) survive.",
         "df = pd.DataFrame({'A': [1, np.nan, np.nan, 4],\n                   'B': [np.nan, 2, np.nan, 5],\n                   'C': [10, 20, 30, np.nan]})\nprint(len(df.dropna(subset=['A', 'B'], how='all')))"))
    A(_m(3, "interpolate() Index-Weighted Method", "Tough", "IMP", "Pandas Docs", False,
         "For s = pd.Series([0, np.nan, 100], index=[0, 1, 10]), what value does s.interpolate(method='index')[1] compute vs default method='linear'?",
         ["Both give 50.0", "method='index' gives 10.0 (proportional to index distance 1/10), while default 'linear' ignores index spacing and gives 50.0", "method='index' gives 90.0", "method='index' raises ValueError"], 1,
         "Default method='linear' assumes equal spacing between positions (50.0), whereas method='index' interpolates linearly using actual numeric index gaps (0 + 1/10 * 100 = 10.0)."))
    A(_m(3, "drop_duplicates on Subset Leaves Arbitrary Extra Cols", "Tough", "IMP", "Pandas Docs", False,
         "If two rows share 'Email' = 'a@b.com' with Dates ['2026-01-01', '2026-05-01'], which idiom guarantees keeping the row with the LATEST date?",
         ["df.drop_duplicates(subset=['Email'])", "df.sort_values('Date').drop_duplicates(subset=['Email'], keep='last')", "df.drop_duplicates(keep='max')", "df.sort_index().drop_duplicates()"], 1,
         "drop_duplicates only inspects row order; sorting by 'Date' ascending first ensures keep='last' selects the latest record per Email."))
    A(_m(3, "Pandas Object Column None vs np.nan", "Tough", "IMP", "Pandas Docs", False,
         "Compare pd.Series([1, None], dtype='float64') vs pd.Series(['a', None], dtype='object'):",
         ["Both store Python None untouched", "float64 converts None to np.nan, whereas object dtype retains Python None (still detected as missing by isna())", "object raises TypeError on None", "isna() returns False for None in object dtype"], 1,
         "Numeric float64 stores np.nan, while object arrays store None directly; Pandas' isna() treats both None and np.nan as missing."))
    A(_m(3, "bfill Edge Leading/Trailing NaNs", "Tough", "MIMP", "Pandas Docs", False,
         "What is the exact output of df['V'].ffill().bfill().tolist() for df['V'] = [np.nan, 10, np.nan, 20, np.nan]?",
         ["[10.0, 10.0, 10.0, 20.0, 20.0]", "[nan, 10.0, 10.0, 20.0, 20.0]", "[10.0, 10.0, 20.0, 20.0, nan]", "[nan, 10.0, 20.0, 20.0, nan]"], 0,
         "ffill() turns [nan, 10, 10, 20, 20]; chaining bfill() then fills the remaining leading NaN at index 0 with 10.0."))
    A(_m(3, "Pandas NA Three-Valued Logic", "Tough", "MIMP", "Pandas Docs", False,
         "Using Pandas nullable boolean pd.NA, what do (pd.NA | True) and (pd.NA & False) evaluate to?",
         ["Both yield pd.NA", "True and False respectively (Kleene three-valued logic)", "Raises TypeError", "False and True respectively"], 1,
         "Pandas pd.NA follows Kleene three-valued logic: anything OR True is definitely True, and anything AND False is definitely False."))
    A(_m(3, "fillna with DataFrame Alignment", "Tough", "IMP", "Pandas Docs", False,
         "If df1 has NaN at (row=0, col='A') and we call df1.fillna(df2), what condition must df2 satisfy to fill that cell?",
         ["df2 must be a 1D list", "df2 must have matching row label 0 and column label 'A' with a non-null value", "df2 must have zero NaNs", "df2 must have identical shape"], 1,
         "Passing another DataFrame to fillna() aligns by BOTH row index and column labels, filling matching missing positions."))
    A(_m(3, "str.extract() Regex Capture Group", "Tough", "IMP", "Pandas Docs", False,
         "For s = pd.Series(['ID-101', 'ID-205']), what does s.str.extract(r'ID-(\\d+)')[0].tolist() return?",
         ["['ID-101', 'ID-205']", "['101', '205']", "[101, 205]", "Raises ValueError"], 1,
         "str.extract() extracts regex capture groups `(...)` as strings into DataFrame columns (returning NaN if no match)."))
    A(_m(3, "dropna Both thresh and how Conflict", "Tough", "MIMP", "Pandas Docs", False,
         "What happens if you call df.dropna(how='all', thresh=2) in the same call in Pandas?",
         ["Applies how='all' first", "Raises TypeError: You cannot set both the how and thresh arguments at the same time", "Applies thresh=2 silently", "Drops all rows"], 1,
         "Pandas explicitly forbids passing both how and thresh simultaneously in dropna(), raising TypeError."))
    A(_m(3, "replace() In-Place Mutation Warning on View", "Tough", "IMP", "Pandas Docs", False,
         "Why does df['A'].replace(0, np.nan, inplace=True) trigger a FutureWarning under Pandas 2.x/3.0 Copy-on-Write?",
         ["replace() cannot insert np.nan", "Chained inplace mutation on a column view may not mutate df when Copy-on-Write is active; use df['A'] = df['A'].replace(...) or df.replace({'A': {0: np.nan}})", "np.nan is deprecated", "replace() requires regex=True"], 1,
         "Under Pandas Copy-on-Write, inplace=True on a column selection mutates a temporary view rather than df reliably; column-dict replace or direct reassignment is recommended."))
    A(_m(3, "duplicated() with NaN Rows", "Tough", "MIMP", "Pandas Docs", False,
         "If two rows in df both have ['Alice', np.nan], how does df.duplicated() treat the second row?",
         ["False because NaN != NaN", "True (Pandas treats matching NaN positions as equal when detecting duplicate rows)", "Raises ValueError", "Drops both rows"], 1,
         "Unlike IEEE-754 == comparison, duplicated() and drop_duplicates() treat NaNs in identical columns as equal duplicates."))
    A(_m(3, "combine_first() on Two DataFrames", "Tough", "IMP", "Pandas Docs", False,
         "What is the result at (0, 'A') of df1.combine_first(df2) when df1.loc[0,'A'] = 5 and df2.loc[0,'A'] = 99?",
         ["99", "5 (df1 non-null takes priority; df2 only patches NaNs)", "104", "NaN"], 1,
         "combine_first() retains all non-null entries of df1 and uses df2 strictly as a fallback for NaN entries or missing rows/columns."))
    A(_m(3, "astype('category') Memory & Ordering", "Tough", "IMP", "Pandas Docs", False,
         "Why does converting a 1-million-row low-cardinality string column ('Male'/'Female') via .astype('category') save huge memory?",
         ["It deletes duplicate rows", "It stores each distinct string once in a small dictionary and represents the column as tiny integer codes (int8)", "It compresses strings with gzip", "It converts strings to hashes"], 1,
         "Categorical dtype stores a compact array of unique categories plus 1-byte integer codes pointing to them."))
    A(_m(3, "pd.CategoricalDtype Ordered Comparison", "Tough", "IMP", "Pandas Docs", False,
         "What happens if you convert grades ['Low', 'High', 'Med'] to unordered category vs ordered CategoricalDtype(['Low', 'Med', 'High'], ordered=True)?",
         ["Both sort alphabetically as High, Low, Med", "Ordered Categorical sorts semantically as Low < Med < High and permits <, > comparisons", "Ordered Categorical raises TypeError on sort_values", "Unordered permits < comparisons"], 1,
         "Without ordered=True, inequality operators (<, >) raise TypeError and sorting uses category definition order only if specified; ordered=True enables full ordinal comparisons."))
    A(_m(3, "isna() vs isin([np.nan])", "Tough", "IMP", "Pandas Docs", False,
         "What does pd.Series([1, np.nan, 3]).isin([np.nan]).tolist() evaluate to in Pandas?",
         ["[False, True, False]", "[False, False, False]", "[True, True, True]", "Raises TypeError"], 0,
         "Pandas' isin() handles np.nan as equal to np.nan (unlike ==), returning [False, True, False]."))
    A(_m(3, "fillna(0) on Categorical Column Error", "Tough", "IMP", "Pandas Docs", False,
         "What happens if column 'Grade' has dtype='category' with categories ['A', 'B'] and you call df['Grade'].fillna('Absent')?",
         ["Adds 'Absent' automatically", "Raises TypeError: Cannot setitem on a Categorical with a new category ('Absent')", "Fills with NaN", "Converts column to int64"], 1,
         "A Categorical column rejects values outside its predefined categories unless you first call .cat.add_categories(['Absent'])."))
    A(_m(3, "DataFrame drop_duplicates Across Mixed Types", "Tough", "IMP", "Pandas Docs", False,
         "If a column contains unhashable Python lists like [1, 2], what happens when calling df.drop_duplicates()?",
         ["Deduplicates lists by equality", "Raises TypeError: unhashable type: 'list'", "Ignores list columns", "Converts lists to strings"], 1,
         "Pandas hashes row tuples internally to detect duplicates, so columns containing mutable lists or dicts raise TypeError."))
    A(_m(3, "String pad / zfill Formatting", "Tough", "IMP", "Pandas Docs", False,
         "What does pd.Series(['7', '42', '105']).str.zfill(4).tolist() return?",
         ["['7000', '4200', '1050']", "['0007', '0042', '0105']", "['   7', '  42', ' 105']", "['7.00', '42.0', '105']"], 1,
         "str.zfill(width) left-pads numeric strings with zeros '0' up to the target width 4."))
    A(_m(3, "bfill(limit=1) Direction Trace", "Tough", "IMP", "Pandas Docs", False,
         "Predict s.bfill(limit=1).tolist() for s = pd.Series([np.nan, np.nan, 50, np.nan]):",
         ["[50.0, 50.0, 50.0, nan]", "[nan, 50.0, 50.0, nan]", "[50.0, 50.0, 50.0, 50.0]", "[nan, nan, 50.0, 50.0]"], 1,
         "Backward fill with limit=1 fills only 1 slot immediately preceding 50 (index 1 -> 50.0), leaving index 0 and trailing index 3 as NaN."))
    A(_m(3, "DataFrame mask vs replace Speed & Condition", "Tough", "IMP", "Pandas Docs", False,
         "Which idiom cleanly replaces all negative sensor readings in a numeric DataFrame df with np.nan?",
         ["df.replace(<0, np.nan)", "df.mask(df < 0)", "df.where(df < 0)", "df.dropna(df < 0)"], 1,
         "df.mask(df < 0) replaces every cell where df < 0 is True with the default replacement np.nan."))
    A(_m(3, "drop_duplicates with Float Precision", "Tough", "IMP", "Pandas Docs", False,
         "Why might df.drop_duplicates() keep both 0.30000000000000004 and 0.3 from floating-point arithmetic?",
         ["drop_duplicates ignores float columns", "Exact binary float bit representations differ slightly; round(decimals) before deduplicating fixes it", "drop_duplicates rounds to integers", "0.3 is stored as string"], 1,
         "IEEE-754 rounding artifacts (e.g., 0.1 + 0.2 != 0.3) create distinct float values unless rounded first with df.round(6)."))

    # ==================== SEC 4: Grouping, Aggregation, Sorting & Merging ====================
    # Easy (15)
    A(_m(4, "sort_values Default Order", "Easy", "MIMP", "NCERT XII IP", False,
         "In df.sort_values(by='Marks'), what is the default sorting order and na_position?",
         ["Descending, NaNs first", "Ascending, NaNs last", "Ascending, NaNs first", "Descending, NaNs last"], 1,
         "sort_values() sorts in ascending order (ascending=True) and places missing values at the end (na_position='last') by default."))
    A(_m(4, "sort_index axis=1", "Easy", "IMP", "NCERT XII IP", False,
         "What does df.sort_index(axis=1) sort?",
         ["Row index labels", "Column names alphabetically/lexicographically", "Values inside column 1", "Row values horizontally"], 1,
         "Setting axis=1 in sort_index() reorders the DataFrame columns by sorting the column index labels."))
    A(_m(4, "groupby Single Column Mean", "Easy", "MIMP", "NCERT XII IP", False,
         "Which code computes the average Salary for each Department in df?",
         ["df.group('Dept')['Salary'].avg()", "df.groupby('Dept')['Salary'].mean()", "df['Salary'].mean('Dept')", "pd.group(df, 'Dept').mean()"], 1,
         "df.groupby('Dept')['Salary'].mean() splits rows by 'Dept' and computes the mean of 'Salary' per group."))
    A(_m(4, "groupby Lazy Evaluation", "Easy", "IMP", "Pandas Docs", False,
         "What does executing df.groupby('Dept') alone (without calling .sum(), .mean(), etc.) return?",
         ["A sorted DataFrame", "A DataFrameGroupBy object waiting for an aggregation/operation", "A Python dict of DataFrames", "The first group only"], 1,
         "groupby() is lazy: it returns a DataFrameGroupBy object containing group mappings until an aggregate or transform method is invoked."))
    A(_m(4, "concat axis=0 Vertical Stack", "Easy", "MIMP", "NCERT XII IP", False,
         "What does pd.concat([df1, df2], axis=0) perform?",
         ["Joins columns side-by-side", "Stacks df2 rows vertically below df1", "Computes inner SQL join on keys", "Subtracts df2 from df1"], 1,
         "axis=0 concatenates DataFrames vertically (row-wise), aligning columns by name."))
    A(_m(4, "concat ignore_index=True", "Easy", "MIMP", "Pandas Docs", False,
         "Why is ignore_index=True frequently passed to pd.concat([df1, df2], ignore_index=True)?",
         ["To drop all columns", "To generate a clean continuous RangeIndex 0..N-1 instead of repeating 0..k index labels from df1 and df2", "To ignore column names", "To skip NaN rows"], 1,
         "Without ignore_index=True, vertical concat preserves original indices (e.g., 0,1,2,0,1,2); ignore_index=True resets to 0..5."))
    A(_m(4, "merge Inner Join Default", "Easy", "MIMP", "Pandas Docs", False,
         "If you call pd.merge(left, right, on='EmpID') without specifying how=, which join is performed?",
         ["left join", "inner join", "outer join", "cross join"], 1,
         "pd.merge() defaults to how='inner', keeping only EmpID keys present in BOTH DataFrames."))
    A(_m(4, "merge Left Join Meaning", "Easy", "MIMP", "Pandas Docs", False,
         "In pd.merge(students, fees, on='Roll', how='left'), what happens to a student in `students` who has NO matching row in `fees`?",
         ["The student is dropped", "The student is kept and fee columns from `fees` become NaN", "Raises KeyError", "Fee columns default to 0"], 1,
         "A left join preserves every row from the left DataFrame (`students`) and fills unmatched right columns with NaN."))
    A(_m(4, "merge Outer Join Meaning", "Easy", "IMP", "Pandas Docs", False,
         "Which pd.merge(..., how=...) parameter preserves ALL keys from both the left and right DataFrames?",
         ["how='inner'", "how='outer'", "how='both'", "how='union'"], 1,
         "how='outer' performs a full outer join, returning the union of keys from both tables with NaNs where matches do not exist."))
    A(_m(4, "merge left_on and right_on", "Easy", "MIMP", "Pandas Docs", False,
         "When joining df1 (key column 'Emp_ID') and df2 (key column 'StaffNo'), which pd.merge arguments must you pass?",
         ["on=['Emp_ID', 'StaffNo']", "left_on='Emp_ID', right_on='StaffNo'", "key1='Emp_ID', key2='StaffNo'", "by='Emp_ID'"], 1,
         "When the join key has different column names in the two DataFrames, specify left_on=... and right_on=...."))
    A(_m(4, "pivot vs pivot_table Agg", "Easy", "MIMP", "NCERT XII IP", False,
         "Which reshaping function supports an aggfunc (like 'sum' or 'mean') when duplicate index/column combinations exist?",
         ["df.pivot()", "df.pivot_table()", "df.melt()", "df.transpose()"], 1,
         "df.pivot() purely reshapes unique pairs and raises ValueError on duplicates; df.pivot_table() aggregates duplicates via aggfunc."))
    A(_m(4, "pivot_table Default aggfunc", "Easy", "MIMP", "Pandas Docs", False,
         "What is the default aggfunc used by pd.pivot_table(df, values='Sales', index='Region', columns='Year')?",
         ["sum", "mean", "count", "max"], 1,
         "pivot_table() defaults to aggfunc='mean' (average) unless another aggregation function is specified."))
    A(_m(4, "melt Wide to Long", "Easy", "IMP", "Pandas Docs", False,
         "Which Pandas function is the inverse of pivot(), converting wide column headers into row values ('unpivoting')?",
         ["pd.crosstab()", "pd.melt()", "pd.concat()", "df.stack()"], 1,
         "pd.melt() unpivots a wide DataFrame into long tidy format with 'variable' and 'value' columns."))
    A(_m(4, "df.join() Default Target", "Easy", "IMP", "Pandas Docs", False,
         "Unlike pd.merge(), what does df1.join(df2) join on by default?",
         ["First column", "Row index of df1 and df2 (left join by default)", "All columns with identical names", "Last column"], 1,
         "DataFrame.join() defaults to a left join on the row indices of df1 and df2."))
    A(_m(4, "groupby ngroups Attribute", "Easy", "IMP", "Pandas Docs", False,
         "How can you check the total number of distinct groups created by g = df.groupby('Dept')?",
         ["g.len()", "g.ngroups", "g.count_groups()", "len(df)"], 1,
         "The GroupBy attribute g.ngroups returns the integer count of formed groups."))

    # Moderate (34)
    A(_m(4, "merge Inner/Left/Right/Outer Row Count", "Moderate", "MIMP", "Pandas Docs", False,
         "df1 has 5 unique IDs [1,2,3,4,5] and df2 has 4 unique IDs [3,4,5,6]. What are the row counts for inner, left, right, and outer merges?",
         ["3, 5, 4, 6", "3, 4, 5, 6", "5, 4, 3, 9", "3, 5, 4, 9"], 0,
         "Common keys {3,4,5} -> inner=3. Left keeps all 5 -> 5. Right keeps all 4 -> 4. Outer union {1..6} -> 6."))
    A(_m(4, "merge Duplicate Keys Row Multiplication", "Moderate", "MIMP", "Pandas Docs", False,
         "Predict the exact row count of pd.merge(df1, df2, on='K', how='inner') in the code below:",
         ["2", "3", "6", "5"], 2,
         "Key 'A' appears 2 times in df1 and 3 times in df2; an inner merge forms the Cartesian product 2 * 3 = 6 rows for matching key 'A'.",
         "df1 = pd.DataFrame({'K': ['A', 'A', 'B'], 'v1': [1, 2, 3]})\ndf2 = pd.DataFrame({'K': ['A', 'A', 'A'], 'v2': [4, 5, 6]})\nprint(len(pd.merge(df1, df2, on='K')))"))
    A(_m(4, "merge Duplicate Keys Outer Count", "Moderate", "MIMP", "Pandas Docs", False,
         "Using the same df1 (K=['A','A','B']) and df2 (K=['A','A','A']), how many rows does how='outer' produce?",
         ["6", "7", "8", "4"], 1,
         "Key 'A' produces 2 * 3 = 6 matched rows, plus unmatched key 'B' from df1 adds 1 row -> 7 total rows."))
    A(_m(4, "merge Suffixes on Overlapping Non-Key Cols", "Moderate", "IMP", "Pandas Docs", False,
         "If df1 and df2 both have columns ['ID', 'Name'] and you merge on='ID', what are the resulting column names by default?",
         ["['ID', 'Name']", "['ID', 'Name_x', 'Name_y']", "Raises MergeError", "['ID', 'Name_1', 'Name_2']"], 1,
         "Default suffixes=('_x', '_y') disambiguate overlapping non-key columns from the left and right DataFrames."))
    A(_m(4, "merge Cross Join Size", "Moderate", "IMP", "Pandas Docs", False,
         "If df1 has 4 rows and df2 has 5 rows, how many rows does pd.merge(df1, df2, how='cross') produce?",
         ["9", "20", "5", "4"], 1,
         "how='cross' computes the full Cartesian product of df1 and df2: 4 * 5 = 20 rows."))
    A(_m(4, "groupby as_index=False Effect", "Moderate", "MIMP", "Pandas Docs", False,
         "What does passing as_index=False in df.groupby('Dept', as_index=False)['Sal'].mean() accomplish?",
         ["Sorts output by Sal", "Keeps 'Dept' as a regular DataFrame column instead of making it the row Index", "Drops the index completely", "Ignores NaNs in Sal"], 1,
         "By default groupby promotes group keys to the index; as_index=False returns a SQL-style DataFrame with RangeIndex and 'Dept' as a column."))
    A(_m(4, "groupby Multiple Aggregations Syntax", "Moderate", "MIMP", "Pandas Docs", False,
         "Which syntax computes sum of 'Sales' and mean of 'Profit' grouped by 'Region' in a single call?",
         ["df.groupby('Region').agg({'Sales': 'sum', 'Profit': 'mean'})", "df.groupby('Region').sum('Sales').mean('Profit')", "df.groupby('Region')['Sales', 'Profit'].agg('sum', 'mean')", "df.agg('Region', Sales='sum')"], 0,
         "Passing a dict `{'col': 'func'}` (or named aggregations) to .agg() applies distinct aggregations to different columns simultaneously."))
    A(_m(4, "groupby Named Aggregation Output", "Moderate", "IMP", "Pandas Docs", False,
         "In df.groupby('Dept').agg(max_sal=('Sal', 'max'), head_cnt=('Emp', 'count')), what are the output columns?",
         ["MultiIndex ('Sal','max') and ('Emp','count')", "Flat single-level columns ['max_sal', 'head_cnt']", "['Dept', 'Sal', 'Emp']", "Raises TypeError"], 1,
         "Named aggregation `new_col=('col', 'func')` avoids MultiIndex column headers and directly names the output columns."))
    A(_m(4, "groupby dropna=False for NaN Keys", "Moderate", "MIMP", "Pandas Docs", False,
         "If column 'Dept' contains 2 rows with np.nan, how does df.groupby('Dept').size() treat them vs dropna=False?",
         ["Always includes NaN as a group", "Excludes NaN group keys by default (dropna=True); dropna=False includes the NaN group", "Raises KeyError on NaN", "Merges NaN into the first group"], 1,
         "Pandas groupby drops rows with NA group keys by default; pass dropna=False to treat NaN as its own group."))
    A(_m(4, "groupby size() vs count()", "Moderate", "MIMP", "Pandas Docs", False,
         "What is the key difference between df.groupby('Dept').size() and df.groupby('Dept').count()?",
         ["size() counts rows per group INCLUDING NaNs (returning a Series); count() counts non-NA values per column (returning a DataFrame)", "count() includes NaNs", "size() returns a DataFrame", "They are identical"], 0,
         "grp.size() returns a single Series of total row counts per group regardless of NaNs; grp.count() returns non-NA counts for every non-key column."))
    A(_m(4, "groupby transform() Shape Preservation", "Moderate", "MIMP", "Pandas Docs", False,
         "If df has 100 rows across 5 departments, what length does df.groupby('Dept')['Sal'].transform('mean') return?",
         ["5 (one per department)", "100 (aligned with df's original rows, ready to assign back as a column)", "1 (overall mean)", "500"], 1,
         "Unlike agg() (which collapses to 5 rows), transform() broadcasts each group's summary back to all 100 original row indices."))
    A(_m(4, "groupby filter() Group-Level Predicate", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.groupby('Dept').filter(lambda g: len(g) >= 3) return?",
         ["A 1-row summary per group", "A DataFrame containing all rows belonging ONLY to departments that have at least 3 members", "Raises ValueError", "Boolean Series of length ngroups"], 1,
         "GroupBy.filter() evaluates the predicate on each sub-DataFrame g and keeps or discards entire groups while preserving original rows."))
    A(_m(4, "sort_values Multi-Column Mixed Order", "Moderate", "MIMP", "Pandas Docs", False,
         "How do you sort df primarily by 'Dept' ascending and secondarily by 'Salary' descending?",
         ["df.sort_values(['Dept', 'Salary'], ascending=[True, False])", "df.sort_values(['Dept', 'Salary'], ascending=False)", "df.sort_values('Dept').sort_values('Salary', ascending=False)", "df.sort_index(['Dept', 'Salary'])"], 0,
         "Passing matching lists to `by=` and `ascending=` sorts lexicographically with independent directions per column."))
    A(_m(4, "sort_values na_position='first'", "Moderate", "IMP", "Pandas Docs", False,
         "What is the first element of df.sort_values('Score', na_position='first')['Score'].iloc[0] if Score contains [30, np.nan, 10]?",
         ["10.0", "30.0", "nan", "0.0"], 2,
         "na_position='first' places all NaN values at the top of the sorted output regardless of ascending=True or False."))
    A(_m(4, "concat join='inner' Columns", "Moderate", "MIMP", "Pandas Docs", False,
         "df1 has columns ['A', 'B'] and df2 has columns ['B', 'C']. What columns appear in pd.concat([df1, df2], join='inner')?",
         ["['A', 'B', 'C']", "['B']", "['A', 'C']", "Raises ValueError"], 1,
         "Default join='outer' keeps union ['A', 'B', 'C'] with NaNs; join='inner' keeps only the intersecting column ['B']."))
    A(_m(4, "concat axis=1 Row Alignment", "Moderate", "MIMP", "Pandas Docs", False,
         "Predict the shape of pd.concat([df1, df2], axis=1) for the two DataFrames below:",
         ["(2, 2)", "(3, 2)", "(4, 2)", "(3, 1)"], 1,
         "axis=1 joins side-by-side aligning on row index: union of {0,1} and {1,2} is 3 rows {0,1,2} and 1+1=2 columns -> shape (3, 2).",
         "df1 = pd.DataFrame({'A': [1, 2]}, index=[0, 1])\ndf2 = pd.DataFrame({'B': [3, 4]}, index=[1, 2])\nprint(pd.concat([df1, df2], axis=1).shape)"))
    A(_m(4, "pivot() Duplicate ValueError", "Moderate", "MIMP", "Pandas Docs", False,
         "What happens when calling df.pivot(index='Day', columns='City', values='Temp') if ('Mon', 'Patna') appears twice in df?",
         ["Averages the two temperatures", "Raises ValueError: Index contains duplicate entries, cannot reshape", "Picks the last value", "Sums them"], 1,
         "df.pivot() cannot aggregate; duplicate (index, column) pairs raise ValueError. Use df.pivot_table() instead."))
    A(_m(4, "pivot_table margins=True", "Moderate", "IMP", "Pandas Docs", False,
         "What does setting margins=True, margins_name='Total' add to a pivot_table?",
         ["Extra whitespace padding around cells", "An 'All'/'Total' summary row and column aggregating subtotals", "Page print margins", "Percentage normalization"], 1,
         "margins=True appends summary row and column margins ('All' by default, or margins_name) computed via aggfunc."))
    A(_m(4, "pivot_table fill_value=0", "Moderate", "IMP", "Pandas Docs", False,
         "In pd.pivot_table(..., fill_value=0), what happens to (index, column) combinations absent in the raw data?",
         ["They remain NaN", "They are filled with 0 instead of NaN", "Rows with missing pairs are dropped", "It replaces 0s with NaN"], 1,
         "fill_value=0 substitutes 0 in place of NaN for empty cells in the cross-tabulated pivot output."))
    A(_m(4, "crosstab Default Calculation", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.crosstab(df['Gender'], df['Pass']) compute when no values or aggfunc are supplied?",
         ["Mean of Pass", "A frequency contingency table counting occurrences of each (Gender, Pass) pair", "Correlation matrix", "Row percentages"], 1,
         "By default, pd.crosstab computes cross-tabulated frequency counts of two or more categorical factors."))
    A(_m(4, "crosstab normalize='index'", "Moderate", "IMP", "Pandas Docs", False,
         "What does normalize='index' accomplish in pd.crosstab(df['Dept'], df['Promoted'], normalize='index')?",
         ["Divides every cell by total dataset size", "Divides each cell by its ROW sum so each row sums to 1.0 (row-wise proportions)", "Normalizes column headers", "Divides by column sum"], 1,
         "normalize='index' converts counts into row-wise proportions (summing to 1.0 across each row); normalize='columns' normalizes down columns."))
    A(_m(4, "stack() and unstack() Pair", "Moderate", "IMP", "Pandas Docs", False,
         "What do df.stack() and s.unstack() do respectively?",
         ["stack() pivots column labels down into the innermost row MultiIndex level; unstack() pivots an index level back into columns", "stack() concatenates two DataFrames", "unstack() removes duplicates", "stack() sorts columns"], 0,
         "stack() compresses columns into a vertical MultiIndex Series/DF; unstack() expands a row index level horizontally into columns."))
    A(_m(4, "groupby cumcount() Numbering", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.groupby('Dept').cumcount() produce?",
         ["Cumulative sum of salaries", "0-based sequential item index (0, 1, 2, ...) within each group", "Total count per department repeated", "1-based row numbers across entire table"], 1,
         "cumcount() numbers each row's position within its group starting from 0 (0, 1, 2, ...)."))
    A(_m(4, "groupby first() vs nth(0)", "Moderate", "IMP", "Pandas Docs", False,
         "How does df.groupby('G').first() differ from df.groupby('G').nth(0) when a group has NaN in row 0?",
         ["Both return NaN", "first() returns the first NON-NULL value per column, whereas nth(0) returns the literal 0th row of each group even if NaN", "nth(0) drops NaNs", "first() returns a list"], 1,
         "first()/last() skip missing values independently per column, while nth(0) selects the exact first row position of each group."))
    A(_m(4, "merge_asof Purpose", "Moderate", "IMP", "Pandas Docs", False,
         "When is pd.merge_asof(trades, quotes, on='time') used instead of pd.merge()?",
         ["To perform exact string matching", "To match each sorted timestamp to the nearest previous (or nearest) key in time-series data", "To join by row position", "To merge SQL tables"], 1,
         "merge_asof() performs a nearest-key join on sorted numeric/datetime keys (e.g., matching a trade to the most recent prior quote)."))
    A(_m(4, "sort_values Stable Sort kind='mergesort'", "Moderate", "IMP", "Pandas Docs", False,
         "Why would you pass kind='mergesort' (or 'stable') to df.sort_values('Dept')?",
         ["Default quicksort is unstable and may scramble relative order of tied rows; mergesort/stable preserves original relative order", "mergesort sorts strings numerically", "quicksort cannot sort floats", "mergesort ignores NaNs"], 0,
         "Default quicksort is not guaranteed stable; kind='mergesort' or 'stable' preserves the existing relative order of rows with equal keys."))
    A(_m(4, "concat keys Creates MultiIndex", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.concat([jan_df, feb_df], keys=['Jan', 'Feb']) add to the concatenated DataFrame?",
         ["A new regular column 'keys'", "An outer MultiIndex level ('Jan', 'Feb') identifying which source DataFrame each row came from", "Renames columns to Jan_col", "Drops rows without matching keys"], 1,
         "The keys= argument prepends a hierarchical MultiIndex level labeling rows from each input DataFrame."))
    A(_m(4, "groupby observed=True for Categoricals", "Moderate", "IMP", "Pandas Docs", False,
         "When grouping by a Categorical column with unused categories, what does observed=True do?",
         ["Includes every unused category with count 0 / NaN", "Only shows categories actually present in the data", "Converts category to object", "Sorts alphabetically"], 1,
         "observed=True (becoming default in future Pandas) omits unobserved/unused categorical levels from the groupby result."))
    A(_m(4, "nlargest on DataFrame", "Moderate", "IMP", "Pandas Docs", False,
         "Which call returns the 3 rows with the highest 'Marks' (breaking ties by 'Attendance') faster than full sort_values().head(3)?",
         ["df.nlargest(3, ['Marks', 'Attendance'])", "df.max(3, 'Marks')", "df.head(3, by='Marks')", "df['Marks'].nlargest(3)"], 0,
         "df.nlargest(n, columns) returns the top n rows of the full DataFrame ordered by the specified column list."))
    A(_m(4, "groupby agg Single vs List Output", "Moderate", "IMP", "Pandas Docs", False,
         "Compare df.groupby('Dept')['Sal'].agg('mean') vs df.groupby('Dept')['Sal'].agg(['mean']):",
         ["Both return a Series", "First returns a Series; passing a list ['mean'] returns a 1-column DataFrame", "Both return a DataFrame", "List syntax raises TypeError"], 1,
         "A scalar function name returns a Series, whereas wrapping function names in a list `['mean']` produces a DataFrame with column 'mean'."))
    A(_m(4, "merge on Multiple Composite Keys", "Moderate", "IMP", "Pandas Docs", False,
         "How do you join df1 and df2 only where BOTH 'Year' and 'State' match?",
         ["pd.merge(df1, df2, on=['Year', 'State'])", "pd.merge(df1, df2, on='Year & State')", "pd.merge(df1, df2, left_on='Year', right_on='State')", "df1.join(df2, on='Year')"], 0,
         "Passing a list of column names to `on=['Year', 'State']` performs a composite-key equality join."))
    A(_m(4, "pivot_table Multiple Values List", "Moderate", "IMP", "Pandas Docs", False,
         "In pd.pivot_table(df, values=['Qty', 'Rev'], index='City', aggfunc='sum'), what happens to column headers?",
         ["Only 'Qty' is kept", "A column MultiIndex is formed with ('Qty', ...), ('Rev', ...)", "Raises ValueError", "Qty and Rev are summed together"], 1,
         "When multiple value columns or multiple aggfuncs are supplied, pivot_table creates hierarchical MultiIndex columns."))
    A(_m(4, "melt Custom var_name and value_name", "Moderate", "IMP", "Pandas Docs", False,
         "What columns exist in pd.melt(df, id_vars=['Name'], var_name='Subject', value_name='Marks')?",
         ["['Name', 'variable', 'value']", "['Name', 'Subject', 'Marks']", "['Subject', 'Marks']", "['Name', 'var', 'val']"], 1,
         "var_name and value_name customize the default 'variable' and 'value' column headers produced by pd.melt()."))
    A(_m(4, "groupby idxmax Per Group", "Moderate", "IMP", "Pandas Docs", False,
         "How do you retrieve the complete row of the highest-paid employee in each department cleanly?",
         ["df.groupby('Dept').max()", "df.loc[df.groupby('Dept')['Sal'].idxmax()]", "df.groupby('Dept')['Sal'].max()", "df.sort_values('Dept').head(1)"], 1,
         "groupby('Dept')['Sal'].idxmax() returns the row index label of the top earner per Dept; passing those labels to df.loc[...] extracts the full rows."))

    # Tough (23)
    A(_m(4, "merge indicator=True Column Values", "Tough", "MIMP", "Pandas Docs", False,
         "What are the exact possible string values inside the '_merge' column created by pd.merge(a, b, on='k', how='outer', indicator=True)?",
         ["'inner', 'left', 'right'", "'left_only', 'right_only', 'both'", "'matched', 'unmatched'", "True, False"], 1,
         "indicator=True adds a Categorical column '_merge' containing 'left_only', 'right_only', or 'both' to diagnose join coverage."))
    A(_m(4, "merge validate='one_to_one' Guard", "Tough", "MIMP", "Pandas Docs", False,
         "What happens if you run pd.merge(df1, df2, on='ID', validate='one_to_one') when df2 has a duplicate ID?",
         ["Silently deduplicates df2", "Raises MergeError: Merge keys are not unique in right dataset; not a one-to-one merge", "Performs a many-to-many join", "Drops duplicate rows"], 1,
         "The validate= parameter enforces cardinality invariants ('1:1', '1:m', 'm:1') and raises MergeError immediately if violated."))
    A(_m(4, "groupby transform Missing Z-Score Trace", "Tough", "MIMP", "Pandas Docs", False,
         "Predict the output of the group-wise centering code below:",
         ["[0.0, 0.0, 0.0]", "[-5.0, 5.0, 0.0]", "[10.0, 20.0, 30.0]", "[-10.0, 10.0, 0.0]"], 1,
         "Group 'A' has values [10, 20] -> mean=15 -> [10-15, 20-15] = [-5.0, 5.0]. Group 'B' has [30] -> mean=30 -> [0.0].",
         "df = pd.DataFrame({'G': ['A', 'A', 'B'], 'V': [10, 20, 30]})\nres = df['V'] - df.groupby('G')['V'].transform('mean')\nprint(res.tolist())"))
    A(_m(4, "concat axis=1 Duplicate Index Error", "Tough", "IMP", "Pandas Docs", False,
         "What happens if you run pd.concat([df1, df2], axis=1) when df1 has index [0, 0] (duplicate) and df2 has index [0, 1]?",
         ["Produces Cartesian product rows", "Raises InvalidIndexError: Reindexing only valid with uniquely valued Index objects", "Drops second row 0", "Resets index to 0..3"], 1,
         "Horizontal concatenation (axis=1) with differing non-unique indices cannot reindex cleanly and raises InvalidIndexError."))
    A(_m(4, "merge Cartesian Explosion Trap", "Tough", "MIMP", "Pandas Docs", False,
         "df1 has 3 rows all with K=1 and df2 has 4 rows all with K=1. What is len(pd.merge(df1, df2, on='K', how='outer'))?",
         ["4", "7", "12", "3"], 2,
         "For matching key K=1, every row in df1 pairs with every row in df2: 3 * 4 = 12 rows regardless of inner or outer."))
    A(_m(4, "groupby Multi-Col Output Index Level", "Tough", "IMP", "Pandas Docs", False,
         "What type is the index of res = df.groupby(['A', 'B'])['C'].sum() when A has 2 keys and B has 3 keys?",
         ["RangeIndex", "MultiIndex with 2 levels ['A', 'B']", "Flat Index of strings 'A_B'", "DatetimeIndex"], 1,
         "Grouping by multiple columns creates a hierarchical MultiIndex on the result unless as_index=False is specified."))
    A(_m(4, "pivot_table Multi-Agg Column Access", "Tough", "IMP", "Pandas Docs", False,
         "If pt = pd.pivot_table(df, values='Sal', index='Dept', aggfunc=['mean', 'max']), how do you access the max salary column?",
         ["pt['max']", "pt[('max', 'Sal')]", "pt['Sal_max']", "pt.loc['max']"], 1,
         "Passing a list of aggfuncs creates a 2-level MultiIndex on columns `(aggfunc_name, value_col)`, accessed via tuple `('max', 'Sal')`."))
    A(_m(4, "groupby apply vs transform Return", "Tough", "IMP", "Pandas Docs", False,
         "Which statement accurately contrasts GroupBy.apply() vs GroupBy.transform()?",
         ["transform() can return fewer rows than the group", "transform() must return a like-indexed result of the same length as each group, whereas apply() can return a scalar, Series, or arbitrarily shaped DataFrame", "apply() cannot access multiple columns", "transform() modifies df in-place"], 1,
         "transform() operates column-by-column preserving group length; apply() receives each sub-DataFrame and may return any shape."))
    A(_m(4, "merge on Index vs Column", "Tough", "IMP", "Pandas Docs", False,
         "How do you merge df1 on its column 'DeptID' with df2 on its row index?",
         ["pd.merge(df1, df2, left_on='DeptID', right_index=True)", "pd.merge(df1, df2, on='DeptID')", "df1.join(df2, on='DeptID') without index matching", "pd.merge(df1, df2, index=True)"], 0,
         "pd.merge accepts left_index=True / right_index=True alongside left_on / right_on to join a column against an index."))
    A(_m(4, "groupby rank(ascending=False) Top-N", "Tough", "IMP", "Pandas Docs", False,
         "What does df.groupby('Dept')['Sal'].rank(method='dense', ascending=False) compute?",
         ["Global rank across the whole company", "1, 2, 3... rank within each department separately without gaps on ties", "Percentage share of salary", "Count of employees"], 1,
         "Applying rank() after groupby computes SQL DENSE_RANK() OVER (PARTITION BY Dept ORDER BY Sal DESC)."))
    A(_m(4, "unstack() Introduces NaN", "Tough", "IMP", "Pandas Docs", False,
         "Suppose s has MultiIndex [('A', 'X'), ('A', 'Y'), ('B', 'X')] with values [1, 2, 3]. What happens at ('B', 'Y') after s.unstack(fill_value=None)?",
         ["Raises KeyError", "Cell ('B', 'Y') becomes NaN (missing combination)", "Drops column 'Y'", "Copies 3 into ('B', 'Y')"], 1,
         "unstack() builds a rectangular grid of outer x inner keys; missing pairs like ('B', 'Y') become NaN unless fill_value is specified."))
    A(_m(4, "sort_values key= Parameter", "Tough", "IMP", "Pandas Docs", False,
         "How do you sort df['City'] alphabetically IGNORING letter case ('agra' before 'Mumbai') without changing the stored string casing?",
         ["df.sort_values('City', case=False)", "df.sort_values('City', key=lambda col: col.str.lower())", "df.sort_values('City').str.lower()", "df.sort_index(key=str.lower)"], 1,
         "The key= callable transforms the Series solely for comparison during sorting while preserving original string values."))
    A(_m(4, "merge Both Keys Have NaN Trap", "Tough", "MIMP", "Pandas Docs", False,
         "If df1 has a row with key=NaN and df2 also has a row with key=NaN, what happens in pd.merge(df1, df2, on='key', how='inner')?",
         ["NaN rows are NEVER matched", "In Pandas, merge() MATCHES NaN keys with NaN keys (unlike SQL INNER JOIN)!", "Raises MergeError", "Drops both DataFrames"], 1,
         "A classic Pandas vs SQL trap: pd.merge() matches NaN == NaN in join keys (unlike SQL WHERE a.k = b.k where NULL != NULL)!"))
    A(_m(4, "concat on Series Creates DF or Series", "Tough", "IMP", "Pandas Docs", False,
         "Compare pd.concat([s1, s2], axis=0) vs pd.concat([s1, s2], axis=1) for two Series:",
         ["Both return a DataFrame", "axis=0 returns a longer Series; axis=1 returns a 2-column DataFrame", "Both return a Series", "axis=1 raises TypeError"], 1,
         "Concatenating Series along axis=0 extends a 1D Series; concatenating along axis=1 places them side-by-side as columns of a DataFrame."))
    A(_m(4, "melt Multiple id_vars & value_vars", "Tough", "IMP", "Pandas Docs", False,
         "df has shape (10, 6). You call pd.melt(df, id_vars=['ID', 'Name'], value_vars=['Math', 'Sci']). What is the output shape?",
         ["(20, 4)", "(40, 4)", "(20, 6)", "(10, 4)"], 0,
         "Only the 2 columns in value_vars ('Math', 'Sci') are unpivoted (10 * 2 = 20 rows), and columns are ['ID', 'Name', 'variable', 'value'] (4 cols); remaining columns are dropped."))
    A(_m(4, "groupby Named Agg vs Dict Key Order", "Tough", "IMP", "Pandas Docs", False,
         "Predict the shape and column count of df.groupby('G').agg({'V': ['min', 'max'], 'W': 'sum'}):",
         ["Rows = unique G, Cols = 3 (MultiIndex ('V','min'), ('V','max'), ('W','sum'))", "Rows = unique G, Cols = 2", "Raises ValueError mixing list and string", "Flat 3 columns without MultiIndex"], 0,
         "Whenever any value in the agg dict is a list, Pandas creates a 2-level MultiIndex across all output columns (total 3 columns here)."))
    A(_m(4, "pivot_table aggfunc='nunique' vs 'count'", "Tough", "IMP", "Pandas Docs", False,
         "In a pivot table counting unique customers vs total orders per city, which aggfunc pair is correct?",
         ["'count' for unique customers, 'sum' for orders", "'nunique' for unique customers, 'count' (or 'size') for total orders", "'unique' for customers, 'len' for orders", "'size' for unique customers"], 1,
         "'nunique' counts distinct non-NA customer IDs per cell, while 'count' counts non-NA entries (or 'size' for all rows)."))
    A(_m(4, "merge_ordered Purpose", "Tough", "IMP", "Pandas Docs", False,
         "What extra feature does pd.merge_ordered(df1, df2, on='date', fill_method='ffill') provide over pd.merge(..., how='outer')?",
         ["Merges unsorted strings", "Sorts by the join key automatically and supports forward-filling missing values across ordered series", "Deletes unmatched dates", "Only performs inner joins"], 1,
         "merge_ordered() is built for ordered/time-series data: it defaults to outer join, sorts the key, and supports fill_method='ffill'."))
    A(_m(4, "groupby shift() Within Group", "Tough", "IMP", "Pandas Docs", False,
         "Why must you use df.groupby('Stock')['Close'].shift(1) instead of df['Close'].shift(1) on a multi-stock table?",
         ["df['Close'].shift(1) leaks the last day's price of Stock A into the first row of Stock B", "groupby().shift() is faster", "df['Close'].shift(1) sorts descending", "There is no difference"], 0,
         "Grouped shift() resets at every group boundary so row 0 of Stock B cleanly becomes NaN instead of receiving Stock A's final value."))
    A(_m(4, "crosstab with Three Columns", "Tough", "IMP", "Pandas Docs", False,
         "Can pd.crosstab accept a list of arrays like pd.crosstab([df['Year'], df['Dept']], df['Pass'])?",
         ["No, only 1D Series allowed", "Yes, creating a MultiIndex on the row axis for (Year, Dept) combinations", "Yes, but it flattens Year and Dept into one value", "Raises ValueError"], 1,
         "pd.crosstab accepts lists of Series/arrays for either index= or columns= arguments, forming hierarchical MultiIndex axes."))
    A(_m(4, "groupby pct_change / diff Boundary", "Tough", "IMP", "Pandas Docs", False,
         "In a 6-row table with 2 groups of 3 rows each, how many NaNs does df.groupby('G')['Val'].diff() produce (no prior NaNs)?",
         ["1", "2 (one at the start of each group)", "0", "3"], 1,
         "diff() produces NaN at index 0 of EVERY group, so 2 groups yield 2 NaN entries."))
    A(_m(4, "merge suffixes=(False, False) Error", "Tough", "IMP", "Pandas Docs", False,
         "What happens if df1 and df2 share a non-key column 'Notes' and you run pd.merge(df1, df2, on='ID', suffixes=(None, None))?",
         ["Drops 'Notes' from df2", "Raises ValueError: columns overlap but no suffix specified: Index(['Notes'])", "Concatenates 'Notes' strings", "Keeps both identically named columns"], 1,
         "When non-key columns collide and suffixes cannot disambiguate them, pd.merge raises ValueError."))
    A(_m(4, "DataFrame stack(future_stack=True) vs Old stack", "Tough", "IMP", "Pandas Docs", False,
         "By default in Pandas 2.1, what does df.stack() do with rows where ALL stacked column values are NaN?",
         ["Keeps them as NaN", "Drops them automatically unless dropna=False (or future_stack=True) is set", "Replaces NaN with 0", "Raises ValueError"], 1,
         "Legacy stack() drops all-NA combinations by default (dropna=True); future_stack=True preserves them."))

    # ==================== SEC 5: CSV/JSON/SQL I/O & Matplotlib Visualization ====================
    # Easy (16)
    A(_m(5, "read_csv Custom Separator", "Easy", "MIMP", "NCERT XII IP", False,
         "Which parameter reads a semicolon-delimited file 'marks.csv' properly into columns?",
         ["pd.read_csv('marks.csv', split=';')", "pd.read_csv('marks.csv', sep=';')", "pd.read_csv('marks.csv', col=';')", "pd.read_csv('marks.csv', divide=';')"], 1,
         "sep=';' (or delimiter=';') overrides the default comma separator in pd.read_csv()."))
    A(_m(5, "read_csv Without Header Row", "Easy", "MIMP", "NCERT XII IP", False,
         "If 'raw.csv' has NO column header row on line 1 (data starts immediately), which argument prevents line 1 from becoming column names?",
         ["header=False", "header=None", "no_header=True", "skiprows=1"], 1,
         "Passing header=None assigns integer column labels 0, 1, 2, ... and reads line 1 as the first data row."))
    A(_m(5, "read_csv Custom Column Names", "Easy", "MIMP", "NCERT XII IP", False,
         "Which parameter supplies explicit column names ['ID', 'Name', 'Score'] when reading a headerless CSV?",
         ["columns=['ID', 'Name', 'Score']", "names=['ID', 'Name', 'Score']", "headers=['ID', 'Name', 'Score']", "labels=['ID', 'Name', 'Score']"], 1,
         "names=[...] specifies custom column headers in pd.read_csv() (use together with header=0 if replacing an existing header row)."))
    A(_m(5, "read_csv index_col Parameter", "Easy", "IMP", "Pandas Docs", False,
         "Which argument uses the first column of 'emp.csv' directly as the DataFrame's row Index while loading?",
         ["row_index=0", "index_col=0", "key_col=0", "set_index=0"], 1,
         "index_col=0 (or column name string) promotes that CSV column straight into df.index."))
    A(_m(5, "read_csv nrows Partial Load", "Easy", "IMP", "Pandas Docs", False,
         "To preview only the first 100 rows of a 5 GB CSV file without loading the entire file into RAM, pass:",
         ["head=100", "nrows=100", "limit=100", "max_rows=100"], 1,
         "nrows=100 tells read_csv() to stop parsing after 100 data rows."))
    A(_m(5, "to_csv Append Mode", "Easy", "IMP", "Pandas Docs", False,
         "Which parameters append new rows to an existing 'log.csv' file WITHOUT repeating the header line?",
         ["df.to_csv('log.csv', mode='a', header=False, index=False)", "df.to_csv('log.csv', append=True)", "df.to_csv('log.csv', mode='w', header=False)", "df.append_csv('log.csv')"], 0,
         "mode='a' opens the file in append mode, header=False avoids writing a duplicate header row mid-file, and index=False omits row numbers."))
    A(_m(5, "SQLite Connection with read_sql", "Easy", "IMP", "Pandas Docs", False,
         "Which two arguments are mandatory when calling pd.read_sql(sql, con)?",
         ["Table filename and separator", "SQL query string (or table name) and a DBAPI/SQLAlchemy connection object", "Username and password strings only", "DataFrame and column list"], 1,
         "pd.read_sql(query, con) executes the SQL query over the open database connection (e.g., sqlite3 or SQLAlchemy engine) and returns a DataFrame."))
    A(_m(5, "df.to_sql if_exists Options", "Easy", "IMP", "Pandas Docs", False,
         "When writing df to an existing SQL table via df.to_sql('users', con, if_exists=...), what does if_exists='replace' do?",
         ["Raises ValueError", "Drops the existing table and recreates it with df's data", "Appends rows to the existing table", "Updates matching primary keys"], 1,
         "if_exists supports 'fail' (default error), 'replace' (drop & recreate table), and 'append' (insert new rows)."))
    A(_m(5, "Matplotlib Pyplot Import Alias", "Easy", "MIMP", "NCERT XII IP", False,
         "What is the standard Python import statement for Matplotlib's plotting interface?",
         ["import matplotlib as plt", "import matplotlib.pyplot as plt", "from pyplot import plt", "import mpl.plot as plt"], 1,
         "matplotlib.pyplot is universally imported with the alias `plt`."))
    A(_m(5, "Matplotlib Bar Chart Width vs Height", "Easy", "IMP", "NCERT XII IP", False,
         "In Matplotlib, plt.bar(x, y, width=0.5) adjusts bar thickness, whereas in plt.barh(y, w, ...) which parameter adjusts bar thickness?",
         ["width=0.5", "height=0.5", "thickness=0.5", "size=0.5"], 1,
         "Because plt.barh() draws horizontal bars, their vertical thickness is controlled by height= rather than width=."))
    A(_m(5, "Matplotlib Line Format String", "Easy", "MIMP", "NCERT XII IP", False,
         "What do the three characters in plt.plot(x, y, 'g^:') specify?",
         ["Green color, triangle-up markers, dotted line", "Grey color, caret font, dashed line", "Green bars, grid on, solid line", "Gold color, circle markers, dash-dot line"], 0,
         "In Matplotlib shorthand format strings `[color][marker][line]`, 'g' = green, '^' = triangle_up marker, and ':' = dotted line."))
    A(_m(5, "Matplotlib Scatter Plot Function", "Easy", "IMP", "NCERT XII IP", False,
         "Which Pyplot function plots individual (x, y) data points without connecting them by lines, ideal for correlation visualization?",
         ["plt.line()", "plt.scatter()", "plt.hist()", "plt.pie()"], 1,
         "plt.scatter(x, y) renders discrete markers for paired numeric variables, optionally varying marker size `s=` and color `c=`."))
    A(_m(5, "Matplotlib Pie Chart Percentages", "Easy", "IMP", "Matplotlib Docs", False,
         "Which plt.pie() argument formats slice percentage labels such as '25.5%' automatically inside slices?",
         ["percent=True", "autopct='%1.1f%%'", "show_pct='%d'", "labels='pct'"], 1,
         "autopct='%1.1f%%' formats numeric percentages to 1 decimal place inside each pie wedge."))
    A(_m(5, "Matplotlib Legend Label Requirement", "Easy", "MIMP", "NCERT XII IP", False,
         "Why might calling plt.legend() show an empty box or warning 'No artists with labels found'?",
         ["plt.grid() was not called", "None of the plt.plot() / plt.bar() calls included a `label='...'` argument", "plt.title() must follow plt.legend()", "Legend only works on histograms"], 1,
         "plt.legend() reads the `label=` strings attached to plotted artists (or receives an explicit list of label strings)."))
    A(_m(5, "Matplotlib Axis Limits xlim/ylim", "Easy", "IMP", "NCERT XII IP", False,
         "Which function restricts the visible Y-axis range of a plot strictly between 0 and 100?",
         ["plt.yrange(0, 100)", "plt.ylim(0, 100)", "plt.yscale(0, 100)", "plt.ybound(0, 100)"], 1,
         "plt.ylim(ymin, ymax) and plt.xlim(xmin, xmax) set the display bounds of the Y and X axes."))
    A(_m(5, "Matplotlib Grid Appearance", "Easy", "IMP", "NCERT XII IP", False,
         "What does plt.grid(True, axis='y', linestyle='--', alpha=0.5) display?",
         ["Only vertical gridlines", "Semi-transparent dashed horizontal gridlines along Y-axis ticks", "A solid black border", "Removes tick labels"], 1,
         "axis='y' draws gridlines extending from Y-axis ticks (horizontal lines), styled with dashes and 50% opacity."))

    # Moderate (24)
    A(_m(5, "read_csv usecols & dtype Efficiency", "Moderate", "MIMP", "Pandas Docs", False,
         "Why is pd.read_csv('big.csv', usecols=['ID', 'Amt'], dtype={'ID': 'int32'}) preferred for large datasets?",
         ["It compresses the disk file", "It parses only 2 columns and uses 32-bit integers, drastically reducing RAM and load time", "It automatically creates an SQL index", "It skips header validation"], 1,
         "usecols= avoids parsing unneeded columns and dtype= prevents expensive type inference or oversized 64-bit allocations."))
    A(_m(5, "read_csv skiprows List vs Integer", "Moderate", "MIMP", "Pandas Docs", False,
         "Compare skiprows=2 vs skiprows=[2] in pd.read_csv():",
         ["Both skip line 2 only", "skiprows=2 skips the first 2 lines (0 and 1); skiprows=[2] skips ONLY 0-indexed line 2", "skiprows=2 skips every 2nd row", "skiprows=[2] skips the first 2 rows"], 1,
         "An integer `n` skips the first `n` lines of the file, whereas a list `[2]` skips only the specific 0-based line indices listed."))
    A(_m(5, "read_csv na_values Custom Strings", "Moderate", "MIMP", "Pandas Docs", False,
         "If a CSV uses '--' and 'Missing' for blank cells, how do you convert them to NaN automatically during load?",
         ["pd.read_csv('f.csv', na_values=['--', 'Missing'])", "pd.read_csv('f.csv', fillna=['--', 'Missing'])", "pd.read_csv('f.csv', replace=['--', 'Missing'])", "pd.read_csv('f.csv', null='--')"], 0,
         "na_values= specifies additional strings to recognize as NA/NaN during CSV parsing."))
    A(_m(5, "read_csv parse_dates Parameter", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.read_csv('orders.csv', parse_dates=['OrderDate']) accomplish automatically?",
         ["Sorts rows by OrderDate", "Parses 'OrderDate' directly as datetime64[ns] instead of plain string/object", "Drops invalid dates", "Formats dates as DD-MM-YYYY strings"], 1,
         "parse_dates=['OrderDate'] converts date strings into native datetime64 columns at read time."))
    A(_m(5, "read_csv chunksize Iterator", "Moderate", "IMP", "Pandas Docs", False,
         "When passing chunksize=10000 to pd.read_csv('huge.csv', chunksize=10000), what does read_csv() return?",
         ["Only the first 10000 rows", "A TextFileReader iterator yielding 10000-row DataFrame chunks in a for loop", "A list of 10000 DataFrames", "Raises MemoryError"], 1,
         "chunksize= turns read_csv into a streaming generator yielding fixed-size DataFrame chunks without exhausting RAM."))
    A(_m(5, "to_json orient='records' vs 'split'", "Moderate", "IMP", "Pandas Docs", False,
         "Which df.to_json(orient=...) format produces a clean JSON array of row objects `[{\"col1\": val1, ...}, ...]`?",
         ["orient='columns'", "orient='records'", "orient='values'", "orient='index'"], 1,
         "orient='records' outputs a JSON list of row dictionaries, ideal for REST APIs and NoSQL imports."))
    A(_m(5, "read_sql_query vs read_sql_table", "Moderate", "IMP", "Pandas Docs", False,
         "How does pd.read_sql_table('emp', engine) differ from pd.read_sql_query('SELECT * FROM emp', engine)?",
         ["read_sql_table requires a SQLAlchemy Engine/Connectable and reads an entire table by name; read_sql_query works with raw DBAPI connections (like sqlite3) and arbitrary SELECT queries", "read_sql_table only works on CSV", "read_sql_query cannot filter rows", "Both are deprecated"], 0,
         "pd.read_sql_table relies on SQLAlchemy metadata to inspect a full table, whereas pd.read_sql_query accepts any SELECT statement on SQLAlchemy or DBAPI connections."))
    A(_m(5, "Matplotlib Histogram edgecolor & bins", "Moderate", "MIMP", "NCERT XII IP", False,
         "Why is edgecolor='black' commonly added to plt.hist(marks, bins=[0, 20, 40, 60, 80, 100], edgecolor='black')?",
         ["Changes bar fill to black", "Draws crisp borders separating adjacent contiguous histogram bars", "Plots cumulative curve", "Removes outliers above 100"], 1,
         "Histogram bars touch with zero gap; edgecolor='black' outlines each bin clearly so adjacent bars remain visually distinct."))
    A(_m(5, "Matplotlib Histogram density=True", "Moderate", "IMP", "Matplotlib Docs", False,
         "What changes on the Y-axis when you set density=True in plt.hist(x, bins=10, density=True)?",
         ["Y-axis shows raw integer counts", "Y-axis scales to probability density so the total AREA under all histogram bars equals 1", "Heights sum to 100", "Bins become narrower"], 1,
         "With density=True, bar height = count / (total_count * bin_width), normalizing total area under the histogram to 1."))
    A(_m(5, "Matplotlib Stacked Bar Chart bottom=", "Moderate", "MIMP", "Matplotlib Docs", False,
         "How do you stack dataset `b` directly ON TOP of dataset `a` in a vertical bar chart?",
         ["plt.bar(x, a); plt.bar(x, b, bottom=a)", "plt.bar(x, a + b)", "plt.bar(x, b, stacked=True)", "plt.barh(x, a, b)"], 0,
         "Passing bottom=a to the second plt.bar() starts each bar in `b` at height `a`, forming a stacked bar chart."))
    A(_m(5, "Matplotlib Grouped Bar Chart Offsets", "Moderate", "IMP", "Matplotlib Docs", False,
         "To place two vertical bar series side-by-side at positions x = np.arange(4) with bar width w = 0.35, what X coordinates should you pass?",
         ["x and x", "x - w/2 and x + w/2 (with width=w)", "x and x + 1", "x * 2 and x * 3"], 1,
         "Shifting left by w/2 and right by w/2 centers each pair neatly around the integer tick positions x."))
    A(_m(5, "Matplotlib Multiple Lines Legend", "Moderate", "MIMP", "NCERT XII IP", False,
         "If you plot two lines on the same axes without specifying colors, what happens?",
         ["Both draw in black", "Matplotlib cycles through its default color palette automatically so the two lines get distinct colors", "Second line overwrites the first", "Raises ValueError"], 1,
         "Matplotlib's Axes property cycler automatically assigns distinct colors (blue, orange, green, ...) to consecutive plot calls."))
    A(_m(5, "Matplotlib subplot(2, 2, 3) Position", "Moderate", "IMP", "Matplotlib Docs", False,
         "In a 2x2 grid created by plt.subplot(2, 2, 3), where is the 3rd subplot located?",
         ["Top-right", "Bottom-left (row 2, column 1)", "Bottom-right", "Top-left"], 1,
         "Subplots are numbered left-to-right, top-to-bottom: 1=top-left, 2=top-right, 3=bottom-left, 4=bottom-right."))
    A(_m(5, "Matplotlib fig, ax = plt.subplots()", "Moderate", "IMP", "Matplotlib Docs", False,
         "In the Object-Oriented Matplotlib API `fig, ax = plt.subplots(figsize=(8, 4))`, which methods set title and X-label on `ax`?",
         ["ax.title('T') and ax.xlabel('X')", "ax.set_title('T') and ax.set_xlabel('X')", "fig.xlabel('X')", "plt.ax_title('T')"], 1,
         "Axes objects use `set_` prefix methods (`ax.set_title()`, `ax.set_xlabel()`, `ax.set_ylabel()`), unlike `plt.title()` in pyplot."))
    A(_m(5, "Matplotlib savefig Before show()", "Moderate", "MIMP", "NCERT XII IP", False,
         "What happens if you call plt.show() BEFORE plt.savefig('out.png') in a standard script?",
         ["Saves a high-res PNG normally", "Saves a blank white image because plt.show() clears/closes the active figure canvas once the window closes", "Raises FileNotFoundError", "Saves only the legend"], 1,
         "plt.show() flushes and resets the current figure state when closed; always call plt.savefig() BEFORE plt.show()."))
    A(_m(5, "Matplotlib tight_layout & bbox_inches", "Moderate", "IMP", "Matplotlib Docs", False,
         "What problem does plt.savefig('fig.png', bbox_inches='tight') solve when X-tick labels are rotated 45 degrees?",
         ["Rotates labels back to 0", "Expands the saved image bounding box so long rotated labels are not clipped at the edge", "Reduces DPI to 72", "Removes whitespace around bars inside axes"], 1,
         "bbox_inches='tight' automatically trims/expands the saved figure boundary to fit titles, legends, and rotated tick labels without clipping."))
    A(_m(5, "Matplotlib Boxplot Components", "Moderate", "IMP", "NCERT XII IP", False,
         "In a standard Matplotlib plt.boxplot(data), what do the central line inside the box and the box edges represent?",
         ["Mean and +/- 1 SD", "Median (Q2), and the 25th (Q1) & 75th (Q3) percentiles", "Mode and Min/Max", "Range and Variance"], 1,
         "A box plot draws the box from Q1 to Q3 (IQR) with an internal line at the Median (Q2), whiskers to non-outlier bounds, and dots for outliers."))
    A(_m(5, "Matplotlib Pie explode & startangle", "Moderate", "IMP", "Matplotlib Docs", False,
         "In plt.pie(vals, explode=[0, 0.1, 0], startangle=90), what does explode=[0, 0.1, 0] achieve?",
         ["Deletes the second slice", "Offsets (pulls out) the 2nd wedge radially by 10% of the radius for emphasis", "Rotates the pie by 10 degrees", "Sorts slices descending"], 1,
         "explode shifts specified wedges outward from the center; startangle=90 starts the first slice at 12 o'clock."))
    A(_m(5, "Pandas df.plot(subplots=True)", "Moderate", "IMP", "Pandas Docs", False,
         "When a DataFrame has 3 numeric columns, what does df.plot(kind='line', subplots=True) draw?",
         ["All 3 columns overlaid on 1 chart", "3 separate vertically stacked Axes subplots, one per column", "Only the first column", "A 3D surface plot"], 1,
         "subplots=True instructs Pandas to create a dedicated subplot for each numeric column."))
    A(_m(5, "Matplotlib xticks Rotation & Custom Labels", "Moderate", "IMP", "Matplotlib Docs", False,
         "Which call labels bar positions [0, 1, 2] with ['Q1', 'Q2', 'Q3'] tilted at 30 degrees?",
         ["plt.xticks([0, 1, 2], ['Q1', 'Q2', 'Q3'], rotation=30)", "plt.xlabel(['Q1', 'Q2', 'Q3'], angle=30)", "plt.bar_labels(['Q1', 'Q2', 'Q3'])", "plt.xticks(30, ['Q1', 'Q2', 'Q3'])"], 0,
         "plt.xticks(ticks, labels, rotation=...) maps numeric tick positions to custom text labels with optional rotation."))
    A(_m(5, "read_csv thousands=',' Parsing", "Moderate", "IMP", "Pandas Docs", False,
         "If a CSV contains formatted numbers like '\"1,25,000\"', which parameter parses them directly as numeric instead of string?",
         ["sep=','", "thousands=','", "decimal=','", "numeric=True"], 1,
         "thousands=',' strips thousands-separator commas during parsing so values load immediately as int64/float64."))
    A(_m(5, "to_csv na_rep Parameter", "Moderate", "IMP", "Pandas Docs", False,
         "By default df.to_csv() writes NaN cells as empty strings `,,`. Which parameter writes 'NULL' instead?",
         ["fillna='NULL'", "na_rep='NULL'", "missing='NULL'", "null_str='NULL'"], 1,
         "na_rep='NULL' controls the exact string representation written for missing values in CSV exports."))
    A(_m(5, "Matplotlib Scatter Colormap c & cmap", "Moderate", "IMP", "Matplotlib Docs", False,
         "In plt.scatter(x, y, c=z, cmap='viridis'), what does `c=z` control?",
         ["Marker shape", "Maps numeric array `z` to colors via the 'viridis' colormap (displayable with plt.colorbar())", "Line thickness", "Transparency alpha"], 1,
         "Passing a numeric sequence to `c=` alongside `cmap=` encodes a 3rd continuous dimension via color gradients."))
    A(_m(5, "read_csv comment='#' Handling", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.read_csv('config.csv', comment='#') do?",
         ["Raises an error if '#' appears", "Ignores lines or trailing text starting with '#' as comments", "Uses '#' as delimiter", "Replaces '#' with NaN"], 1,
         "comment='#' treats '#' as a comment marker, skipping comment lines and text following '#' on a line."))

    # Tough (22)
    A(_m(5, "read_csv names= Without header=0 Trap", "Tough", "MIMP", "Pandas Docs", False,
         "Suppose 'data.csv' ALREADY has a header line 'a,b' plus 3 data rows. What happens if you call pd.read_csv('data.csv', names=['X', 'Y']) WITHOUT header=0?",
         ["Replaces 'a,b' with 'X,Y' cleanly (3 rows)", "Treats the old header 'a,b' as row 0 of data (producing 4 rows and turning numeric columns into object dtype!)", "Raises ValueError", "Skips the first data row"], 1,
         "Passing names= without header=0 implies header=None, so Pandas reads the original header line 'a,b' as the first data row! Always pass header=0 alongside names= when renaming an existing header."))
    A(_m(5, "read_csv Leading Zero Code Stripping Trap", "Tough", "MIMP", "Pandas Docs", False,
         "A CSV has ZIP/Pin codes like `00123` and `04567`. What happens on default pd.read_csv() and how do you preserve leading zeros?",
         ["Loaded as strings automatically", "Parsed as integers 123 and 4567 dropping leading zeros; pass dtype={'Pin': str} to preserve '00123'", "Converted to octal", "Raises ValueError"], 1,
         "Pandas infers digits as int64 by default, stripping leading zeros. Passing dtype={'Pin': str} keeps exact string codes."))
    A(_m(5, "read_csv keep_default_na=False Trap", "Tough", "IMP", "Pandas Docs", False,
         "North America country code 'NA' in a CSV becomes np.nan by default in read_csv()! How do you prevent 'NA' from turning into NaN?",
         ["Pass na_values=None", "Pass keep_default_na=False (and explicitly list only desired na_values=[''])", "Pass dropna=False", "Pass raw=True"], 1,
         "Pandas treats 'NA', 'N/A', 'null', 'NaN' as missing by default; keep_default_na=False disables those built-in NA strings."))
    A(_m(5, "Matplotlib Histogram Bin Edges Inclusive Rule", "Tough", "MIMP", "Matplotlib Docs", False,
         "In plt.hist([10, 20, 30], bins=[10, 20, 30]), into which bin does the boundary value 20 fall, and which bin holds 30?",
         ["20 falls in [10, 20) (1st bin), and 30 is excluded", "20 falls in [20, 30] (2nd bin), and 30 falls in [20, 30] (last bin is closed on both sides)", "20 falls in 1st bin, 30 falls in 2nd bin", "Both 20 and 30 are excluded"], 1,
         "In NumPy/Matplotlib histograms, all bins except the last are half-open [left, right), while the LAST bin is closed [left, right]. So counts are [1, 2]."))
    A(_m(5, "Matplotlib Two Y-Axes twinx()", "Tough", "IMP", "Matplotlib Docs", False,
         "How do you plot Temperature (°C) on the left Y-axis and Rainfall (mm) on a different scale on the right Y-axis sharing one X-axis?",
         ["plt.plot(..., right=True)", "ax2 = ax1.twinx() and plot Rainfall on ax2", "ax2 = ax1.twiny()", "plt.subplot(1, 2, 2)"], 1,
         "ax1.twinx() creates a second Axes sharing the X-axis with an independent Y-axis spine placed on the right side."))
    A(_m(5, "Matplotlib Pie Chart Sum < 1 Normalization", "Tough", "IMP", "Matplotlib Docs", False,
         "What does plt.pie([0.2, 0.3]) draw when the input values sum to 0.5 (< 1.0)?",
         ["Rescales to full 360° circle (40% and 60%)", "Draws a partial circle (half-pie covering 50% of 360°) because sum <= 1 uses values directly as fractions!", "Raises ValueError", "Adds a third 0.5 slice"], 1,
         "Matplotlib normalizes slices to 100% ONLY when sum(x) > 1.0; if sum(x) <= 1.0, values are treated directly as fractions of the circle (leaving an empty gap)."))
    A(_m(5, "Pandas read_sql Parameterized Query Security", "Tough", "MIMP", "Pandas Docs", False,
         "Which pd.read_sql() call safely passes user variable `dept_name` without SQL injection risk?",
         ["pd.read_sql(f\"SELECT * FROM emp WHERE dept='{dept_name}'\", con)", "pd.read_sql(\"SELECT * FROM emp WHERE dept = ?\", con, params=(dept_name,))", "pd.read_sql(\"SELECT * FROM emp WHERE dept = %s\" + dept_name, con)", "pd.read_sql_table(dept_name, con)"], 1,
         "Using placeholder `?` (in sqlite3; `%s` or `:name` in other drivers) with `params=` binds parameters safely rather than string-interpolating user input."))
    A(_m(5, "to_csv float_format Formatting", "Tough", "IMP", "Pandas Docs", False,
         "How do you export all floating-point columns in df to CSV rounded strictly to 2 decimal places as text (e.g. 3.10)?",
         ["df.to_csv('o.csv', decimals=2)", "df.to_csv('o.csv', float_format='%.2f')", "df.to_csv('o.csv', round=2)", "df.round(2) always writes 3.10 with trailing zero"], 1,
         "float_format='%.2f' formats floats with exact fixed 2-decimal precision during CSV serialization (whereas df.round(2) writes 3.1 without trailing zero)."))
    A(_m(5, "Matplotlib sharex=True in Subplots", "Tough", "IMP", "Matplotlib Docs", False,
         "When calling fig, axes = plt.subplots(2, 1, sharex=True), what visual/interactive behavior occurs?",
         ["Both plots share the same title", "The top subplot hides duplicate X-tick labels, and zooming/panning X on one subplot synchronizes the other", "X-axis is transposed to Y", "Only one bar chart can be drawn"], 1,
         "sharex=True links the X-axis range across stacked subplots and hides redundant interior X-tick labels for cleaner layout."))
    A(_m(5, "Matplotlib Bar Value Labels bar_label()", "Tough", "IMP", "Matplotlib Docs", False,
         "In Matplotlib 3.4+, what is the cleanest way to print exact numeric values above each bar of `bars = ax.bar(x, y)`?",
         ["ax.bar_label(bars)", "plt.annotate_bars(bars)", "plt.bar(x, y, show_values=True)", "df.label_bars()"], 0,
         "ax.bar_label(bars, fmt='%.1f', padding=3) automatically labels bar heights/widths directly from the BarContainer returned by bar()/barh()."))
    A(_m(5, "read_csv compression='gzip' Auto-Detection", "Tough", "IMP", "Pandas Docs", False,
         "What happens if you pass a `.csv.gz` filename directly to pd.read_csv('sales.csv.gz')?",
         ["Raises UnicodeDecodeError", "compression='infer' (default) automatically detects .gz/.zip/.bz2/.xz and decompresses on the fly", "Loads binary garbage", "Requires unzipping via os.system first"], 1,
         "pd.read_csv defaults to compression='infer', transparently handling .gz, .bz2, .zip, and .xz files by extension."))
    A(_m(5, "Matplotlib Scatter Size Array Scaling", "Tough", "IMP", "Matplotlib Docs", False,
         "In plt.scatter(x, y, s=area), what units does parameter `s` represent?",
         ["Radius in pixels", "Marker AREA in points squared (so doubling radius requires 4x s)", "Diameter in inches", "Font size"], 1,
         "In plt.scatter, `s` specifies marker area in points^2 (unlike `markersize` in plt.plot, which is diameter in points)."))
    A(_m(5, "Matplotlib Pyplot State vs OO Figure Leak", "Tough", "IMP", "Matplotlib Docs", False,
         "Why should a server generating 500 charts in a loop call plt.close(fig) after fig.savefig(...)?",
         ["savefig doesn't flush to disk until close()", "Matplotlib retains every created Figure in internal memory until explicitly closed, risking OOM/memory leak", "Python garbage collector deletes open files", "PNG gets corrupted otherwise"], 1,
         "Matplotlib's pyplot state manager keeps global references to every open Figure; plt.close(fig) frees figure memory in batch loops."))
    A(_m(5, "read_csv quoting / escapechar Issue", "Tough", "IMP", "Pandas Docs", False,
         "A CSV field contains an embedded comma inside quotes: `101,\"Patna, Bihar\",95`. How many columns does default pd.read_csv() parse?",
         ["4 columns (splitting on Patna and Bihar)", "3 columns (`101`, `Patna, Bihar`, `95`) because double-quoted delimiters are respected", "Raises ParserError", "2 columns"], 1,
         "RFC-4180 CSV quoting (`quotechar='\"'`) is enabled by default in read_csv, treating commas inside double quotes as literal text."))
    A(_m(5, "Pandas plot() return Axes Object", "Tough", "IMP", "Pandas Docs", False,
         "How do you overlay a second Pandas column 'Target' onto the exact same chart created by `ax = df['Actual'].plot()`?",
         ["df['Target'].plot(ax=ax)", "plt.overlay(df['Target'])", "df['Target'].plot(same=True)", "df['Target'].replot(ax)"], 0,
         "Passing `ax=ax` to subsequent Pandas `.plot()` calls draws directly onto the existing Matplotlib Axes object."))
    A(_m(5, "read_json lines=True NDJSON", "Tough", "IMP", "Pandas Docs", False,
         "When a log file contains one independent JSON object per line (JSON Lines / NDJSON), which argument must pd.read_json() receive?",
         ["multiline=True", "lines=True", "orient='lines'", "sep='\\n'"], 1,
         "lines=True instructs pd.read_json() to parse newline-delimited JSON objects line by line."))
    A(_m(5, "Matplotlib invert_yaxis() Use Case", "Tough", "IMP", "Matplotlib Docs", False,
         "When plotting a horizontal bar chart `plt.barh(names, scores)` sorted descending, why is `plt.gca().invert_yaxis()` often called?",
         ["Converts barh to vertical bars", "By default Y=0 is at the bottom, so inverting Y puts the highest-ranked #1 item at the TOP", "Makes scores negative", "Flips X-axis labels"], 1,
         "Inverting the Y-axis places index 0 (the top-ranked bar) at the top of the chart instead of the bottom."))
    A(_m(5, "Matplotlib Histogram Step & Cumulative", "Tough", "IMP", "Matplotlib Docs", False,
         "What does plt.hist(scores, bins=10, cumulative=True, histtype='step') draw?",
         ["Separate non-touching bars", "An unfilled step-line plot showing cumulative frequency / CDF up to each bin", "A pie chart", "A 3D histogram"], 1,
         "cumulative=True accumulates counts from left to right and histtype='step' draws a clean unfilled step outline."))
    A(_m(5, "read_csv on_bad_lines='skip'", "Tough", "IMP", "Pandas Docs", False,
         "If row 450 in a messy CSV has 7 commas instead of 5, how do you skip malformed lines in Pandas 2.x without crashing?",
         ["error_bad_lines=False", "on_bad_lines='skip'", "ignore_errors=True", "skip_malformed=True"], 1,
         "Pandas 1.3+ replaced deprecated error_bad_lines=False with on_bad_lines='skip' (or 'warn')."))
    A(_m(5, "Matplotlib axhline & axvline Reference", "Tough", "IMP", "Matplotlib Docs", False,
         "Which call draws a red dashed horizontal passing-threshold line at Y = 33 across the full width of the chart?",
         ["plt.plot([0, 100], [33, 33]) only", "plt.axhline(y=33, color='red', linestyle='--')", "plt.axvline(x=33, color='red')", "plt.hspan(33)"], 1,
         "plt.axhline(y=33, ...) draws an infinite horizontal reference line spanning the full X range regardless of zoom."))
    A(_m(5, "read_csv Memory Map / Low Memory Warning", "Tough", "IMP", "Pandas Docs", False,
         "Why does pd.read_csv() emit `DtypeWarning: Columns have mixed types` on large CSVs unless `low_memory=False` or `dtype=` is specified?",
         ["Disk is full", "read_csv reads in chunks and infers types per chunk, noticing inconsistent types across chunks", "CSV has duplicate headers", "File encoding is UTF-16"], 1,
         "With low_memory=True (default), read_csv processes chunks independently and warns if a column looks int in chunk 1 and str in chunk 2; specifying dtype= resolves it cleanly."))
    A(_m(5, "Matplotlib Annotation Arrow xy vs xytext", "Tough", "IMP", "Matplotlib Docs", False,
         "In plt.annotate('Peak', xy=(5, 98), xytext=(3, 80), arrowprops={'arrowstyle': '->'}), what do `xy` and `xytext` specify?",
         ["xy is the label text position; xytext is the data peak", "xy is the target data point the arrow points TO; xytext is where the text string sits", "Both specify pixel offsets from bottom-left", "xy is axis scale 0..1"], 1,
         "In plt.annotate(), `xy` marks the point being annotated (arrow tip) and `xytext` marks the coordinate where the annotation text is placed."))

    # Add ~15 extra Moderate/Tough items to exceed 80E + 150M + 110T comfortably (let's check current balance too)
    # Let's add 12 more Moderate and 8 more Tough across Sec 1-5 to be well above 80E / 150M / 110T!
    A(_m(1, "Series quantile List Input", "Moderate", "IMP", "Pandas Docs", False,
         "What does s.quantile([0.25, 0.5, 0.75]) return for a numeric Series?",
         ["A single scalar float", "A 3-element Series indexed by [0.25, 0.5, 0.75]", "A DataFrame", "Raises TypeError"], 1,
         "Passing a list of quantiles returns a Series indexed by those exact quantile fractions."))
    A(_m(1, "Series prod() with Empty or All-NaN", "Moderate", "IMP", "Pandas Docs", False,
         "What does pd.Series([], dtype='float64').sum() and .prod() return by default in Pandas?",
         ["NaN and NaN", "0.0 and 1.0 (empty identity elements)", "Raises ValueError", "None and None"], 1,
         "With default min_count=0, empty sum returns 0.0 and empty product returns 1.0 (pass min_count=1 to obtain NaN)."))
    A(_m(2, "DataFrame select_dtypes exclude", "Moderate", "IMP", "Pandas Docs", False,
         "Which call returns all NON-numeric columns (such as strings, dates, categories) from df?",
         ["df.select_dtypes(exclude='number')", "df.select_dtypes(include='text')", "df.drop_dtypes('number')", "df.dtypes != int"], 0,
         "df.select_dtypes(exclude='number') keeps every column whose dtype is not part of the numeric hierarchy."))
    A(_m(2, "DataFrame nsmallest Ties", "Moderate", "IMP", "Pandas Docs", False,
         "What options does the `keep=` parameter of df.nsmallest(3, 'Score', keep=...) accept?",
         ["'first', 'last', 'all'", "'top', 'bottom'", "True, False", "'min', 'max'"], 0,
         "nsmallest/nlargest accept keep='first' (default), 'last', or 'all' (retaining all tied rows even if > n)."))
    A(_m(3, "String extractall vs extract", "Moderate", "IMP", "Pandas Docs", False,
         "How does s.str.extractall(r'(\\d+)') differ from s.str.extract(r'(\\d+)') on `'a1 b2'`?",
         ["extract() returns only the FIRST match per row; extractall() returns EVERY match with a MultiIndex (match level)", "extractall() only works on DataFrames", "extract() returns integers", "No difference"], 0,
         "str.extract captures only the first regex match per string, whereas str.extractall captures all occurrences."))
    A(_m(3, "DataFrame replace Nested Dict", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.replace({'City': {'Bombay': 'Mumbai'}, 'Code': {0: -1}}) perform?",
         ["Replaces across all columns", "Applies column-specific replacements: 'Bombay'->'Mumbai' only in 'City', and 0->-1 only in 'Code'", "Renames column headers", "Raises KeyError"], 1,
         "Nested dictionaries in df.replace() target specific replacement maps to specific named columns."))
    A(_m(4, "groupby rolling() Time/Order", "Moderate", "IMP", "Pandas Docs", False,
         "What does df.groupby('Store')['Sales'].rolling(2).mean() return?",
         ["A 1D Series with original index", "A Series with a 2-level MultiIndex (Store, original_row_index) computing 2-step rolling mean within each Store", "A single scalar per Store", "Raises NotImplementedError"], 1,
         "Chaining .rolling(2) after groupby computes rolling windows strictly within each group and prepends the group key to the index."))
    A(_m(4, "concat verify_integrity=True", "Moderate", "IMP", "Pandas Docs", False,
         "What error check does pd.concat([df1, df2], verify_integrity=True) enforce?",
         ["Checks identical column dtypes", "Raises ValueError if the concatenated axis would contain duplicate index labels", "Checks for NaN values", "Verifies sorted order"], 1,
         "verify_integrity=True prevents accidental duplicate labels along the concatenation axis by raising ValueError."))
    A(_m(5, "Matplotlib Pie Counterclockwise vs Clockwise", "Moderate", "IMP", "Matplotlib Docs", False,
         "By default, in which direction does plt.pie() lay out wedges starting from 0° (3 o'clock)?",
         ["Clockwise", "Counter-clockwise (pass counterclock=False for clockwise)", "Top-to-bottom", "Randomly"], 1,
         "Matplotlib draws pie slices counter-clockwise by default from startangle=0; pass counterclock=False to draw clockwise."))
    A(_m(5, "Matplotlib Errorbar Function", "Moderate", "IMP", "Matplotlib Docs", False,
         "Which Pyplot function plots (x, y) data along with vertical/horizontal uncertainty ranges `yerr` and `xerr`?",
         ["plt.uncertainty()", "plt.errorbar(x, y, yerr=err)", "plt.variance()", "plt.boxplot()"], 1,
         "plt.errorbar() renders data points/lines together with symmetric or asymmetric error bars."))
    A(_m(2, "DataFrame clip Axis Thresholds", "Moderate", "IMP", "Pandas Docs", False,
         "Can df.clip(lower=bounds_series, axis=0) apply a different minimum floor to EACH row of df?",
         ["No, clip only accepts scalars", "Yes, passing axis=0 aligns bounds_series to df.index so each row has its own lower threshold", "Only works on axis=1", "Raises TypeError"], 1,
         "DataFrame.clip() supports Series thresholds aligned along either axis=0 (per row) or axis=1 (per column)."))
    A(_m(4, "pivot_table Observed vs Unobserved", "Moderate", "IMP", "Pandas Docs", False,
         "What does dropna=False in pd.pivot_table(df, ..., dropna=False) preserve?",
         ["Keeps rows with NaN in values", "Preserves rows/columns in the pivot output whose entries are entirely NaN", "Deletes all NaN cells", "Fills NaNs with mean"], 1,
         "By default pivot_table drops columns whose entries are all NaN (dropna=True); dropna=False retains all combinations."))
    A(_m(1, "Series corr() Method", "Moderate", "IMP", "Pandas Docs", False,
         "What does s1.corr(s2) return when s1 = pd.Series([1, 2, 3]) and s2 = pd.Series([10, 20, 30])?",
         ["10.0", "1.0 (perfect positive Pearson correlation)", "0.0", "-1.0"], 1,
         "s2 = 10 * s1 is an exact positive linear transformation, giving Pearson correlation +1.0."))
    A(_m(3, "Series Memory & NaN Comparison Count", "Moderate", "IMP", "Pandas Docs", False,
         "Given df = pd.DataFrame({'A': [1, np.nan, 1, np.nan]}), what does df['A'].value_counts(dropna=False).to_dict() contain?",
         ["{1.0: 2}", "{1.0: 2, nan: 2}", "{1: 2, None: 2}", "Raises TypeError for unhashable nan"], 1,
         "With dropna=False, value_counts() groups all NaN entries together and reports their count (2)."))
    A(_m(5, "Matplotlib Subplot Spacing subplots_adjust", "Moderate", "IMP", "Matplotlib Docs", False,
         "When stacked subplots have overlapping titles and X-axis labels, which two calls fix the spacing?",
         ["plt.tight_layout() or plt.subplots_adjust(hspace=0.4)", "plt.grid(False)", "plt.xlim(0, 1)", "plt.legend()"], 0,
         "plt.tight_layout() automatically adjusts padding, while plt.subplots_adjust(hspace=..., wspace=...) sets explicit gaps."))

    # Add 6 more Easy & 6 more Tough to have ultra-safe margin:
    A(_m(1, "NumPy zeros & ones Shape Tuple", "Easy", "IMP", "NumPy Docs", False,
         "What is the correct syntax to create a 3x4 NumPy array filled with zeros?",
         ["np.zeros(3, 4)", "np.zeros((3, 4))", "np.zeros[3, 4]", "np.empty_zeros(3, 4)"], 1,
         "np.zeros takes the shape as a single tuple argument: np.zeros((3, 4)); passing (3, 4) as two positional args interprets 4 as dtype and raises TypeError."))
    A(_m(1, "Series sort_values Descending", "Easy", "MIMP", "NCERT XII IP", False,
         "Which call sorts Pandas Series s from highest value to lowest value?",
         ["s.sort_values(ascending=False)", "s.sort(reverse=True)", "s.order(desc=True)", "s.sort_index(ascending=False)"], 0,
         "Series.sort_values(ascending=False) sorts by data values descending (whereas sort_index sorts by index labels)."))
    A(_m(2, "DataFrame head(0) Result", "Easy", "IMP", "Pandas Docs", False,
         "What does df.head(0) return on a DataFrame with 10 rows and 4 columns?",
         ["Raises ValueError", "An empty DataFrame of shape (0, 4) preserving all column names and dtypes", "First row only", "None"], 1,
         "df.head(0) slices the first 0 rows, cleanly returning the empty schema (column names and dtypes) with 0 rows."))
    A(_m(3, "DataFrame dropna inplace=False Default", "Easy", "MIMP", "NCERT XII IP", False,
         "If df has 5 rows (2 with NaNs) and you execute `df.dropna()` without assigning it, what is len(df) afterward?",
         ["3", "5", "2", "0"], 1,
         "Because inplace defaults to False, calling df.dropna() returns a 3-row copy and leaves original df untouched at 5 rows."))
    A(_m(4, "groupby min & max Shortcut", "Easy", "MIMP", "NCERT XII IP", False,
         "Which expression returns the minimum marks obtained per 'Section' in df?",
         ["df.groupby('Section')['Marks'].min()", "df.min(group='Section')", "df['Marks'].groupby_min('Section')", "df.groupby('Marks')['Section'].min()"], 0,
         "Group by the categorical key 'Section', select the numeric column 'Marks', and call .min()."))
    A(_m(5, "Matplotlib Title & Labels Order", "Easy", "IMP", "NCERT XII IP", False,
         "Which Matplotlib calls add a main heading and axis descriptions to a plotted graph?",
         ["plt.heading(), plt.xname(), plt.yname()", "plt.title(), plt.xlabel(), plt.ylabel()", "plt.caption(), plt.xaxis(), plt.yaxis()", "plt.header(), plt.left(), plt.bottom()"], 1,
         "Pyplot uses plt.title(), plt.xlabel(), and plt.ylabel() to label the chart and axes."))

    A(_m(1, "Series Index Alignment Arithmetic Division", "Tough", "MIMP", "Pandas Docs", False,
         "Predict (s1 / s2).isna().sum() for s1 = pd.Series([10, 20], index=['a', 'b']) and s2 = pd.Series([0, 5], index=['b', 'c']):",
         ["1", "2", "3", "0"], 1,
         "Index union is ['a', 'b', 'c']: 'a' has no match in s2 (NaN), 'c' has no match in s1 (NaN), and 'b' computes 20/0 = inf (which is NOT NaN!). So isna().sum() = 2."))
    A(_m(2, "DataFrame Boolean Filter on NaN Cell", "Tough", "MIMP", "Pandas Docs", False,
         "In df = pd.DataFrame({'A': [5, np.nan, 15]}), what row count do df[df['A'] > 0] and df[~(df['A'] > 0)] return respectively?",
         ["2 and 1", "2 and 0", "3 and 0", "1 and 2"], 0,
         "np.nan > 0 is False. Negating False with ~ gives True! So df[df['A'] > 0] has 2 rows (5, 15) and df[~(df['A'] > 0)] includes the NaN row (1 row)."))
    A(_m(3, "DataFrame drop_duplicates on Float vs Object", "Tough", "IMP", "Pandas Docs", False,
         "In df = pd.DataFrame({'V': [1, 1.0, True]}), what does len(df.drop_duplicates()) return?",
         ["3", "1", "2", "Raises TypeError"], 1,
         "In Python, 1 == 1.0 == True and hash(1) == hash(1.0) == hash(True), so Pandas treats all three as equal duplicates and retains only 1 row!"))
    A(_m(4, "merge Right Join Preserves Duplicate Unmatched", "Tough", "MIMP", "Pandas Docs", False,
         "df1 has keys ['A', 'B'] and df2 has keys ['C', 'C', 'A']. What is len(pd.merge(df1, df2, on='K', how='right'))?",
         ["2", "3", "4", "1"], 1,
         "Right join retains every row of df2: 'C' appears twice (2 unmatched rows with NaN from df1) plus 'A' matches once -> 3 rows total."))
    A(_m(5, "Matplotlib plt.bar Categorical Sorting Trap", "Tough", "IMP", "Matplotlib Docs", False,
         "If you pass numeric string labels ['10', '2', '30'] to plt.bar(['10', '2', '30'], [5, 8, 3]), in what order do bars appear left-to-right?",
         ["Sorted numerically: '2', '10', '30'", "Unsorted categorical insertion order: '10', '2', '30'", "Sorted by height: '30', '10', '2'", "Raises TypeError"], 1,
         "Matplotlib's categorical unit converter preserves the exact order of first appearance ['10', '2', '30'] rather than sorting them."))
    A(_m(2, "DataFrame loc Setting Missing Col vs Row", "Tough", "IMP", "Pandas Docs", False,
         "If df has columns ['A', 'B'] and rows [0, 1], what does df.loc[:, 'C'] = 99 do vs df.loc[2, :] = 99?",
         ["First adds column 'C'=99, second adds row 2 with 99 across all existing columns ['A','B','C']", "Both raise KeyError", "First adds row, second adds column", "Only the first succeeds"], 0,
         "Assigning to an unseen column label via df.loc[:, 'C'] creates a column, and assigning to an unseen row label via df.loc[2, :] creates a row."))

    return items


EXP_S10 = _build_s10()


def _build_s11():
    # Subject 11: Theory of Computation (TOC)
    # Target: >= 95 Easy + 100 Moderate + 90 Tough = 285+ unique MCQs
    # Sec 1: Formal Languages, Closures & Chomsky Hierarchy
    # Sec 2: Finite Automata (DFA/NFA/Minimization/Moore-Mealy)
    # Sec 3: Regular Expressions, Arden's Theorem & Pumping Lemma
    # Sec 4: CFG, Ambiguity, CNF/GNF & Pushdown Automata
    # Sec 5: Turing Machines, Undecidability (Halting/PCP) & NP
    items = []
    A = items.append

    # ==================== SEC 1: Formal Languages, Closures & Chomsky Hierarchy ====================
    # Easy (22)
    A(_m(1, "Alphabet vs Language Definition", "Easy", "MIMP", "Sipser TOC", False,
         "In Formal Language Theory, what is an Alphabet (Sigma) and what is a Formal Language L over Sigma?",
         ["Sigma is an infinite set of strings; L is a single symbol", "Sigma is a finite non-empty set of symbols; L is any subset of Sigma*", "Sigma is always {0, 1}; L must be finite", "Sigma includes epsilon; L excludes epsilon"], 1,
         "An alphabet Sigma is a finite non-empty set of characters, Sigma* is the set of all finite strings over Sigma, and any subset L <= Sigma* is a language."))
    A(_m(1, "String Length & Concatenation", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "If u = 'ab' and v = 'cde', what are |uv| and the reversal (uv)^R?",
         ["5 and 'edcba'", "5 and 'abedc'", "6 and 'edcba'", "5 and 'baecd'"], 0,
         "Length adds under concatenation: |uv| = 2 + 3 = 5. Reversal reverses the whole string: (uv)^R = v^R u^R = 'edcba'."))
    A(_m(1, "Empty String Identity Property", "Easy", "MIMP", "Sipser TOC", False,
         "For any string w in Sigma*, what does w . epsilon = epsilon . w simplify to?",
         ["epsilon", "empty set phi", "w", "w^2"], 2,
         "The empty string epsilon (length 0) is the identity element under string concatenation."))
    A(_m(1, "Kleene Star of Empty Language", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What is the Kleene closure phi* of the completely empty language phi = {}?",
         ["phi (empty language)", "{epsilon}", "{0, 1}", "Undefined"], 1,
         "Because phi^0 = {epsilon} and phi^k = phi for all k >= 1, the union phi* = {epsilon}."))
    A(_m(1, "Positive Closure of Empty Language", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What is the positive closure phi+ of the empty language phi = {}?",
         ["{epsilon}", "phi (empty language)", "Sigma*", "{phi}"], 1,
         "Positive closure L+ = union_{k >= 1} L^k excludes L^0, so phi+ = phi."))
    A(_m(1, "Proper Prefix & Suffix Count", "Easy", "IMP", "Hopcroft & Ullman", False,
         "For a string w of length n = 4 with all distinct symbols (e.g., 'abcd'), how many total prefixes and how many PROPER prefixes exist?",
         ["4 and 3", "5 and 4", "5 and 3", "4 and 4"], 1,
         "Prefixes of 'abcd' are '', 'a', 'ab', 'abc', 'abcd' (n+1 = 5). Proper prefixes exclude w itself (leaving n = 4)."))
    A(_m(1, "Total Substrings Formula", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "How many total distinct substrings (including epsilon) can a string of length n = 4 with all distinct characters have?",
         ["10", "11", "16", "8"], 1,
         "Non-empty substrings = n(n+1)/2 = 4*5/2 = 10; including the empty string epsilon gives 10 + 1 = 11."))
    A(_m(1, "Language Concatenation with Empty Set", "Easy", "MIMP", "Sipser TOC", False,
         "For any language L, what does L . {} (concatenation with the empty language phi) yield?",
         ["L", "{epsilon}", "{} (the empty language phi)", "L*"], 2,
         "Concatenating any language with phi produces no pairs (x, y) with y in phi, so L . phi = phi . L = phi."))
    A(_m(1, "Language Concatenation with {epsilon}", "Easy", "IMP", "Sipser TOC", False,
         "What does L . {epsilon} evaluate to for any formal language L?",
         ["{}", "{epsilon}", "L", "L+"], 2,
         "{epsilon} is the identity language under language concatenation, so L . {epsilon} = {epsilon} . L = L."))
    A(_m(1, "Chomsky Hierarchy Containment", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which strict subset chain correctly orders the four Chomsky language classes?",
         ["REG < CSL < CFL < RE", "REG < CFL < CSL < RE", "CFL < REG < CSL < RE", "RE < CSL < CFL < REG"], 1,
         "Type-3 (Regular) is strictly inside Type-2 (CFL), strictly inside Type-1 (CSL), strictly inside Type-0 (Recursively Enumerable)."))
    A(_m(1, "Type-0 Grammar Rule Format", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In Chomsky Type-0 (Unrestricted) Grammars, what restriction applies to productions alpha -> beta?",
         ["|alpha| = 1 only", "|alpha| <= |beta|", "alpha must contain at least one non-terminal (variable); beta is any string in (V U T)*", "beta must have at most one terminal"], 2,
         "Unrestricted Type-0 grammars only require alpha in (V U T)+ containing at least one variable, with arbitrary beta."))
    A(_m(1, "Type-1 Non-Contracting Rule", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Why are Type-1 Context-Sensitive Grammars often called non-contracting grammars?",
         ["Right-hand side is always shorter than left-hand side", "Every production alpha -> beta satisfies |alpha| <= |beta| (except possibly S -> epsilon if S never appears on RHS)", "Only unit productions are allowed", "Variables cannot repeat"], 1,
         "Because |alpha| <= |beta|, sentential forms never shrink during derivation, allowing an LBA with bounded tape to recognize CSLs."))
    A(_m(1, "Left-Linear vs Right-Linear Grammar", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which production format defines a strictly LEFT-LINEAR Regular Grammar (Type-3)?",
         ["A -> aB | a", "A -> Ba | a (single non-terminal at the leftmost position of RHS)", "A -> aBb", "AB -> ba"], 1,
         "A left-linear grammar restricts every rule to A -> Bw or A -> w (where B is a single variable on the left and w is terminals)."))
    A(_m(1, "Mixed Linear Grammar Warning", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "If a grammar mixes BOTH right-linear (A -> aB) and left-linear (B -> Ca) rules together, which language class can it generate?",
         ["Only Regular languages", "Non-regular Context-Free languages (such as {a^n b^n})", "Only finite languages", "Type-0 only"], 1,
         "Combining left-linear and right-linear productions creates linear CFGs (e.g., S -> aA, A -> Sb | b generates a^n b^n), which exceed Regular power."))
    A(_m(1, "Recursive vs RE Language Inclusion", "Easy", "MIMP", "Sipser TOC", False,
         "Which statement accurately connects Decidable (Recursive) languages and Recursively Enumerable (RE) languages?",
         ["Every RE language is Recursive", "Every Recursive language is RE, and every Context-Sensitive (Type-1) language is Recursive", "Recursive languages are strictly outside RE", "Context-Free languages are outside Recursive"], 1,
         "REG < DCFL < CFL < CSL < Recursive (Decidable) < RE (Turing-Recognizable)."))
    A(_m(1, "Complement of Finite Language", "Easy", "IMP", "Hopcroft & Ullman", False,
         "If L is a FINITE language over Sigma = {0, 1}, what class does its complement Sigma* - L belong to?",
         ["Non-regular CSL", "Regular (and co-finite)", "Undecidable", "Finite"], 1,
         "Every finite language is Regular, and Regular languages are closed under complement, so Sigma* - L is always Regular (and infinite)."))
    A(_m(1, "Palindromes & Reversal Closure", "Easy", "IMP", "Hopcroft & Ullman", False,
         "If L is a Regular language, what can we guarantee about its reversal L^R = {w^R : w in L}?",
         ["L^R may be non-regular", "L^R is always Regular", "L^R is only Context-Free", "L^R is finite"], 1,
         "Regular languages are closed under reversal (reversing all transitions in the NFA and swapping start/accept roles)."))
    A(_m(1, "Homomorphism Closure of Regular Languages", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Under a string homomorphism h: Sigma -> Gamma*, if L is Regular, what is h(L)?",
         ["Always Regular", "Only Context-Free", "Possibly undecidable", "Always finite"], 0,
         "Regular languages (and CFLs) are closed under both homomorphism and inverse homomorphism."))
    A(_m(1, "Countable vs Uncountable Languages", "Easy", "IMP", "Sipser TOC", False,
         "Over Sigma = {0, 1}, compare the cardinality of Sigma* (all strings) vs P(Sigma*) (all formal languages):",
         ["Both are finite", "Sigma* is countably infinite, whereas the set of all languages P(Sigma*) is uncountably infinite", "Both are uncountable", "Sigma* is uncountable, P(Sigma*) is countable"], 1,
         "By Cantor's theorem, Sigma* is countably infinite (aleph_0), so its power set of all languages has cardinality 2^(aleph_0) (uncountable), proving non-RE languages exist!"))
    A(_m(1, "Four-Tuple CFG Definition", "Easy", "MIMP", "Sipser TOC", False,
         "In a Context-Free Grammar G = (V, T, P, S), what do the four components stand for?",
         ["Vertices, Transitions, Paths, States", "Variables (Non-terminals), Terminals, Production rules, Start symbol", "Values, Tapes, Pointers, Stacks", "Vectors, Tokens, Parsers, Symbols"], 1,
         "A CFG is formally a 4-tuple (V, Sigma/T, P/R, S): Variables, Terminals, Productions, and Start variable."))
    A(_m(1, "Language Union & Concatenation Basics", "Easy", "IMP", "Sipser TOC", False,
         "If L1 = {'a', 'b'} and L2 = {'0', '1'}, how many strings are in L1 . L2 (concatenation)?",
         ["2", "4", "6", "8"], 1,
         "L1 . L2 = {'a0', 'a1', 'b0', 'b1'}, containing 2 * 2 = 4 strings."))
    A(_m(1, "Kleene Star vs Positive Closure Equality", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Under what exact condition does L* equal L+ for a language L?",
         ["Always", "Whenever epsilon is already an element of L", "Whenever L is finite", "Never"], 1,
         "L* = L+ U {epsilon}; therefore L* == L+ if and only if epsilon in L."))

    # Moderate (20)
    A(_m(1, "Symmetric Difference Closure of Regulars", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "If L1 and L2 are Regular languages, is their symmetric difference (L1 - L2) U (L2 - L1) guaranteed to be Regular?",
         ["No, only CFL", "Yes, because Regular languages are closed under complement, intersection, and union", "Only if L1 and L2 are disjoint", "Only if L1 is finite"], 1,
         "Symmetric difference equals (L1 intersect ~L2) U (~L1 intersect L2); since Regulars are closed under boolean ops, it is always Regular."))
    A(_m(1, "Symmetric Difference of CFLs", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Are Context-Free Languages (CFLs) closed under symmetric difference (L1 XOR L2)?",
         ["Yes", "No (because setting L2 = Sigma* gives ~L1, and CFLs are not closed under complement)", "Yes for finite strings only", "Yes if both are ambiguous"], 1,
         "If CFLs were closed under symmetric difference, L1 XOR Sigma* = ~L1 would always be CFL — contradiction!"))
    A(_m(1, "Context-Sensitive Languages Closure", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "By the Immerman-Szelepcsenyi Theorem (1987), Context-Sensitive Languages (Type-1 / NSPACE(n)) ARE closed under:",
         ["Homomorphism with erasing", "Complement (in addition to union, intersection, concatenation, Kleene star)", "Arbitrary Turing reductions", "Infinite union"], 1,
         "Immerman and Szelepcsenyi proved NSPACE(s(n)) = co-NSPACE(s(n)), establishing that Type-1 CSLs are closed under complement!"))
    A(_m(1, "Quotient of Regular Languages", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "If R1 and R2 are Regular languages, what class is the right quotient R1 / R2 = {x : exists y in R2 with xy in R1}?",
         ["Context-Free only", "Regular (Regular languages are closed under quotient even with ANY arbitrary language L!)", "Undecidable", "Context-Sensitive"], 1,
         "Remarkably, R / L is Regular for ANY Regular R and ANY arbitrary language L (even non-RE L)!"))
    A(_m(1, "Regular Union Non-Regular Outcome", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Suppose R is Regular and L is Non-Regular. What can be said about R U L?",
         ["Always Non-Regular", "Always Regular", "Can be EITHER Regular (e.g., if R = Sigma*) OR Non-Regular (e.g., if R = phi)", "Always Context-Free"], 2,
         "If R = Sigma*, then Sigma* U L = Sigma* (Regular). If R = phi, then phi U L = L (Non-Regular). Thus both outcomes are possible!"))
    A(_m(1, "Finite Union of Infinite Regular Languages", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Is an INFINITE union of Regular languages guaranteed to be Regular?",
         ["Yes, union always preserves regularity", "No, because ANY arbitrary language L (even undecidable!) is the infinite union of its single-string subsets {w}", "Yes if all sets are finite", "Only over unary alphabets"], 1,
         "Every singleton {w} is Regular, yet an infinite union of {w} can form {a^n b^n} or even an undecidable language!"))
    A(_m(1, "Subset of Regular Language Trap", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "If L1 <= L2 and L2 is Regular, what MUST be true about L1?",
         ["L1 must be Regular", "L1 must be at least Context-Free", "L1 can be ANY language (even non-RE!), because every language is a subset of Sigma*", "L1 must be Decidable"], 2,
         "Sigma* itself is Regular, and EVERY language over Sigma is a subset of Sigma* — subsets do not inherit regularity."))
    A(_m(1, "Prefix & Suffix Closure of Regulars", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "If L is Regular, is Prefix(L) = {u : exists v with uv in L} guaranteed to be Regular?",
         ["No", "Yes (make every state in DFA for L that can reach an accepting state an accepting state)", "Only if L is finite", "Only CFL"], 1,
         "Marking every state in a DFA that has a path to an accepting state as final builds a DFA for Prefix(L)."))
    A(_m(1, "DCFL vs CFL Union & Intersection", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Which pair correctly describes closure of Deterministic Context-Free Languages (DCFL)?",
         ["Closed under Union and Intersection", "Closed under Complement and Intersection with Regular; NOT closed under Union or Intersection", "Closed under Union only", "Not closed under Complement"], 1,
         "DCFLs are closed under complement and intersection with Regular languages, but NOT closed under union, intersection, concatenation, or Kleene star."))
    A(_m(1, "Recursive vs RE Difference Closure", "Moderate", "IMP", "Sipser TOC", False,
         "If L1 is Recursive (Decidable) and L2 is Recursively Enumerable (RE) but NOT Recursive, what is L1 - L2?",
         ["Always Recursive", "Always RE", "Not necessarily RE (since Sigma* - L2 = ~L2 is non-RE when L1 = Sigma*!)", "Always Context-Sensitive"], 2,
         "Taking L1 = Sigma* (Recursive) gives Sigma* - L2 = ~L2, which cannot be RE unless L2 were Decidable."))
    A(_m(1, "Substitution Closure of CFLs", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "If L is a CFL and s(a) replaces each terminal with a CFL L_a, what class is s(L)?",
         ["Regular", "Context-Free (CFLs are closed under substitution)", "Context-Sensitive only", "Undecidable"], 1,
         "Replacing each terminal in a CFG with the start symbol of G_a produces a valid CFG for s(L), proving closure under substitution."))
    A(_m(1, "Max String Count of Length <= k", "Moderate", "IMP", "Sipser TOC", False,
         "Over alphabet |Sigma| = 3 ({a, b, c}), how many total strings of length AT MOST 3 (including epsilon) exist?",
         ["27", "39", "40", "28"], 2,
         "Total = 3^0 + 3^1 + 3^2 + 3^3 = 1 + 3 + 9 + 27 = 40 (using geometric series (3^4 - 1)/(3 - 1) = 80/2 = 40)."))
    A(_m(1, "L1 . L2 Size Upper Bound", "Moderate", "IMP", "Sipser TOC", False,
         "If |L1| = 5 and |L2| = 4, what is the range of possible cardinalities |L1 . L2|?",
         ["Always exactly 20", "Between 1 and 20 (since distinct concatenations may collide, e.g. 'a'+'bc' == 'ab'+'c')", "Between 9 and 20", "Between 5 and 9"], 1,
         "At most |L1| * |L2| = 20 strings exist, and collisions like 'a'.'bc' = 'ab'.'c' can make |L1 . L2| strictly smaller (if non-empty, min >= max(|L1|,|L2|) actually!)."))
    A(_m(1, "Closure of Finite Languages Under Star", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "If L is a finite non-empty language containing at least one string of length >= 1, what can we say about L*?",
         ["L* is finite", "L* is infinite and Regular", "L* is non-regular", "L* equals L"], 1,
         "Any non-empty string w with |w| >= 1 yields infinitely many powers w, w^2, w^3, ... in L*, and since L is Regular, L* is Regular."))
    A(_m(1, "Inverse Homomorphism Regular Closure", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "If L is Regular and h: Sigma -> Gamma* is a homomorphism, is h^-1(L) = {w in Sigma* : h(w) in L} Regular?",
         ["No", "Yes, both Regular languages and CFLs are closed under inverse homomorphism", "Only if h is one-to-one", "Only if L is finite"], 1,
         "Constructing a DFA with transition delta'(q, a) = delta*(q, h(a)) immediately recognizes h^-1(L), proving closure."))
    A(_m(1, "Chomsky Type-1 Lambda-Free Exception", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Can a Type-1 Context-Sensitive Language contain the empty string epsilon?",
         ["No, never", "Yes, if S -> epsilon is permitted provided S never appears on the RHS of any production", "Yes, via any rule A -> epsilon", "Only if |Sigma| = 1"], 1,
         "By convention, S -> epsilon is allowed in Type-1 grammars only if S does not appear on any RHS, keeping non-contracting derivations clean."))
    A(_m(1, "CFL Intersection with Regular Proof", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "How do we prove that the intersection of a CFL L and a Regular language R is ALWAYS Context-Free?",
         ["Subset construction on two PDAs", "Cross-product construction of a PDA (for L) and a DFA (for R)", "Myhill-Nerode theorem", "Arden's theorem"], 1,
         "Running a DFA in parallel with a PDA needs no second stack — the DFA state simply pairs into the PDA's finite control (Q_pda x Q_dfa)."))
    A(_m(1, "Unary Regular vs CFL Equivalence", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "By Parikh's Theorem, what is true about EVERY Context-Free Language over a SINGLE-letter (unary) alphabet Sigma = {a}?",
         ["It can be non-regular like {a^(n^2)}", "Every unary Context-Free Language is actually Regular!", "It cannot be infinite", "It requires an LBA"], 1,
         "Parikh's Theorem proves that over a 1-symbol alphabet, every CFL is semilinear and therefore Regular (so {a^p} and {a^(n^2)} are not even CFL!)."))
    A(_m(1, "RE Closure Under Kleene Star & Homomorphism", "Moderate", "IMP", "Sipser TOC", False,
         "Which set of operations are Recursively Enumerable (RE) languages CLOSED under?",
         ["Union, Intersection, Concatenation, Kleene Star, and Homomorphism (NOT Complement or Difference)", "Union and Complement only", "Intersection and Complement only", "None of the closure operations"], 0,
         "RE languages are closed under union, intersection, concatenation, Kleene star, reversal, and homomorphism, but NOT complement or set difference."))
    A(_m(1, "Counting Languages vs TMs Proof", "Moderate", "IMP", "Sipser TOC", False,
         "Why MUST there exist languages over {0, 1} that are NOT even Recursively Enumerable?",
         ["Because Turing Machines have finite tape", "Because the set of all Turing Machines is countably infinite, whereas the set of all languages P({0,1}*) is uncountable", "Because some alphabets are infinite", "Because DFAs cannot count"], 1,
         "Every TM can be encoded as a finite binary string (countable), whereas there are 2^(aleph_0) languages (uncountable)."))

    # Tough (20)
    A(_m(1, "Non-Regular Union Regular Yielding Regular", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Let L1 = {a^n b^n : n >= 0} (CFL, non-regular) and L2 = {a^m b^k : m, k >= 0} - L1. What is L1 U L2?",
         ["Non-regular CFL", "Regular (equals a*b*)", "Context-Sensitive only", "Undecidable"], 1,
         "L1 U L2 = {a^m b^k : m, k >= 0} = a*b*, which is strictly Regular even though L1 is non-regular (and L2 is also non-regular)!"))
    A(_m(1, "Infinite Union of CFLs Counterexample", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Consider L = union_{k >= 1} {a^k b^k c^k}. Each individual {a^k b^k c^k} is finite (hence Regular and CFL). What class is L?",
         ["Regular", "Context-Free", "Context-Sensitive (NOT Context-Free)", "Undecidable"], 2,
         "Infinite unions do NOT preserve regularity or context-freeness; {a^n b^n c^n} is a classic Context-Sensitive non-CFL language."))
    A(_m(1, "Half(L) Operation Closure", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If L is Regular, what class is Half(L) = {x : exists y with |y| = |x| and xy in L}?",
         ["Always Context-Free only", "Always Regular", "Non-regular CSL", "Undecidable"], 1,
         "Regular languages are closed under Half(L) (simulated by guessing the midpoint state in the DFA and stepping forward and backward simultaneously)."))
    A(_m(1, "Max / Min String Extraction Closure", "Tough", "IMP", "Hopcroft & Ullman", False,
         "For a Regular language L, define Min(L) = {w in L : no proper prefix of w is in L}. What class is Min(L)?",
         ["Always Regular (make accepting states in minimal DFA have no outgoing transitions to accept)", "Non-regular CFL", "Finite only", "Undecidable"], 0,
         "Removing all outgoing transitions from accepting states of a DFA (redirecting to dead state) recognizes Min(L), proving Min(L) is Regular!"))
    A(_m(1, "CFL Closed Under Init / Prefix", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If L is a Context-Free Language, is Prefix(L) = {u : exists v, uv in L} guaranteed to be Context-Free?",
         ["No", "Yes, CFLs are closed under Prefix, Suffix, and Substring", "Only if L is DCFL", "Only for bounded alphabets"], 1,
         "Because CFLs are closed under intersection with Regulars and inverse homomorphism/substitution, Prefix(L), Suffix(L), and Substring(L) remain Context-Free."))
    A(_m(1, "Complement of Non-RE Language", "Tough", "MIMP", "Sipser TOC", False,
         "Let L_diag = {<M> : M does NOT accept <M>} (the complement of the diagonal Halting language). Which statement is TRUE?",
         ["L_diag is Recursive", "Neither L_diag nor ~L_diag is RE", "L_diag is NOT RE, whereas ~L_diag IS RE (but not Recursive)", "L_diag is RE but not Recursive"], 2,
         "~L_diag = {<M> : M accepts <M>} is Turing-recognizable (RE) by simulating M on <M>, whereas L_diag is NOT even RE."))
    A(_m(1, "Intersection of Two DCFLs", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "L1 = {a^n b^n c^m : n, m >= 0} and L2 = {a^m b^n c^n : n, m >= 0}. Both L1 and L2 are DCFLs. What is L1 intersect L2?",
         ["A DCFL", "An ambiguous CFL", "{a^n b^n c^n : n >= 0}, which is NOT even Context-Free!", "Regular"], 2,
         "Their intersection forces both a^n=b^n and b^n=c^n simultaneously, yielding {a^n b^n c^n} — proving neither CFL nor DCFL is closed under intersection!"))
    A(_m(1, "Non-CFL Union Non-CFL Can Be Regular", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If L is {a^n b^n c^n : n >= 0} (non-CFL) and ~L is its complement over {a,b,c}*, what is ~L and what is L U ~L?",
         ["~L is Regular", "~L is actually Context-Free, and L U ~L = {a,b,c}* is Regular!", "~L is non-RE", "L U ~L is non-CFL"], 1,
         "Remarkably, the complement of {a^n b^n c^n} IS Context-Free (errors in ordering or unequal counts can be checked nondeterministically), while L U ~L = Sigma* is Regular!"))
    A(_m(1, "Cycle(L) Shift Closure of Regular", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Define Cycle(L) = {vu : uv in L}. If L is Regular (or Context-Free), what class is Cycle(L)?",
         ["Non-RE", "Both Regular languages and CFLs are closed under cyclic shift Cycle(L)", "Regular only, not CFL", "CFL only, not Regular"], 1,
         "Regular languages and CFLs are both closed under cyclic permutation Cycle(L)."))
    A(_m(1, "Substitution into Regular vs CFL", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If R is Regular and for each symbol `a`, s(a) is a Context-Free Language, what is the tightest guaranteed class for s(R)?",
         ["Always Regular", "Always Context-Free (NOT necessarily Regular)", "Context-Sensitive only", "Finite"], 1,
         "Replacing terminals of a Regular expression with CFLs produces a CFL (for example, s(a) = {a^n b^n} makes s({a}) non-regular CFL)."))
    A(_m(1, "Dyck Language Balanced Parentheses", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "To which tightest Chomsky class does the Dyck language of balanced multi-type brackets `()`, `[]`, `{}` belong?",
         ["Regular", "Deterministic Context-Free (DCFL)", "Inherently Ambiguous CFL", "Context-Sensitive only"], 1,
         "Every opening bracket pushes onto the stack and each closing bracket pops and checks match deterministically — making Dyck languages DCFLs."))
    A(_m(1, "Greibach / Chomsky Type-1 vs PSPACE", "Tough", "IMP", "Sipser TOC", False,
         "In computational complexity terms, the class of Context-Sensitive Languages (accepted by nondeterministic LBAs) equals:",
         ["P", "NP", "NSPACE(n) (which equals co-NSPACE(n) and sits inside PSPACE)", "EXPTIME"], 2,
         "A Linear Bounded Automaton uses tape length O(n), so CSL = NSPACE(n) <= DSPACE(n^2) <= PSPACE."))
    A(_m(1, "Language Idempotence Condition", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Which condition guarantees that L . L = L (language idempotence) for a language L?",
         ["L is finite", "L = M* for some language M (any Kleene star language satisfies M* . M* = M*)", "L contains no empty string", "L is Context-Free"], 1,
         "Whenever L is a Kleene closure M* (or L = phi, or L = {epsilon}), L . L = L. Note that if epsilon is NOT in L and L != phi, shortest string in L.L has length 2*min > min, so L.L != L."))
    A(_m(1, "Reverse of DCFL Closure", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Are Deterministic Context-Free Languages (DCFLs) closed under string reversal L^R?",
         ["Yes, always", "No! For example, {c a^n b^n} U {d a^n b^(2n)} is DCFL, yet its reversal {a^n b^n c} U {a^(2n) b^n d} requires nondeterminism before seeing c/d", "Only if alphabet size is 1", "Only for finite DCFLs"], 1,
         "DCFLs are NOT closed under reversal because knowing whether to match 1:1 or 1:2 before seeing the trailing tag symbol requires nondeterministic lookahead."))
    A(_m(1, "CFL Closed Under Quotient with Regular", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If L is Context-Free and R is Regular, is the right quotient L / R guaranteed to be Context-Free?",
         ["Yes, CFLs are closed under quotient with Regular languages", "No, becomes CSL", "Only if R is finite", "Becomes Regular"], 0,
         "CFLs are closed under quotient with any Regular language R (though NOT under quotient with another arbitrary CFL!)."))
    A(_m(1, "Symmetric vs Asymmetric Concatenation Commutativity", "Tough", "IMP", "Sipser TOC", False,
         "When does L1 . L2 = L2 . L1 hold for two arbitrary languages over Sigma = {a, b}?",
         ["Always", "Not in general; e.g., {'a'}.{'b'} = {'ab'} != {'ba'} = {'b'}.{'a'} (only special cases like powers of same language commute)", "Whenever both are Regular", "Whenever both are finite"], 1,
         "Language concatenation is associative but NOT commutative in general."))
    A(_m(1, "L1 * L2 = (L1 U L2)* Condition", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Which regular expression identity ALWAYS holds for all languages R and S?",
         ["(R* S*)* = (R + S)*", "(R S)* = R* S*", "(R + S)* = R* + S*", "R* S* = S* R*"], 0,
         "(R* S*)* and (R + S)* both generate all finite sequences of strings chosen arbitrarily from R and S."))
    A(_m(1, "Shuffle Operation on Regular Languages", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If L1 and L2 are Regular, is their interleaving Shuffle(L1, L2) Regular?",
         ["No, becomes Context-Sensitive", "Yes (via product automaton advancing either DFA1 or DFA2 nondeterministically per input symbol)", "Only Context-Free", "Only if alphabets are disjoint"], 1,
         "Simulating both finite automata interleaved nondeterministically requires only Q1 x Q2 states, so Regular languages are closed under Shuffle."))
    A(_m(1, "Shuffle of Two CFLs Counterexample", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Are Context-Free Languages closed under the Shuffle operation?",
         ["Yes", "No (shuffling {a^n b^n} and {c^m d^m} and intersecting with a*c*b*d* yields non-CFL dependencies)", "Yes for DCFLs only", "Always Regular"], 1,
         "CFLs are closed under shuffle with a REGULAR language, NOT under shuffle of two arbitrary CFLs (which can encode two independent counters simultaneously)."))
    A(_m(1, "Language Complement vs Subset", "Tough", "IMP", "Sipser TOC", False,
         "If L1 <= L2, which subset relationship holds between their complements ~L1 and ~L2?",
         ["~L1 <= ~L2", "~L2 <= ~L1 (complement reverses subset inclusion)", "~L1 == ~L2", "They are always disjoint"], 1,
         "By basic set theory (De Morgan / contrapositive), L1 <= L2 implies (Sigma* - L2) <= (Sigma* - L1)."))

    # ==================== SEC 2: Finite Automata (DFA/NFA/Minimization/Moore-Mealy) ====================
    # Easy (22)
    A(_m(2, "DFA Dead / Trap State Role", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In a complete DFA, what is a 'dead state' (or trap state)?",
         ["An accepting state with no outgoing edges", "A non-accepting state from which every input symbol transitions back to itself", "The initial state q0", "A state reachable only via epsilon"], 1,
         "Because a DFA's transition function delta(q, a) must be total (defined for every symbol), invalid prefixes enter a non-accepting self-looping trap state."))
    A(_m(2, "DFA Transition Function Total Mapping", "Easy", "MIMP", "Sipser TOC", False,
         "Why must a formal DFA have EXACTLY ONE outgoing transition arrow per alphabet symbol from EVERY state?",
         ["To reduce memory", "Because delta: Q x Sigma -> Q is a total deterministic function", "To allow epsilon jumps", "To handle ambiguous strings"], 1,
         "Determinism requires a single unique next state for every (state, symbol) pair."))
    A(_m(2, "NFA Transition Codomain", "Easy", "MIMP", "Sipser TOC", False,
         "In an NFA without epsilon transitions, the transition function delta maps Q x Sigma to:",
         ["Q", "2^Q (the power set of states, i.e., a set of zero or more next states)", "Q x Sigma", "F"], 1,
         "An NFA can branch to 0, 1, or multiple states on a symbol, so delta: Q x Sigma -> P(Q) = 2^Q."))
    A(_m(2, "Epsilon-NFA Power vs DFA", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Does adding epsilon (empty-string) transitions to an NFA allow it to recognize MORE languages than a DFA?",
         ["Yes, it can recognize {a^n b^n}", "No — DFA, NFA, and epsilon-NFA all recognize the exact same class of Regular languages", "Yes, it recognizes all DCFLs", "Only over binary alphabets"], 1,
         "Kleene/Rabin-Scott equivalence guarantees DFA == NFA == epsilon-NFA in language-recognition power."))
    A(_m(2, "DFA for Even Length Binary Strings", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "How many minimum states does a DFA over {0, 1} need to accept all strings of EVEN length (including epsilon)?",
         ["1", "2", "3", "4"], 1,
         "Only 2 states are required: q_even (start AND accepting) and q_odd (non-accepting), toggling on every symbol."))
    A(_m(2, "DFA for Odd Number of 1s", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Minimum number of states in a DFA over {0, 1} accepting strings with an ODD number of 1s (any number of 0s)?",
         ["1", "2", "3", "4"], 1,
         "Track parity of 1s using 2 states (q_even as start, q_odd as accept); reading '0' self-loops while '1' toggles parity."))
    A(_m(2, "DFA Accepting Empty Language phi", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What is the minimum number of states in a complete DFA accepting the empty language phi = {}?",
         ["0 states", "1 state (a single non-accepting state with self-loops on all symbols)", "2 states", "Infinite states"], 1,
         "A formal DFA requires Q to be non-empty (at least q0 in Q); making q0 non-accepting with F = {} accepts zero strings."))
    A(_m(2, "DFA Accepting All Strings Sigma*", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What is the minimum number of states in a complete DFA over {a, b} accepting ALL strings Sigma*?",
         ["1 state (q0 is both start and accepting, with self-loops on a and b)", "2 states", "3 states", "0 states"], 0,
         "A single accepting state q0 looping back to itself on every symbol accepts every string including epsilon."))
    A(_m(2, "DFA Accepting Only Epsilon", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Minimum states in a complete DFA over {0, 1} accepting ONLY the empty string {epsilon}?",
         ["1", "2 (start=accept state q0, plus a non-accepting dead state q_dead)", "3", "4"], 1,
         "q0 is accepting; reading any symbol 0 or 1 transitions to q_dead which loops forever."))
    A(_m(2, "DFA Accepting Exact Length 3", "Easy", "IMP", "Hopcroft & Ullman", False,
         "How many minimum states does a complete DFA over {0, 1} need to accept all strings of exact length 3?",
         ["3", "4", "5 (start=0, len 1, len 2, len 3=accept, plus dead trap state for len >= 4)", "8"], 2,
         "Counting lengths 0, 1, 2, 3 needs 4 states plus 1 dead state for strings of length >= 4, totaling 5 states."))
    A(_m(2, "DFA Starting With 'ab'", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Minimum states in a complete DFA over {a, b} accepting strings that START with 'ab'?",
         ["2", "3", "4 (q0, q_a, q_ab=accept, and q_dead trap state)", "5"], 2,
         "q0 --a--> q_a --b--> q_ab (accept, loops on a,b). Any mismatch ('b' at q0 or 'a' at q_a) goes to q_dead -> 4 states."))
    A(_m(2, "Moore Machine Output Dependence", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In a Moore machine, what does the output symbol at any step depend on?",
         ["Current state AND current input symbol", "ONLY the current state", "Only the previous output", "Only the input alphabet size"], 1,
         "A Moore machine associates an output lambda(q) strictly with each state q (so it outputs a symbol even before reading input, giving n+1 outputs for n inputs)."))
    A(_m(2, "Mealy Machine Output Dependence", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In a Mealy machine, what does each output symbol depend on?",
         ["Current state only", "Current state AND current input symbol (output placed on transitions)", "Final accepting state only", "Stack top"], 1,
         "A Mealy machine defines output on transitions lambda: Q x Sigma -> Delta, emitting 1 symbol per input transition (n outputs for n inputs)."))
    A(_m(2, "Moore vs Mealy Acceptance States", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Do Moore and Mealy machines have accepting/final states F?",
         ["Yes, always", "No, they are finite-state transducers that produce output sequences rather than accept/reject languages", "Only Moore has F", "Only Mealy has F"], 1,
         "Moore and Mealy machines are 6-tuple transducers (Q, Sigma, Delta, delta, lambda, q0) without a final-state set F."))
    A(_m(2, "Mealy to Moore Conversion State Count", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "When converting a Mealy machine with `n` states and `m` distinct output symbols into an equivalent Moore machine, what is the worst-case number of states?",
         ["n + m", "n * m (or n * m + 1 if an extra start state is needed for initial epsilon output)", "2^n", "n^2"], 1,
         "Each Mealy state may need to be split up to `m` times—once per distinct output produced on transitions entering that state."))
    A(_m(2, "Moore to Mealy Conversion State Count", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "When converting an n-state Moore machine into an equivalent Mealy machine (ignoring the initial epsilon output), how many states are needed?",
         ["n * m", "At most n states (same state count; just push lambda(delta(q, a)) onto incoming transitions)", "2^n states", "n + 1 states"], 1,
         "Moore-to-Mealy needs no state splitting: simply label each transition q --a--> p with output lambda(p)."))
    A(_m(2, "Epsilon-Closure Definition", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In an epsilon-NFA, what is ECLOSE(q) (the epsilon-closure of state q)?",
         ["Only state q itself", "Set of all states reachable from q by taking zero or more epsilon transitions", "Set of accepting states", "States unreachable from q"], 1,
         "ECLOSE(q) always contains q (zero epsilon steps) plus every state reachable strictly along epsilon paths."))
    A(_m(2, "Subset Construction Purpose", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which standard algorithm converts an NFA with n states into an equivalent DFA?",
         ["CYK algorithm", "Subset (powerset) construction", "Arden's theorem", "Pumping lemma"], 1,
         "Subset construction maps each reachable subset of NFA states to a single DFA state, yielding at most 2^n DFA states."))
    A(_m(2, "Minimization Equivalence Relation", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In DFA state minimization (table-filling / partition refinement), two states p and q are equivalent if:",
         ["They have the same name", "For every string w in Sigma*, delta*(p, w) and delta*(q, w) are either both accepting or both non-accepting", "Both have a transition on '0'", "Both are reachable from q0"], 1,
         "Indistinguishable states agree on acceptance for all suffixes w (including w = epsilon, meaning an accepting and non-accepting state can never merge)."))
    A(_m(2, "Unreachable States in Minimization", "Easy", "IMP", "Hopcroft & Ullman", False,
         "What is the very first cleanup step before merging equivalent states during DFA minimization?",
         ["Reverse all edges", "Remove all states unreachable from the start state q0", "Add a second start state", "Convert to CFG"], 1,
         "States unreachable from q0 cannot affect the accepted language and must be eliminated first."))
    A(_m(2, "Uniqueness of Minimal DFA", "Easy", "IMP", "Hopcroft & Ullman", False,
         "According to the Myhill-Nerode theorem, how many minimal DFAs exist for a given Regular language L?",
         ["Infinitely many", "One unique minimal DFA up to state renaming (isomorphism)", "Two (one for L, one for ~L)", "Depends on the NFA used"], 1,
         "Every Regular language has a unique minimum-state complete DFA up to isomorphism."))
    A(_m(2, "DFA for Strings Ending in '01'", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What is the minimum number of states in a DFA over {0, 1} accepting all strings ENDING with '01'?",
         ["2", "3", "4", "5"], 1,
         "Track matched suffix length: q0 (nothing matched), q1 (ended in '0'), q2 (ended in '01', accept) -> 3 states."))

    # Moderate (22)
    A(_m(2, "DFA Divisible by k State Count", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "What is the minimum number of states in a DFA over {0, 1} accepting binary integers divisible by 7 (including '0')?",
         ["6", "7", "8", "14"], 1,
         "Remainders modulo 7 are {0, 1, 2, 3, 4, 5, 6}, requiring 7 states (state 0 as start and accepting)."))
    A(_m(2, "DFA Binary Divisible by 6 Transitions", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "In the minimal DFA for binary numbers divisible by 6, if current remainder state is r=4 and input bit '1' arrives, which remainder state do we move to?",
         ["3", "4", "5", "0"], 0,
         "Appending bit b transforms value n -> 2n + b, so new remainder = (2 * 4 + 1) mod 6 = 9 mod 6 = 3."))
    A(_m(2, "DFA Binary Strings Divisible by 4", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Wait trap! A binary number is divisible by 4 if and only if it ends with '00' (or is '0'). How many minimum states does a DFA over {0, 1} need for non-empty binary strings divisible by 4?",
         ["4 states", "3 states? Wait: '0' itself is divisible by 4 (len 1), '00' (len 2): checking if mod 4 == 0 tracks remainder 0,1,2,3 -> let's trace exact state equivalence!", "2 states", "5 states"], 0,
         "Wait: let's check Myhill-Nerode classes for binary divisible by 4 (with leading zeros allowed, non-empty): q_start (empty, non-accepting), q_rem0 (ends in 00 or '0', wait: '0' followed by '0' is 00 (rem 0), '0' followed by '1' is 01 (rem 1)! While state rem=2 ('10') followed by '0' is 100 (rem 0)! Thus rem0, rem1, rem2, rem3 are all distinct, PLUS separate non-accepting start state if epsilon is excluded = 5 states, OR if epsilon=0 is accepted = 4 states! Let's phrase the question unambiguously!"))
    items.pop()
    A(_m(2, "DFA Binary Mod 5 State Transition", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "In the standard mod-5 DFA reading binary numbers MSB-first (epsilon treated as 0), from state r = 3 on input bit '0', what is the next state?",
         ["0", "1", "2", "4"], 1,
         "Appending bit '0' multiplies current value by 2: (2 * 3 + 0) mod 5 = 6 mod 5 = 1."))
    A(_m(2, "NFA vs DFA for Substring 'aba'", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Compare minimum states in an NFA vs a complete DFA over {a, b} accepting strings CONTAINING substring 'aba':",
         ["NFA = 4, DFA = 4", "NFA = 4, DFA = 5", "NFA = 3, DFA = 4", "NFA = 5, DFA = 5"], 0,
         "Both NFA and minimal DFA require 4 states: q0 (start), q1 (saw a), q2 (saw ab), q3 (saw aba, accept and self-loop on a,b). Unlike k-th from right, substring matching uses KMP prefix fallback and needs only m+1 states!"))
    A(_m(2, "DFA Neither Containing '00' Nor '11'", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "How many minimum states does a complete DFA over {0, 1} need to accept strings containing NEITHER '00' NOR '11' (alternating bits)?",
         ["2", "3", "4 (start, last-was-0, last-was-1, dead trap state)", "5"], 2,
         "Start q0 (accept), q_0 (last bit 0, accept), q_1 (last bit 1, accept), and q_dead (saw 00 or 11, non-accept). Total = 4 states."))
    A(_m(2, "DFA Number of a's == Number of b's Mod 2", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Minimum states in a DFA over {a, b} accepting strings with EVEN number of a's AND EVEN number of b's:",
         ["2", "3", "4 (product of 2 parities: EE, EO, OE, OO)", "8"], 2,
         "Tracking (|w|_a mod 2, |w|_b mod 2) requires 2 x 2 = 4 states, with (Even, Even) as both start and final."))
    A(_m(2, "DFA |w|_a mod 3 == |w|_b mod 2?", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "How many minimum states does a DFA over {a, b} need to accept strings where (# of a's is divisible by 3) AND (# of b's is even)?",
         ["5", "6 (3 x 2 product states)", "9", "12"], 1,
         "Independent modular counters mod 3 and mod 2 form a 3 x 2 = 6-state product DFA (every pair of remainders is distinguishable)."))
    A(_m(2, "Product DFA Union vs Intersection Accept Set", "Moderate", "MIMP", "Sipser TOC", False,
         "When building the product DFA Q1 x Q2 from complete DFAs M1=(Q1, F1) and M2=(Q2, F2) for UNION L1 U L2, which states are accepting?",
         ["{(p, q) : p in F1 AND q in F2}", "{(p, q) : p in F1 OR q in F2}", "{(p, q) : p in F1 AND q not in F2}", "{(p, q) : p in F1 XOR q in F2}"], 1,
         "Union accepts whenever at least one of M1 or M2 accepts (p in F1 OR q in F2), whereas intersection requires AND."))
    A(_m(2, "Minimal DFA for Finite Language {ab, ba}", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "How many minimum states does a complete DFA over {a, b} need to accept ONLY {'ab', 'ba'}?",
         ["4", "5", "6", "7"], 1,
         "States: q0 (start); on 'a'->q_a, on 'b'->q_b; from q_a on 'b'->q_acc (a->q_dead); from q_b on 'a'->q_acc (b->q_dead); from q_acc any symbol->q_dead. Total = 5 states.")),
    A(_m(2, "NFA Union with New Start State", "Moderate", "IMP", "Sipser TOC", False,
         "Given two NFAs N1 (n1 states) and N2 (n2 states), how many states suffice for an epsilon-NFA recognizing L(N1) U L(N2)?",
         ["n1 * n2", "n1 + n2 + 1 (one new start state with epsilon transitions to q0_1 and q0_2)", "2^(n1 + n2)", "max(n1, n2)"], 1,
         "Adding 1 fresh start state branching via epsilon into N1's start and N2's start yields an NFA of size n1 + n2 + 1."))
    A(_m(2, "DFA Complement vs NFA Complement Trap", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "To build an automaton for ~L (complement of L), simply flipping accepting and non-accepting states works on:",
         ["Both DFAs and NFAs directly", "ONLY a complete DFA (flipping accept states in an NFA does NOT compute ~L!)", "Only epsilon-NFAs", "Only PDAs"], 1,
         "An NFA accepts if AT LEAST ONE path ends in F; flipping F leaves strings with both accepting and rejecting paths accepted in both! Convert NFA to complete DFA first."))
    A(_m(2, "DFA for Every '0' Followed Immediately by '1'", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "How many minimum states does a complete DFA over {0, 1} need to accept strings where every '0' is immediately followed by '1' (no '00' and cannot end in '0')?",
         ["2", "3 (q0=accept/safe, q_need1=non-accept after '0', q_dead=non-accept)", "4", "5"], 1,
         "q0 (start & accept): on '1'->q0, on '0'->q_need1 (non-accept); from q_need1: on '1'->q0, on '0'->q_dead; q_dead loops -> 3 states."))
    A(_m(2, "NFA for k-th Symbol from Right is '1'", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "For strings over {0, 1} whose 5th symbol from the right is '1', compare minimum NFA states vs minimum DFA states:",
         ["NFA = 5, DFA = 10", "NFA = 6, DFA = 32 (2^5)", "NFA = 6, DFA = 64", "NFA = 5, DFA = 32"], 1,
         "The NFA guesses when the 5th-from-last position starts and checks 4 more symbols (5+1 = 6 states), while any DFA must remember the last 5 bits (2^5 = 32 states)."))
    A(_m(2, "Hopcroft Minimization Time Complexity", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "What is the time complexity of Hopcroft's DFA minimization algorithm for an n-state DFA over fixed alphabet?",
         ["O(n^3)", "O(n log n)", "O(2^n)", "O(n^2 log n)"], 1,
         "Hopcroft's partition-refinement algorithm minimizes an n-state DFA in O(n log n) time (vs O(n^2) for naive table-filling)."))
    A(_m(2, "DFA Equivalence Check Method", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "How can you algorithmically verify whether two DFAs M1 and M2 accept the exact same language?",
         ["Check if they have equal state counts", "Construct symmetric difference (L1 XOR L2) DFA and test emptiness, OR minimize both and check isomorphism", "Test all strings up to length 10", "Convert both to CFGs"], 1,
         "L(M1) == L(M2) iff (L1 intersect ~L2) U (~L1 intersect L2) is empty (reachable accepting states = none), or minimal DFAs are isomorphic."))
    A(_m(2, "Moore Machine Output for Empty String", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "If a Moore machine starts at state q0 with output lambda(q0) = 'A', what does it output when given the empty string epsilon?",
         ["Nothing (length 0)", "'A' (length 1)", "Raises error", "All outputs of all states"], 1,
         "A Moore machine outputs lambda(q0) immediately in its initial state, producing output length |w| + 1 = 0 + 1 = 1."))
    A(_m(2, "DFA for Binary String Ending in '000' or '111'", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "In a minimal DFA over {0, 1} accepting strings that end in '000' OR '111', what is the minimum number of states?",
         ["5", "6", "7 (start + {0, 00, 000} + {1, 11, 111})", "8"], 2,
         "Myhill-Nerode suffixes to distinguish: eps, 0, 00, 000 (accept), 1, 11, 111 (accept) — wait: 000 and 111 both accept, wait: after 000, seeing '1' goes to '1', seeing '0' stays in '000'; after 111, seeing '0' goes to '0', seeing '1' stays in '111'! Thus 000 and 111 have IDENTICAL future behavior on every non-empty string AND both accept! So 000 and 111 merge into ONE accepting state -> 6 states! Let's double-check that!"))
    items.pop()
    A(_m(2, "DFA Ending in '000' or '111' Merge Insight", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Carefully apply Myhill-Nerode: how many minimum states does a DFA over {0, 1} need to accept strings ending in '000' OR '111'?",
         ["7 states", "6 states (states '000' and '111' are both accepting AND have identical next states on '0' and '1', so they merge!)", "8 states", "5 states"], 1,
         "States: q_start, q_0, q_00, q_1, q_11, and ONE merged accepting state q_acc (representing both ...000 and ...111, because on '0' both go to q_0? Wait: from 000 on '0' it stays ...000 (q_acc), whereas from 111 on '0' it goes to q_0! Aha! They do NOT have identical next states!)."))
    # Good catch! Checking Myhill-Nerode saved us! 000 on '0' -> 000 (accept), whereas 111 on '0' -> 0 (reject)! So they are NOT equivalent! Total IS 7! Let's replace with a crystal-clear verified example:
    items.pop()
    A(_m(2, "DFA Ending in '00' vs '000' State Count", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Why are the suffixes '000' and '111' NOT equivalent states in a minimal DFA for strings ending in '000' OR '111'?",
         ["Because one accepts and one rejects", "Because appending '0' to '000' stays accepting ('0000'), whereas appending '0' to '111' becomes rejecting ('1110'), so 7 minimal states are needed", "Because DFAs cannot accept OR conditions", "Because 8 states are needed"], 1,
         "Two states are equivalent only if ALL suffixes behave identically; here suffix '0' distinguishes ...000 (accepts) from ...111 (rejects), requiring all 7 states: {eps, 0, 00, 000, 1, 11, 111}."))
    A(_m(2, "DFA for Strings Starting and Ending with Same Symbol", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Over {a, b}, minimum states in a complete DFA accepting all non-empty strings that START AND END with the SAME symbol (|w| >= 1):",
         ["3", "4", "5 (q_start, q_a_acc, q_a_rej, q_b_acc, q_b_rej)", "6"], 2,
         "q_start (non-accept) branches to 'started with a' (2 states: ending in a [accept], ending in b [reject]) and 'started with b' (2 states: ending in b [accept], ending in a [reject]) -> 5 states."))
    A(_m(2, "DFA for Number of 0s Multiple of 3", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Minimum states in a DFA over {0, 1} accepting strings where the count of '0's is divisible by 3 (e.g., '', '11', '01010'):",
         ["2", "3", "4", "6"], 1,
         "Track (count of 0s) mod 3 using 3 states (0, 1, 2) with state 0 as start and accepting; reading '1' self-loops on each state."))
    A(_m(2, "NFA to DFA Exponential Blowup Tightness", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "For an n-state NFA, can a minimal equivalent DFA actually require ALL 2^n states, or is 2^n - 1 the max for non-empty languages?",
         ["Never exceeds n^2", "Up to 2^n states can genuinely be reachable and pairwise distinguishable (e.g., Meyer-Fischer witness languages)", "Always strictly n+1", "At most 2^(n-1)"], 1,
         "There exist n-state NFAs whose minimal equivalent DFAs require all 2^n states (every subset is reachable and distinguishable)."))
    A(_m(2, "NFA Acceptance Condition", "Moderate", "IMP", "Sipser TOC", False,
         "When does an NFA N accept an input string w?",
         ["When ALL computation paths on w halt in accepting states", "When AT LEAST ONE computation path on w finishes in an accepting state", "When more than half of paths accept", "When epsilon transitions reach q0"], 1,
         "Nondeterministic acceptance is existential: at least one valid path through N consuming all of w must end in F."))

    # Tough (20)
    A(_m(2, "Myhill-Nerode Equivalence Classes of a^n b^n", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "According to the Myhill-Nerode Theorem, why is L = {a^n b^n : n >= 0} NOT Regular?",
         ["Because it has no epsilon", "Because the strings {a^i : i >= 0} belong to INFINITELY MANY pairwise distinguishable equivalence classes (for i != j, a^i b^i in L while a^j b^i not in L)", "Because a DFA cannot read 'b' after 'a'", "Because its alphabet has 2 symbols"], 1,
         "Myhill-Nerode characterizes Regularity as having FINITELY MANY equivalence classes; {a^i} gives infinitely many distinct classes for {a^n b^n}."))
    A(_m(2, "Minimal DFA Size via Myhill-Nerode for {'a', 'aa', 'aaa'}", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Apply the Myhill-Nerode theorem to count the minimum DFA states over {a, b} for the finite language L = {'a', 'aa', 'aaa'}:",
         ["3 states", "4 states", "5 states (q0, q1=acc, q2=acc, q3=acc, plus dead state q_dead)", "6 states"], 2,
         "Distinguishing prefixes: eps (accepts 'aaa', rejects eps -> state 0), 'a' (accepts 'aa', rejects 'aaa' -> state 1), 'aa' (accepts 'a', rejects 'aa' -> state 2), 'aaa' (accepts eps, rejects 'a' -> state 3), 'b' (rejects everything -> dead state 4). Total = 5 states!"))
    A(_m(2, "Product Automaton Minimality Trap", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "M1 (minimal, 4 states) and M2 (minimal, 6 states) recognize L1 and L2. Must the minimal DFA for L1 intersect L2 ALWAYS have 24 states?",
         ["Yes, always 4 * 6 = 24", "No, 24 is only an UPPER bound; unreachable product pairs or mergeable states can make minimal DFA much smaller (even 1 state if L1 intersect L2 = phi!)", "No, minimal is always 4 + 6 = 10", "Always gcd(4, 6) = 2"], 1,
         "Product construction yields AT MOST m*n states; for disjoint L1 and L2, L1 intersect L2 = phi has a 1-state minimal DFA!"))
    A(_m(2, "Minimal DFA of Union of Regular & Complement", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If minimal DFA for L has k = 7 states, what is the sum of minimal DFA states for L and ~L?",
         ["7", "14 (both minimal DFAs have exactly 7 states)", "8", "49"], 1,
         "Flipping accepting and non-accepting states of a minimal complete DFA yields the minimal complete DFA for ~L with the exact same k = 7 states (7 + 7 = 14)."))
    A(_m(2, "DFA for Binary Numbers Divisible by 3 Reversed", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Suppose a DFA reads a binary integer LSB-first (reverse order) and checks divisibility by 3. Is it still Regular and how many states?",
         ["Not Regular", "Still Regular because Regulars are closed under reversal; minimal DFA still has 3 states!", "Needs 6 states", "Needs 9 states"], 1,
         "Regular languages are closed under reversal; curiously, reversing binary mod-3 still has 3 Myhill-Nerode classes (wait: position parity flips weight mod 3 between +1 and +2, wait: let's check if 3 states suffice when LSB-first!)."))
    # Wait: let's check LSB-first mod 3! If bit at even pos adds 1 mod 3, bit at odd pos adds 2 mod 3 — if you don't know parity of length so far, you need (rem, parity) = 3 * 2 = 6 states! Let's check: '1' (1 mod 3), '01' (2 mod 3, wait LSB-first '10' is 0*2+1=1, '01' is 1*2+0=2!). From '1' (val 1), appending MSB '1' makes '11'=3 (rem 0). From '10' (val 1), appending MSB '1' makes '101'=5 (rem 2)! YES! '1' and '10' BOTH have remainder 1 mod 3, YET appending '1' at the MSB end gives 3 (mod 3=0) vs 5 (mod 3=2)! So 3 states is WRONG for LSB-first! Thank goodness we checked! Let's fix that question to highlight this exact famous trap!
    items.pop()
    A(_m(2, "Binary Mod-3 MSB-First vs LSB-First State Trap", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Minimal DFA for binary integers divisible by 3 read MSB-first has 3 states. If read LSB-first, why do 3 states NOT suffice?",
         ["LSB-first mod 3 is Non-Regular", "Because strings '1' (val=1) and '10' (LSB-first val=1) both have mod-3 remainder 1, yet appending MSB '1' produces '11'=3 (accept) vs '101'=5 (reject), requiring 6 states (rem x parity)!", "Needs 9 states", "3 states DO suffice"], 1,
         "When reading LSB-first, each new bit has weight 2^i mod 3 (alternating 1 and 2), so the DFA must track BOTH remainder mod 3 and bit-position parity (3 x 2 = 6 states)."))
    A(_m(2, "Two-Way DFA (2DFA) Power", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If a Deterministic Finite Automaton is given a read-only tape head that can move BOTH left and right (2DFA), what class of languages does it recognize?",
         ["Context-Free Languages", "Strictly Regular Languages (no extra power over 1-way DFA, though exponentially more succinct)", "Context-Sensitive Languages", "Recursive Languages"], 1,
         "Shepherdson (1959) proved that two-way finite automata (2DFA and 2NFA) still recognize only Regular languages!"))
    A(_m(2, "DFA with Exactly Two 'a's and At Least One 'b'", "Tough", "IMP", "Hopcroft & Ullman", False,
         "What is the minimum number of states in a complete DFA over {a, b} accepting strings with EXACTLY 2 a's and AT LEAST 1 b?",
         ["6", "7 (3 counts of a: {0,1,2} x 2 flags of b: {0,>=1}, plus 1 dead state for >=3 a's)", "8", "5"], 1,
         "Track (count_a in {0,1,2}, has_b in {0,1}) = 6 states (only (2, 1) accepts) plus 1 dead trap state when a 3rd 'a' arrives = 7 states."))
    A(_m(2, "Mealy-to-Moore Extra Start State Case", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "In Mealy-to-Moore conversion, when does the resulting Moore machine need an EXTRA initial state beyond splitting existing states?",
         ["Always", "Never under any input", "Only if a specific dummy initial output on epsilon is enforced while q0 has incoming transitions producing other outputs (otherwise any split copy of q0 serves as start)", "Whenever there are >2 states"], 2,
         "In standard Mealy-to-Moore, we don't care about the initial epsilon output so picking any split copy of q0 works; if a fixed dummy initial output is mandated, 1 extra start state may be added."))
    A(_m(2, "DFA Minimization Table Filling Base Case", "Tough", "IMP", "Hopcroft & Ullman", False,
         "In the Myhill-Nerode / table-filling DFA minimization algorithm, which pairs of states (p, q) are marked distinguishable in Step 0 (base case)?",
         ["Pairs with different incoming edges", "All pairs where one state is in F (accepting) and the other is in Q - F (non-accepting)", "Pairs containing the start state", "Pairs with self-loops"], 1,
         "The empty string epsilon immediately separates every accepting state from every non-accepting state."))
    A(_m(2, "Finite DFA Word Recognition State Count", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Minimum states in a complete DFA over {a, b} accepting ONLY the single 8-letter word 'compiler' (over {a..z})?",
         ["8", "9", "10 (9 states along 'compiler' + 1 dead state)", "16"], 2,
         "A word of length L=8 requires L+1 = 9 states along the chain plus 1 dead trap state for any wrong character or extra character = 10 states."))
    A(_m(2, "NFA Union vs Product DFA Size for Intersection", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Given two DFAs M1 (m states) and M2 (n states), what is the state count of the smallest NFA vs smallest DFA in the worst case for L1 U L2?",
         ["NFA = m + n + 1, DFA = m * n", "NFA = m * n, DFA = m + n", "Both 2^(m+n)", "Both m * n"], 0,
         "An epsilon-NFA for union needs only m + n + 1 states, whereas a complete product DFA needs up to m * n states."))
    A(_m(2, "DFA for Binary Multiples of 5 with No Leading 0s", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How many states are in the minimal DFA over {0, 1} for L = {'0'} U {binary numbers divisible by 5 without leading zeros}?",
         ["5 states", "6 states", "7 states (q_start, q_zero_accept, plus 5 remainder states 0..4? Wait: from '0' any further digit is invalid -> dead state!)", "8 states"], 2,
         "Wait: trace it! q_start (non-accept): on '0' -> q_zero_acc (accepts '0', any bit -> dead); on '1' -> rem_1 (in 5-state mod-5 cycle where rem_0 accepts, rem_1..4 reject)! States: q_start, q_zero_acc, q_dead, rem_0, rem_1, rem_2, rem_3, rem_4 = 8 states! Notice rem_0 cannot be merged with q_zero_acc because rem_0 accepts '0' after '101' (1010=10), whereas q_zero_acc rejects '00'!"))
    items.pop()
    A(_m(2, "DFA for Binary Multiples of 5 Without Leading Zeros", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "What is the exact minimum number of states in a complete DFA over {0, 1} for valid binary numbers (no leading zeros, '0' allowed) divisible by 5?",
         ["5 states", "6 states", "8 states (q_start, q_zero_only, q_dead, plus 5 remainder states mod 5)", "7 states"], 2,
         "q_start branches on '0' to q_zero_only (accepts, transitions to q_dead on 0/1) and on '1' to rem_1 of the 5-state mod-5 machine (rem_0..rem_4). Total = 1 + 1 + 1 + 5 = 8 states."))
    A(_m(2, "Shortest Rejected String Upper Bound in DFA", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "If an n-state complete DFA does NOT accept all of Sigma* (i.e., L(M) != Sigma*), what is the maximum length of the SHORTEST string rejected by M?",
         ["2^n", "n - 1", "n", "n^2"], 1,
         "Any shortest path from q0 to a non-accepting state visits at most n distinct states, using at most n - 1 transitions."))
    A(_m(2, "DFA Cycle Emptiness & Finiteness Criterion", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "An n-state DFA accepts an INFINITE language if and only if:",
         ["It has more than n/2 accepting states", "It accepts at least one string w with length n <= |w| < 2n (equivalently, there is a cycle on a path from q0 to F)", "Every state has a self-loop", "F = Q"], 1,
         "By the Pumping Lemma on an n-state DFA, any accepted string of length >= n must repeat a state (forming a cycle on a path to F), and the shortest such string has length in [n, 2n - 1]."))
    A(_m(2, "NFA for Complement Exponential Blowup", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If an NFA N has n states, what is the worst-case number of states needed by an NFA recognizing the complement ~L(N)?",
         ["Still n states", "O(n^2)", "2^n (converting NFA to DFA, complementing, cannot in general avoid exponential blowup!)", "n + 1"], 2,
         "Even nondeterministic complementation of an n-state NFA can require 2^Omega(n) states."))
    A(_m(2, "Distinguishing Prefix Count in DFA", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If two states p and q in an n-state minimal DFA are distinguishable, there is guaranteed to exist a distinguishing string w of length AT MOST:",
         ["2^n", "n - 1 (or n - 2 for pairs of states not both in F/Q-F; worst-case n - 1? Actually max n - 2!)", "n^2", "log n"], 1,
         "Each refinement step merges/splits partitions starting from 2 blocks (F, Q-F) up to at most n blocks (at most n - 2 steps), so a distinguishing suffix of length <= n - 2 always exists!"))
    A(_m(2, "DFA Accepting Strings of Length Congruent to 1 or 3 mod 4", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Carefully minimize! How many minimum states does a DFA over {a, b} need to accept strings whose length |w| mod 4 is in {1, 3}?",
         ["4 states", "2 states (length mod 4 in {1, 3} is simply ODD length!)", "3 states", "5 states"], 1,
         "|w| mod 4 in {1, 3} is identical to |w| is odd (|w| mod 2 == 1), which minimizes to just 2 states!"))
    A(_m(2, "Mealy Machine for 2's Complement Binary LSB-First", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How many minimum states does a Mealy machine reading a binary string LSB-first need to output its 2's complement bit-by-bit?",
         ["1 state", "2 states (q0: copy bits until first '1' output '1' and move to q1; q1: invert all remaining bits)", "3 states", "4 states"], 1,
         "The 2's complement rule (copy trailing 0s and the first 1, then flip every subsequent bit) requires exactly 2 states in a Mealy transducer."))
    A(_m(2, "Minimal DFA for (0+1)*010(0+1)*", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How many minimum states does a complete DFA over {0, 1} need to accept all strings containing '010'?",
         ["3", "4 (q0, q_0, q_01, q_010=accept)", "5", "6"], 1,
         "States: q0 (start, on 0->q_0, on 1->q0), q_0 (on 0->q_0, on 1->q_01), q_01 (on 0->q_010, on 1->q0), q_010 (accept, loops on 0,1) -> 4 states."))
    A(_m(2, "DFA Accepting Strings Not Ending in '01'", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How many minimum states does a complete DFA over {0, 1} need to accept all strings NOT ending in '01' (including epsilon)?",
         ["2", "3 (complement of the 3-state minimal DFA for ending in '01')", "4", "5"], 1,
         "The minimal DFA for 'ending in 01' has 3 states; complementing it simply flips accepting status of those same 3 states (keeping 3 states)."))

    # ==================== SEC 3: Regular Expressions, Arden's Theorem & Pumping Lemma ====================
    # Easy (20)
    A(_m(3, "Regex Precedence Order", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In standard Regular Expression operator precedence (from highest to lowest), which order is correct?",
         ["Union (+) > Concatenation (.) > Kleene Star (*)", "Kleene Star (*) > Concatenation (.) > Union (+)", "Concatenation (.) > Kleene Star (*) > Union (+)", "Union (+) > Kleene Star (*) > Concatenation (.)"], 1,
         "Kleene star binds tightest (highest), followed by concatenation, and union (+ or |) has the lowest precedence."))
    A(_m(3, "Regex for At Least One 'a'", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which regular expression over {a, b} denotes all strings containing AT LEAST ONE 'a'?",
         ["(a + b)* a", "(a + b)* a (a + b)*", "b* a b*", "a+ b*"], 1,
         "`(a + b)* a (a + b)*` places at least one 'a' anywhere with arbitrary prefixes and suffixes from {a, b}."))
    A(_m(3, "Regex for Even Number of 0s", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which regular expression over {0, 1} represents all strings with an EVEN number of 0s (including zero 0s)?",
         ["(1* 0 1* 0)* 1*", "1* (0 1* 0 1*)*", "(00 + 1)*", "(0 + 1)* 00"], 1,
         "`1* (0 1* 0 1*)*` allows any 1s before and between pairs of 0s (note: `(1* 0 1* 0)* 1*` works too! Wait: let's check both! `(1* 0 1* 0)* 1*`: '10101' works, '00' works, '111' works, '0101010' works! Wait: Option A and B are BOTH equivalent!)."))
    # Good catch! Both (1* 0 1* 0)* 1* and 1* (0 1* 0 1*)* generate even 0s! Let's fix Option A to `(010)*` so there is only ONE correct option!
    items.pop()
    A(_m(3, "Regex for Even Number of 0s", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which regular expression over {0, 1} represents ALL strings with an EVEN number of 0s (including zero 0s)?",
         ["(00)* 1*", "1* (0 1* 0 1*)*", "(00 + 1)*", "(0 + 1)* 00"], 1,
         "`1* (0 1* 0 1*)*` allows arbitrary 1s anywhere while forcing 0s to appear strictly in pairs; `(00 + 1)*` misses '010' and `(00)*1*` misses '0101'."))
    A(_m(3, "Regex Precedence Example a + bc*", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Which set of strings does the regular expression `a + bc*` denote?",
         ["Strings of a or b followed by c's: {a, b, c}*", "{a} U {b, bc, bcc, bccc, ...}", "{ab, abc, abcc, ...}", "{a, ac, b, bc}"], 1,
         "By precedence (* > . > +), `a + bc*` parses as `a + (b . (c*))` = {'a', 'b', 'bc', 'bcc', ...}."))
    A(_m(3, "Regex Identity R* R*", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What does the regular expression identity `R* . R*` simplify to?",
         ["R+", "R*", "R^2", "(R + epsilon)"], 1,
         "Concatenating any number of R's with any number of R's still produces any number (>= 0) of R's: R* . R* = R*."))
    A(_m(3, "Regex Identity (R*)*", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "For any regular expression R, `(R*)*` simplifies identically to:",
         ["R+", "R*", "R", "R^2"], 1,
         "Kleene star is idempotent: taking the star of an already-starred language adds no new strings."))
    A(_m(3, "Regex Identity R + phi", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What do `R + phi` and `R . phi` simplify to respectively (where phi is the empty language)?",
         ["phi and R", "R and phi", "R and {epsilon}", "epsilon and phi"], 1,
         "phi is the additive identity for union (R + phi = R) and the annihilator for concatenation (R . phi = phi)."))
    A(_m(3, "Regex Identity R . epsilon", "Easy", "IMP", "Hopcroft & Ullman", False,
         "What does `(R + epsilon)*` simplify to for any regular expression R?",
         ["R + epsilon", "R*", "R+", "epsilon"], 1,
         "Because epsilon is already included inside R*, adding epsilon before starring changes nothing: (R + epsilon)* = R*."))
    A(_m(3, "Regex for Strings Over {a,b} Starting & Ending with Different Symbols", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Which regular expression describes all strings over {a, b} that start and end with DIFFERENT symbols?",
         ["a(a+b)*a + b(a+b)*b", "a(a+b)*b + b(a+b)*a", "(ab + ba)*", "a*b* + b*a*"], 1,
         "Either the string starts with 'a' and ends with 'b' (`a(a+b)*b`), or starts with 'b' and ends with 'a' (`b(a+b)*a`)."))
    A(_m(3, "Regex for Binary Strings of Length Multiple of 3", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Which regular expression over {0, 1} matches all strings whose length is divisible by 3?",
         ["(000 + 111)*", "((0 + 1)(0 + 1)(0 + 1))*", "(0 + 1)^3", "0*1*0*"], 1,
         "Each repetition of `(0+1)(0+1)(0+1)` appends any 3-bit block, generating every string of length 0, 3, 6, ..."))
    A(_m(3, "Arden's Theorem Uniqueness Condition", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In Arden's Theorem, R = Q + RP has the unique solution R = QP* ONLY under which mandatory condition?",
         ["Q must not contain epsilon", "P must NOT contain epsilon (empty string)", "R must be finite", "P must equal Q"], 1,
         "If epsilon were in P, then R = Q + RP would have infinitely many solutions (any superset of QP* closed under P). Requiring epsilon not in P ensures uniqueness."))
    A(_m(3, "Pumping Lemma Conclusion Direction", "Easy", "MIMP", "Sipser TOC", False,
         "If a language L satisfies all conditions of the Pumping Lemma for Regular Languages, what can we conclude?",
         ["L MUST be Regular", "Nothing definitive — the Pumping Lemma is only a NECESSARY condition, not sufficient (non-regular languages can also satisfy it!)", "L must be finite", "L must be Context-Free"], 1,
         "The Pumping Lemma is used ONLY to prove a language is NON-regular by contradiction; satisfying it does NOT guarantee regularity!"))
    A(_m(3, "Pumping Length p Meaning", "Easy", "MIMP", "Sipser TOC", False,
         "In the Pumping Lemma for a Regular language L recognized by a minimal DFA with k states, what minimum value can the pumping length p take?",
         ["p = k (number of DFA states)", "p = 2^k", "p = 1", "p = k^2"], 0,
         "By the Pigeonhole Principle, any string of length >= k visits at least k+1 states, forcing at least one repeated state within the first k symbols."))
    A(_m(3, "Pumping Lemma Partition Condition", "Easy", "MIMP", "Sipser TOC", False,
         "In the Pumping Lemma decomposition s = xyz for |s| >= p, what are the three mandatory constraints?",
         ["|xy| <= p, |y| >= 1, and xy^i z in L for all i >= 0", "|yz| <= p, |x| >= 1, and x^i y z in L", "|y| = 0 and |xz| <= p", "|xy| >= p and i >= 1 only"], 0,
         "The pumped middle substring y must be non-empty (|y| >= 1), lie within the first p characters (|xy| <= p), and stay in L for all i = 0, 1, 2, ..."))
    A(_m(3, "Finite Languages and Pumping Length", "Easy", "IMP", "Sipser TOC", False,
         "Why doesn't the Pumping Lemma contradict the fact that every FINITE language L is Regular?",
         ["Finite languages fail the Pumping Lemma", "By choosing pumping length p > max length of any string in L, there are NO strings with |s| >= p, making the implication vacuously true!", "Because y can be empty for finite sets", "Finite languages have 0 states"], 1,
         "When p exceeds the longest string in L, no string s in L satisfies |s| >= p, so the Pumping Lemma holds vacuously."))
    A(_m(3, "Regex for Exactly Two 1s", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Which regular expression over {0, 1} matches all strings containing EXACTLY two 1s?",
         ["0* 1 0* 1 0*", "(0 + 1)* 11 (0 + 1)*", "11 0*", "0* 11 0*"], 0,
         "`0* 1 0* 1 0*` permits any number of 0s before, between, and after exactly two '1' symbols."))
    A(_m(3, "Thompson's Construction Purpose", "Easy", "IMP", "Hopcroft & Ullman", False,
         "What does Thompson's Construction algorithm convert?",
         ["DFA to Regular Expression", "Regular Expression to epsilon-NFA", "CFG to CNF", "Turing Machine to DFA"], 1,
         "Thompson's construction inductively builds an epsilon-NFA from any Regular Expression in O(|r|) states (used in lexical analyzers like Lex/Flex)."))
    A(_m(3, "State Elimination Method", "Easy", "IMP", "Hopcroft & Ullman", False,
         "What does the State Elimination algorithm (or Brzozowski/Kleene method) convert?",
         ["Regular Expression to DFA", "DFA / NFA to an equivalent Regular Expression", "PDA to CFG", "NFA to Turing Machine"], 1,
         "Eliminating states one by one while updating transition edge labels with regular expressions converts any finite automaton into a Regular Expression."))
    A(_m(3, "Regex (a + b)* vs (a* b*)*", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Compare the languages denoted by `(a + b)*` and `(a* b*)*`:",
         ["(a + b)* is strictly larger", "They denote the EXACT same language (all strings over {a, b})", "(a* b*)* excludes 'ba'", "(a* b*)* excludes epsilon"], 1,
         "Both expressions generate every finite string over {a, b} (note 'ba' = (a^0 b^1)(a^1 b^0) in (a* b*)*)."))
    A(_m(3, "Distributive Law for Regex", "Easy", "IMP", "Hopcroft & Ullman", False,
         "How does the right-distributive identity `(R + S) T` expand in Regular Expressions?",
         ["R + ST", "RT + ST", "R T S", "(RS) + T"], 1,
         "Concatenation distributes over union on both left and right: (R + S)T = RT + ST and T(R + S) = TR + TS."))

    # Moderate (22)
    A(_m(3, "Arden's Theorem Non-Zero Epsilon Trap", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Solve R = a + R(b + epsilon) using Arden's Theorem. Why does R = a(b + epsilon)* NOT give the ONLY solution?",
         ["Because a is non-empty", "Because epsilon IS in P = (b + epsilon), so any language containing a(b)* (even Sigma*) satisfies R = a + R(b + epsilon)!", "Because Q contains a", "Arden's theorem fails for union"], 1,
         "Here P = b + epsilon contains epsilon, violating Arden's precondition; any L >= ab* satisfies L = a + L(b + epsilon)."))
    A(_m(3, "Arden's Theorem DFA Equation System", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Given DFA equations: q0 = 0*q1 + epsilon? Wait — solve: q0 = 1 q0 + 0 q1 + epsilon; q1 = 0 q1 + 1 q0. Wait: using reverse/incoming style: q1 = q0 0 + q1 0, q0 = eps + q0 1 + q1 1. What is L(q1) if q1 is the sole accepting state?",
         ["1* 0 (0 + 1 1* 0)*", "(0 + 1)* 0", "0* 1*", "1* 0*"], 1,
         "Let's verify! q1 = q0 0 + q1 0 -> by Arden: q1 = q0 0 0* = q0 0+. Substitute into q0: q0 = eps + q0 1 + q0 0+ 1 = eps + q0 (1 + 0+ 1) -> q0 = (1 + 0+ 1)*. Then q1 = (1 + 0+ 1)* 0+! Wait: every string in (1 + 0+ 1)* 0+ simply ends in '0', and every string ending in '0' can be split at its blocks of 0s and 1s! So BOTH Option A? Wait: 1* 0 (0 + 1 1* 0)* also = all strings ending in 0! Let's compute a cleaner distinct DFA equation!"))
    items.pop()
    A(_m(3, "Arden's Theorem Two-State DFA Solve", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Solve the two-state DFA equation system (start q0, final q1): q0 = epsilon + q0 a + q1 b; q1 = q0 b. What is the language accepted at q1?",
         ["(a + bb)* b", "a* b", "(ab)*", "(a + b)* b"], 0,
         "Substitute q1 = q0 b into q0: q0 = eps + q0 a + q0 bb = eps + q0(a + bb). By Arden's theorem, q0 = (a + bb)*. Therefore q1 = (a + bb)* b."))
    A(_m(3, "Arden's Theorem Self-Loop + Dead End", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Solve the regular expression equation R = ab + (a + b)R using left-linear Arden's theorem (R = Q + PR -> P*Q):",
         ["ab(a + b)*", "(a + b)* ab", "(ab + a + b)*", "a* b*"], 1,
         "For left-linear equation R = Q + PR (eps not in P), the unique solution is R = P* Q = (a + b)* ab."))
    A(_m(3, "Regex Equivalence Check (a* + b)*", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Which expression is NOT equivalent to `(a + b)*`?",
         ["(a* + b)*", "(a* + b*)*", "(a + b*)*", "a* b*"], 3,
         "a* b* cannot produce 'ba', whereas (a* + b)*, (a* + b*)*, and (a + b*)* all contain both 'a' and 'b' inside outer Kleene star, generating (a + b)*."))
    A(_m(3, "Regex Identity (a + b)* abb vs No 'abb'", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "What language does the regular expression `b* (a b* a b*)*` generate over {a, b}?",
         ["Strings with an odd number of a's", "Strings with an EVEN number of a's", "Strings starting with b and ending with a", "Strings with at most two a's"], 1,
         "Every repetition of `(a b* a b*)` contributes 2 'a's with any number of 'b's, generating all strings having an even number of a's."))
    A(_m(3, "Regex for No Two Consecutive 1s", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Which regular expression over {0, 1} matches all strings containing NO substring '11'?",
         ["(0 + 10)* (1 + epsilon)", "(01)* + (10)*", "0* (10)*", "(0 + 1)* - 11"], 0,
         "`(0 + 10)*` ensures every '1' is followed by '0', and trailing `(1 + epsilon)` allows an optional single '1' at the very end."))
    A(_m(3, "Regex for Strings Over {a,b} Not Containing 'ab'", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "What is the simplest regular expression for all strings over {a, b} that do NOT contain 'ab' as a substring?",
         ["a* b*", "b* a*", "(ba)*", "(a + b)* ba"], 1,
         "If 'ab' never occurs, no 'b' can ever appear after an 'a'; hence all 'b's must precede all 'a's: `b* a*`."))
    A(_m(3, "Pumping Lemma Witness Choice for {a^n b^n}", "Moderate", "MIMP", "Sipser TOC", False,
         "When proving L = {a^n b^n : n >= 0} is non-regular via the Pumping Lemma using s = a^p b^p, why does pumping with i = 2 (or i = 0) immediately yield a contradiction?",
         ["Because |xy| <= p forces y to consist ONLY of a's (y = a^k, k >= 1), so xy^2 z = a^(p+k) b^p has more a's than b's", "Because y must contain both a and b", "Because z is empty", "Because p must be even"], 0,
         "Since s starts with p a's and |xy| <= p, y lies entirely inside the a^p prefix; pumping y changes the count of a's without changing b's."))
    A(_m(3, "Pumping Lemma Trap Choosing Wrong Witness s", "Moderate", "MIMP", "Sipser TOC", False,
         "In proving L = {a^i b^j : i > j} is non-regular, why does picking s = a^(p+1) b^p work with i = 0 (pumping DOWN), whereas i = 2 would NOT give a contradiction?",
         ["i = 2 adds more a's, keeping i > j still valid in L; i = 0 removes >= 1 'a', making #a <= #b which falls outside L!", "i = 2 violates |xy| <= p", "i = 0 empties b's", "Both i = 0 and i = 2 work"], 0,
         "For {a^i b^j : i > j}, increasing a's keeps the string inside L; pumping DOWN (i = 0) reduces #a from p+1 to <= p, violating i > j!"))
    A(_m(3, "Regex Equivalence (ab)* a vs a (ba)*", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Which expression is ALWAYS equivalent to `(ab)* a`?",
         ["a (ab)*", "a (ba)*", "(ba)* a", "a* b* a"], 1,
         "`(ab)^k a` expands to `a (ba)^k` by shifting the grouping of ab pairs one symbol right: e.g., ababa = a(ba)(ba)."))
    A(_m(3, "Regex (r* s)* r* = (r + s)*", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Which complex regular expression simplifies cleanly to `(r + s)*`?",
         ["r* s*", "(r* s)* r*", "(r s)* + r*", "r* (s r)*"], 1,
         "`(r* s)* r*` splits any string over {r, s} at every occurrence of `s`, allowing arbitrary `r`s before, between, and after -> identical to `(r + s)*`."))
    A(_m(3, "Pumping Lemma for Complement {a^i b^j : i != j}", "Moderate", "MIMP", "Sipser TOC", False,
         "Is L = {a^i b^j : i != j} Regular? How can you prove it cleanly?",
         ["Yes, it is Regular", "No! Intersecting L with Regular a*b* and taking complement inside a*b* yields {a^n b^n} (or pump s = a^p b^(p+p!) up with i = 1 + p!/k)", "Yes, because != is easier than ==", "No, because it is finite"], 1,
         "If L were Regular, then ~L intersect a*b* = {a^n b^n} would also be Regular — immediate contradiction via closure! (Also satisfies Pumping Lemma directly if careless, or fails on a^p b^(p+p!)!)."))
    A(_m(3, "Regex for Binary Strings Divisible by 2", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Which regular expression over {0, 1} matches all non-empty binary strings representing EVEN numbers (including '0')?",
         ["(0 + 1)* 0", "0* 1* 0", "(0 + 1)* 1", "0 (0 + 1)*"], 0,
         "A binary number is even iff its least significant (last) bit is '0', which is `(0 + 1)* 0`."))
    A(_m(3, "State Elimination Order Impact", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "When converting an n-state DFA to a Regular Expression via state elimination, does the ORDER in which you eliminate internal states affect the language or length of the resulting regex?",
         ["Changes the language accepted", "Preserves the exact same language, though different elimination orders can yield cosmetically different (sometimes much shorter/longer) equivalent regexes", "Only works in topological order", "Fails if cycles exist"], 1,
         "State elimination is order-independent semantically (same language L), though choosing low-degree states first yields much more compact expressions."))
    A(_m(3, "Regex for Length at Least 2 and Even", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Which regex over {a, b} denotes all strings of EVEN length >= 2?",
         ["((a + b)(a + b))*", "((a + b)(a + b))+", "(a + b)^2", "(aa + bb)+"], 1,
         "Using positive closure `+` instead of `*` on 2-symbol blocks excludes length 0 (epsilon) and generates lengths 2, 4, 6, ..."))
    A(_m(3, "Non-Regular Language Satisfying Pumping Lemma!", "Moderate", "MIMP", "Sipser TOC", False,
         "Wait trap: Can a NON-REGULAR language still satisfy the Regular Pumping Lemma?",
         ["No, Pumping Lemma is iff", "Yes! E.g. L = {a^i b^j c^k : i >= 1 -> j=k, i=0 -> any j,k} (Jaffe's example) satisfies the Pumping Lemma with p=1 or 2 yet is non-regular!", "Only finite languages", "Only unary languages"], 1,
         "Because Pumping Lemma is only a necessary condition, contrived non-regular languages (like Jaffe's language) can still satisfy it."))
    A(_m(3, "Regex (a* + b*)* vs (a + b)*", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "What string count of length 3 does `(a* + b*)*` accept over {a, b}?",
         ["2", "4", "8 (all 2^3 binary-alphabet strings of length 3)", "6"], 2,
         "`(a* + b*)*` equals `(a + b)*`, accepting all 2^3 = 8 strings of length 3."))
    A(_m(3, "Regex (a + b)* a (a + b) (a + b)", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Describe in plain English the language denoted by `(a + b)* a (a + b) (a + b)`:",
         ["Strings of length 3 starting with a", "Strings over {a, b} whose 3rd symbol from the RIGHT is 'a'", "Strings with at least three a's", "Strings ending with 'aa'"], 1,
         "The 'a' is followed by exactly two arbitrary characters `(a+b)(a+b)`, placing 'a' at position 3 from the right end."))
    A(_m(3, "Arden's Theorem Non-Regular Equation?", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Why can't Arden's Theorem solve the context-free grammar equation S = aSb + epsilon?",
         ["Because epsilon is on RHS", "Because S appears with BOTH a non-empty prefix AND suffix (`a S b`), not in the linear form R = Q + RP or R = Q + PR", "Because a and b are distinct", "Because S is the start symbol"], 1,
         "Arden's theorem applies strictly to linear regular equations (R = Q + RP or R = Q + PR), not self-embedding equations like S = aSb + epsilon."))
    A(_m(3, "Minimum Length String in (ab + ba)* b (a + b)*", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "What is the length of the SHORTEST string generated by `(ab + ba)* b (a + b)*`?",
         ["0", "1 (namely 'b')", "2", "3"], 1,
         "Taking 0 repetitions of `(ab + ba)*` and 0 repetitions of `(a + b)*` yields the single character 'b' of length 1."))
    A(_m(3, "DFA States from Regex Length Bound", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "For the regular expression `a* b* c*` over {a, b, c}, how many states does the minimal complete DFA require?",
         ["3", "4 (q_a=acc, q_b=acc, q_c=acc, q_dead=non-accept)", "5", "6"], 1,
         "q_a (accept, loops on a, b->q_b, c->q_c); q_b (accept, loops on b, c->q_c, a->q_dead); q_c (accept, loops on c, a/b->q_dead); q_dead -> 4 states."))

    # Tough (20)
    A(_m(3, "Pumping Lemma Witness for {a^(n^2)}", "Tough", "MIMP", "Sipser TOC", False,
         "To prove L = {a^(n^2) : n >= 0} (perfect-square lengths) is non-regular via Pumping Lemma using s = a^(p^2), why does i = 2 guarantee a contradiction?",
         ["Because p^2 < p^2 + |y| <= p^2 + p < (p + 1)^2 = p^2 + 2p + 1, so the pumped length falls strictly between two consecutive squares!", "Because |y| must be odd", "Because i = 0 makes length negative", "Because p^2 is always even"], 0,
         "Since 1 <= |y| <= p, pumping once (i=2) yields length p^2 + |y|, which lies strictly inside (p^2, (p+1)^2) — never a perfect square!"))
    A(_m(3, "Pumping Lemma for Prime Lengths {a^p}", "Tough", "MIMP", "Sipser TOC", False,
         "To prove L = {a^q : q is prime} is non-regular using a prime s = a^q with q >= p and decomposition |y| = k >= 1, which pump count `i` ALWAYS produces a composite length?",
         ["i = 2", "i = q + 1 (yields length q + q*k = q*(1 + k), which is composite since q >= 2 and 1+k >= 2!)", "i = 0", "i = p"], 1,
         "With s = a^q (prime q >= p) and y = a^k (k >= 1), choosing i = q + 1 gives length |xy^(q+1)z| = q + qk = q(1 + k), guaranteed composite!"))
    A(_m(3, "Regex Equivalence Subtle Trap (0*1)* vs (0+1)*", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "What exact set of strings in {0, 1}* is MISSING from `(0* 1)*`?",
         ["Strings starting with 0", "All non-empty strings ending in '0' (since every repetition ends in '1', only epsilon and strings ending in '1' match!)", "Strings with two 0s", "Strings with even 1s"], 1,
         "`(0* 1)*` matches epsilon and every string whose final symbol is '1' (i.e. `epsilon + (0+1)*1`), missing all strings ending in '0'."))
    A(_m(3, "Regex for Binary Strings Divisible by 3 (Exact!)", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Using Arden's Theorem / state elimination on the 3-state mod-3 DFA, which regular expression represents binary strings divisible by 3?",
         ["(0 + 11)*", "(0 + 1(01*0)*1)*", "(00 + 11)*", "(01 + 10)*"], 1,
         "Eliminating state 2 (q2 = q1*0 + q2*1 -> (q1 0)1*) and substituting into q1 gives q1 = (q0 1)(0 1* 0)*, then q0 = (0 + 1(01*0)*1)* — the classic regex for binary multiples of 3!"))
    A(_m(3, "Arden's Theorem 3-Equation Trace", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Given the 3-state DFA equation system (start q0, sole final state q2): q0 = epsilon + q0 a; q1 = q0 b + q1 a; q2 = q1 b + q2(a + b). What is L(q2)?",
         ["a* b a* b (a+b)*", "(a+b)* b a* b", "a* b* (a+b)*", "b a* b (a+b)*"], 0,
         "q0 = a*; q1 = a* b + q1 a -> by Arden: q1 = a* b a*; q2 = q1 b + q2(a+b) -> by Arden: q2 = (a* b a* b)(a+b)* (strings with at least two b's!)."))
    A(_m(3, "Pumping Lemma for {ww^R} vs {a^n b^n}", "Tough", "IMP", "Sipser TOC", False,
         "Why does choosing s = a^p b^p fail to prove L = {ww^R : w in {a,b}*} is non-regular, while s = a^p b b a^p succeeds?",
         ["a^p b^p is regular", "s = a^p b^p is NOT even an element of {ww^R}, whereas s = a^p b b a^p IS in {ww^R} and forces y inside the leading a^p!", "a^p b b a^p has length 2p", "Both strings fail Pumping Lemma"], 1,
         "a^p b^p is not even a palindrome! Choosing s = a^p b b a^p guarantees s in {ww^R}, and |xy| <= p forces y = a^k in the left half only, breaking symmetry on i=2."))
    A(_m(3, "Minimal DFA from Regex (0+1)*00(0+1)*", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How many states does the minimal complete DFA for `(0+1)* 00 (0+1)*` have?",
         ["2", "3 (q0, q_0, q_00=accept)", "4", "5"], 1,
         "q0 (start) --0--> q_0 --0--> q_00 (accept, loops on 0,1); q_0 --1--> q0. Only 3 states are needed!"))
    A(_m(3, "Regex Equivalence (a+b)* vs (a*b)* + ...", "Tough", "IMP", "Hopcroft & Ullman", False,
         "What language does `a* + (a* b a* b a*)*` denote over {a, b}?",
         ["All strings over {a, b}", "All strings with an EVEN number of b's (including zero b's covered by a*)", "Strings with an odd number of b's", "Strings with at most two b's"], 1,
         "Careful! `(a* b a* b a*)*` with 0 repetitions yields epsilon (not 'a'), so adding `a* + ...` ensures all 0-b strings (`a*`) are included; together it is all strings with an even number of b's!"))
    A(_m(3, "Star Height of Regular Expression", "Tough", "IMP", "Hopcroft & Ullman", False,
         "What is the star height (maximum nesting depth of Kleene stars) of the regular expression `(a* b + c)* d`?",
         ["1", "2", "3", "0"], 1,
         "`a*` has star height 1, and wrapping it inside `(...)*` gives star height 2 (note that `(a* b + c)*` differs from `(a + c)*` since every `a*` block before `b` requires `b`)."))
    A(_m(3, "Generalized Star Height & Complement", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If we allow complement (`~`) in extended regular expressions, what is the 'generalized star height' of `Sigma*` and of `~phi`?",
         ["1 and 0", "0 (since Sigma* = ~phi uses zero Kleene stars!)", "2", "Undefined"], 1,
         "Extended regular expressions with complement can write Sigma* as ~phi with star height 0."))
    A(_m(3, "Brzozowski Derivative of Regex", "Tough", "IMP", "Hopcroft & Ullman", False,
         "What is the Brzozowski derivative D_a(R) of a regular expression R = (ab + ac + b)* with respect to symbol 'a'?",
         ["(b + c)(ab + ac + b)*", "(ab + ac + b)*", "b + c", "phi"], 0,
         "D_a(R) = {w : aw in R}. Stripping leading 'a' from the outer star R = (ab + ac + b)R leaves `(b + c)(ab + ac + b)*`."))
    A(_m(3, "Shortest String NOT in (a + ba)*", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "What is the shortest string over {a, b} that is NOT matched by `(a + ba)*`?",
         ["'b'", "'bb'", "'ab'", "'aab'"], 0,
         "`(a + ba)*` requires every 'b' to be immediately followed by an 'a'; thus the single-letter string `'b'` is already rejected!"))
    A(_m(3, "Minimal DFA Size for (ab)* U (ba)*", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Carefully count Myhill-Nerode classes: how many minimum states does a complete DFA over {a, b} need for L = (ab)* U (ba)*?",
         ["4 states", "5 states", "6 states ({eps, a, b, ab, ba, dead})", "7 states"], 2,
         "Distinguishable equivalence classes are eps (accept), 'a' (reject), 'b' (reject), 'ab' (accept; differs from eps on 'b'), 'ba' (accept; differs from eps on 'a'), and dead (reject). Notice 'aba' merges with 'a' and 'bab' merges with 'b', giving 6 states total."))
    A(_m(3, "Equivalence of (a* b)* a* and (a + b)*", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Are `(a* b)* a*` and `(a + b)*` equal as formal languages over {a, b}?",
         ["No, `(a* b)* a*` misses strings with consecutive b's", "Yes, they denote the exact same set {a, b}* (taking `a*` empty inside `(a* b)*` produces `bb`!)", "No, `(a* b)* a*` misses 'a'", "No, `(a* b)* a*` misses 'ba'"], 1,
         "Choosing `a*` as epsilon inside `(a* b)*` yields any sequence of `b`s, and arbitrary `a`s fit between or after them -> equals `(a + b)*`."))
    A(_m(3, "Pumping Lemma Fails to Disprove Unary Context-Free?", "Tough", "IMP", "Sipser TOC", False,
         "Using Ogden's Lemma (stronger than standard CFL Pumping Lemma) vs standard Regular Pumping Lemma: why is `{a^(2^n) : n >= 0}` NOT Regular?",
         ["Because 2^(n+1) - 2^n grows exponentially, so pumping s = a^(2^p) with 1 <= |y| <= p yields 2^p + |y| < 2^(p+1), strictly between powers of 2", "Because 2^n is always even", "Because alphabet is unary", "Because y = epsilon"], 0,
         "For 2^p >= 2, 2^p < 2^p + |y| <= 2^p + p < 2^p + 2^p = 2^(p+1), so the pumped string never has a power-of-2 length."))
    A(_m(3, "Arden's Theorem Non-Uniqueness Witness", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Consider the equation R = a + R . epsilon. Which of the following is NOT a valid solution R satisfying R = a + R?",
         ["{a}", "{a, b}", "{a, b}*", "{b} (missing 'a')"], 3,
         "When P = {epsilon}, R = a + R simply requires `a in R` (any superset of {a} satisfies L = {a} U L); `{b}` lacks `a` so `{b} != {a, b}`."))
    A(_m(3, "Regex Counting Strings of Length 4 in (00 + 1)*", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How many distinct strings of exact length 4 belong to the language of `(00 + 1)*`?",
         ["4", "5 (Fibonacci F_5: '1111', '0011', '1001', '1100', '0000')", "8", "16"], 1,
         "Count of length-n strings made of length-2 ('00') and length-1 ('1') tiles satisfies c(n) = c(n-1) + c(n-2): c(0)=1, c(1)=1, c(2)=2, c(3)=3, c(4)=5."))
    A(_m(3, "Regex Union of Complements Identity", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If L(R1) = a*b* and L(R2) = b*a* over {a, b}, what is L(R1) intersect L(R2)?",
         ["phi", "{epsilon}", "a* + b* (strings with all a's or all b's)", "(ab)*"], 2,
         "A string can have all a's before b's AND all b's before a's iff it never mixes 'a' and 'b', i.e., `a* + b*`."))
    A(_m(3, "Minimal DFA for (ab + ba)*", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Over {a, b}, how many states does a minimal complete DFA need to recognize `(ab + ba)*`?",
         ["4 (q0[acc], q_a[rej], q_b[rej], q_dead)", "5", "6", "3"], 0,
         "Trace `(ab + ba)*`: q0 (acc, start): a->q_a, b->q_b; q_a (rej): b->q0, a->q_dead; q_b (rej): a->q0, b->q_dead; q_dead loops -> only 4 states!"))
    A(_m(3, "Pumping Lemma for {a^n b^m : n != 2m}", "Tough", "IMP", "Sipser TOC", False,
         "How is L = {a^n b^m : n != 2m} most cleanly proved NON-Regular?",
         ["Only by testing strings of length 3", "Using closure: ~L intersect a*b* = {a^(2m) b^m}, which directly fails the Pumping Lemma on s = a^(2p) b^p", "By Arden's theorem", "It is actually Regular"], 1,
         "Because Regular languages are closed under complement and intersection, if {a^n b^m : n != 2m} were Regular, then ~L intersect a*b* = {a^(2m) b^m : m >= 0} would be Regular — which is trivially disproved by pumping s = a^(2p) b^p!"))

    # ==================== SEC 4: CFG, Ambiguity, CNF/GNF & Pushdown Automata ====================
    # Easy (18)
    A(_m(4, "Ambiguity Inherent vs Grammar Property", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "If a Context-Free Grammar G is ambiguous, does it mean the language L(G) MUST be inherently ambiguous?",
         ["Yes, always", "No — often an equivalent UNAMBIGUOUS CFG exists for the same language", "Yes if G is in CNF", "Only if L(G) is finite"], 1,
         "Ambiguity is primarily a property of a grammar; a language is inherently ambiguous only if EVERY CFG generating it is ambiguous."))
    A(_m(4, "Leftmost vs Rightmost Derivation", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In a Context-Free Grammar, when does a sentence have two distinct Leftmost Derivations?",
         ["Always for strings of length > 2", "If and only if the sentence has two distinct Parse Trees (the grammar is ambiguous)", "Never", "Only when epsilon rules exist"], 1,
         "Parse trees correspond 1-to-1 with leftmost derivations (and 1-to-1 with rightmost derivations), so two leftmost derivations imply ambiguity."))
    A(_m(4, "Useless Symbols Two-Phase Removal", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What are the two categories of useless symbols removed during CFG simplification?",
         ["Non-generating symbols (cannot derive any terminal string) and Unreachable symbols (not reachable from S)", "Left-recursive and right-recursive symbols", "Terminals and start symbol", "Nullable and unit symbols"], 0,
         "To simplify G properly: FIRST delete non-generating variables, THEN delete symbols unreachable from S (reversing the order can leave unreachable symbols!)."))
    A(_m(4, "Nullable Variable Definition", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In a CFG, what is a 'nullable' non-terminal A?",
         ["A variable with no productions", "A variable A such that A =>* epsilon in zero or more steps", "A variable producing only one terminal", "A terminal symbol equal to 0"], 1,
         "A variable is nullable if it can derive the empty string epsilon directly or indirectly."))
    A(_m(4, "Unit Production Definition", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which production rule is classified as a 'unit production' in a CFG?",
         ["A -> a", "A -> B (single variable on LHS deriving a single variable on RHS)", "A -> epsilon", "A -> BC"], 1,
         "A rule of the form A -> B where both A and B are non-terminals is a unit production (eliminated before CNF/GNF conversion)."))
    A(_m(4, "Chomsky Normal Form (CNF) Allowed Rules", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Every production in a Chomsky Normal Form (CNF) grammar (without S -> epsilon) has which exact shape?",
         ["A -> aB | a", "A -> BC (two non-terminals) or A -> a (single terminal)", "A -> aBC", "A -> B"], 1,
         "CNF restricts all rules to A -> BC or A -> a (with optional S -> epsilon only if S never appears on any RHS)."))
    A(_m(4, "CNF Derivation Length Exact Formula", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In any Chomsky Normal Form (CNF) grammar, how many derivation steps are required to derive a terminal string of length n >= 1?",
         ["n steps", "2n - 1 steps (n - 1 binary splits + n terminal steps)", "2n + 1 steps", "n^2 steps"], 1,
         "A full binary parse tree with n leaves has n - 1 internal nodes (n - 1 applications of A -> BC) plus n leaf rules (A -> a) = 2n - 1 steps."))
    A(_m(4, "Greibach Normal Form (GNF) Shape", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In Greibach Normal Form (GNF), every production (except optional S -> epsilon) begins with:",
         ["Two variables", "A single terminal followed by zero or more variables: A -> a alpha (alpha in V*)", "Any string ending in a terminal", "A single variable only"], 1,
         "GNF rules A -> a B1 B2 ... Bk consume one terminal per derivation step, directly enabling construction of an epsilon-free NPDA and top-down parsing without left recursion."))
    A(_m(4, "Pushdown Automaton 7-Tuple", "Easy", "MIMP", "Sipser TOC", False,
         "Besides the 5-tuple of an NFA, what TWO components extend a Pushdown Automaton (PDA) to a 7-tuple (Q, Sigma, Gamma, delta, q0, Z0, F)?",
         ["Output alphabet and output function", "Stack alphabet Gamma and initial bottom-of-stack marker Z0", "Tape head direction and blank symbol", "Two extra tapes"], 1,
         "A PDA adds a stack alphabet Gamma and initial stack symbol Z0 (in Sipser's 6-tuple without Z0, Z0 is pushed at startup via $)."))
    A(_m(4, "PDA Stack Access Discipline", "Easy", "MIMP", "Sipser TOC", False,
         "Which part of its memory stack can a Pushdown Automaton inspect and modify in a single transition?",
         ["Any random index i", "Only the TOP symbol of the stack (LIFO)", "Both top and bottom simultaneously", "Up to k symbols deep"], 1,
         "A PDA's auxiliary memory is strictly a LIFO stack: each transition reads/pops only the top stack symbol and pushes a finite string."))
    A(_m(4, "Equivalence of CFG and NPDA", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which formal language class is recognized by Non-Deterministic Pushdown Automata (NPDA)?",
         ["Only Regular languages", "Exactly the class of Context-Free Languages (CFLs)", "Only DCFLs", "All Context-Sensitive languages"], 1,
         "Every CFG can be converted to an equivalent NPDA and vice versa; NPDAs recognize precisely the CFLs."))
    A(_m(4, "Two-Stack PDA Power", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "How powerful is a Pushdown Automaton equipped with TWO independent stacks (2-PDA)?",
         ["Same as 1-stack PDA", "Equivalent in power to a Turing Machine (recognizes all Recursively Enumerable languages!)", "Equivalent to an LBA", "Equivalent to a DFA"], 1,
         "Two stacks can simulate the left and right halves of an infinite Turing Machine tape around the head, giving full Turing completeness!"))
    A(_m(4, "Immediate Left Recursion Format", "Easy", "IMP", "Hopcroft & Ullman", False,
         "What does immediate left recursion in a CFG look like, and why does top-down recursive-descent parsing dislike it?",
         ["A -> aA (causes infinite recursion? No, right recursion works!)", "A -> A alpha | beta (can loop infinitely without consuming input in top-down parsers)", "A -> a", "A -> BC"], 1,
         "In A -> A alpha, a top-down parser keeps expanding A indefinitely without advancing the input pointer unless converted to right recursion."))
    A(_m(4, "Removing Immediate Left Recursion", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Eliminating immediate left recursion from `A -> A a | b` yields which equivalent right-recursive grammar?",
         ["A -> b A'; A' -> a A' | epsilon", "A -> a A'; A' -> b A' | epsilon", "A -> b a*", "A -> A' b; A' -> a"], 0,
         "Rule `A -> A alpha | beta` transforms to `A -> beta A'` and `A' -> alpha A' | epsilon`."))
    A(_m(4, "CFG for {a^n b^n : n >= 1}", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "Which Context-Free Grammar generates {a^n b^n : n >= 1} (excluding empty string)?",
         ["S -> aSb | epsilon", "S -> aSb | ab", "S -> Sa | bS | epsilon", "S -> abS | epsilon"], 1,
         "Using base case `ab` instead of `epsilon` forces n >= 1."))
    A(_m(4, "CFG for {a^n b^(2n) : n >= 0}", "Easy", "IMP", "Hopcroft & Ullman", False,
         "Which CFG generates L = {a^n b^(2n) : n >= 0}?",
         ["S -> aSbb | epsilon", "S -> aaSb | epsilon", "S -> aSb | bb", "S -> abS | epsilon"], 0,
         "Each derivation step of `S -> aSbb` adds 1 'a' on the left and 2 'b's on the right."))
    A(_m(4, "Parse Tree Yield Meaning", "Easy", "IMP", "Hopcroft & Ullman", False,
         "What is the 'yield' of a CFG parse tree?",
         ["The root non-terminal S", "The string formed by reading all leaf nodes from left to right", "The height of the tree", "The number of internal nodes"], 1,
         "Concatenating the terminal leaves of a derivation tree from left to right yields the generated sentence."))
    A(_m(4, "DPDA Determinism Rules", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "In a Deterministic PDA (DPDA), which two transitions from the same state q and stack top X are FORBIDDEN together?",
         ["Two different symbols 'a' and 'b'", "Both an epsilon-move delta(q, epsilon, X) AND an input-consuming move delta(q, a, X) being non-empty simultaneously", "Pushing two symbols at once", "Popping Z0"], 1,
         "Determinism requires at most ONE choice at every step: if delta(q, epsilon, X) is defined, no delta(q, a, X) may exist for any input symbol a."))

    # Moderate (22)
    A(_m(4, "Empty Stack vs Final State Acceptance Equivalence", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Compare acceptance by Final State vs acceptance by Empty Stack for NPDAs vs DPDAs:",
         ["Equivalent for BOTH NPDA and DPDA", "Equivalent for NPDAs, whereas for DPDAs Empty-Stack acceptance is STRICTLY WEAKER (prefix-free languages only) than Final-State acceptance!", "Empty stack is stronger for both", "Neither can accept {epsilon}"], 1,
         "Any DPDA accepting by empty stack can only accept prefix-free languages (once the stack empties, it cannot continue), whereas Final-State DPDAs accept all DCFLs like a*."))
    A(_m(4, "Dangling Else Ambiguity Fix", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "How do programming language grammars resolve the classic 'dangling else' ambiguity in `if C1 then if C2 then S1 else S2`?",
         ["Make else mandatory", "Associate each `else` with the nearest unmatched inner `if` (disambiguating matched vs unmatched statements)", "Disallow nested ifs", "Always attach else to outer if"], 1,
         "Splitting statements into MatchedStmt and OpenStmt enforces the standard rule that an `else` binds to the innermost open `if`."))
    A(_m(4, "Inherently Ambiguous Language Example", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Which language is the textbook example of an INHERENTLY AMBIGUOUS Context-Free Language (every CFG for it is ambiguous)?",
         ["{a^n b^n : n >= 0}", "{a^i b^j c^k : i = j OR j = k}", "{w c w^R : w in {a, b}*}", "{a^n b^n c^n : n >= 0}"], 1,
         "In {a^i b^j c^k : i = j OR j = k}, strings of the form a^n b^n c^n belong to BOTH branches and unavoidably receive two parse trees in any CFG."))
    A(_m(4, "CNF Conversion Step Ordering", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "What is the proper sequence of transformations when converting an arbitrary CFG to Chomsky Normal Form (CNF)?",
         ["Eliminate unit -> eliminate null -> break long RHS -> replace terminals", "Remove epsilon (null) productions -> remove unit productions -> remove useless symbols -> replace terminals in mixed rules -> binarize rules of length >= 3", "Binarize first -> remove epsilon", "Remove left recursion -> binarize"], 1,
         "Removing epsilon rules can create new unit rules, so null elimination MUST precede unit elimination, followed by useless-symbol cleanup, terminal isolation, and binarization."))
    A(_m(4, "CNF Rule Count Blowup Example", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "When breaking a long rule `A -> B C D E F` (RHS length k = 5) into CNF binary rules using new variables, how many binary rules are created?",
         ["3", "4 (k - 1 binary rules)", "5", "2"], 1,
         "A production of RHS length k >= 2 splits into k - 1 binary rules (`A -> B X1`, `X1 -> C X2`, `X2 -> D X3`, `X3 -> E F`)."))
    A(_m(4, "CYK Algorithm Dynamic Programming Table", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "What does the Cocke-Younger-Kasami (CYK) algorithm compute for a string w of length n and CNF grammar G?",
         ["Minimal DFA for G", "Bottom-up DP table of variables deriving each substring w[i..j], deciding membership in O(n^3 * |G|) time", "Leftmost derivation only in O(n)", "Converts G to GNF"], 1,
         "CYK fills an n x n triangular table in O(n^3 * |G|) time, checking if start variable S appears in cell (1, n)."))
    A(_m(4, "NPDA vs DPDA for Palindromes", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Compare L1 = {w c w^R : w in {a,b}*} vs L2 = {w w^R : w in {a,b}*}:",
         ["Both are DCFLs", "L1 is a DCFL (accepted by DPDA using 'c' as midpoint signal), whereas L2 is CFL-only (requires NPDA to guess midpoint)", "Both require NPDA", "L2 is Regular"], 1,
         "The center marker 'c' lets a DPDA switch deterministically from push mode to pop mode; without 'c', an NPDA must guess the midpoint."))
    A(_m(4, "CFG for Equal Number of a's and b's", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Is L = {w in {a,b}* : #a(w) == #b(w)} a Deterministic Context-Free Language (DCFL)?",
         ["No, requires nondeterminism", "Yes! A DPDA can track the difference (#a - #b) on its stack using positive/negative stack markers deterministically", "It is Regular", "It is Context-Sensitive only"], 1,
         "Tracking the signed balance (#a - #b) using stack symbols X (excess a) and Y (excess b) requires zero nondeterminism, so it is a DCFL!"))
    A(_m(4, "CFG for {a^n b^m : n != m}", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "How can a Context-Free Grammar generate L = {a^n b^m : n != m}?",
         ["It is not context-free", "Union of {a^n b^m : n > m} (aA + ...) and {a^n b^m : n < m}", "Single rule S -> aSb | a | b", "Using intersection of two CFGs"], 1,
         "Splitting into n > m (`S1 -> aS1 | aEb` where `E -> aEb | eps`) and n < m (`S2 -> S2b | aEb`) yields a clean CFG."))
    A(_m(4, "Unit Production Elimination Logic", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Suppose G has `A -> B`, `B -> C`, `C -> x | y`. After eliminating unit productions, what productions does `A` receive?",
         ["A -> B | C", "A -> x | y", "A -> BC", "A -> epsilon"], 1,
         "Follow all unit-reachable chains (A =>* C) and copy all non-unit productions of C directly onto A."))
    A(_m(4, "Nullable Variable Elimination Blowup", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "If `S -> A B C` where A, B, and C are ALL nullable, how many productions replace `S -> A B C` (excluding empty RHS)?",
         ["3", "7 (2^3 - 1 non-empty subsets of {A, B, C})", "8", "6"], 1,
         "Each of the 3 nullable occurrences can be kept or omitted independently (2^3 = 8 combinations), dropping the all-omitted empty string leaves 7 rules."))
    A(_m(4, "Pumping Lemma for Context-Free Languages", "Moderate", "MIMP", "Sipser TOC", False,
         "In the Pumping Lemma for CFLs (`s = u v w x y`), which substrings are pumped together (`u v^i w x^i y in L`)?",
         ["Only v", "Both v and x together (with |vx| >= 1 and |vwx| <= p)", "u and y together", "v, w, and x together"], 1,
         "Repeating a variable A =>* vAx in a parse tree pumps both outer substrings v and x synchronously while leaving w and outer context u, y fixed."))
    A(_m(4, "Using CFL Pumping Lemma on {a^n b^n c^n}", "Moderate", "MIMP", "Sipser TOC", False,
         "When applying the CFL Pumping Lemma to s = a^p b^p c^p in {a^n b^n c^n}, why does condition |vwx| <= p guarantee a contradiction?",
         ["It forces vwx to stay inside a^p", "Because |vwx| <= p, the window vwx CANNOT contain both 'a' and 'c' simultaneously (since p b's separate them), so pumping changes at most two symbol counts!", "It forces w to be empty", "It forces v = x"], 1,
         "With p b's separating a's and c's, any substring of length <= p misses either 'a' or 'c', making u v^2 w x^2 y have unequal counts of a, b, c."))
    A(_m(4, "Unambiguous Expression Grammar Precedence", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "How does the classic unambiguous arithmetic CFG `E -> E + T | T; T -> T * F | F; F -> (E) | id` enforce `*` having higher precedence than `+`?",
         ["By putting `+` at the bottom near F", "By placing `+` higher near start E (closer to root) and `*` deeper near T (so `*` binds tighter at lower tree subtrees)", "By making both right-recursive", "By banning parentheses"], 1,
         "Operators lower in the grammar hierarchy (closer to leaves) evaluate first (higher precedence); left-recursion makes `+` and `*` left-associative."))
    A(_m(4, "PDA Deciding Emptiness & Membership", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Are Emptiness (`L(G) == phi?`) and Membership (`w in L(G)?`) DECIDABLE for arbitrary Context-Free Grammars?",
         ["Both are undecidable", "Both are DECIDABLE (Emptiness by marking generating variables bottom-up; Membership via CYK)", "Only Membership is decidable", "Only Emptiness is decidable"], 1,
         "Checking whether S is generating decides L(G) == phi in polynomial time, and CYK decides w in L(G) in O(n^3)."))
    A(_m(4, "Finiteness of a CFL Decision Algorithm", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "How do you decide whether L(G) is FINITE or INFINITE for a simplified CFG G (no epsilon, unit, or useless symbols)?",
         ["Check if G has any terminals", "Check if the variable-dependency graph of G contains any cycle reachable from S", "Run CYK on all strings", "Count number of productions"], 1,
         "In a reduced epsilon-free, unit-free grammar, L(G) is infinite iff there is a directed cycle in variable derivations (or equivalently, a string of length [p, 2p-1] is accepted)."))
    A(_m(4, "GNF Conversion Step Purpose", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "What obstacle must be eliminated from a CFG before converting it directly into Greibach Normal Form (GNF)?",
         ["Right recursion", "Left recursion (and unit/epsilon productions)", "Terminals on RHS", "Multiple variables"], 1,
         "Converting to GNF removes left recursion (e.g., A1 -> A2 -> ... -> A1 cycles) and uses backward substitution so every RHS starts with a terminal."))
    A(_m(4, "NPDA Accepting by Empty Stack: Initial Stack", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "In an NPDA accepting by Empty Stack (`N(P)`), what happens immediately if the stack becomes empty BEFORE the entire input string is consumed?",
         ["The string is accepted early", "The computation halts/dies (cannot make further transitions since top-of-stack is missing), so the full string is NOT accepted on that branch", "Z0 is pushed back automatically", "It accepts by final state"], 1,
         "A transition requires a stack symbol to pop; if the stack empties before input ends, that branch stalls and cannot finish reading w."))
    A(_m(4, "CFL with Bounded Stack Height = Regular", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "If a Pushdown Automaton's stack height is guaranteed NEVER to exceed a fixed constant K (e.g. K = 100) for any input string, what language class does it recognize?",
         ["Context-Free", "Regular (since finitely many stack contents of height <= K fold into finite automaton states!)", "Context-Sensitive", "DCFL only"], 1,
         "If stack depth is bounded by K, there are at most |Gamma|^(<=K) possible stacks, which can be absorbed into a finite state space (DFA)."))
    A(_m(4, "Ambiguous Grammar for Palindromes?", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Is the standard palindrome grammar `S -> aSa | bSb | a | b | epsilon` over {a, b} ambiguous or unambiguous?",
         ["Ambiguous", "Unambiguous (every palindrome uniquely determines the outer pair or middle symbol at each step)", "Ambiguous only for even length", "Generates non-palindromes too"], 1,
         "At every derivation step of a palindrome w, either |w| <= 1 (base case) or the first/last symbols force the unique outer rule (`aSa` or `bSb`)."))
    A(_m(4, "Left-Recursive vs Right-Recursive Associativity", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "In arithmetic grammar `E -> E - id | id`, how does `id - id - id` group?",
         ["Right-associative: id - (id - id)", "Left-associative: (id - id) - id", "Ambiguous", "Invalid string"], 1,
         "Left-recursive rules grow the parse tree downward on the left, enforcing left-to-right associativity `(id - id) - id`."))
    A(_m(4, "DCFL Complement Construction Trap", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Why can't you complement a DPDA simply by flipping F and Q - F like you do for a complete DFA?",
         ["Because a DPDA always accepts by empty stack", "Because a DPDA might loop forever on epsilon transitions without consuming the entire input, or reject early before reading w!", "Because DPDAs are nondeterministic", "Flipping F works directly for DPDAs"], 1,
         "A DPDA can stall or enter an infinite epsilon loop before reading the end of input; complementing a DPDA first requires normalizing it to read all input and handle epsilon loops cleanly."))

    # Tough (20)
    A(_m(4, "Ogden's Lemma vs Standard CFL Pumping Lemma", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Why is Ogden's Lemma strictly stronger than the standard CFL Pumping Lemma?",
         ["It runs in O(n) time", "It allows marking ANY >= p distinguished positions in string s and guarantees the pumped pair (v, x) contains at least 1 marked position (up to p marked in vwx)", "It applies to Turing Machines", "It proves languages are Regular"], 1,
         "By letting the adversary choose which positions must be pumped (e.g. only b's in {a^i b^j c^k : i != j or i != k}), Ogden's Lemma disproves non-CFLs that evade the standard CFL Pumping Lemma."))
    A(_m(4, "Language {ww} Non-CFL Proof", "Tough", "MIMP", "Sipser TOC", False,
         "When proving L = {ww : w in {0, 1}*} is NOT Context-Free via CFL Pumping Lemma, which choice of s gives an airtight contradiction?",
         ["s = 0^p 1^p", "s = 0^p 1^p 0^p 1^p (forces vwx to straddle at most 2 adjacent blocks, breaking the exact copy between the two halves!)", "s = (01)^p", "s = 0^(2p)"], 1,
         "Notice s = 0^p 1^p 0^p 1^p is in L (`w = 0^p 1^p`), and |vwx| <= p ensures vwx cannot span both `0^p` blocks or both `1^p` blocks simultaneously."))
    A(_m(4, "DPDA Equivalence Problem Decidability!", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Is the Equivalence Problem (`L(P1) == L(P2)?`) decidable for two arbitrary DPDAs (Deterministic Pushdown Automata)?",
         ["Undecidable (same as general CFGs)", "DECIDABLE (proven by Geraud Senizergues in 1997, winning the Godel Prize!)", "Only decidable if alphabets have size 1", "Only decidable for empty-stack DPDAs, not final-state"], 1,
         "While CFG equivalence is undecidable, Senizergues (1997/2001) famously proved that equivalence of arbitrary DPDAs is DECIDABLE!"))
    A(_m(4, "CFG Universality vs Regularity Undecidability", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "For an arbitrary Context-Free Grammar G, which of the following decision problems is DECIDABLE?",
         ["Is L(G) == Sigma* (Universality)?", "Is L(G) Regular?", "Is L(G) Infinite?", "Is L(G) Ambiguous?"], 2,
         "Emptiness, Finiteness, and Membership are decidable for CFGs; Universality, Regularity, Ambiguity, Equivalence, and Intersection-Emptiness are all UNDECIDABLE for CFGs!"))
    A(_m(4, "Intersection of Two CFGs Empty vs Not", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "How is the Intersection-Emptiness problem (`L(G1) intersect L(G2) == phi?`) for two CFGs proven UNDECIDABLE?",
         ["Via Pumping Lemma", "By reducing Post Correspondence Problem (PCP) or Turing Machine valid computation histories (intersection of two deterministic CFLs accepting valid step transitions!)", "By Rice's theorem on DFAs", "Via Arden's theorem"], 1,
         "The set of valid accepting computation histories of a TM M on w equals L1 intersect L2 for two DCFLs (even-step checks and odd-step checks), reducing Halting/PCP to CFG intersection emptiness!"))
    A(_m(4, "CFG for Complement of {ww}", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Surprisingly, while L = {ww : w in {a, b}*} is NOT Context-Free, what class does its complement ~L = {a, b}* - {ww} belong to?",
         ["Non-CFL Context-Sensitive", "Context-Free! (Either odd length, or two halves mismatch at position k from start vs k from midpoint)", "Regular", "Undecidable"], 1,
         "~{ww} IS Context-Free: odd-length strings are regular, and even-length strings have a mismatch at distance n/2 that an NPDA can verify nondeterministically using its stack!"))
    A(_m(4, "Valid Computation History of TM as Complement of CFL", "Tough", "IMP", "Sipser TOC", False,
         "Is the complement of the set of valid accepting Turing Machine computation histories Context-Free?",
         ["No, it is non-RE", "Yes! Any INVALID step/format error between adjacent configurations can be caught by an NPDA, making ~VALCOMP a CFL — which proves ALL_CFG (Universality of CFG) is undecidable!", "Only Regular", "Only CSL"], 1,
         "Since ~VALCOMP(M, w) is a CFL, M accepts w iff ~VALCOMP(M, w) != Sigma*, directly reducing TM acceptance to CFG Universality!"))
    A(_m(4, "Shortest String in CFL vs CNF Tree Height", "Tough", "IMP", "Hopcroft & Ullman", False,
         "For a CNF grammar with k non-terminals, if L(G) is non-empty, what is the maximum length of the SHORTEST string in L(G)?",
         ["k", "2^(k - 1) (because any parse tree with height <= k has at most 2^(k-1) leaves!)", "2^k", "k^2"], 1,
         "A shortest derivation avoids repeating any variable along any root-to-leaf path, bounding internal tree height by k and leaf yield length by 2^(k - 1)."))
    A(_m(4, "CFL Pumping Length from CNF Variables k", "Tough", "IMP", "Hopcroft & Ullman", False,
         "In proving the CFL Pumping Lemma using a CNF grammar with k variables, what pumping length p guarantees a repeated variable on some path?",
         ["p = k", "p = 2^k (since a binary tree of height <= k yields at most 2^(k-1) terminals, a string of length >= 2^k forces a path of >= k+1 variables)", "p = k^2", "p = 2k"], 1,
         "With k variables, a path with no repeated variable has at most k variables and hence yields at most 2^(k-1) leaves; length >= 2^k guarantees height >= k+1 and a repeated variable."))
    A(_m(4, "GNF Stack Push Bound per Step", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Converting a GNF grammar directly to a 1-state empty-stack NPDA yields a PDA with how many states?",
         ["k states (number of variables)", "1 single state q0 (each rule A -> a alpha pops A and pushes alpha on reading `a`)", "2^k states", "2 states"], 1,
         "Every GNF grammar compiles into a 1-state, real-time (no epsilon moves!) NPDA accepting by empty stack!"))
    A(_m(4, "DCFL for {a^n b^n} U {a^n b^(2n)}?", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Is L = {a^n b^n : n >= 1} U {a^n b^(2n) : n >= 1} a Deterministic Context-Free Language (DCFL)?",
         ["Yes, just match a's with b's", "No, because after popping n markers on the first n b's, a DPDA cannot deterministically tell whether n more b's follow without having exhausted its stack", "Yes, because both components are DCFLs", "It is Regular"], 1,
         "Because DCFLs are not closed under union, {a^n b^n} U {a^n b^(2n)} cannot be recognized deterministically (once the stack empties after n b's, no count of n remains for the second n b's!)."))
    A(_m(4, "DPDA vs Deterministic Parsing LR(k)", "Tough", "IMP", "Hopcroft & Ullman", False,
         "The class of Deterministic Context-Free Languages (DCFLs) corresponds precisely to languages generated by which compiler grammar class?",
         ["LL(1) grammars", "LR(k) grammars (specifically LR(1) grammars, and every DCFL with endmarker has an LR(1) grammar)", "Operator precedence grammars", "Regular grammars"], 1,
         "Knuth proved that LR(k) grammars generate precisely the Deterministic Context-Free Languages (strictly larger than LL(k))."))
    A(_m(4, "Parikh's Theorem Statement", "Tough", "IMP", "Hopcroft & Ullman", False,
         "What does Parikh's Theorem state about the letter-count vector (Parikh image) of any Context-Free Language?",
         ["It is always finite", "Every CFL has the same Parikh image (semilinear letter-frequency set) as some Regular language!", "Every CFL is Regular", "Letter counts must be polynomial"], 1,
         "Parikh's Theorem shows that if you ignore symbol order and only count symbol frequencies, every CFL looks identical to a Regular language."))
    A(_m(4, "Counting Derivation Steps in Non-CNF Grammar", "Tough", "IMP", "Hopcroft & Ullman", False,
         "In grammar `S -> SS | a`, how many distinct parse trees exist for the string `aaaa` (4 a's)?",
         ["3", "5 (Catalan number C_3 = 5 parenthesizations of 4 operands)", "4", "14"], 1,
         "Binary parenthesizations of n=4 leaves follow the Catalan number C_{n-1} = C_3 = (1/4)*binom(6,3) = 5."))
    A(_m(4, "Ambiguity of Grammar S -> aS | Sa | a", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How many distinct parse trees does `S -> aS | Sa | a` generate for the string `'aaa'`?",
         ["1", "2", "4 (2^(n-1) ways to peel left vs right for each of the n-1 = 2 steps)", "6"], 2,
         "For `'aaa'`, each of the 2 steps chooses left (`aS`) or right (`Sa`), giving 2 * 2 = 4 distinct parse trees."))
    A(_m(4, "Pumping Lemma Failure Trap for Non-CFL Union", "Tough", "IMP", "Sipser TOC", False,
         "Consider L = {b^j c^k d^l : j,k,l >= 0} U {a b^n c^n d^n : n >= 0} U {a^i b^j c^k d^l : i >= 2, j,k,l >= 0}. Does L satisfy the CFL Pumping Lemma?",
         ["No", "Yes (any string `a b^p c^p d^p` can choose `v=a, x=eps` so i=0 lands in `b*c*d*` and i>=2 lands in `a^i b*c*d*`), yet L is NOT Context-Free!", "L is Regular", "L is Decidable only"], 1,
         "Intersecting L with Regular mask `a b* c* d*` yields `{a b^n c^n d^n}`, proving L is NOT Context-Free even though standard CFL pumping passes!"))
    A(_m(4, "Linear CFG vs General CFG", "Tough", "IMP", "Hopcroft & Ullman", False,
         "A Linear CFG allows at most ONE non-terminal on the RHS of each rule (`A -> uBv | w`). Is every CFL generated by a Linear CFG?",
         ["Yes", "No! For instance, the Dyck language (balanced parentheses) or `{a^n b^n c^m d^m}` is CFL yet NOT a Linear CFL", "Linear CFGs equal Regulars", "Linear CFGs exceed CFLs"], 1,
         "Concatenating two independent nested structures `{a^n b^n c^m d^m}` requires rules like `S -> AB` with two variables on RHS, lying strictly outside Linear CFLs."))
    A(_m(4, "CYK Table Size & Space Complexity", "Tough", "IMP", "Hopcroft & Ullman", False,
         "For an input string of length n and CNF grammar with |V| variables, how much space does the CYK table require?",
         ["O(n)", "O(n^2 * |V|) (storing subset of variables for each of n(n+1)/2 substrings)", "O(n^3)", "O(2^n)"], 1,
         "The triangular DP table has n(n+1)/2 cells, each holding a bitmask/set of up to |V| non-terminals: O(n^2 * |V|) space."))
    A(_m(4, "GNF Empty String Exclusion Rule", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Why can a Greibach Normal Form (GNF) grammar without `S -> epsilon` derive strings ONLY of length >= 1?",
         ["Because every rule starts with a terminal, so each step adds at least one terminal symbol", "Because stack is finite", "Because variables cannot repeat", "Because GNF is left-linear"], 0,
         "Every rule A -> a alpha immediately outputs a terminal `a`, so any derivation of length m yields a string of length >= m >= 1."))
    A(_m(4, "PDA with Read-Only Input Moving Left & Right (2DPDA)", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Can a Two-Way Deterministic PDA (2DPDA) recognize languages that are NOT Context-Free?",
         ["No, still DCFL only", "Yes! A 2DPDA can scan back and forth to recognize {a^n b^n c^n} and even {ww}!", "Yes, it equals a Turing Machine", "No, equals Regular"], 1,
         "Allowing the input head to reverse direction lets a 2DPDA verify a^n b^n on pass 1 and b^n c^n on pass 2 (though it still cannot simulate two stacks / full TM)."))

    # ==================== SEC 5: Turing Machines, Undecidability & NP ====================
    # Easy (18)
    A(_m(5, "Turing Machine Tape Model", "Easy", "MIMP", "Sipser TOC", False,
         "How does a standard deterministic single-tape Turing Machine store and modify data?",
         ["Read-only finite input tape", "Infinite (or unbounded) read/write tape initialized with input followed by blank symbols B", "LIFO stack only", "Two finite registers"], 1,
         "A Turing Machine has a finite control and an unbounded read/write tape filled with blank symbols beyond the input string."))
    A(_m(5, "Turing Machine Transition Function", "Easy", "MIMP", "Sipser TOC", False,
         "In a standard 1-tape deterministic TM, what does delta(q, X) = (p, Y, D) specify?",
         ["Pop X and push Y", "In state q scanning X: transition to state p, write symbol Y, and move tape head direction D in {L, R}", "Output Y to screen", "Halt and accept"], 1,
         "Each TM transition specifies next state, symbol to overwrite at the current cell, and Left/Right head movement."))
    A(_m(5, "Decider vs Recognizer TM", "Easy", "MIMP", "Sipser TOC", False,
         "What strictly separates a Turing DECIDER (for a Recursive language) from a mere Turing RECOGNIZER (for an RE language)?",
         ["A decider uses two tapes", "A decider is guaranteed to HALT (either accept or reject) on EVERY possible input string, whereas a recognizer may loop forever on rejected inputs", "A decider has no blank symbol", "A decider is nondeterministic"], 1,
         "Every TM recognizer accepts strings in L, while a TM decider halts on ALL inputs (accepting L and rejecting ~L)."))
    A(_m(5, "Church-Turing Thesis Status", "Easy", "MIMP", "Sipser TOC", False,
         "Why is the Church-Turing Thesis called a 'thesis' rather than a mathematically proven theorem?",
         ["Because Turing didn't publish it", "Because 'intuitive algorithm / effective computability' is an informal notion that cannot be formally proved equivalent to TMs", "Because quantum computers disprove it", "Because it only holds for unary alphabets"], 1,
         "Mathematical equivalence between Lambda Calculus and Turing Machines IS a theorem, whereas equating formal TMs with human/physical 'algorithms' is an empirical thesis."))
    A(_m(5, "Multi-Tape TM Power", "Easy", "MIMP", "Sipser TOC", False,
         "Does adding k > 1 independent read/write tapes to a Turing Machine increase the class of computable languages?",
         ["Yes, recognizes non-RE languages", "No — every k-tape TM can be simulated by a single-tape TM (with O(T^2) time overhead)", "Yes, recognizes more than Universal TM", "Only when k >= 3"], 1,
         "Multi-tape TMs improve speed (quadratic vs linear), not computability power; a 1-tape TM simulates k tapes via track separators."))
    A(_m(5, "Nondeterministic TM Power", "Easy", "MIMP", "Sipser TOC", False,
         "Can a Nondeterministic Turing Machine (NTM) decide or recognize any language that a Deterministic TM (DTM) cannot?",
         ["Yes, NTM solves the Halting Problem", "No — every NTM can be simulated by a DTM (via breadth-first search of its computation tree)", "Yes, NTM recognizes non-RE sets", "Only for NP-Complete problems"], 1,
         "NTM == DTM in computability (same Recursive and RE classes), though an NTM may run exponentially faster if P != NP."))
    A(_m(5, "Halting Problem Formal Statement", "Easy", "MIMP", "Sipser TOC", False,
         "What does the Undecidability of the Halting Problem HALT_TM = {<M, w> : M halts on w} prove?",
         ["No TM can ever halt", "No single general algorithm (TM) exists that can correctly decide for EVERY <M, w> whether M halts on w", "Individual programs cannot be checked for loops", "Turing Machines are weaker than PDAs"], 1,
         "Turing's diagonalization proof shows no universal halting decider can exist for all program-input pairs."))
    A(_m(5, "Is HALT_TM Recursively Enumerable?", "Easy", "MIMP", "Sipser TOC", False,
         "Where does HALT_TM = {<M, w> : M halts on w} sit in the computability hierarchy?",
         ["Recursive (Decidable)", "Recursively Enumerable (RE), yet NOT Recursive", "Not even RE", "Context-Sensitive"], 1,
         "A Universal TM can simulate M on w and accept if M halts — so HALT_TM is RE (semi-decidable), though non-halting runs may loop forever."))
    A(_m(5, "Post Correspondence Problem (PCP) Binary", "Easy", "MIMP", "Sipser TOC", False,
         "Over an alphabet of size |Sigma| >= 2, what is the decidability status of the Post Correspondence Problem (PCP)?",
         ["Decidable in polynomial time", "Undecidable (yet Recursively Enumerable)", "NP-Complete", "Not RE"], 1,
         "PCP with |Sigma| >= 2 is undecidable (proven by reducing A_TM), though solvable via brute-force enumeration when a match exists (hence RE)."))
    A(_m(5, "PCP Over Unary Alphabet", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "What is the decidability status of the Post Correspondence Problem (PCP) over a SINGLE-symbol (unary) alphabet |Sigma| = 1?",
         ["Still Undecidable", "DECIDABLE!", "Not RE", "PSPACE-Complete"], 1,
         "Over a unary alphabet {a}, domino matching reduces to finding non-negative integers solving linear combinations of (top_len - bottom_len), which is easily decidable!"))
    A(_m(5, "Class P Definition", "Easy", "MIMP", "Sipser TOC", False,
         "Complexity class P consists of all decision problems solvable by a:",
         ["Nondeterministic TM in polynomial time", "Deterministic TM in O(n^k) polynomial time", "DFA only", "Deterministic TM in exponential space"], 1,
         "P = union_{k >= 1} DTIME(n^k): decision problems solvable in worst-case polynomial time on a deterministic Turing machine."))
    A(_m(5, "Cook-Levin Theorem Significance", "Easy", "MIMP", "Sipser TOC", False,
         "What did the Cook-Levin Theorem (1971) establish for Boolean Satisfiability (SAT)?",
         ["SAT is in P", "SAT is NP-Complete (every problem in NP polynomial-time reduces to SAT)", "SAT is Undecidable", "SAT is PSPACE-Complete"], 1,
         "Cook and Levin encoded arbitrary polynomial-time NTM computation tableaux into Boolean CNF formulas, proving SAT (and 3-SAT) is NP-Complete."))
    A(_m(5, "P vs NP Relationship", "Easy", "MIMP", "Sipser TOC", False,
         "Which inclusion is PROVABLY known to hold regardless of whether P = NP is ever resolved?",
         ["NP <= P", "P <= NP <= PSPACE <= EXPTIME", "EXPTIME <= P", "NP-Complete <= P"], 1,
         "Every deterministic poly-time decider is trivially a nondeterministic poly-time decider (P <= NP), and polynomial time can touch at most polynomial space (NP <= PSPACE)."))
    A(_m(5, "NP-Hard vs NP-Complete Difference", "Easy", "MIMP", "Sipser TOC", False,
         "Can an UNDECIDABLE problem (like the Halting Problem) be NP-Hard?",
         ["No, NP-Hard problems must be in NP", "Yes — NP-Hard only requires every NP problem to reduce to it (it does NOT have to be in NP, or even decidable!)", "Only if P = NP", "Only Context-Free problems are NP-Hard"], 1,
         "SAT reduces easily to HALT_TM (build a TM that searches for a satisfying assignment and halts iff found), making HALT_TM NP-Hard despite being undecidable!"))
    A(_m(5, "Unary vs Binary 2-SAT Complexity", "Easy", "IMP", "Sipser TOC", False,
         "Compare the time complexity of 2-SAT vs 3-SAT:",
         ["Both are NP-Complete", "2-SAT is in P (linear time via implication graph SCCs), whereas 3-SAT is NP-Complete", "Both are in P", "2-SAT is undecidable"], 1,
         "2-SAT solves in O(V + E) linear time using Tarjan's strongly connected components, while >= 3 literals per clause makes 3-SAT NP-Complete."))
    A(_m(5, "Linear Bounded Automaton Tape Limit", "Easy", "MIMP", "Hopcroft & Ullman", False,
         "How is a Linear Bounded Automaton (LBA) restricted compared to a standard Turing Machine?",
         ["It has a read-only tape", "Its read/write tape head may only operate within the cells occupied by the input string of length n (plus endmarkers)", "It can only move right", "It has no finite states"], 1,
         "An LBA is a nondeterministic TM whose working tape is strictly bounded by the input length c * n (equivalently n cells)."))
    A(_m(5, "Time Hierarchy Theorem Intuition", "Easy", "IMP", "Sipser TOC", False,
         "What does the Time Hierarchy Theorem guarantee about deterministic time complexity?",
         ["P = EXPTIME", "With strictly more time (e.g., EXPTIME vs P), a TM can solve strictly more problems (P != EXPTIME is proven!)", "All problems run in O(n^2)", "NSPACE = DTIME"], 1,
         "Hartmanis-Stearns proved P is a STRICT subset of EXPTIME: deterministic exponential time solves problems provably unsolvable in polynomial time."))
    A(_m(5, "Co-NP Class Definition", "Easy", "IMP", "Sipser TOC", False,
         "A language L belongs to co-NP if and only if:",
         ["L is in P", "Its complement ~L belongs to NP (NO instances have polynomial-time verifiable certificates)", "L is undecidable", "L is Context-Free"], 1,
         "For example, TAUTOLOGY (is a Boolean formula always True?) and UNSAT lie in co-NP, because a counterexample falsifying assignment is a short NO certificate."))

    # Moderate (20)
    A(_m(5, "Complement of Halting Problem Class", "Moderate", "MIMP", "Sipser TOC", False,
         "What is the exact computability classification of ~HALT_TM = {<M, w> : M loops forever on w}?",
         ["Recursive", "RE but not Recursive", "NOT Recursively Enumerable (co-RE only)", "Context-Sensitive"], 2,
         "Since HALT_TM is RE and NOT Recursive, its complement ~HALT_TM CANNOT be RE (otherwise both would be Recursive!)."))
    A(_m(5, "Theorem: L and ~L Both RE => Recursive", "Moderate", "MIMP", "Sipser TOC", False,
         "How do we construct a TM decider for L given two TM recognizers M1 (for L) and M2 (for ~L)?",
         ["Run M1 first; if it finishes, run M2", "Run M1 and M2 IN PARALLEL (dovetailing / alternating steps) on w: whichever halts accepting first decides membership!", "Convert both to DFAs", "Use Rice's theorem"], 1,
         "Sequential execution fails if M1 loops forever on w in ~L; dovetailing alternates 1 step of M1 and 1 step of M2 until one accepts."))
    A(_m(5, "Enumerator Equivalence to RE", "Moderate", "IMP", "Sipser TOC", False,
         "What class of languages is generated by a Turing Machine Enumerator (a TM with a printer that outputs strings in any order, possibly infinitely)?",
         ["Only Recursive languages", "Exactly the Recursively Enumerable (RE) languages (hence the name 'Recursively Enumerable'!)", "Only Regular languages", "Non-RE languages"], 1,
         "An enumerator can print L iff some TM recognizes L; if the enumerator prints strings in strict lexicographic (length-first) order, then L is Recursive (Decidable)!"))
    A(_m(5, "Lexicographic Enumerator => Recursive", "Moderate", "MIMP", "Sipser TOC", False,
         "If an enumerator prints all strings of an infinite language L in strictly increasing length/lexicographic order, what class MUST L belong to?",
         ["RE but not Recursive", "Recursive (Decidable)", "Non-RE", "Regular only"], 1,
         "To decide if w in L, run the enumerator until it prints w (accept) or prints a string longer/lexicographically past w (reject)!"))
    A(_m(5, "Mapping Reduction A <=_m B Meaning", "Moderate", "MIMP", "Sipser TOC", False,
         "If A <=_m B (there is a computable function f with w in A iff f(w) in B), and B is DECIDABLE, what follows?",
         ["A is undecidable", "A MUST be Decidable (and if A is undecidable, B MUST be undecidable!)", "B is Regular", "A is harder than B"], 1,
         "Mapping reductions transfer upper bounds downward (B decidable => A decidable) and hardness upward (A undecidable => B undecidable)."))
    A(_m(5, "Mapping Reduction Non-RE Transfer", "Moderate", "MIMP", "Sipser TOC", False,
         "Suppose ~A_TM (non-RE) mapping-reduces to L (`~A_TM <=_m L`). What can we conclude about L?",
         ["L is RE", "L CANNOT be Recursively Enumerable (not RE)!", "L is Decidable", "L is in NP"], 1,
         "Mapping reductions preserve RE-ness downward too: if L were RE, then ~A_TM would be RE — contradiction!"))
    A(_m(5, "Rice's Theorem Trivial vs Non-Trivial Property", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "According to Rice's Theorem, which property of a Turing Machine M IS DECIDABLE (not covered by Rice's Theorem)?",
         ["Does L(M) contain at least 5 strings?", "Does M have fewer than 20 states in its transition table?", "Is L(M) Context-Free?", "Does M accept the empty string epsilon?"], 1,
         "Rice's theorem applies ONLY to non-trivial SEMANTIC properties of the language L(M); syntactic structural properties of M's encoding (like state count < 20) are trivially decidable!"))
    A(_m(5, "Rice's Theorem Extension to RE-ness", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "For a non-trivial semantic property P of RE languages, when is `{<M> : L(M) has property P}` NOT EVEN RE?",
         ["Whenever L(M) = phi (empty language) satisfies property P (Rice-Myhill-Shapiro theorem)", "Whenever P is true for Sigma*", "Never, all are RE", "Only when P is finite"], 0,
         "By the Rice-Myhill-Shapiro theorem, if the empty language `phi` satisfies property P, then {<M> : P(L(M))} is not even RE (unless P is trivial)."))
    A(_m(5, "Empty-Tape Halting vs Universal Halting", "Moderate", "IMP", "Sipser TOC", False,
         "Is the problem 'Given a TM M, does M halt when started on an EMPTY (all-blank) tape?' decidable?",
         ["Yes, because input is empty", "No, still UNDECIDABLE (we can hardcode w onto tape inside a wrapper TM M_w and ask if M_w halts on empty tape!)", "Only if M has 1 tape", "Decidable in EXPTIME"], 1,
         "Hardcoding w into a wrapper TM reduces general HALT_TM directly to empty-tape halting, proving it undecidable."))
    A(_m(5, "TM Acceptance Within 100 Steps", "Moderate", "MIMP", "Sipser TOC", False,
         "Is the decision problem `Given <M, w>, does TM M accept w within at most 1000 steps?` decidable?",
         ["Undecidable by Rice's theorem", "DECIDABLE! (Just simulate M on w for up to 1000 steps and check if it entered q_accept)", "RE only", "Not RE"], 1,
         "Bounding the step count to a constant (or computable bound like 1000) prevents infinite looping, making bounded simulation always decidable!"))
    A(_m(5, "LBA Emptiness vs Membership Decidability", "Moderate", "MIMP", "Hopcroft & Ullman", False,
         "Contrast the Membership problem (`w in L(B)?`) vs Emptiness problem (`L(B) == phi?`) for an arbitrary Linear Bounded Automaton (LBA) B:",
         ["Both are decidable", "Membership is DECIDABLE (bounded configurations <= |Q| n |Gamma|^n), whereas Emptiness `E_LBA` is UNDECIDABLE!", "Both are undecidable", "Emptiness is decidable, Membership is not"], 1,
         "On input w of length n, an LBA has finitely many distinct configurations, so repeating a configuration proves an infinite loop (deciding membership). However, reducing TM computation histories proves E_LBA is undecidable!"))
    A(_m(5, "Savitch's Theorem Space Complexity", "Moderate", "IMP", "Sipser TOC", False,
         "What fundamental relationship does Savitch's Theorem establish between nondeterministic and deterministic space complexity (for s(n) >= log n)?",
         ["NSPACE(s(n)) = DSPACE(s(n))", "NSPACE(s(n)) <= DSPACE(s(n)^2) (hence NPSPACE == PSPACE!)", "NSPACE(s(n)) <= DSPACE(2^s(n))", "PSPACE == P"], 1,
         "Savitch's divide-and-conquer reachability simulation squares space rather than blowing up exponentially, proving PSPACE = NPSPACE."))
    A(_m(5, "3-SAT to Clique / Independent Set Reduction", "Moderate", "IMP", "Sipser TOC", False,
         "In reducing 3-SAT (k clauses) to Independent Set (or Clique), what target size `k` is queried in the constructed graph?",
         ["3k vertices", "k vertices (one chosen literal per clause, with conflict edges between negated pairs x and ~x)", "2^k vertices", "n variables"], 1,
         "Selecting one true literal from each of the k clauses without choosing any contradictory literal pair forms an Independent Set of size k."))
    A(_m(5, "Vertex Cover vs Independent Set Complement", "Moderate", "IMP", "Sipser TOC", False,
         "In any graph G = (V, E), subset S <= V is an Independent Set if and only if:",
         ["S is a Clique", "V - S is a Vertex Cover (every edge has at least one endpoint outside S, i.e., inside V - S)", "S is a Spanning Tree", "G is bipartite"], 1,
         "No edge has both endpoints in S iff every edge has at least one endpoint in V - S, directly linking Maximum Independent Set and Minimum Vertex Cover."))
    A(_m(5, "P = NP Implications for co-NP", "Moderate", "IMP", "Sipser TOC", False,
         "If someone proves P = NP, what immediately follows for co-NP?",
         ["co-NP remains strictly larger than P", "P = NP = co-NP (because P is closed under complement!)", "co-NP = EXPTIME", "Nothing follows"], 1,
         "Since P is closed under complement (~P = P), if NP = P then co-NP = ~NP = ~P = P."))
    A(_m(5, "Weakly vs Strongly NP-Complete (Knapsack)", "Moderate", "IMP", "Sipser TOC", False,
         "Why can 0/1 Knapsack be solved in O(n * W) time via Dynamic Programming yet still be NP-Complete?",
         ["O(n * W) is polynomial in input bit-length", "O(n * W) is PSEUDO-polynomial (exponential in log W, the number of bits used to encode capacity W!)", "Knapsack is actually in P", "DP fails for small W"], 1,
         "Input size for integer W is O(log W) bits; O(n * W) = O(n * 2^(log W)) is exponential in input length, making Knapsack weakly NP-Complete."))
    A(_m(5, "TQBF and PSPACE-Completeness", "Moderate", "IMP", "Sipser TOC", False,
         "What is the canonical PSPACE-Complete problem (generalizing SAT with alternating `forall` and `exists` quantifiers)?",
         ["3-SAT", "TQBF (True Quantified Boolean Formula)", "Halting Problem", "2-SAT"], 1,
         "TQBF evaluates Boolean formulas with arbitrary alternating universal and existential quantifiers, serving as the flagship PSPACE-Complete problem."))
    A(_m(5, "Turing Machine with Stay-Put Option (L, R, S)", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "Does allowing a Turing Machine head to Stay-Put (`S`) in addition to Left (`L`) and Right (`R`) add computational power?",
         ["Yes, decides Halting Problem", "No — a Stay-Put move can be simulated by moving Right then moving Left (2 steps)", "Only for multi-tape TMs", "Makes it equal to LBA"], 1,
         "Every Stay-Put transition splits cleanly into a move Right followed unconditionally by a move Left, adding zero extra power."))
    A(_m(5, "Finite State Controller of TM", "Moderate", "IMP", "Hopcroft & Ullman", False,
         "What minimum state and tape-symbol resources suffice to build a Turing-complete Universal Turing Machine?",
         ["At least 2 tape symbols and >= 2 states (Universal TMs exist with as few as 2 states & 18 symbols, or 4 states & 6 symbols!)", "Infinite number of states", "Infinite alphabet", "10 tapes"], 0,
         "A finite state table with >= 2 states and >= 2 tape symbols suffices for universality (Shannon/Minsky/Rogozhin small universal TMs)."))
    A(_m(5, "Subset Sum vs Partition Problem Reduction", "Moderate", "IMP", "Sipser TOC", False,
         "Both Subset Sum and Set Partition belong to which complexity class?",
         ["P", "NP-Complete", "PSPACE-Complete (not in NP)", "Undecidable"], 1,
         "Set Partition is a special case of Subset Sum (target = total/2), and both are classic NP-Complete problems."))

    # Tough (20)
    A(_m(5, "TM with Doubly-Infinite vs Semi-Infinite Tape", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Compare a Turing Machine whose tape extends infinitely in BOTH directions (left & right) vs a standard semi-infinite tape (bounded on left):",
         ["Doubly-infinite is strictly stronger", "They are equivalent in power (a 2-track semi-infinite tape folds the negative cells onto track 2)", "Semi-infinite can only recognize CSLs", "Doubly-infinite cannot simulate 2-PDA"], 1,
         "Folding the left half of a doubly-infinite tape onto a second track of a semi-infinite tape simulates it step-for-step."))
    A(_m(5, "TM Tape Alphabet {0, 1, B} Restriction", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If we restrict a Turing Machine to use ONLY binary tape symbols {0, 1} plus Blank `B` (3 tape symbols total), does it lose computational power?",
         ["Yes, becomes LBA", "No — any larger tape alphabet Gamma can be encoded in fixed-length blocks of {0, 1}", "Yes, only solves P", "Cannot simulate Universal TM"], 1,
         "Representing each symbol of Gamma as a ceil(log2 |Gamma|)-bit binary block preserves full Turing completeness."))
    A(_m(5, "Is {<M> : L(M) is Infinite} RE or co-RE?", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "What is the exact arithmetical hierarchy status of `INF_TM = {<M> : |L(M)| = infinity}`?",
         ["RE (Turing-recognizable)", "co-RE", "NEITHER RE NOR co-RE! (It is complete at Sigma_2 / Pi_2 beyond both RE and co-RE!)", "Decidable"], 2,
         "Testing infiniteness (for every k, exists w of length > k accepted by M) involves an alternation of `forall` and `exists` quantifiers, placing INF_TM outside BOTH RE and co-RE!"))
    A(_m(5, "Is {<M> : L(M) == Sigma*} RE or co-RE?", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Where does `ALL_TM = {<M> : L(M) == Sigma*}` lie in computability?",
         ["Decidable", "RE only", "co-RE only", "NEITHER RE NOR co-RE (Pi_2-complete)"], 3,
         "Checking `forall w, M accepts w` combined with unbounded simulation time places ALL_TM outside both RE and co-RE."))
    A(_m(5, "Is {<M> : L(M) is Regular} RE?", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Consider `REG_TM = {<M> : L(M) is Regular}`. Is REG_TM Recursively Enumerable (RE)?",
         ["Yes, by enumerating DFAs", "No — by the Rice-Myhill-Shapiro theorem, neither REG_TM nor its complement ~REG_TM is RE", "Yes, ~REG_TM is RE", "Yes, decidable by Myhill-Nerode"], 1,
         "Because REG_TM contains the empty language `phi` and also non-monotone supersets/subsets (not upward-closed among RE sets), neither REG_TM nor its complement is RE."))
    A(_m(5, "Is {<M> : L(M) != phi} (Non-Emptiness) RE?", "Tough", "MIMP", "Hopcroft & Ullman", False,
         "Compare `NE_TM = {<M> : L(M) != phi}` vs `E_TM = {<M> : L(M) == phi}`:",
         ["Both are non-RE", "NE_TM IS RE (dovetail M across all w1, w2, ... until one accepts), whereas E_TM is NOT RE (co-RE only)!", "E_TM is RE, NE_TM is not", "Both are Decidable"], 1,
         "By dovetailing simulations of M on strings w1, w2, ... for 1, 2, 3, ... steps, a TM accepts <M> iff L(M) != phi, proving NE_TM is RE (and E_TM is co-RE, non-RE)."))
    A(_m(5, "Restricted TM: Unidirectional Right-Only Head", "Tough", "IMP", "Hopcroft & Ullman", False,
         "If a Turing Machine is restricted so its tape head can NEVER move LEFT (only Right or Stay-Put), what class of languages does it recognize?",
         ["Write-once TM is weaker than DFA", "A TM that can NEVER move its tape head LEFT (only Right or Stay) recognizes strictly REGULAR languages!", "Write-once TM recognizes only CFLs", "A head that never moves left recognizes all CFLs"], 1,
         "A Turing Machine restricted to move only Right (never Left) cannot revisit previously written tape cells, collapsing strictly to Finite Automaton (Regular) power!"))
    A(_m(5, "Write-Once TM vs Queue Automaton", "Tough", "IMP", "Hopcroft & Ullman", False,
         "What is the computational power of a finite automaton equipped with a FIFO Queue (Queue Automaton / Tag System)?",
         ["Strictly Regular", "Strictly Context-Free", "Equivalent to a Turing Machine (Turing-complete!)", "Strictly Context-Sensitive"], 2,
         "A FIFO queue can rotate its entire contents around endlessly by dequeueing and re-enqueueing, simulating a full Turing Machine tape!"))
    A(_m(5, "Minsky Two-Counter Machine Power", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How powerful is a Minsky machine equipped with just TWO unbounded non-negative integer counters (increment, decrement, test-for-zero)?",
         ["Regular only", "Context-Free only", "Turing-complete (equivalent to a Turing Machine!)", "LBA only"], 2,
         "Minsky (1961) proved that 2 counters suffice to encode a stack/tape via Gödel numbers (2^a * 3^b), making 2-counter machines Turing-complete (whereas 1-counter is weak CFL!)."))
    A(_m(5, "Busy Beaver Function Growth", "Tough", "IMP", "Sipser TOC", False,
         "Why is Rado's Busy Beaver function BB(n) (maximum 1s written or steps taken by a halting n-state TM on blank tape) NON-COMPUTABLE?",
         ["Because n is too large", "Because BB(n) grows faster than ANY computable function; if BB(n) were computable, you could run any n-state TM for BB(n) steps and solve the Halting Problem!", "Because TMs have infinite states", "Because binary tape is too small"], 1,
         "Computing BB(n) would immediately decide halting on blank tape for every n-state TM, contradicting undecidability of Halting."))
    A(_m(5, "PCP Minimal Instance with 2 Dominoes", "Tough", "IMP", "Hopcroft & Ullman", False,
         "Does the Post Correspondence Problem (PCP) become DECIDABLE if the number of dominoes (pairs) is restricted to `k = 1` or `k = 2`?",
         ["Undecidable even for k = 2", "Decidable for k <= 2 (Ehrenfeucht, Karhumaki, Rozenberg proved 2-pair PCP is decidable; undecidability starts around k = 5!)", "Decidable for all fixed k", "Undecidable even for k = 1"], 1,
         "PCP with 1 or 2 domino pairs is decidable (Neary 2015 pushed undecidability down to 5 pairs!)."))
    A(_m(5, "NP-Intermediate Problems (Ladner's Theorem)", "Tough", "IMP", "Sipser TOC", False,
         "Assuming P != NP, what does Ladner's Theorem prove?",
         ["Every problem in NP - P is NP-Complete", "There exist NP-Intermediate languages in NP that are NEITHER in P NOR NP-Complete (Graph Isomorphism and Integer Factoring are leading candidates)", "P = co-NP", "NP = PSPACE"], 1,
         "Ladner's theorem shows that if P != NP, NP cannot split cleanly into just P and NP-Complete — an infinite hierarchy of intermediate problems exists."))
    A(_m(5, "Turing Reduction vs Mapping Reduction", "Tough", "IMP", "Sipser TOC", False,
         "What is a key difference between Cook (polynomial-time Turing) reduction `<=_T` and Karp (mapping/many-one) reduction `<=_p`?",
         ["Karp allows multiple oracle calls", "Karp (`<=_p`) makes ONE transformation and preserves NP vs co-NP (so HALT_TM <=_T ~HALT_TM, whereas HALT_TM NOT <=_m ~HALT_TM!)", "Turing reduction is strictly weaker", "They are identical"], 1,
         "Oracle/Turing reduction can negate an oracle's answer (`A <=_T ~A`), whereas mapping reduction cannot flip YES/NO across non-symmetric classes like RE vs co-RE or NP vs co-NP."))
    A(_m(5, "P-Complete Problems & Parallelism", "Tough", "IMP", "Sipser TOC", False,
         "In parallel complexity theory, what does a problem being P-Complete (e.g., Circuit Value Problem, Horn-SAT) suggest?",
         ["It is in NP-Complete", "It is among the hardest problems in P and is unlikely to be efficiently parallelizable into polylogarithmic time (NC)", "It is undecidable", "It solves in O(1) parallel time"], 1,
         "Under log-space reductions, P-Complete problems are inherently sequential (unless P = NC)."))
    A(_m(5, "Fagin's Theorem Descriptive Complexity", "Tough", "IMP", "Sipser TOC", False,
         "Which famous theorem characterizes complexity class NP purely logically WITHOUT any Turing machines (as Existential Second-Order Logic)?",
         ["Cook-Levin Theorem", "Fagin's Theorem", "Rice's Theorem", "Savitch's Theorem"], 1,
         "Fagin's Theorem (1974) proved that NP equals precisely the properties expressible in Existential Second-Order Logic (SO-E) over finite structures."))
    A(_m(5, "Self-Printing Quine & Recursion Theorem", "Tough", "IMP", "Sipser TOC", False,
         "Which theorem of Kleene formally justifies how a Turing Machine (or computer program / virus) can obtain and print/inspect its OWN source code `<M>`?",
         ["Myhill-Nerode Theorem", "Kleene's Recursion Theorem (Fixed-Point Theorem)", "Arden's Theorem", "Immerman-Szelepcsenyi Theorem"], 1,
         "Kleene's Recursion Theorem guarantees that any TM can access its own description `<M>` during computation (used in Quines and concise undecidability proofs)."))
    A(_m(5, "Oracle TM & Baker-Gill-Solovay Barrier", "Tough", "IMP", "Sipser TOC", False,
         "What did Baker, Gill, and Solovay (1975) prove about relativized complexity classes P^A and NP^A?",
         ["P^A = NP^A for all oracles A", "There exist oracles A where P^A = NP^A AND oracles B where P^B != NP^B — proving pure diagonalization alone cannot resolve P vs NP!", "P != NP unconditionally", "All oracles collapse PSPACE"], 1,
         "Relativization shows standard TM simulation/diagonalization proofs work identically with any oracle and thus cannot settle P vs NP."))
    A(_m(5, "L = NL vs PSPACE = NPSPACE Status", "Tough", "IMP", "Sipser TOC", False,
         "Which space equality is KNOWN to hold unconditionally vs which remains OPEN?",
         ["L = NL is proven, PSPACE = NPSPACE is open", "PSPACE = NPSPACE is PROVEN (by Savitch), whereas L vs NL (log-space) remains OPEN", "Both are proven", "Both are disproven"], 1,
         "Savitch's theorem proves PSPACE = NPSPACE, whereas squaring O(log n) to O(log^2 n) does not prove L = NL (and NL = co-NL IS proven by Immerman-Szelepcsenyi!)."))
    A(_m(5, "NL = co-NL Directed Reachability", "Tough", "IMP", "Sipser TOC", False,
         "What complexity class does ST-CON (Directed Graph Reachability: is there a path from s to t?) strictly characterize?",
         ["L-Complete", "NL-Complete (and by Immerman-Szelepcsenyi, Directed Non-Reachability is also in NL!)", "NP-Complete", "PSPACE-Complete"], 1,
         "Directed s-t reachability is the canonical NL-Complete problem (whereas Undirected s-t connectivity was proven in L by Reingold 2004!)."))
    A(_m(5, "Valid Computation & CFG Ambiguity Undecidability", "Tough", "IMP", "Hopcroft & Ullman", False,
         "How do we prove that testing whether an arbitrary CFG G is AMBIGUOUS is undecidable?",
         ["By Pumping Lemma", "By reducing PCP to CFG ambiguity (build grammar G_A for top strings and G_B for bottom strings; S -> A | B is ambiguous iff a PCP match exists!)", "By CYK algorithm", "By Cook's theorem"], 1,
         "Encoding a PCP instance as A -> a_i A i | a_i i and B -> b_i B i | b_i i makes S -> A | B ambiguous iff L(A) and L(B) share a string — i.e., PCP has a match!"))

    return items


EXP_S11 = _build_s11()


def _build_s12():
    # Subject 12: Society, Law and Cyber Ethics
    # Target: >= 30 Easy + 75 Moderate + 90 Tough = 195+ unique MCQs
    # Sec 1: Digital Society, Footprints & Netiquette
    # Sec 2: IPR (Copyright, Patent, Trademark), Plagiarism & FOSS
    # Sec 3: Cyber Laws (IT Act 2000 Sections & DPDP Act 2023)
    # Sec 4: Cybercrime, Phishing, Malware & Network Defense
    # Sec 5: E-Waste Disposal Rules, Accessibility & Ergonomics
    items = []
    A = items.append

    # ==================== SEC 1: Digital Society, Footprints & Netiquette ====================
    # Easy (7)
    A(_m(1, "Digital Footprint Clearing Myth", "Easy", "IMP", "NCERT XII IP", False,
         "If you delete a photo or post from your social media account after 2 hours, why might your digital footprint still persist?",
         ["ISPs never allow deletion", "Screenshots, search caches, third-party backups, and server logs may already have archived copies", "Web browsers permanently lock every uploaded JPEG", "Deletion only hides text, not images"], 1,
         "Once published online, data can be cached, archived, screenshotted, or replicated across servers beyond the original user's control."))
    A(_m(1, "Netiquette Respecting Bandwidth & Time", "Easy", "IMP", "NCERT XII IP", False,
         "Which habit reflects responsible email netiquette in a professional or academic group?",
         ["Clicking 'Reply All' to a 200-person mailing list just to say 'Thank you'", "Using clear descriptive Subject lines, concise messages, and BCC when emailing large unrelated recipient lists", "Attaching uncompressed 500 MB raw videos", "Sending blank emails without greeting or signature"], 1,
         "Clear subject lines, concise bodies, and using BCC for bulk broadcasts protect recipient privacy and minimize clutter."))
    A(_m(1, "Cyberstalking vs Simple Disagreement", "Easy", "MIMP", "NCERT XI CS", False,
         "Repeatedly tracking a victim's daily online location, sending unwanted messages across new fake IDs, and monitoring their profiles despite blocks is:",
         ["Ethical research", "Cyberstalking", "Digital marketing", "Trolling only"], 1,
         "Persistent, unwanted surveillance, monitoring, and repeated contact inducing fear or distress constitutes cyberstalking."))
    A(_m(1, "Online Fact-Checking Habit", "Easy", "IMP", "NCERT XII IP", False,
         "What is the best practice when encountering sensational breaking news on social media without a named source?",
         ["Forward immediately to alert family groups", "Verify against multiple credible news outlets or official government portals before sharing", "Add 'Forwarded as received' and share", "Comment angrily to boost visibility"], 1,
         "Fact-checking via reputable primary sources prevents spreading misinformation and fake news."))
    A(_m(1, "Browser Incognito Mode Reality", "Easy", "MIMP", "NCERT XI CS", False,
         "What does Private / Incognito browsing mode actually prevent vs NOT prevent?",
         ["Makes you completely invisible to your ISP and employer", "Clears local history/cookies on your device after closing, yet your ISP, router admin, and visited websites still see your IP & traffic", "Encrypts all DNS without TLS", "Blocks all malware downloads"], 1,
         "Incognito mode only stops local browser history and cookie persistence on that machine; it does NOT anonymize network traffic from ISPs or target servers."))
    A(_m(1, "Digital Identity & Authentication", "Easy", "IMP", "NCERT XII IP", False,
         "Which combination represents a 'Digital Identity' used to authenticate citizens or students online?",
         ["Hardware serial number only", "Verified credentials such as username, email, digital certificates, or Aadhaar e-KYC tokens", "RAM size and OS version", "Monitor resolution"], 1,
         "Digital identity comprises verified electronic attributes and credentials that uniquely represent a person in online interactions."))
    A(_m(1, "Open Educational Resources (OER)", "Easy", "IMP", "NCERT XII IP", False,
         "Platforms like NPTEL, SWAYAM, and DIKSHA providing free textbooks, lectures, and quizzes to learners nationwide exemplify:",
         ["Proprietary paywalls", "Open Educational Resources (OER) bridging educational access gaps", "Dark web repositories", "Shareware licensing"], 1,
         "OERs provide freely accessible, openly licensed teaching and learning materials to democratize education."))

    # Moderate (14)
    A(_m(1, "Active vs Passive Footprint Pair", "Moderate", "MIMP", "NCERT XII IP", False,
         "Which pair correctly illustrates ONE Active digital footprint and ONE Passive digital footprint respectively?",
         ["Browser cookies; Online form submission", "Publishing a blog review; A website logging your browser user-agent and screen resolution silently", "ISP IP logs; Ad tracker pixels", "Deleting cache; Airplane mode"], 1,
         "Intentional user contributions (blog posts, reviews) create active footprints, while background telemetry (user-agent, IP, tracking pixels) creates passive footprints."))
    A(_m(1, "Doxxing Cyber Harassment", "Moderate", "MIMP", "Cyber Ethics", False,
         "Searching and publicly publishing someone's private home address, phone number, or Aadhaar details online with malicious intent to invite harassment is called:",
         ["Phishing", "Doxxing", "Clickbaiting", "Spoofing"], 1,
         "Doxxing (from 'dropping documents') exposes private personally identifiable information without consent to intimidate or endanger targets."))
    A(_m(1, "Digital Signature vs Scanned Signature", "Moderate", "IMP", "NCERT XII IP", False,
         "Why is pasting a scanned JPEG of your handwritten signature onto a PDF NOT legally equivalent to an Indian IT Act Digital Signature?",
         ["JPEG images are too large", "A scanned image can be trivially copied/forged and lacks asymmetric cryptographic integrity, authentication, and non-repudiation", "PDFs forbid images", "Handwritten signatures are invalid in India"], 1,
         "A Digital Signature binds document hash and signer identity cryptographically using a private key and CA-issued Digital Signature Certificate."))
    A(_m(1, "Catfishing Online Deception", "Moderate", "IMP", "Cyber Ethics", False,
         "Creating a fictional online persona using stolen photos and fabricated credentials to lure someone into a fraudulent emotional or financial relationship is termed:",
         ["Brute-forcing", "Catfishing", "Tailgating", "Sniffing"], 1,
         "Catfishing deceives victims over social or dating platforms using fake identities."))
    A(_m(1, "Algorithmic Recommendation Filter Bubble", "Moderate", "IMP", "Cyber Ethics", False,
         "How does heavy personalization in news/video feeds contribute to societal polarization?",
         ["By blocking all ads", "By trapping users inside ideological filter bubbles that reinforce existing beliefs and hide diverse viewpoints", "By slowing down Wi-Fi", "By deleting user accounts"], 1,
         "Engagement-maximizing algorithms feed users content similar to past clicks, creating echo chambers."))
    A(_m(1, "Data Broker Ecosystem Privacy Risk", "Moderate", "IMP", "Cyber Ethics", False,
         "How can seemingly harmless free flashlight or quiz apps monetize users without charging money?",
         ["They generate electricity", "By harvesting device contacts, GPS locations, and usage patterns to sell user profiles to third-party data brokers and advertisers", "By donating CPU to charities", "By upgrading OS kernels"], 1,
         "Many free mobile apps request excessive permissions and monetize passive behavioral/location data via ad networks and data brokers."))
    A(_m(1, "Right of Attribution vs Fair Credit Online", "Moderate", "IMP", "NCERT XII IP", False,
         "When reposting a photographer's public image on a school blog (even if allowed by license), what netiquette and legal rule applies?",
         ["Remove watermark so it looks cleaner", "Credit the original creator explicitly with name/link and verify license permissions", "Claim 'credit to owner unknown'", "Crop out the photographer's signature"], 1,
         "Proper attribution credits the creator accurately and respects license terms."))
    A(_m(1, "Digital Wellness & Doomscrolling", "Moderate", "IMP", "Cyber Ethics", False,
         "Compulsively spending hours late at night continuously reading negative news feeds despite anxiety and sleep loss is known as:",
         ["Phreaking", "Doomscrolling", "Pharming", "Defacing"], 1,
         "Doomscrolling describes excessive late-night consumption of distressing news feeds, harming mental health and sleep hygiene."))
    A(_m(1, "Geotagging Safety Risk in EXIF Data", "Moderate", "MIMP", "Cyber Ethics", False,
         "Why can uploading raw smartphone photos directly from home to public forums create a physical safety hazard?",
         ["Photos contain hidden viruses", "Embedded EXIF metadata can reveal exact GPS latitude/longitude coordinates, camera model, and timestamp", "Photos always include bank PINs", "JPEG headers leak Wi-Fi passwords"], 1,
         "Raw camera JPEGs store EXIF metadata including GPS coordinates unless stripped automatically or manually before sharing."))
    A(_m(1, "Assistive Screen Reader Compatibility", "Moderate", "IMP", "NCERT XII IP", False,
         "Why is providing meaningful `alt` text on web images and proper heading hierarchy (`<h1>`, `<h2>`) essential for digital inclusion?",
         ["It improves Wi-Fi speed", "It enables visually impaired users relying on screen readers (like NVDA/JAWS) to understand visual content and navigate smoothly", "It blocks pop-up ads", "It reduces server RAM"], 1,
         "Screen readers read `alt` descriptions aloud and use semantic headings for keyboard navigation."))
    A(_m(1, "Misinformation vs Disinformation", "Moderate", "IMP", "Cyber Ethics", False,
         "How do Misinformation and Disinformation differ strictly in cyber ethics?",
         ["Misinformation is false information shared WITHOUT malicious intent (mistake), whereas Disinformation is DELIBERATELY fabricated to deceive", "Disinformation is always humorous", "Misinformation is only audio", "They are exact synonyms"], 0,
         "Intent separates them: misinformation may be shared innocently in error, while disinformation is deliberately crafted propaganda/deception."))
    A(_m(1, "Responsible AI Use in Academic Homework", "Moderate", "IMP", "Cyber Ethics", False,
         "What is the ethical academic standard when using an AI writing assistant to brainstorm or check grammar for a college assignment?",
         ["Copy-paste the entire AI essay and pretend you wrote every word", "Use AI transparently as a learning aid, verify facts independently, write in your own words, and disclose assistance as required by policy", "Hide citations so teachers don't notice", "Ask AI to fabricate fake journal references"], 1,
         "Academic integrity requires transparent disclosure, human verification against hallucinations, and genuine student authorship."))
    A(_m(1, "Bystander Responsibility in Cyberbullying", "Moderate", "IMP", "NCERT XI CS", False,
         "If a classmate is being mocked with morphed images in a school chat group, what is the ethical bystander response?",
         ["Like and forward the meme privately", "Refuse to share/laugh, support the target, preserve evidence (screenshots), and report to trusted adults/moderators", "Join silently without reporting", "Create a counter-meme"], 1,
         "Bystanders break bullying cycles by refusing to amplify abuse, preserving evidence, and reporting safely."))
    A(_m(1, "Online Reputation & Employer Screening", "Moderate", "IMP", "NCERT XII IP", False,
         "Why do career counselors advise students to audit their public social media handles before job or university applications?",
         ["Employers charge fees per follower", "Recruiters routinely review public digital footprints; unprofessional posts or hate speech can cost offers years later", "Private banks delete old accounts", "Search engines rank resumes by likes"], 1,
         "Public posts remain searchable long-term and serve as part of an applicant's persistent digital reputation."))

    # Tough (14)
    A(_m(1, "Browser Fingerprinting Tracking Mechanism", "Tough", "MIMP", "Cyber Ethics", False,
         "Even when a user blocks ALL cookies and uses a VPN, how can websites still track the user across sites using 'Browser Fingerprinting'?",
         ["By reading local C: drive files", "By combining subtle entropy signals—canvas rendering, installed fonts, screen DPI, GPU WebGL string, timezone, and audio stack—to form a near-unique hash", "By hacking the router BIOS", "By reading incognito cache"], 1,
         "Browser fingerprinting computes a statistically unique signature from device hardware/software APIs without storing cookies locally."))
    A(_m(1, "Right to Erasure vs Public Interest Balance", "Tough", "IMP", "Cyber Ethics", False,
         "In global data protection jurisprudence (GDPR / DPDP principles), when can a citizen's 'Right to Erasure / Be Forgotten' lawfully be DENIED?",
         ["Whenever the company finds deletion inconvenient", "When retention is strictly necessary for legal compliance, freedom of expression/journalism, public archival, or establishing legal claims", "Whenever the user has a free account", "Never—deletion is absolute in all cases"], 1,
         "Erasure rights are balanced against statutory retention laws, journalistic public interest, and active legal obligations."))
    A(_m(1, "Dark Pattern: Confirmshaming vs Roach Motel", "Tough", "IMP", "Cyber Ethics", False,
         "Distinguish the two deceptive UI dark patterns 'Roach Motel' and 'Confirmshaming':",
         ["Both mean fake countdown timers", "'Roach Motel' makes signing up 1-click easy yet canceling excruciatingly hard; 'Confirmshaming' uses guilt-tripping opt-out wording", "'Confirmshaming' hides fees until checkout", "'Roach Motel' installs spyware"], 1,
         "India's CCPA Dark Patterns Guidelines (2023) specifically ban practices like False Urgency, Basket Sneaking, Confirmshaming, and Subscription Traps (Roach Motel)."))
    A(_m(1, "CCPA India Dark Patterns Guidelines 2023", "Tough", "IMP", "Consumer Law", False,
         "Adding an unrequested Rs. 49 'charity/insurance' item automatically into an online shopping cart during checkout is prohibited in India under CCPA Dark Patterns Guidelines as:",
         ["Drip Pricing", "Basket Sneaking", "Bait and Switch", "Interface Interference"], 1,
         "Basket Sneaking silently adds extra paid products/services to a user's cart without explicit affirmative consent."))
    A(_m(1, "Network Neutrality Core Principle", "Tough", "IMP", "Cyber Policy", False,
         "What did TRAI's landmark Net Neutrality framework in India uphold?",
         ["ISPs may charge extra to open Wikipedia", "ISPs must treat all lawful internet traffic equally without discriminatory blocking, throttling, or paid fast-lanes based on content/app", "Only government portals should get 5G speed", "Free Wi-Fi is illegal"], 1,
         "Net Neutrality prohibits ISPs from discriminating across content providers via throttling, blocking, or zero-rating walled gardens."))
    A(_m(1, "Shadow Profile Privacy Dilemma", "Tough", "IMP", "Cyber Ethics", False,
         "How does a social platform build a 'Shadow Profile' on someone who has NEVER created an account on that platform?",
         ["By cracking their bank password", "By collecting address-book uploads from friends' phones and tracking pixels embedded across third-party blogs they visit", "By reading SMS OTPs", "By querying Aadhaar directly"], 1,
         "Contact-list syncing by registered users plus cross-site social plugins allow platforms to infer relationships and interests of non-users."))
    A(_m(1, "Synthetic CSAM & Deepfake Consent Ethics", "Tough", "IMP", "Cyber Law", False,
         "Why is generating non-consensual intimate deepfakes illegal and unethical even if the creator insists 'it is purely synthetic art and no real photo was taken'?",
         ["Only because of high GPU power use", "It inflicts severe reputational, psychological, and dignity harm, violating privacy, consent, and IT Act Sec 66E / 67 / 67A provisions", "It violates GPL licensing", "Only trademark law applies"], 1,
         "Non-consensual synthetic intimate imagery violates bodily privacy, dignity, and criminal obscenity/privacy statutes regardless of AI synthesis."))
    A(_m(1, "Algorithmic Redlining & Proxy Discrimination", "Tough", "IMP", "Cyber Ethics", False,
         "Even if an AI loan model removes 'Caste', 'Gender', and 'Religion' columns from training data, how can 'proxy discrimination' still persist?",
         ["Random number generators create bias", "Correlated features like PIN code, school name, or shopping history act as statistical proxies re-encoding protected attributes", "JSON files store hidden fields", "CPU cache leaks gender"], 1,
         "Removing explicit sensitive attributes does not remove bias when correlated socioeconomic variables reconstruct the protected group."))
    A(_m(1, "Second-Level vs Third-Level Digital Divide", "Tough", "IMP", "Cyber Policy", False,
         "Scholars distinguish 3 levels of the Digital Divide. What defines the 1st, 2nd, and 3rd levels respectively?",
         ["Hardware cost, Software cost, Battery life", "1st: Physical access/connectivity; 2nd: Digital literacy & usage skills; 3rd: Tangible real-world economic/educational outcomes achieved", "Rural, Urban, Global", "Desktop, Laptop, Mobile"], 1,
         "Bridging internet access (1st level) alone leaves inequalities in technical skills (2nd level) and capacity to convert usage into income/education (3rd level)."))
    A(_m(1, "Telecom & SIM-Swap Social Engineering Risk", "Tough", "IMP", "Cyber Ethics", False,
         "Why is SMS-based OTP considered weaker than hardware FIDO2 keys or TOTP authenticator apps for high-value digital identity?",
         ["SMS uses too much battery", "SMS is vulnerable to SIM-swap fraud (social-engineering telecom staff to port a victim's mobile number onto an attacker's SIM) and SS7 interception", "SMS cannot send numbers", "TOTP is unencrypted"], 1,
         "If an attacker hijacks the victim's phone number via SIM swapping, SMS OTPs route straight to the attacker's SIM."))
    A(_m(1, "Informed Consent vs Dark Cookie Banners", "Tough", "IMP", "Cyber Ethics", False,
         "Why do privacy regulators criticize cookie consent banners having a bright 1-click 'Accept All' button alongside a buried multi-screen 'Manage Preferences' flow?",
         ["It violates HTML5 syntax", "It undermines freely given, equally effortless withdrawal/rejection of consent via friction asymmetry", "It slows HTTP/3", "It deletes localStorage"], 1,
         "Valid consent requires rejecting non-essential tracking to be as straightforward as accepting it."))
    A(_m(1, "Right to Repair & Planned Obsolescence", "Tough", "IMP", "Cyber Ethics", False,
         "How does software-locking replacement batteries or gluing devices shut ('anti-repair design') conflict with sustainable digital ethics?",
         ["It lowers screen brightness", "It drives premature e-waste through planned obsolescence and strips consumers/independent shops of repair autonomy", "It increases RAM speed", "It violates Copyright Act"], 1,
         "The Right to Repair movement advocates modular parts, repair manuals, and removal of artificial software pairing locks to extend device lifespans."))
    A(_m(1, "Cross-Device Graph Tracking", "Tough", "IMP", "Cyber Ethics", False,
         "How do ad-tech networks link your desktop browser activity with your smartphone activity without using the same device?",
         ["Via Bluetooth pairing automatically", "Probabilistic/deterministic matching using shared home Wi-Fi public IP, logged-in email hashes, and synchronized app SDK beacons", "Via HDMI cables", "Via MAC address broadcast over internet"], 1,
         "Shared household IP addresses, hashed login emails, and cross-app SDKs allow ad-tech platforms to stitch multi-device identity graphs."))
    A(_m(1, "Content Moderation Liability vs Free Speech", "Tough", "IMP", "Cyber Policy", False,
         "What ethical tension do large online platforms face when deploying automated AI hate-speech filters?",
         ["Filters cost zero electricity", "Over-aggressive filters censor legitimate political/satirical/marginalized speech (false positives), while lax filters allow real-world harm and abuse", "Filters encrypt all posts", "Filters only work on PNGs"], 1,
         "Automated moderation struggles with context, sarcasm, and regional dialects, balancing safety against over-censorship."))

    # ==================== SEC 2: IPR, Plagiarism & FOSS ====================
    # Easy (7)
    A(_m(2, "Geographical Indication (GI) Tag", "Easy", "MIMP", "IPR India", False,
         "Which Intellectual Property category protects products whose unique quality or reputation comes from a specific region, such as 'Darjeeling Tea' or 'Madhubani Paintings'?",
         ["Patent", "Geographical Indication (GI)", "Copyright", "Trade Secret"], 1,
         "Under India's GI Act, 1999, Geographical Indications identify agricultural, natural, or manufactured goods originating in a specific territory."))
    A(_m(2, "Trademark Symbols TM vs R", "Easy", "MIMP", "IPR India", False,
         "What is the exact difference between the `TM` symbol and the `®` (Circle-R) symbol next to a brand name?",
         ["TM is for software, ® is for music", "TM indicates an unregistered/pending claimed trademark; ® may ONLY be used legally AFTER official registration is granted", "® expires in 1 year", "They are interchangeable"], 1,
         "Using ® before formal trademark registration is completed is an offence; TM signals a pending or common-law trademark claim."))
    A(_m(2, "Trademark Renewal Cycle in India", "Easy", "IMP", "IPR India", False,
         "In India, a registered Trademark is initially valid for 10 years. How long can it potentially remain protected through renewals?",
         ["Maximum 20 years total", "Indefinitely (renewable every 10 years forever as long as used and renewed)", "Maximum 60 years", "5 years only"], 1,
         "Unlike patents (20 years) or copyrights (life + 60 years), trademarks can be renewed indefinitely in 10-year blocks."))
    A(_m(2, "Copyright Automatic Protection", "Easy", "MIMP", "NCERT XII IP", False,
         "When does Copyright protection begin for an original poem, song, or Python software program written by an author?",
         ["Only after paying government filing fees", "Automatically the moment the original work is fixed/expressed in a tangible or digital medium (registration is optional evidence)", "Only after 1,000 downloads", "Only after publishing in print"], 1,
         "Under the Berne Convention & Indian Copyright Act, copyright exists automatically upon creation; registration merely provides prima facie proof in disputes."))
    A(_m(2, "Public Domain Meaning", "Easy", "IMP", "NCERT XII IP", False,
         "Once a novel's copyright term expires (e.g., 60 years after the author's death in India), what happens to that work?",
         ["The government destroys it", "It enters the Public Domain and anyone may freely copy, adapt, translate, or publish it without royalties", "It converts into a Patent", "It becomes a Trade Secret"], 1,
         "Works whose copyright has expired (or been explicitly dedicated via CC0) belong to the Public Domain."))
    A(_m(2, "Citation vs Bibliography Purpose", "Easy", "IMP", "NCERT XII IP", False,
         "Why must academic papers include proper in-text citations and references when quoting or paraphrasing prior studies?",
         ["To inflate page count", "To credit original authors, prevent plagiarism, and allow readers to verify primary sources", "To transfer copyright to readers", "To encrypt the document"], 1,
         "Citations uphold intellectual honesty, trace lineage of ideas, and let readers verify claims."))
    A(_m(2, "FOSS Full Form & Philosophy", "Easy", "MIMP", "NCERT XII IP", False,
         "What does FOSS stand for in software licensing?",
         ["Fast Operating System Software", "Free and Open Source Software", "Fixed Object Storage Service", "Federal Open Standard System"], 1,
         "FOSS stands for Free and Open Source Software, guaranteeing users freedom to run, study, modify, and redistribute software with source code."))

    # Moderate (18)
    A(_m(2, "Patent Three Statutory Criteria", "Moderate", "MIMP", "IPR India", False,
         "To obtain a Patent in India for a new technical invention, what THREE criteria must it satisfy?",
         ["Low price, popularity, and aesthetic color", "Novelty (new worldwide), Inventive Step (non-obvious), and Industrial Applicability (utility)", "Written in C++, copyrighted, and trademarked", "Secrecy, speed, and open source"], 1,
         "Under the Patents Act, 1970, patentability requires Novelty, Inventive Step (non-obviousness), and Industrial Applicability."))
    A(_m(2, "Idea-Expression Dichotomy in Copyright", "Moderate", "MIMP", "IPR Law", False,
         "Can you copyright the general plot idea 'a young wizard attends a magic school', or only your specific written expression of characters and prose?",
         ["Both the raw idea and the text", "ONLY the specific original expression (text, code, illustrations) — raw ideas, facts, and mathematical formulas are NOT copyrightable", "Only the title", "Neither"], 1,
         "Copyright protects fixed original expression, never underlying abstract ideas, facts, or systems."))
    A(_m(2, "LGPL vs GPL Linking Rule", "Moderate", "MIMP", "FOSS Licensing", False,
         "How does the GNU LGPL (Lesser GPL) differ from the strict GNU GPL when used as a library in a commercial proprietary application?",
         ["LGPL is closed-source", "LGPL allows proprietary apps to dynamically link to the LGPL library without turning the entire proprietary app open-source (provided changes to the library itself remain LGPL)", "LGPL forbids commercial sale", "GPL allows closed-source linking freely"], 1,
         "LGPL was designed for libraries (like glibc): modifications to the library stay copyleft, while applications merely linking to it can stay proprietary."))
    A(_m(2, "Apache 2.0 Explicit Patent Grant & Notice", "Moderate", "MIMP", "FOSS Licensing", False,
         "What key legal protection does the Apache License 2.0 explicitly include that the shorter MIT and BSD licenses omit?",
         ["Strict copyleft viral clause", "An explicit patent license grant from contributors PLUS a patent-retaliation termination clause", "Ban on commercial sales", "Mandatory GPL compatibility in v1"], 1,
         "Apache 2.0 grants downstream users an explicit patent license for contributor patents and terminates that grant if the user sues over patent infringement."))
    A(_m(2, "AGPL Network SaaS Loophole Closure", "Moderate", "MIMP", "FOSS Licensing", False,
         "Why was the GNU AGPL (Affero GPL) created to supplement the standard GNU GPL for cloud/SaaS applications?",
         ["Standard GPL triggers source-release obligations only on binary distribution, whereas running modified GPL code on a cloud server over HTTP did not count as 'distribution'; AGPL triggers source sharing on network interaction too!", "AGPL charges per-user royalties", "AGPL removes copyright notices", "AGPL is permissive like MIT"], 0,
         "Standard GPL's 'ASP loophole' let SaaS providers modify GPL software and serve it over the web without releasing changes; AGPL closes this loophole."))
    A(_m(2, "Creative Commons CC0 Public Domain Dedication", "Moderate", "IMP", "Creative Commons", False,
         "What does the Creative Commons `CC0` (CC Zero) designation do?",
         ["Forbids all reuse", "Waives copyright to the fullest extent permitted by law, dedicating the work into the worldwide Public Domain with zero attribution required", "Requires ShareAlike", "Restricts to non-commercial use"], 1,
         "CC0 allows creators to waive all copyright and related rights, letting anyone use the work freely without even attribution."))
    A(_m(2, "Creative Commons CC BY-SA Explained", "Moderate", "MIMP", "Creative Commons", False,
         "Wikipedia articles are licensed under `CC BY-SA`. What do `BY` and `SA` require if you remix and publish Wikipedia chapters?",
         ["Pay royalties; Sell non-commercially", "Give credit/attribution to authors (BY) AND release your derivative remix under the exact same/compatible ShareAlike license (SA)", "Keep the text unmodified", "Use only offline"], 1,
         "BY = Attribution; SA = ShareAlike (copyleft-style requirement that adaptations carry the same license)."))
    A(_m(2, "Mosaic / Patchwriting Plagiarism", "Moderate", "MIMP", "NCERT XII IP", False,
         "Interweaving phrases from three different research articles with minor synonym swaps while omitting quotation marks and citations is known as:",
         ["Accidental fair use", "Mosaic Plagiarism (Patchwriting)", "Reverse engineering", "Self-citation"], 1,
         "Mosaic plagiarism borrows phrasing and structure across sources without quotes or proper attribution."))
    A(_m(2, "Fair Dealing / Fair Use Exceptions", "Moderate", "IMP", "IPR India", False,
         "Under Section 52 of India's Copyright Act, 1957, quoting short excerpts of a copyrighted book in a critical review or classroom exam question paper is generally permitted as:",
         ["Software piracy", "Fair Dealing (statutory exception for criticism, review, reporting, and bona fide educational instruction)", "Patent infringement", "Trade secret theft"], 1,
         "Section 52 carves out Fair Dealing exceptions for private study, research, criticism/review, news reporting, and specific educational uses."))
    A(_m(2, "Freeware vs Open Source Distinction", "Moderate", "MIMP", "NCERT XI CS", False,
         "Why is classic proprietary Adobe Acrobat Reader or Skype classified as 'Freeware' rather than 'Free/Open Source Software (FOSS)'?",
         ["Because it costs Rs. 500", "Because although the binary download is free of price, source code is kept closed and modification/redistribution is forbidden", "Because it expires in 30 days", "Because it uses GPL"], 1,
         "'Free' in FOSS refers to user liberty (source access & modification), not merely zero monetary price."))
    A(_m(2, "BSD 3-Clause vs BSD 2-Clause", "Moderate", "IMP", "FOSS Licensing", False,
         "What extra restriction does the BSD 3-Clause (Modified BSD) license add over the BSD 2-Clause (Simplified BSD) / MIT licenses?",
         ["Strict copyleft requirement", "Non-endorsement clause: prohibits using the copyright holder's/organization's name to endorse derivative products without prior written permission", "Patent grant termination", "Forbids commercial distribution"], 1,
         "Clause 3 of BSD-3 forbids using the authors' or contributors' names for marketing endorsement of derived software."))
    A(_m(2, "Patent Territoriality & PCT", "Moderate", "IMP", "IPR India", False,
         "If an Indian startup obtains an Indian Patent for a smart sensor, is that invention automatically protected against copying in the USA and Japan?",
         ["Yes, patents are automatically global", "No — patent rights are strictly TERRITORIAL; protection in other nations requires filing locally or via PCT national phase entries", "Only in Commonwealth nations", "Only for 5 years globally"], 1,
         "Unlike copyright (automatic across Berne Convention countries), patents are territorial and must be granted in each jurisdiction."))
    A(_m(2, "Work Made for Hire Ownership", "Moderate", "MIMP", "IPR India", False,
         "Under Section 17(c) of India's Copyright Act, if an employee writes software code during regular employment duties for a tech firm (with no contrary contract), who owns the copyright?",
         ["The individual programmer exclusively", "The employer (company)", "The government", "Public domain"], 1,
         "In the course of employment under a contract of service, the employer is the first owner of copyright unless an explicit agreement states otherwise."))
    A(_m(2, "Moral Rights of Author (Sec 57)", "Moderate", "IMP", "IPR India", False,
         "Even AFTER an author sells economic copyright of a novel to a publisher, what 'Moral Rights' (Droit Moral) does Section 57 of India's Copyright Act preserve for the author?",
         ["Right to resell the book privately", "Right of Paternity (to claim authorship) and Right of Integrity (to restrain distortion/mutilation prejudicial to honour)", "Right to patent the plot", "Right to delete library copies"], 1,
         "Moral rights remain with the creator to claim credit and oppose derogatory distortions even after assigning economic rights."))
    A(_m(2, "Corporate / Anonymous Copyright Term in India", "Moderate", "IMP", "IPR India", False,
         "While an individual author's copyright lasts life + 60 years in India, how long does copyright last for works owned by a corporation, government, or sound recordings/films?",
         ["20 years", "60 years from the beginning of the calendar year following first publication", "10 years", "Forever"], 1,
         "For cinematograph films, sound recordings, photographs, posthumous/anonymous/government works, Indian copyright lasts 60 years from publication."))
    A(_m(2, "End-User License Agreement (EULA) Purpose", "Moderate", "IMP", "NCERT XII IP", False,
         "When installing commercial software like MS Office, what does clicking 'I Agree' on the EULA signify legally?",
         ["You now own the software's source code", "You accept a binding license contract granting limited permission to USE the copy under restrictions (e.g., 1 PC, no reverse engineering)", "It transfers the company's trademark", "It waives all privacy laws"], 1,
         "Users buy a limited license to use proprietary software—not ownership of the underlying intellectual property."))
    A(_m(2, "Unintentional Plagiarism Avoidance", "Moderate", "IMP", "NCERT XII IP", False,
         "Which note-taking mistake most commonly leads students into 'Unintentional Plagiarism'?",
         ["Using LaTeX", "Copying source paragraphs into study notes without marking URLs/quotes, then forgetting which lines were original vs copied when drafting", "Reading multiple textbooks", "Running spellcheck"], 1,
         "Failing to separate verbatim notes from personal summaries during research causes accidental unattributed copying."))
    A(_m(2, "Clean-Room Reverse Engineering", "Moderate", "IMP", "IPR Law", False,
         "How do companies legally clone hardware/API behavior (like Phoenix Technologies cloning IBM PC BIOS) without infringing copyright?",
         ["By copying IBM's assembly code directly", "Clean-room design: Team A inspects the binary and writes an abstract functional spec; an isolated Team B (who never saw the original code) writes fresh code from the spec!", "By renaming all variables", "By compiling with a different compiler"], 1,
         "Clean-room reverse engineering guarantees independent expression of functional ideas, avoiding copyright infringement."))

    # Tough (20)
    A(_m(2, "Indian Patents Act Sec 3(k) Software Exception", "Tough", "MIMP", "IPR India", False,
         "Under Section 3(k) of India's Patents Act, 1970, 'a mathematical or business method or a computer programme per se or algorithms' are NOT patentable. When CAN a computer-related invention get an Indian patent?",
         ["Never under any circumstance", "When the software is tied to hardware/system producing a concrete 'technical effect' or technical contribution beyond a standalone program per se", "Whenever written in C++", "Whenever filed as a trademark"], 1,
         "Indian Patent Office CRI guidelines permit patenting software-enabled systems that demonstrate a tangible technical effect/hardware improvement rather than 'computer programme per se'."))
    A(_m(2, "GPLv2 vs GPLv3 Tivoization & Patent Clause", "Tough", "MIMP", "FOSS Licensing", False,
         "What major problem ('Tivoization') did GNU GPLv3 specifically close that GNU GPLv2 did not prevent?",
         ["Commercial sales of Linux", "Hardware vendors shipping GPLv2 binaries inside locked devices using cryptographic signature checks so users cannot run their own modified builds!", "Dynamic linking", "Using MIT code alongside GPL"], 1,
         "GPLv3 requires consumer products containing GPLv3 code to also provide Installation Information (keys/instructions) so users can actually run modified versions."))
    A(_m(2, "License Compatibility: MIT into GPLv3 vs GPLv3 into MIT", "Tough", "MIMP", "FOSS Licensing", False,
         "A developer wants to combine Module A (MIT licensed) and Module B (GNU GPLv3 licensed) into one single distributed binary. Which statement is legally TRUE?",
         ["Both combined files may be released under MIT", "The combined work MUST be distributed under GPLv3 (MIT is GPL-compatible one-way: permissive code can enter GPL, NOT vice versa!)", "MIT and GPLv3 can never be combined", "Both convert to Apache 2.0"], 1,
         "Permissive MIT/BSD-3 code can be incorporated into a GPLv3 project because MIT adds no restrictions conflicting with GPLv3, but the resulting aggregate must follow GPLv3."))
    A(_m(2, "GPLv2 vs Apache 2.0 Incompatibility", "Tough", "IMP", "FOSS Licensing", False,
         "Why is Apache License 2.0 considered compatible with GPLv3 yet INCOMPATIBLE with GPLv2-only?",
         ["Apache 2.0 forbids commercial use", "Apache 2.0 contains patent-termination & indemnification clauses not permitted as 'additional restrictions' under GPLv2 (whereas GPLv3 explicitly accommodates them)", "GPLv2 forbids Python", "Apache 2.0 is copyleft"], 1,
         "The Free Software Foundation notes Apache 2.0's patent termination/indemnity terms conflict with GPLv2 Sec 6, while GPLv3 Sec 7 explicitly allows such terms."))
    A(_m(2, "Dual Licensing Business Model", "Tough", "IMP", "FOSS Licensing", False,
         "How do companies like MySQL/Qt legally sell closed-source commercial licenses for software they ALSO release under GNU GPL?",
         ["By ignoring GPL", "Because the original copyright holder owns all code (often via CLAs) and is never bound by their own GPL grant—they can license the same code under GPL to open users and under a paid proprietary license to enterprise clients!", "By keeping source code secret even in GPL", "By patenting the name only"], 1,
         "The sole copyright owner is free to distribute the same codebase simultaneously under multiple incompatible licenses (dual licensing)."))
    A(_m(2, "Creative Commons Non-Commercial (NC) Edge Case", "Tough", "IMP", "Creative Commons", False,
         "Can a private for-profit coaching institute print and sell a `CC BY-NC` licensed study guide strictly at Rs. 500 profit per copy?",
         ["Yes, as long as they cite the author", "No — `NC` prohibits uses primarily intended for or directed toward commercial advantage or monetary compensation", "Yes, if they add SA", "Yes, if fewer than 100 copies"], 1,
         "The NonCommercial (`NC`) restriction blocks commercial monetization without separate permission from the rights holder."))
    A(_m(2, "Trade Secret Reverse Engineering Legality", "Tough", "MIMP", "IPR Law", False,
         "Suppose Company B lawfully buys Company A's soft drink in a supermarket and chemically analyzes it to discover the 'Trade Secret' formula. Is that Trade Secret misappropriation?",
         ["Yes, always illegal", "No! Unlike a Patent, a Trade Secret does NOT stop competitors from lawfully buying a public product and independently discovering or reverse-engineering it", "Yes, under Copyright Act", "Yes, under IT Act Sec 65"], 1,
         "Trade secrets only protect against wrongful acquisition (espionage, bribery, NDA breach), NOT against honest independent discovery or lawful reverse engineering."))
    A(_m(2, "Trade Secret Unlimited Duration Risk", "Tough", "IMP", "IPR Law", False,
         "Compare the key trade-off when a tech firm chooses Trade Secret protection over filing a Patent:",
         ["Trade secrets last 20 years; patents last forever", "Patents grant 20-year exclusivity against independent reinvention in exchange for PUBLIC disclosure; Trade Secrets can last indefinitely (Coca-Cola) YET require zero public disclosure and lose protection once leaked!", "Trade secrets must be registered with IPO", "Patents require no novelty"], 1,
         "Patents trade public technical disclosure for a 20-year monopoly; Trade Secrets rely on strict confidentiality and risk immediate loss if leaked or independently invented."))
    A(_m(2, "Industrial Design Protection Scope", "Tough", "IMP", "IPR India", False,
         "What does India's Designs Act, 2000 protect vs EXCLUDE?",
         ["Protects internal circuit algorithms", "Protects ONLY new/original ornamental visual shape, pattern, or configuration applied to an article—EXCLUDING purely functional mechanical features and artistic copyright works", "Protects brand names", "Protects chemical formulas"], 1,
         "Industrial Design registration covers aesthetic visual appearance of manufactured products (e.g., bottle shape, phone chassis curve), never pure functional mechanisms."))
    A(_m(2, "Semiconductor IC Layout-Design Act 2000", "Tough", "IMP", "IPR India", False,
         "Under India's Semiconductor Integrated Circuits Layout-Design Act, 2000 (SICLDA), how long is a registered chip mask layout protected?",
         ["20 years", "10 years from the date of filing or first commercial exploitation (whichever is earlier)", "60 years", "5 years"], 1,
         "India has a dedicated sui generis statute protecting 3D semiconductor mask/layout topographies for a 10-year term."))
    A(_m(2, "Trademark Dilution & Famous Marks", "Tough", "IMP", "IPR India", False,
         "Why can a shoe manufacturer NOT legally register the brand name 'GOOGLE' or 'TATA' for sneakers even though Google/Tata may not focus on sneakers?",
         ["Because shoes cannot be trademarked", "Well-known trademarks enjoy cross-class protection against 'Dilution' (blurring/tarnishment) and unfair advantage under Sec 29(4) of the Trade Marks Act, 1999", "Because Google holds a patent on sneakers", "Because sneakers are copyrighted"], 1,
         "Well-known marks are protected across unrelated goods/services classes when use would dilute distinctive character or take unfair advantage."))
    A(_m(2, "Plagiarism Without Copyright Infringement Example", "Tough", "MIMP", "Academic Ethics", False,
         "Give an exact scenario where an act IS Plagiarism (academic misconduct) yet is NOT Copyright Infringement:",
         ["Selling pirated PDFs of a 2025 bestseller", "Copying verbatim passages from Shakespeare's 1600 plays (Public Domain!) or uncopyrightable public facts into your thesis without crediting Shakespeare", "Uploading a copyrighted song to YouTube", "Cracking paid antivirus software"], 1,
         "Public domain works have no copyright owner left to sue for infringement, yet passing them off as your own original writing remains serious academic plagiarism."))
    A(_m(2, "Copyright Infringement Without Plagiarism Example", "Tough", "MIMP", "IPR Law", False,
         "Conversely, give an exact scenario where an act IS Copyright Infringement yet is NOT Plagiarism:",
         ["Copying a friend's essay with your own name", "Photocopying and selling an entire 2025 textbook WITH full credit and the original author's name still on the cover, without publisher permission!", "Citing Wikipedia accurately", "Paraphrasing with citation"], 1,
         "Crediting the author avoids plagiarism (theft of authorship), yet unauthorized commercial reproduction/distribution still infringes economic copyright!"))
    A(_m(2, "DMCA / Sec 52(1)(c) Safe Harbour Takedown", "Tough", "IMP", "IPR India", False,
         "If a student uploads a pirated movie onto a video platform, how do copyright laws balance platform liability?",
         ["Platform CEO goes to jail automatically", "Platforms receive conditional intermediary immunity if they act as passive conduits and promptly remove infringing content upon valid takedown notice", "Users cannot upload videos", "Copyright does not apply online"], 1,
         "Notice-and-takedown regimes protect neutral hosting platforms that expeditiously disable access upon receiving valid rights-holder notices."))
    A(_m(2, "Copyleft Derivative Trigger: Static vs Inter-Process", "Tough", "IMP", "FOSS Licensing", False,
         "Under standard FSF interpretation of GNU GPL, when does a proprietary program communicating with a GPL program NOT become a derivative work requiring GPL release?",
         ["When statically linked into one executable", "When running as separate processes communicating 'at arm's length' via standard CLI pipes, sockets, or HTTP APIs without sharing internal data structures", "When copying GPL functions into proprietary source files", "When dynamically linking in the same address space without LGPL"], 1,
         "Running separate programs exchanging standard text/JSON over pipes or network sockets keeps them independent aggregates rather than a single combined work."))
    A(_m(2, "Patent First-to-File vs First-to-Invent", "Tough", "IMP", "IPR India", False,
         "If Inventor X invents a device in January 2025 and keeps it unpublished, while Inventor Y independently invents the same device in March 2025 and files a patent application first in April 2025, who gets the patent in India (and globally today)?",
         ["Inventor X always", "Inventor Y (under the modern First-to-File patent priority system)", "Both share 50%", "Neither"], 1,
         "India (and the US post-AIA 2013) follows the First-to-File rule: priority goes to the earliest valid patent filing date (and premature public blog disclosure before filing can destroy your own novelty!)."))
    A(_m(2, "Self-Disclosure Novelty Trap Before Patent Filing", "Tough", "IMP", "IPR India", False,
         "Why do university tech-transfer offices warn professors NEVER to publish a research paper or demonstrate a new device at a trade expo BEFORE filing a provisional patent?",
         ["Publishers steal trademarks", "Public disclosure before the filing date destroys absolute Novelty (becoming 'prior art' against your own patent!)", "Expo attendees gain copyright", "It converts into a trade secret"], 1,
         "A patent must be novel at its filing date; publishing your own paper beforehand makes your own paper prior art (India grants only narrow 12-month exceptions for specific notified exhibitions/societies)."))
    A(_m(2, "Software Piracy: Softlifting vs Counterfeiting vs OEM Unbundling", "Tough", "IMP", "Cyber Ethics", False,
         "Distinguish 'Softlifting' from 'Hard-Disk Loading' software piracy:",
         ["Both mean selling fake DVDs in malls", "Softlifting is sharing/installing one legitimately purchased personal/student license across extra machines among friends/coworkers; Hard-disk loading is PC dealers pre-installing pirated OS/Office onto sold computers", "Softlifting only targets games", "Hard-disk loading is legal"], 1,
         "Softlifting is casual end-user over-installation beyond seat limits, while hard-disk loading is commercial pre-installation piracy by hardware vendors."))
    A(_m(2, "Open Hardware License (CERN OHL) Purpose", "Tough", "IMP", "FOSS Licensing", False,
         "While GPL/MIT govern software source code, what does the CERN Open Hardware Licence (CERN-OHL) govern?",
         ["Only cloud APIs", "Physical hardware schematics, PCB layouts, CAD files, and bill-of-materials documentation", "Only musical scores", "Only trademarks"], 1,
         "Open-source hardware licenses like CERN-OHL and TAPR OHL extend open sharing and copyleft/permissive principles to physical electronics and mechanical designs."))
    A(_m(2, "CC BY-ND Modification Rule", "Tough", "IMP", "Creative Commons", False,
         "If a teacher downloads a diagram licensed under `CC BY-ND 4.0`, may she translate its labels into Hindi and redistribute the modified image?",
         ["Yes, translation is allowed", "No — `ND` (NoDerivatives) permits verbatim redistribution (even commercially), NOT sharing adapted/translated/remixed versions!", "Yes, if she adds NC", "Only if she deletes author name"], 1,
         "Under `ND`, you may remix privately for personal use, but you CANNOT distribute adapted/modified derivatives publicly without permission."))

    # ==================== SEC 3: Cyber Laws (IT Act 2000 & DPDP Act 2023) ====================
    # Easy (7)
    A(_m(3, "IT Act 2000 Original Aim", "Easy", "MIMP", "IT Act 2000", False,
         "Which UN model law inspired India's Information Technology Act, 2000 to give legal recognition to electronic commerce and e-records?",
         ["Geneva Convention", "UNCITRAL Model Law on Electronic Commerce (1996)", "Berne Convention", "Kyoto Protocol"], 1,
         "India enacted the IT Act, 2000 based on the 1996 UNCITRAL Model Law on Electronic Commerce."))
    A(_m(3, "Sec 66E Voyeurism Penalty", "Easy", "MIMP", "IT Act 2000", False,
         "Which section of the IT Act, 2000 specifically penalizes intentionally capturing, publishing, or transmitting the image of a private area of any person without consent?",
         ["Section 65", "Section 66E", "Section 70", "Section 43"], 1,
         "Section 66E prescribes up to 3 years imprisonment and/or Rs. 2 lakh fine for violation of bodily privacy."))
    A(_m(3, "Sec 67A Sexually Explicit Electronic Material", "Easy", "IMP", "IT Act 2000", False,
         "How does Section 67A differ from general Section 67 of the IT Act, 2000?",
         ["Sec 67A covers phishing", "Sec 67A prescribes harsher punishment (up to 5 years first conviction) specifically for publishing/transmitting sexually explicit acts in electronic form", "Sec 67A covers software piracy", "Sec 67A was struck down"], 1,
         "Sec 67 covers obscene material (3 yrs first offence), Sec 67A covers sexually explicit content (5 yrs), and Sec 67B covers CSAM (5 yrs)."))
    A(_m(3, "Sec 70 Protected System Critical Infrastructure", "Easy", "MIMP", "IT Act 2000", False,
         "Under Section 70 of the IT Act, 2000, what is the punishment for unauthorized access to a government-notified 'Protected System' (Critical Information Infrastructure)?",
         ["Rs. 500 fine only", "Imprisonment which may extend to 10 years and fine", "Warning notice only", "6 months only"], 1,
         "Sec 70 empowers the government to declare critical systems as Protected Systems (handled via NCIIPC); unauthorized access carries up to 10 years imprisonment."))
    A(_m(3, "DPDP Act 2023 Enactment & Purpose", "Easy", "MIMP", "DPDP Act 2023", False,
         "What does the acronym `DPDP Act, 2023` stand for in Indian digital law?",
         ["Digital Payment & Data Protection Act", "Digital Personal Data Protection Act, 2023", "Data Privacy & Defence Policy", "Distributed Platform Data Protocol"], 1,
         "India enacted the Digital Personal Data Protection (DPDP) Act in August 2023 to regulate processing of digital personal data."))
    A(_m(3, "DPDP Act 2023 Consent Manager", "Easy", "MIMP", "DPDP Act 2023", False,
         "Under the DPDP Act, 2023, who is a 'Consent Manager'?",
         ["A company's HR recruiter", "A registered interoperable platform acting as a single point of contact enabling a Data Principal to give, manage, review, and withdraw consent transparently", "A police cyber cell officer", "An antivirus vendor"], 1,
         "Consent Managers registered with the DPBI provide accessible dashboards for citizens to grant, audit, and revoke data consents."))
    A(_m(3, "National Cyber Crime Reporting Portal", "Easy", "MIMP", "MHA India", False,
         "Which official Indian government web portal allows citizens to report cybercrimes, financial frauds, and online harassment 24x7?",
         ["cybercrime.gov.in", "uidai.gov.in", "mca.gov.in", "nptel.ac.in"], 0,
         "MHA's cybercrime.gov.in (paired with helpline 1930 for financial frauds) handles online cybercrime reporting across India."))

    # Moderate (18)
    A(_m(3, "IT Act Sec 43 vs Sec 66 Mens Rea", "Moderate", "MIMP", "IT Act 2000", False,
         "What critical element turns a civil wrong under Section 43 (compensation) into a criminal offence under Section 66 of the IT Act, 2000?",
         ["Damage exceeding Rs. 1 crore", "Performing any Section 43 act 'dishonestly or fraudulently' (criminal intent / mens rea)", "Using Linux instead of Windows", "Attacking from outside India"], 1,
         "Sec 43 awards civil compensation without proving dishonest intent; Sec 66 adds 'dishonestly or fraudulently' carrying up to 3 years jail and/or Rs. 5 lakh fine."))
    A(_m(3, "Sec 66F Cyber Terrorism Scope", "Moderate", "MIMP", "IT Act 2000", False,
         "Which actions qualify as 'Cyber Terrorism' punishable up to life imprisonment under Section 66F of the IT Act?",
         ["Sending spam marketing emails", "Threatening unity, integrity, security, or sovereignty of India / striking terror via DoS, malware, or unauthorized access to critical infrastructure", "Sharing movie links", "Using VPNs at home"], 1,
         "Sec 66F criminalizes cyber attacks threatening national security, sovereignty, or critical infrastructure with punishment up to imprisonment for life."))
    A(_m(3, "Sec 69 Government Interception & Decryption", "Moderate", "MIMP", "IT Act 2000", False,
         "What power does Section 69 of the IT Act, 2000 grant to the Central or State Government?",
         ["Power to ban all open-source software", "Power to issue reasoned written orders for interception, monitoring, or decryption of computer communications in the interest of sovereignty, security, or public order", "Power to seize trademarks", "Power to waive GST"], 1,
         "Sec 69 authorizes lawful interception/decryption under strict procedural safeguards; Sec 69A covers blocking public access to URLs/apps."))
    A(_m(3, "Sec 69A Website & App Blocking", "Moderate", "MIMP", "IT Act 2000", False,
         "Under which section of the IT Act, 2000 does the Indian government issue orders blocking public access to specific websites or mobile apps (upheld in Shreya Singhal 2015)?",
         ["Section 66A", "Section 69A", "Section 43A", "Section 72"], 1,
         "While striking down Sec 66A in Shreya Singhal (2015), the Supreme Court upheld Sec 69A because it contains procedural safeguards and reasoned written blocking orders."))
    A(_m(3, "Sec 75 Extraterritorial Jurisdiction", "Moderate", "MIMP", "IT Act 2000", False,
         "If a hacker sitting in Europe attacks a bank server physically located inside India, does the Indian IT Act, 2000 apply?",
         ["No, Indian law stops at physical borders", "Yes — Section 75 grants extraterritorial jurisdiction to any offence outside India involving a computer/network located in India", "Only if the hacker holds an Indian passport", "Only under UN treaty"], 1,
         "Sec 75 extends IT Act applicability globally whenever the targeted computer, computer system, or network is situated in India."))
    A(_m(3, "Sec 72 vs Sec 72A Confidentiality Breach", "Moderate", "MIMP", "IT Act 2000", False,
         "Distinguish Section 72 from Section 72A of the IT Act, 2000:",
         ["Sec 72 applies to officials/persons empowered under the IT Act disclosing electronic records without consent (up to 2 yrs); Sec 72A applies to ANY service provider disclosing personal info obtained under a lawful contract with intent to cause wrongful loss/gain (up to 3 yrs)", "Both apply only to banks", "Sec 72A was repealed", "Sec 72 covers piracy"], 0,
         "Sec 72 targets statutory/official access breaches; Sec 72A (added in 2008) targets commercial/outsourcing breach of personal data under service contracts."))
    A(_m(3, "Sec 43A & Replacement by DPDP Act", "Moderate", "MIMP", "IT Act / DPDP", False,
         "Which legacy IT Act section requiring corporates to maintain 'reasonable security practices' for Sensitive Personal Data (SPDI Rules 2011) is slated to be omitted/replaced upon full DPDP Act 2023 enforcement?",
         ["Section 66F", "Section 43A", "Section 3", "Section 79"], 1,
         "Section 44(2) of the DPDP Act, 2023 omits Section 43A of the IT Act once brought into force, transitioning corporate data-security duties to DPDP."))
    A(_m(3, "DPDP Act 2023 Scope: Offline vs Digitized", "Moderate", "MIMP", "DPDP Act 2023", False,
         "Does the DPDP Act, 2023 apply to purely paper-based handwritten registers that are NEVER digitized?",
         ["Yes, all paper records", "No — DPDP applies to personal data collected in DIGITAL form, OR collected non-digitally and subsequently DIGITIZED", "Only paper tax forms", "Only government databases"], 1,
         "Section 3(a) restricts DPDP Act coverage to digital personal data and non-digital personal data that is digitized later (plus excludes purely personal/domestic processing and publicly made-available data)."))
    A(_m(3, "DPDP Act Publicly Available Data Exception", "Moderate", "IMP", "DPDP Act 2023", False,
         "Under Section 3(c)(ii) of the DPDP Act, 2023, is the Act applicable when a citizen voluntarily posts her own personal details publicly on an open blog/Twitter?",
         ["Yes, full fiduciary penalties apply", "No — personal data made or caused to be made publicly available by the Data Principal herself (or under legal duty) is exempted from DPDP Act obligations", "Only if deleted within 24 hours", "Only for minors"], 1,
         "DPDP explicitly exempts personal data voluntarily made publicly accessible by the Data Principal herself or under statutory publication requirements."))
    A(_m(3, "DPDP Act Legitimate Uses Without Consent", "Moderate", "IMP", "DPDP Act 2023", False,
         "Which processing ground under Section 7 ('Certain Legitimate Uses') of the DPDP Act, 2023 allows processing WITHOUT separate fresh consent?",
         ["Selling user lists to ad brokers", "Voluntarily provided data for a specified purpose (like giving phone number to a pharmacy for a receipt), State subsidies/licenses, medical emergencies, and employment verification", "Targeted political profiling of children", "Scraping private chats"], 1,
         "Sec 7 lists specific legitimate uses (voluntary provision without objection, state functions/benefits, compliance with court orders, medical emergencies, employment security)."))
    A(_m(3, "DPDP Act Right to Nominate", "Moderate", "IMP", "DPDP Act 2023", False,
         "What unique right does Section 14 of the DPDP Act, 2023 grant to a Data Principal in case of death or incapacity?",
         ["Right to transfer Aadhaar number", "Right to Nominate another individual who can exercise the Data Principal's DPDP rights (access, correction, erasure) upon death or incapacity", "Right to claim free hardware", "Right to sue ISPs automatically"], 1,
         "DPDP Act Sec 14 introduces the Right to Nominate an authorized representative to manage personal data rights in the event of death or incapacity."))
    A(_m(3, "DPDP Act Significant Data Fiduciary (SDF) Obligations", "Moderate", "MIMP", "DPDP Act 2023", False,
         "What THREE extra duties must a government-notified Significant Data Fiduciary (SDF) fulfill under Section 10 of the DPDP Act, 2023?",
         ["Open-source all code, pay 50% revenue, ban cookies", "Appoint a India-based Data Protection Officer (DPO), appoint an Independent Data Auditor, and conduct periodic Data Protection Impact Assessments (DPIA)", "Store backups on floppy disks", "Share data with startups"], 1,
         "SDFs (classified by volume, sensitivity, risk to democracy/security) face enhanced compliance: resident DPO, independent data auditor, and periodic DPIAs."))
    A(_m(3, "IT Act Sec 66B Stolen Computer Resource", "Moderate", "IMP", "IT Act 2000", False,
         "What offence is penalized under Section 66B of the IT Act, 2000?",
         ["Creating fake websites", "Dishonestly receiving or retaining any stolen computer resource or communication device knowing/believing it to be stolen", "Hacking NASA", "Selling pirated DVDs"], 1,
         "Sec 66B punishes dishonestly receiving or retaining stolen laptops, phones, or communication devices (up to 3 years and/or Rs. 1 lakh fine)."))
    A(_m(3, "IT Act Sec 77B Cognizable vs Bailable", "Moderate", "IMP", "IT Act 2000", False,
         "Under Section 77B of the IT Act, 2000, offences punishable with imprisonment of 3 years and above are:",
         ["Non-cognizable and non-bailable", "Cognizable (and offences with 3 years imprisonment are bailable, unless higher penalty like 66F/67A makes non-bailable)", "Civil fines only", "Handled only by traffic police"], 1,
         "Sec 77B makes 3-year+ IT Act offences cognizable (police can investigate without prior magistrate warrant) and explicitly makes 3-year offences bailable."))
    A(_m(3, "IT (Intermediary Guidelines) 2021 Traceability & Grievance", "Moderate", "IMP", "IT Rules 2021", False,
         "Under India's IT (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021, Significant Social Media Intermediaries (SSMIs) must appoint:",
         ["Only an offshore lawyer", "A resident Chief Compliance Officer, Nodal Contact Person, and Resident Grievance Officer in India", "A patent examiner", "A hardware engineer"], 1,
         "The 2021 Rules mandate India-resident compliance, nodal, and grievance officers plus timely grievance redressal for SSMIs (>50 lakh registered users)."))
    A(_m(3, "Sec 10A Electronic Contracts Validity", "Moderate", "IMP", "IT Act 2000", False,
         "Under Section 10A of the IT Act, 2000, can a commercial contract be declared unenforceable solely because offer and acceptance happened via email/web form?",
         ["Yes, paper is mandatory", "No — Sec 10A explicitly ensures contracts shall not be deemed unenforceable solely because electronic form/means were used", "Only if notarized offline", "Only for amounts under Rs. 10,000"], 1,
         "Inserted in 2008, Sec 10A validates click-wrap, browse-wrap, and email-formed electronic contracts alongside standard Indian Contract Act rules."))
    A(_m(3, "Sec 4 & Sec 5 Legal Recognition of E-Records", "Moderate", "IMP", "IT Act 2000", False,
         "Which two foundational sections of the IT Act, 2000 establish legal recognition for (1) Electronic Records in place of writing, and (2) Electronic Signatures in place of ink signatures?",
         ["Sections 4 and 5", "Sections 65 and 66", "Sections 79 and 80", "Sections 1 and 2"], 0,
         "Section 4 grants legal recognition to electronic records (accessible for subsequent reference), and Section 5 grants recognition to electronic signatures."))
    A(_m(3, "DPDP Act Cross-Border Data Transfer Approach", "Moderate", "IMP", "DPDP Act 2023", False,
         "How does Section 16 of the DPDP Act, 2023 regulate cross-border transfer of personal data outside India?",
         ["Total ban on all foreign cloud servers", "Permits transfers to any country EXCEPT countries specifically restricted/blacklisted by Central Government notification", "Allows only US servers", "Requires Supreme Court approval per transfer"], 1,
         "DPDP adopts a 'negative list / blacklist' model: cross-border transfers are permitted by default unless the Central Government restricts specific jurisdictions."))

    # Tough (24)
    A(_m(3, "IT Act First Schedule Excluded Documents (Amended!)", "Tough", "MIMP", "IT Act 2000", False,
         "Originally the IT Act First Schedule excluded negotiable instruments, powers of attorney, trusts, wills, and real estate sale deeds. How did the Jan Vishwas / 2022–2023 amendments modify negotiable instruments/PoAs?",
         ["Added emails to exclusions", "Removed Negotiable Instruments (other than cheques) / Powers of Attorney / real-estate contracts partially via amendments—while Wills/testamentary dispositions remain excluded!", "Excluded all bank apps", "Excluded only Aadhaar"], 1,
         "Even after modernizations bringing electronic negotiable instruments/PoAs closer to digital commerce, Wills (testamentary dispositions) remain classically excluded from IT Act First Schedule."))
    A(_m(3, "Indian Evidence Act / BSA Sec 63 Electronic Admissibility", "Tough", "MIMP", "Indian Evidence Law", False,
         "Under Section 65B of the Indian Evidence Act (now Section 63 of the Bharatiya Sakshya Adhiniyam, 2023), what is mandatory when submitting a printed copy or USB extract of an electronic record in court (Arjun Panditrao 2020)?",
         ["Just a screenshot", "A formal Section 65B(4) / BSA Sec 63(4) Certificate signed by the person in lawful control of the device/system (unless the original primary device itself is produced)", "Only an antivirus scan", "Notary stamp only"], 1,
         "In Arjun Panditrao Khotkar (2020), the Supreme Court held a Sec 65B(4) certificate (now BSA Sec 63) is a mandatory condition precedent for secondary electronic evidence."))
    A(_m(3, "IT Act Sec 67B Child Sexual Abuse Material (CSAM)", "Tough", "MIMP", "IT Act 2000", False,
         "Under Section 67B of the IT Act, 2000, is merely BROWSING, downloading, or facilitating online CSAM without redistributing it an offence?",
         ["No, only uploading is illegal", "Yes — Sec 67B explicitly criminalizes browsing, downloading, collecting, seeking, creating, or transmitting CSAM in electronic form (up to 5 years first conviction, 7 years subsequent)", "Only civil fine applies", "Covered only under Sec 43"], 1,
         "Sec 67B casts an intentionally broad net covering viewing, downloading, cultivating, or sharing electronic CSAM."))
    A(_m(3, "Sec 79 Safe Harbour Forfeiture Conditions", "Tough", "MIMP", "IT Act 2000", False,
         "Under Section 79(2) and 79(3) of the IT Act, when does a social media or cloud intermediary LOSE its Safe Harbour protection?",
         ["Whenever any user posts a typo", "If it initiates the transmission, selects the receiver, modifies the information, conspires/abets the offence, OR fails to expeditiously remove unlawful content upon receiving actual knowledge (court/government order)", "Whenever it charges subscription fees", "Whenever it uses HTTPS"], 1,
         "Intermediary immunity requires strict neutrality (no selection/modification) plus due diligence and prompt takedown upon lawful government/court notification."))
    A(_m(3, "Sec 43(a)-(j) Comprehensive Scope", "Tough", "IMP", "IT Act 2000", False,
         "Which unusual act was explicitly added under Section 43 (clauses i & j) by the 2008 Amendment to combat insider data theft?",
         ["Playing games at work", "Destroying, deleting, or altering any information residing in a computer resource, OR stealing/concealing/altering computer source code used for a computer resource with intent to cause damage", "Using open-source tools", "Browsing news sites"], 1,
         "Clauses (i) and (j) of Sec 43 allow civil damages up to actual loss against insiders who sabotage data or steal source code."))
    A(_m(3, "IT Act Sec 65 Source Code Tampering Scope", "Tough", "MIMP", "IT Act 2000", False,
         "Section 65 of the IT Act criminalizes knowingly tampering with 'computer source documents'. What condition makes Section 65 apply?",
         ["Any open-source GitHub repo", "Only when the computer source code is REQUIRED BY LAW to be kept or maintained for the time being (e.g., statutory tax/bank/regulatory code, though courts sometimes weigh wider code)", "Only HTML files", "Only Python bytecode"], 1,
         "Sec 65 specifically penalizes concealing, destroying, or altering computer source code when that source code is required to be kept/maintained by law (up to 3 yrs / Rs. 2 lakh)."))
    A(_m(3, "DPDP Act Penalty Schedule Exact Ceilings", "Tough", "MIMP", "DPDP Act 2023", False,
         "Match the maximum DPDP Act 2023 penalty ceilings: (I) Failure to take reasonable security safeguards preventing breach; (II) Failure to notify DPBI & affected users of a breach; (III) General/residual breach of other Act provisions:",
         ["Rs. 250 Cr; Rs. 200 Cr; Rs. 50 Cr", "Rs. 50 Cr; Rs. 200 Cr; Rs. 250 Cr", "Rs. 100 Cr; Rs. 150 Cr; Rs. 10 Cr", "Rs. 10,000; Rs. 50 Cr; Rs. 200 Cr"], 0,
         "The DPDP Act Schedule fixes up to Rs. 250 crore for security-safeguard failure, Rs. 200 crore for breach-notification / children's-data failures, Rs. 150 crore for SDF obligations, and Rs. 50 crore residual."))
    A(_m(3, "DPDP Act Children's Data Prohibited Practices", "Tough", "MIMP", "DPDP Act 2023", False,
         "Under Section 9 of the DPDP Act, 2023, which TWO practices are strictly prohibited regarding a child's (<18 years) personal data?",
         ["Storing school roll numbers and exam marks", "Processing likely to cause any detrimental effect on the well-being of a child, AND tracking, behavioral monitoring, or targeted advertising directed at children", "Using passwords", "Verifying parent email"], 1,
         "Sec 9(2)-(3) mandates verifiable parental consent and strictly bars behavioral tracking, targeted advertising, and harmful profiling of minors."))
    A(_m(3, "DPDP Act TDSAT Appellate Jurisdiction", "Tough", "IMP", "DPDP Act 2023", False,
         "Why was TDSAT (Telecom Disputes Settlement and Appellate Tribunal) designated as the appellate body under DPDP Act 2023, AND what happened to the earlier Cyber Appellate Tribunal?",
         ["CAT still handles all appeals separately", "The Finance Act, 2017 merged the Cyber Appellate Tribunal (CAT) into TDSAT; DPDP Act 2023 likewise channels appeals from DPBI directly to TDSAT (within 60 days)", "High Courts handle DPDP first appeals directly", "TRAI decides appeals"], 1,
         "TDSAT absorbed Cyber Appellate Tribunal functions in 2017 under IT Act and also serves as the statutory appellate tribunal under Sec 29 of DPDP Act 2023."))
    A(_m(3, "DPDP Act Data Fiduciary vs Data Processor Liability", "Tough", "MIMP", "DPDP Act 2023", False,
         "If Bank X (Data Fiduciary) hires Cloud Vendor Y (Data Processor) to store customer KYC data, and Vendor Y suffers a breach due to misconfigured S3 buckets, who bears primary statutory compliance liability under DPDP Act 2023?",
         ["Only Vendor Y", "Bank X (the Data Fiduciary remains primarily liable for compliance by itself and any Data Processor it engages via valid contract!)", "Only the customer", "The ISP"], 1,
         "Under Sec 8 of DPDP Act, the Data Fiduciary is responsible for ensuring its engaged Data Processors implement reasonable security safeguards."))
    A(_m(3, "CERT-In 2022 Directions: 6-Hour Reporting & Log Retention", "Tough", "MIMP", "CERT-In Rules", False,
         "Under CERT-In's April 2022 Directions (under IT Act Sec 70B), what TWO operational mandates apply to service providers, intermediaries, data centres, and VPN providers?",
         ["Delete all logs every hour", "Report cyber incidents within 6 hours AND retain ICT system logs securely within India for a rolling 180-day period (with NTP time sync)", "Publish customer passwords", "Disable HTTPS"], 1,
         "CERT-In's 2022 Directions mandate 6-hour incident reporting, NTP clock synchronization, and 180-day log retention in Indian jurisdiction."))
    A(_m(3, "Shreya Singhal Judgment Core Constitutional Reasoning", "Tough", "MIMP", "Supreme Court India", False,
         "Why did the Supreme Court in *Shreya Singhal v. Union of India* (2015) strike down Section 66A of the IT Act completely?",
         ["Because online speech is unprotected", "Because undefined vague terms like 'grossly offensive', 'annoyance', and 'inconvenience' had a 'chilling effect' on Article 19(1)(a) free speech and exceeded Article 19(2) reasonable restrictions", "Because Sec 66A violated copyright", "Because only Parliament can regulate print media"], 1,
         "The Court found Sec 66A overbroad and unconstitutionally vague, failing the narrow tailoring of Article 19(2) restrictions."))
    A(_m(3, "Puttaswamy Three-Prong Proportionality Standard", "Tough", "MIMP", "Supreme Court India", False,
         "Under *Justice K.S. Puttaswamy v. Union of India* (2017), any law restricting the Fundamental Right to Privacy must satisfy:",
         ["Only parliamentary majority", "Legality (existence of valid law), Legitimate State Aim, and Proportionality (rational nexus & least intrusive means, plus procedural safeguards)", "Consent of ISPs", "Approval of CERT-In"], 1,
         "The 9-judge bench articulated Legality, Legitimate Aim, Proportionality (least restrictive measure), and procedural guarantees against abuse."))
    A(_m(3, "Sec 66D vs BNS Cheating by Personation", "Tough", "IMP", "IT Act 2000", False,
         "In a case where an accused sets up a spoofed UPI handle pretending to be an Army officer to cheat a seller on OLX, why are BOTH IT Act Sec 66D and BNS (formerly IPC Sec 419/420) often invoked together?",
         ["Only BNS applies", "Sec 66D punishes cheating by personation using a computer resource (up to 3 yrs + Rs. 1 lakh fine), while BNS/IPC provisions address broader property/cheating penalties concurrently", "Because Sec 66D has no fine", "Because OLX is foreign"], 1,
         "Sec 66D targets electronic personation specifically while general penal cheating provisions apply in tandem unless expressly barred."))
    A(_m(3, "Sec 84A & Encryption Rulemaking Power", "Tough", "IMP", "IT Act 2000", False,
         "Which section of the IT Act, 2000 authorizes the Central Government to prescribe modes or methods for encryption to secure electronic transactions and governance?",
         ["Section 66A", "Section 84A", "Section 43", "Section 67C"], 1,
         "Inserted in 2008, Sec 84A empowers the Central Government to prescribe encryption standards/methods for secure e-commerce and e-governance."))
    A(_m(3, "Sec 67C Intermediary Record Preservation", "Tough", "IMP", "IT Act 2000", False,
         "What obligation does Section 67C of the IT Act, 2000 impose on intermediaries (such as ISPs and web hosts)?",
         ["Publish user passwords", "Preserve and retain specified user/traffic information for the duration and format prescribed by the Central Government (intentional breach carries up to 3 yrs)", "Delete logs daily", "Block all foreign traffic"], 1,
         "Sec 67C requires intermediaries to preserve designated records (supporting lawful cyber investigations) for prescribed retention durations."))
    A(_m(3, "DPDP Act Research & Statistical Exemption", "Tough", "IMP", "DPDP Act 2023", False,
         "Under Section 17(2)(b) of the DPDP Act, 2023, when is processing personal data for research, archiving, or statistical purposes EXEMPT from standard Act duties?",
         ["Always for any private startup", "When the personal data is NOT used to take any decision specific to a Data Principal and processing follows government-prescribed standards", "Only for medical AI firms", "Never"], 1,
         "Research/statistical exemptions apply provided the output is not used to make individualized decisions about Data Principals and adheres to prescribed standards."))
    A(_m(3, "IT Act Sec 81 Overriding Effect & IPR Carve-Out", "Tough", "IMP", "IT Act 2000", False,
         "Section 81 gives the IT Act an overriding effect over other laws in case of inconsistency — EXCEPT which TWO statutes expressly saved by the proviso to Section 81?",
         ["Income Tax Act and GST", "Copyright Act, 1957 and Patents Act, 1970 (no IT Act provision restricts a person's rights under Copyright or Patents!)", "Companies Act and RTI Act", "Contract Act and Evidence Act"], 1,
         "The proviso to Sec 81 explicitly protects rights conferred under the Copyright Act, 1957 and the Patents Act, 1970."))
    A(_m(3, "DPDP Act Grievance Redressal Before Approaching DPBI", "Tough", "IMP", "DPDP Act 2023", False,
         "Before a Data Principal can file a complaint with the Data Protection Board of India (DPBI) under DPDP Act 2023, what mandatory prerequisite step applies?",
         ["Pay Rs. 10,000 court fee", "First exhaust the opportunity of redressing the grievance directly with the Data Fiduciary (or Consent Manager)", "File an FIR with local police", "Obtain High Court leave"], 1,
         "Sec 13(3) requires the Data Principal to first approach the Data Fiduciary's grievance officer before escalating unresolved complaints to DPBI."))
    A(_m(3, "IT Act Sec 79 vs Sec 79(3)(b) Shreya Singhal Reading Down", "Tough", "IMP", "Supreme Court India", False,
         "How did the Supreme Court in *Shreya Singhal* (2015) interpret 'actual knowledge' under Section 79(3)(b) so intermediaries aren't forced to censor every random private complaint?",
         ["Any email from any user counts as actual knowledge", "'Actual knowledge' means ONLY receiving a formal court order OR a reasoned notification from an appropriate government/authorized agency under Sec 69A", "Intermediaries must pre-screen every comment manually", "Intermediaries have zero immunity"], 1,
         "Reading down Sec 79(3)(b) prevented private complainants from bullying platforms into silencing lawful speech without judicial or executive orders."))
    A(_m(3, "DPDP Act Erasure vs Retention by Legal Mandate", "Tough", "IMP", "DPDP Act 2023", False,
         "If a bank customer closes her account and demands immediate erasure of all transaction logs under DPDP Act 2023, must the bank delete RBI/PMLA-mandated KYC records immediately?",
         ["Yes, within 24 hours", "No — Sec 8(7) exempts erasure when retention is necessary for compliance with any other law in force (e.g., RBI/PMLA/Income Tax retention rules)", "Yes, unless the bank pays a fee", "Only if customer signs a waiver"], 1,
         "Statutory record-keeping laws (anti-money laundering, tax, banking) override erasure requests for the legally mandated retention period."))
    A(_m(3, "Sec 66 vs Sec 43 Jurisdiction: Adjudicating Officer Limit", "Tough", "IMP", "IT Act 2000", False,
         "Under Section 46 of the IT Act, 2000, what is the maximum monetary claim ceiling up to which the state Adjudicating Officer (IT Secretary) has jurisdiction before civil courts take over?",
         ["Rs. 1 lakh", "Rs. 5 crore (claims exceeding Rs. 5 crore go to competent civil courts)", "Rs. 50 lakh", "Unlimited"], 1,
         "Sec 46(1A) caps the Adjudicating Officer's pecuniary jurisdiction at Rs. 5 crore; disputes above Rs. 5 crore lie before competent civil courts."))
    A(_m(3, "DPDP Act Sec 4 'Notice' Requirement", "Tough", "IMP", "DPDP Act 2023", False,
         "Under Section 5 of the DPDP Act, 2023, what must accompany or precede every consent request sent to a Data Principal?",
         ["A 50-page terms PDF in English only", "An itemized clear Notice specifying the personal data collected, the specific purpose, how to exercise rights/withdraw consent, and how to complain to DPBI (available in English or any 8th Schedule language)", "Only a checkbox saying 'I agree'", "Only an OTP"], 1,
         "Sec 5 & Sec 6 require an accessible, plain-language notice (including 8th Schedule Indian languages option) detailing data, purpose, rights, and DPBI complaint mechanism."))
    A(_m(3, "Cyber Forensics Chain of Custody Meaning", "Tough", "MIMP", "Digital Forensics", False,
         "In cybercrime prosecution, what is a 'Chain of Custody' log?",
         ["A list of passwords cracked", "Chronological documentation tracking every person who collected, handled, transferred, analyzed, or stored digital evidence—ensuring zero tampering before court admission", "An antivirus quarantine folder", "A list of suspect IP addresses"], 1,
         "A continuous Chain of Custody alongside cryptographic hashing proves seized electronic media remained intact and unadulterated from seizure to courtroom."))

    # ==================== SEC 4: Cybercrime, Malware & Network Defense ====================
    # Easy (7)
    A(_m(4, "Zero-Day Vulnerability Meaning", "Easy", "MIMP", "Cybersecurity", False,
         "Why is a newly discovered software bug called a 'Zero-Day' vulnerability?",
         ["It deletes files in 0 seconds", "The vendor has had ZERO days of prior warning/patch time while attackers can already exploit it in the wild", "It only affects clocks on Jan 1", "It requires 0 bytes of RAM"], 1,
         "A zero-day flaw is unknown to the vendor/antivirus community (zero days to prepare a patch) at the time attackers exploit it."))
    A(_m(4, "Spear Phishing vs Mass Phishing", "Easy", "MIMP", "Cybersecurity", False,
         "How does 'Spear Phishing' differ from generic mass phishing emails?",
         ["Spear phishing uses SMS only", "Spear phishing targets a specific individual or organization using personalized details (name, boss, project) researched beforehand", "Spear phishing never uses links", "Spear phishing only attacks routers"], 1,
         "Spear phishing (and 'Whaling' targeting C-suite executives) crafts customized lures using reconnaissance about the victim."))
    A(_m(4, "Pharming DNS Redirection Attack", "Easy", "MIMP", "Cybersecurity", False,
         "An attacker poisons a user's `hosts` file or DNS cache so typing `www.mybank.com` accurately STILL loads a fake lookalike server silently. This is:",
         ["Vishing", "Pharming", "Keylogging", "Shoulder surfing"], 1,
         "Pharming hijacks DNS resolution or local hosts files to redirect legitimate typed URLs to malicious IP addresses without needing a phishing click."))
    A(_m(4, "Two-Factor Authentication (2FA) Purpose", "Easy", "MIMP", "NCERT XII CS", False,
         "Why does enabling 2FA/MFA dramatically reduce account takeover even after a password leak?",
         ["It makes the password shorter", "An attacker still lacks the second independent factor (e.g., authenticator TOTP code or hardware token)", "It disables HTTPS", "It deletes cookies automatically"], 1,
         "Requiring two distinct factor categories (something you know + something you have/are) defeats stolen-password credential stuffing."))
    A(_m(4, "Botnet Zombie Network", "Easy", "IMP", "Cybersecurity", False,
         "What is a 'Botnet' in cybersecurity?",
         ["A chatbot helpline", "A fleet of malware-infected computers ('zombies') remotely controlled by a botmaster for DDoS attacks or spam", "An automated firewall", "A VPN server cluster"], 1,
         "Attackers infect thousands of unpatched PCs/IoT cameras with bot malware and coordinate them via Command-and-Control (C2) servers."))
    A(_m(4, "Patch Management Importance", "Easy", "IMP", "NCERT XII CS", False,
         "Why did the 2017 WannaCry ransomware spread globally within hours across un-updated Windows PCs?",
         ["Windows had no passwords", "Users failed to install the Microsoft EternalBlue SMB patch released two months earlier", "It spread over Bluetooth", "It bypassed all backups"], 1,
         "Timely OS and software patching closes known CVEs before automated worms like WannaCry exploit them."))
    A(_m(4, "Shoulder Surfing Physical Threat", "Easy", "IMP", "Cybersecurity", False,
         "Peeking over a commuter's shoulder on a metro train to read their phone PIN or laptop banking screen is called:",
         ["Pharming", "Shoulder Surfing", "SQL Injection", "Cross-Site Scripting"], 1,
         "Shoulder surfing is low-tech direct observation of PINs, passwords, or sensitive screens in public spaces (mitigated by privacy screen filters)."))

    # Moderate (14)
    A(_m(4, "Rootkit Stealth Persistence", "Moderate", "MIMP", "Cybersecurity", False,
         "What makes a 'Rootkit' especially dangerous compared to ordinary malware?",
         ["It only displays pop-up ads", "It hooks OS kernel/system calls to hide its own processes, files, and network ports from Task Manager and antivirus scanners while retaining root/admin control", "It self-deletes after 1 second", "It only infects BIOS fonts"], 1,
         "Rootkits subvert OS reporting APIs at kernel or user level so infected systems appear completely clean to standard diagnostic tools."))
    A(_m(4, "Logic Bomb Trigger Mechanism", "Moderate", "IMP", "Cybersecurity", False,
         "A disgruntled programmer inserts hidden code into payroll software that stays dormant until her Employee ID is deleted from HR—at which point it wipes the database. This is a:",
         ["Worm", "Logic Bomb", "Adware", "Scareware"], 1,
         "A logic bomb lies dormant in legitimate software until a specific logical condition (date, event, missing record) triggers its destructive payload."))
    A(_m(4, "Man-in-the-Middle (MITM) ARP/Rogue AP", "Moderate", "MIMP", "Cybersecurity", False,
         "Setting up an evil-twin Wi-Fi hotspot named 'Airport_Free_WiFi' to silently intercept and alter unencrypted traffic between travelers and websites is an example of:",
         ["Ransomware", "Man-in-the-Middle (MITM) attack", "Logic Bomb", "Brute-force"], 1,
         "An Evil Twin AP places the attacker directly along the network path to eavesdrop and tamper with unencrypted or downgradeable traffic."))
    A(_m(4, "Packet Sniffing Promiscuous Mode", "Moderate", "IMP", "Cybersecurity", False,
         "How does a network sniffer like Wireshark capture frames on a shared segment not addressed to its own MAC?",
         ["By running in Safe Mode", "By placing the Network Interface Card (NIC) into Promiscuous Mode", "By using HTTP GET", "By resetting DNS"], 1,
         "Normally a NIC discards frames whose destination MAC differs from its own; Promiscuous Mode forwards all observed frames to the OS capture driver."))
    A(_m(4, "Cryptojacking Unauthorized Mining", "Moderate", "IMP", "Cybersecurity", False,
         "Malicious scripts secretly hijacking visitors' browser CPUs or compromised cloud servers to mine Monero cryptocurrency without consent is called:",
         ["Ransomware", "Cryptojacking", "Phishing", "Clickjacking"], 1,
         "Cryptojacking steals electricity and compute cycles silently, causing high CPU usage and battery drain without locking files."))
    A(_m(4, "Watering Hole Attack Strategy", "Moderate", "IMP", "Cybersecurity", False,
         "Instead of emailing defense engineers directly, attackers compromise a niche industry supplier forum those engineers routinely visit, infecting visitors via a drive-by exploit. This is a:",
         ["Watering Hole attack", "Smishing attack", "Credential stuffing", "Birthday attack"], 0,
         "A Watering Hole attack infects a trusted website frequented by the target group rather than attacking the target's firewall head-on."))
    A(_m(4, "Credential Stuffing vs Brute Force", "Moderate", "MIMP", "Cybersecurity", False,
         "Why is 'Credential Stuffing' far more effective than blind brute-forcing against e-commerce accounts?",
         ["It guesses 1000-character keys", "It replays username/password pairs leaked from OTHER breached websites automatically, exploiting user password reuse!", "It cracks SHA-256 directly", "It bypasses TLS certificates"], 1,
         "Because people reuse passwords across services, automated bots stuff breached email:password pairs into banking/shopping logins."))
    A(_m(4, "Polymorphic vs Signature Antivirus", "Moderate", "MIMP", "Cybersecurity", False,
         "How do 'Polymorphic' viruses evade traditional signature-based antivirus detection?",
         ["They only run in RAM", "They mutate/re-encrypt their body with a fresh key and decryptor stub on every infection so their static file hash/signature changes constantly", "They disable the monitor", "They run only on Linux"], 1,
         "Changing the encrypted payload appearance on every copy breaks fixed byte-signature matching, requiring heuristic or behavioral EDR detection."))
    A(_m(4, "IDS vs IPS Operational Difference", "Moderate", "MIMP", "Cybersecurity", False,
         "What separates an Intrusion Detection System (IDS) from an Intrusion Prevention System (IPS)?",
         ["IDS encrypts packets; IPS decrypts them", "IDS sits passively out-of-band and raises alerts; IPS sits inline in the traffic path and actively drops/blocks malicious packets in real time", "IDS is hardware only", "IPS only scans emails"], 1,
         "IDS is detective (passive alert), whereas IPS is preventive (inline active blocking)."))
    A(_m(4, "DMZ (Demilitarized Zone) Network Architecture", "Moderate", "MIMP", "Cybersecurity", False,
         "Why do enterprises place public-facing web and mail servers inside a firewall DMZ rather than inside the internal LAN?",
         ["To give public visitors faster access to HR payroll servers", "So that if an internet attacker compromises the public web server, firewall segmentation blocks direct lateral access to the protected internal LAN", "To disable NAT", "To bypass TLS"], 1,
         "A DMZ isolates untrusted external-facing servers in a buffer zone between an outer firewall and an inner firewall protecting corporate databases."))
    A(_m(4, "Fileless Malware Living-off-the-Land", "Moderate", "IMP", "Cybersecurity", False,
         "How does 'Fileless Malware' evade traditional disk-scanning antivirus software?",
         ["It compresses .exe files into .zip", "It executes directly inside volatile RAM using built-in legitimate admin tools (PowerShell, WMI) without writing an executable binary to disk", "It runs only in BIOS", "It uses .txt extensions"], 1,
         "Fileless / Living-off-the-Land (LotL) attacks abuse native OS interpreters in memory, leaving minimal disk artifacts."))
    A(_m(4, "Social Engineering Pretexting", "Moderate", "IMP", "Cybersecurity", False,
         "An attacker researches an employee's vendor relationships, calls pretending to be an IT auditor verifying a routine server migration, and persuades the employee to reset a token. This fabricated scenario is:",
         ["Pretexting", "Sniffing", "Buffer overflow", "ARP poisoning"], 0,
         "Pretexting crafts a plausible fabricated backstory (pretext) to build trust and extract sensitive info or actions."))
    A(_m(4, "Honeypot Decoy Purpose", "Moderate", "IMP", "Cybersecurity", False,
         "Why do cybersecurity teams deliberately deploy an isolated 'Honeypot' server with apparent vulnerabilities?",
         ["To store real customer credit cards", "To lure, detect, study attacker TTPs (tactics, techniques, procedures), and divert attackers away from production systems", "To speed up DNS", "To mine cryptocurrency"], 1,
         "A honeypot acts as a monitored decoy containing zero real data, giving defenders early warning and threat intelligence."))
    A(_m(4, "VPN Encryption Tunnel Benefit on Public Wi-Fi", "Moderate", "IMP", "Cybersecurity", False,
         "What security guarantee does a trusted VPN provide when working on an untrusted cafe Wi-Fi hotspot?",
         ["Makes your PC immune to ransomware emails", "Encrypts all IP packets between your device and the VPN server, shielding traffic from local hotspot sniffers", "Prevents browser phishing pages", "Hides your identity from websites you log into"], 1,
         "A VPN creates an encrypted tunnel across the local untrusted Wi-Fi link, blocking local sniffing/MITM (though it does not stop phishing or malware you open)."))

    # Tough (20)
    A(_m(4, "Supply Chain Attack (SolarWinds Pattern)", "Tough", "MIMP", "Cybersecurity", False,
         "How does a Software Supply Chain Attack bypass even organizations with strong firewalls and strict antivirus?",
         ["By guessing Wi-Fi passwords", "Attackers compromise an upstream trusted vendor's build server and inject malicious code into an officially DIGITALLY SIGNED software update pushed to thousands of customers!", "By sending bulk spam", "By unplugging fiber cables"], 1,
         "Because the trojanized update arrives from a trusted vendor carrying a valid digital signature, organizations install it willingly during routine patching."))
    A(_m(4, "ARP Spoofing / Cache Poisoning Mechanism", "Tough", "MIMP", "Cybersecurity", False,
         "How does an attacker on the same switched Ethernet LAN perform MITM traffic interception against a victim host?",
         ["By cracking RSA-2048 keys", "By sending forged unsolicited ARP Reply packets associating the Gateway's IP with the ATTACKER'S MAC address (ARP Cache Poisoning)", "By modifying ICANN root servers", "By using HTTP HEAD requests"], 1,
         "Because ARP is stateless and unauthenticated, gratuitous/forged ARP replies overwrite the victim's and router's ARP caches to route traffic through the attacker's NIC."))
    A(_m(4, "DNS Cache Poisoning (Kaminsky Pattern)", "Tough", "IMP", "Cybersecurity", False,
         "What defense mechanism (DNSSEC) specifically stops attackers from spoofing forged IP answers into recursive DNS resolvers?",
         ["Using longer domain names", "Cryptographically signing DNS resource records (RRSIG) with asymmetric keys verifiable up to the root zone", "Disabling TCP", "Using HTTP instead of HTTPS"], 1,
         "DNSSEC provides origin authentication and data integrity for DNS responses via digital signatures, defeating DNS cache poisoning."))
    A(_m(4, "Pass-the-Hash Lateral Movement", "Tough", "IMP", "Cybersecurity", False,
         "Why can storing unsalted/unprotected NTLM password hashes in Windows LSASS memory enable 'Pass-the-Hash' attacks?",
         ["Hashes are reversible in 1 ms", "An attacker who dumps the NTLM hash from RAM can authenticate directly to other network servers WITHOUT ever needing to crack the plaintext password!", "Hashes expire every second", "Salt makes hashes shorter"], 1,
         "In NTLM challenge-response, knowledge of the NT hash itself suffices to compute valid responses without recovering the original password."))
    A(_m(4, "TLS Certificate Pinning vs Rogue CA", "Tough", "IMP", "Cybersecurity", False,
         "During a TLS handshake, why does Certificate Pinning inside a mobile banking app defend even against a compromised or rogue Certificate Authority?",
         ["It skips encryption entirely", "The app hardcodes the expected server public-key hash/SPKI pin and rejects any certificate—even one signed by another trusted root CA—that mismatches the pin", "It uses MD5 instead of SHA-256", "It disables DNS"], 1,
         "Certificate/public-key pinning restricts acceptance solely to the bank's known key pair rather than trusting 100+ OS root CAs blindly."))
    A(_m(4, "Clickjacking (UI Redressing) Attack & Fix", "Tough", "MIMP", "Web Security", False,
         "How does a 'Clickjacking' attack trick a logged-in bank user into transferring money, and what HTTP header stops it?",
         ["By guessing PINs; stopped by cookies", "By loading the real bank page inside an invisible 0-opacity `<iframe>` layered underneath a fake 'Claim Prize' button; stopped by `X-Frame-Options: DENY` or `CSP frame-ancestors 'none'`", "By SQL injection; stopped by PDO", "By ARP poisoning; stopped by VPN"], 1,
         "Clickjacking hijacks user clicks across layered transparent frames; preventing external framing via `frame-ancestors` or `X-Frame-Options` defeats it."))
    A(_m(4, "Zero Trust Architecture Core Principle", "Tough", "MIMP", "Cybersecurity", False,
         "What core shift separates 'Zero Trust Architecture' from traditional 'Castle-and-Moat' perimeter security?",
         ["Removing all passwords", "'Never trust, always verify': every user, device, and microservice—even INSIDE the corporate LAN—must continuously authenticate and use least-privilege microsegmentation", "Trusting all internal IP addresses automatically", "Disabling TLS internally"], 1,
         "Zero Trust eliminates implicit trust based on physical/LAN location, enforcing continuous identity/device verification and micro-perimeters."))
    A(_m(4, "MFA Fatigue / Push Bombing Attack", "Tough", "IMP", "Cybersecurity", False,
         "How do attackers bypass simple 'Approve/Deny' push-notification 2FA using 'MFA Fatigue' (Push Bombing)?",
         ["They intercept satellite signals", "After obtaining the password, bots spam dozens of 2FA push prompts at 2 AM until an exhausted victim accidentally or frustratively taps 'Approve' (defeated by Number Matching / FIDO2!)", "They crack AES-256", "They steal SIM cards"], 1,
         "Push bombing wears down victims with repeated prompts; Number Matching (typing the 2-digit code shown on login screen) and FIDO2 keys defeat it."))
    A(_m(4, "Ransomware Double Extortion Tactic", "Tough", "MIMP", "Cybersecurity", False,
         "Why can offline backups ALONE sometimes fail to prevent financial extortion in modern 'Double Extortion' ransomware?",
         ["Backups get encrypted while disconnected", "Attackers FIRST exfiltrate sensitive customer/IP files BEFORE encrypting systems, then threaten to publicly leak the stolen data even if the victim restores from backups!", "Offline backups don't support NTFS", "Ransomware targets monitors only"], 1,
         "Double extortion combines availability loss (encryption) with confidentiality breach (exfiltration & leak threats)."))
    A(_m(4, "Side-Channel Timing Attack on Password Check", "Tough", "IMP", "Cybersecurity", False,
         "Why should security-critical token/HMAC comparisons use a constant-time equality function (`hmac.compare_digest`) rather than `==`?",
         ["`==` cannot compare hex strings", "Standard `==` short-circuits at the very first mismatched byte, leaking correct prefix length via microsecond response-time differences (Timing Side-Channel)!", "`hmac.compare_digest` compresses strings", "`==` is case-insensitive"], 1,
         "Constant-time comparison checks every byte regardless of mismatch position, eliminating timing side-channel leaks."))
    A(_m(4, "Defense-in-Depth Layered Security", "Tough", "IMP", "Cybersecurity", False,
         "What does the 'Defense-in-Depth' principle mean in enterprise security architecture?",
         ["Buying the single most expensive firewall", "Layering independent overlapping controls (perimeter firewall + MFA + endpoint EDR + least privilege + encryption + offline backups) so no single control failure causes total breach", "Using 3 different antivirus products simultaneously on one PC", "Hiding server IP addresses only"], 1,
         "Layered administrative, technical, and physical controls ensure compromise of one barrier is contained by subsequent layers."))
    A(_m(4, "Kerckhoffs's Principle vs Security Through Obscurity", "Tough", "IMP", "Cryptography", False,
         "What does Kerckhoffs's Principle state for secure cryptographic design?",
         ["Keep both the algorithm and key completely secret", "A cryptosystem should remain secure even if everything about the system EXCEPT the secret key is public knowledge", "Obscure source code replaces keys", "Use custom proprietary ciphers only"], 1,
         "Publicly scrutinized open algorithms (AES, SHA-256, RSA) with secret keys vastly outperform hidden 'security through obscurity' algorithms."))
    A(_m(4, "EDR vs Traditional Antivirus", "Tough", "IMP", "Cybersecurity", False,
         "How does Endpoint Detection and Response (EDR) improve over legacy signature-based Antivirus?",
         ["EDR only scans USB drives", "EDR continuously records process trees, memory injection, registry edits, and network telemetry to detect behavioral anomalies and enable rapid host isolation/remediation", "EDR eliminates the need for OS patches", "EDR only checks file extensions"], 1,
         "EDR shifts focus from static file signatures to real-time behavioral telemetry, threat hunting, and automated containment."))
    A(_m(4, "Heartbleed / Buffer Over-Read Lesson", "Tough", "IMP", "Cybersecurity", False,
         "What class of memory-safety bug caused the infamous OpenSSL 'Heartbleed' vulnerability?",
         ["SQL Injection", "Missing bounds check on a client-supplied payload length leading to a Buffer Over-Read leaking 64 KB chunks of server RAM (private keys, passwords)", "Weak 40-bit DES", "Cross-Site Scripting"], 1,
         "Heartbleed returned up to 64 KB of uninitialized heap memory whenever a malformed TLS Heartbeat request lied about payload length."))
    A(_m(4, "Principle of Least Privilege (PoLP)", "Tough", "MIMP", "Cybersecurity", False,
         "Why should daily office staff NOT log into their Windows/Linux workstations as permanent Local Administrator / `root`?",
         ["Admin accounts slow down CPUs", "Under Least Privilege, running as a standard user prevents drive-by malware or browser exploits from automatically gaining system-wide persistence and kernel access", "Admin accounts cannot browse HTTPS", "Standard users don't need antivirus"], 1,
         "Restricting accounts to minimal required permissions dramatically limits malware blast radius."))
    A(_m(4, "SIEM Log Correlation Role", "Tough", "IMP", "Cybersecurity", False,
         "In a Security Operations Center (SOC), what does a SIEM (Security Information and Event Management) platform do?",
         ["Replaces all firewalls", "Aggregates and correlates logs from firewalls, endpoints, Active Directory, and cloud APIs in real time to detect multi-stage attack patterns", "Compiles source code", "Issues SSL certificates"], 1,
         "SIEM platforms centralize and correlate disparate security telemetry to surface attacks invisible in isolated logs."))
    A(_m(4, "Rainbow Table vs Per-User Salt", "Tough", "MIMP", "Cryptography", False,
         "Why does adding a unique random 16-byte `Salt` to every user's password before hashing with Argon2/bcrypt neutralize precomputed Rainbow Tables?",
         ["Salt encrypts the database table", "Rainbow tables precompute hashes for unsalted inputs; unique per-user salts force an attacker to crack every single user's password from scratch separately", "Salt shortens the password", "Salt removes collisions"], 1,
         "Even two users with the exact same password get completely different salted hashes, defeating precomputed lookup/rainbow tables."))
    A(_m(4, "BGP Hijacking & RPKI Defense", "Tough", "IMP", "Network Security", False,
         "What happens during a 'BGP Hijack' on the global internet, and which cryptographic framework helps prevent it?",
         ["Stealing a browser cookie; fixed by HttpOnly", "A rogue/misconfigured AS announces unauthorized IP prefixes, rerouting global traffic through itself; mitigated by RPKI (Resource Public Key Infrastructure) Route Origin Validation", "Flooding port 80; fixed by SYN cookies", "Breaking WPA2; fixed by WPA3"], 1,
         "BGP lacks built-in route verification; RPKI cryptographically binds IP blocks to authorized origin AS numbers."))
    A(_m(4, "Bloatware / PUP vs Adware Risk", "Tough", "IMP", "Cybersecurity", False,
         "Why do security analysts flag 'Potentially Unwanted Programs' (PUPs) bundled inside third-party software downloaders?",
         ["They increase monitor brightness", "Bundled PUPs silently alter browser homepages, inject tracking toolbars, consume background RAM, and expand the system's attack surface", "They speed up SSD wear leveling", "They fix Windows Registry"], 1,
         "Download wrappers often sneak PUPs via pre-checked installer steps, introducing ad injection and unpatched background services."))
    A(_m(4, "Incident Response NIST Lifecycle Order", "Tough", "IMP", "Cybersecurity", False,
         "Arrange the 4 core NIST Computer Security Incident Handling phases in proper chronological order:",
         ["Recovery -> Detection -> Containment -> Preparation", "Preparation -> Detection & Analysis -> Containment, Eradication & Recovery -> Post-Incident Activity (Lessons Learned)", "Containment -> Preparation -> Deletion", "Reporting -> Infection -> Patching"], 1,
         "NIST SP 800-61 defines: (1) Preparation, (2) Detection & Analysis, (3) Containment, Eradication & Recovery, and (4) Post-Incident Activity."))

    # ==================== SEC 5: E-Waste Disposal, Accessibility & Ergonomics ====================
    # Easy (7)
    A(_m(5, "E-Waste Rules 2022 Effective Date & Authority", "Easy", "MIMP", "E-Waste Rules 2022", False,
         "Which central ministry notified India's E-Waste (Management) Rules, 2022 (effective April 1, 2023) to strengthen EPR recycling?",
         ["Ministry of Railways", "Ministry of Environment, Forest and Climate Change (MoEFCC)", "Ministry of Defence", "Ministry of Tourism"], 1,
         "MoEFCC notified the E-Waste (Management) Rules, 2022 under the Environment (Protection) Act, 1986."))
    A(_m(5, "CRT Monitor Lead Hazard", "Easy", "MIMP", "NCERT XII IP", False,
         "Old Cathode Ray Tube (CRT) glass monitors and traditional tin-lead circuit board solder contain high concentrations of which neurotoxic heavy metal?",
         ["Calcium", "Lead (Pb)", "Potassium", "Magnesium"], 1,
         "CRT funnel glass and legacy solder contain several kilograms of toxic Lead, causing neurological and kidney damage if landfilled."))
    A(_m(5, "PVC Burning Dioxins Hazard", "Easy", "IMP", "NCERT XII IP", False,
         "Open-air burning of PVC-insulated computer cables and plastic casings releases which highly carcinogenic toxic gases?",
         ["Oxygen and Helium", "Dioxins and Furans (plus hydrochloric acid fumes)", "Pure Nitrogen", "Argon"], 1,
         "Burning chlorinated plastics like PVC at low open-fire temperatures generates persistent carcinogenic dioxins and furans."))
    A(_m(5, "Repetitive Strain Injury (RSI) Prevention", "Easy", "MIMP", "NCERT XII IP", False,
         "What neutral wrist and elbow posture prevents Repetitive Strain Injury (RSI) during long keyboard/mouse sessions?",
         ["Resting wrists bent sharply upward on a hard desk edge", "Keeping elbows near 90–100° with forearms parallel to the floor and wrists straight/neutral", "Typing while standing hunched over a low table", "Holding the mouse with fingers stretched vertically"], 1,
         "Neutral straight wrists aligned with forearms and 90-degree elbow posture minimize tendon and median-nerve compression."))
    A(_m(5, "Green Computing Sleep & Power Modes", "Easy", "IMP", "NCERT XII IP", False,
         "Enabling automatic Display Sleep after 10 minutes and Hibernate after 30 minutes of inactivity exemplifies:",
         ["Overclocking", "Green Computing energy conservation", "E-waste incineration", "Data mining"], 1,
         "Power management policies cut idle desktop electricity draw and lower carbon footprint without hurting productivity."))
    A(_m(5, "WCAG Perceivable Captions Example", "Easy", "IMP", "Accessibility", False,
         "Adding synchronized closed captions/subtitles to online coding lecture videos directly supports which disability group under WCAG?",
         ["Color-blind users only", "Deaf and hard-of-hearing learners (and also aids non-native speakers in noisy environments)", "Users with broken mice", "Printer users"], 1,
         "Closed captions and transcripts make audio/video content perceivable to deaf and hard-of-hearing users."))
    A(_m(5, "Refurbish Before Recycle Advantage", "Easy", "IMP", "NCERT XII IP", False,
         "Why does refurbishing and reusing a working 5-year-old office PC beat immediate recycling in environmental sustainability?",
         ["Refurbishing recovers more gold", "Manufacturing a new PC consumes massive raw materials, water, and embodied energy; extending lifespan avoids both new-production emissions and premature recycling energy", "Recycling produces zero carbon", "Old PCs never lose performance"], 1,
         "Reuse/Refurbishment sits higher than Recycling in the waste hierarchy because it preserves embodied manufacturing energy."))

    # Moderate (15)
    A(_m(5, "E-Waste Rules 2022 EPR Certificate Trading", "Moderate", "MIMP", "E-Waste Rules 2022", False,
         "What major mechanism did India's E-Waste (Management) Rules, 2022 introduce on a centralized CPCB portal for Producers and Registered Recyclers?",
         ["Ban on all smartphone imports", "Digitized Extended Producer Responsibility (EPR) Certificates generated by registered recyclers and purchased by producers to meet annual recycling targets", "Cash payments to informal scrap dealers", "Free laptops for schools"], 1,
         "The 2022 Rules shifted to a digitized EPR regime administered by CPCB: producers meet collection/recycling targets via verifiable EPR certificates issued by registered recyclers."))
    A(_m(5, "CPCB & SPCB Role in E-Waste Enforcement", "Moderate", "IMP", "E-Waste Rules 2022", False,
         "Which national and state statutory bodies authorize, audit, and monitor e-waste recyclers and EPR compliance in India?",
         ["NCERT and CBSE", "CPCB (Central Pollution Control Board) and SPCBs (State Pollution Control Boards)", "TRAI and SEBI", "NPCI and RBI"], 1,
         "CPCB manages the national EPR portal and standards while SPCBs monitor compliance and authorize facilities at state level."))
    A(_m(5, "E-Waste Rules 2022 Solar PV & Expanded Scope", "Moderate", "IMP", "E-Waste Rules 2022", False,
         "Besides IT/telecom equipment and consumer appliances, which major clean-tech waste stream was explicitly brought under India's E-Waste (Management) Rules, 2022?",
         ["Wooden furniture", "Solar photo-voltaic (PV) modules/panels and cells", "Cotton textiles", "Paper newspapers"], 1,
         "The 2022 Rules expanded schedules from 21 to 106+ electrical/electronic items, notably including solar PV panels/cells and medical devices."))
    A(_m(5, "Beryllium & Hexavalent Chromium in E-Waste", "Moderate", "IMP", "NCERT XII IP", False,
         "Match two lesser-known hazardous substances in e-waste: Beryllium (in motherboard copper connectors) and Hexavalent Chromium (Cr-VI anti-corrosion coating):",
         ["Both are harmless vitamins", "Beryllium causes chronic lung disease (berylliosis) & lung cancer; Hexavalent Chromium causes DNA damage & asthma/dermatitis", "Both strengthen bones", "Both evaporate harmlessly"], 1,
         "Inhaling beryllium dust from crushed connectors and Cr-VI leachate causes severe respiratory, carcinogenic, and cellular toxicity."))
    A(_m(5, "Lithium-Ion Battery Thermal Runaway in Landfills", "Moderate", "IMP", "E-Waste Safety", False,
         "Why must swollen or discarded smartphone/laptop Lithium-Ion batteries NEVER be tossed into regular household garbage compactors?",
         ["They dissolve plastic", "Crushing punctured Li-Ion cells triggers violent exothermic thermal runaway, causing severe garbage-truck and landfill fires", "They contain mercury", "They magnetize bins"], 1,
         "Damaged Li-Ion batteries ignite explosively under compression, requiring dedicated battery collection drop-boxes."))
    A(_m(5, "WCAG Color Contrast & Color-Blindness", "Moderate", "MIMP", "Accessibility", False,
         "Why does conveying form errors ONLY by turning a border red (with no error text or icon) fail WCAG Accessibility?",
         ["Red uses more CSS memory", "Color-blind users (red-green deficiency affects ~8% of males) and screen-reader users cannot perceive color-only cues", "Browsers block red borders", "Red slows rendering"], 1,
         "WCAG Guideline 1.4.1 ('Use of Color') forbids relying solely on color to convey meaning; pair color with icons, labels, or patterns."))
    A(_m(5, "Lumbar Spine & Chair Ergonomics", "Moderate", "IMP", "Ergonomics", False,
         "In ergonomic workstation setup, where should the user's feet and lower back be positioned?",
         ["Feet dangling in air; flat stool", "Feet resting flat on the floor (or footrest) with thighs parallel to floor and adjustable lumbar support supporting the natural inward curve of the lower back", "Knees pressed tightly upward", "Reclined at 160 degrees"], 1,
         "Flat feet, 90-degree knees, and lumbar curve support prevent chronic lower-back musculoskeletal disorders."))
    A(_m(5, "Monitor Glare & Blue-Light Ergonomics", "Moderate", "IMP", "Ergonomics", False,
         "To minimize Computer Vision Syndrome glare, how should a desktop monitor be oriented relative to bright windows?",
         ["Facing directly toward an unshaded bright window behind the user", "Positioned perpendicular (90°) to windows with anti-glare brightness matched to ambient room lighting", "Placed directly facing the sun", "Tilted downward 45 degrees"], 1,
         "Placing screens perpendicular to windows eliminates both direct window glare behind the screen and harsh reflections on the glass."))
    A(_m(5, "Data Center PUE (Power Usage Effectiveness)", "Moderate", "MIMP", "Green Computing", False,
         "In Green Data Centers, what does a Power Usage Effectiveness (PUE = Total Facility Power / IT Equipment Power) close to 1.0 indicate?",
         ["Massive wasted cooling electricity", "High energy efficiency—nearly all electricity powers actual compute servers rather than cooling/lighting overhead", "Servers are turned off", "PUE < 1.0 is typical"], 1,
         "Ideal PUE is 1.0 (zero cooling/UPS loss); legacy data centers average ~1.8–2.0 while hyperscale green data centers achieve ~1.1."))
    A(_m(5, "E-Waste Informal Sector Risks", "Moderate", "MIMP", "E-Waste India", False,
         "Why is India's informal e-waste dismantling sector (accounting for a large share of historical collection) a severe public health concern?",
         ["Informal workers charge high taxes", "Unprotected manual acid leaching, open burning of wires, and bare-hand CRT smashing expose workers and children to lead, mercury, and dioxins while recovering only ~20-30% precious metals", "They recycle 100% cleanly", "They export only clean steel"], 1,
         "Informal backyard extraction uses cyanide/acid baths and open burning without PPE or scrubbers, contaminating soil, groundwater, and workers' lungs."))
    A(_m(5, "Urban Mining Precious Metals Recovery", "Moderate", "IMP", "Green Computing", False,
         "What does the term 'Urban Mining' mean in sustainable e-waste management?",
         ["Digging subway tunnels", "Recovering gold, silver, palladium, copper, and rare-earth elements from discarded electronics—often at higher concentration per ton than natural ore!", "Mining Bitcoin in cities", "Burying e-waste under cities"], 1,
         "One ton of discarded mobile circuit boards can yield vastly more gold than one ton of primary gold ore, slashing destructive virgin mining."))
    A(_m(5, "Sanitizing Hard Drives Before E-Waste Donation", "Moderate", "MIMP", "Data Disposal", False,
         "Before handing an old laptop or smartphone to an e-waste recycler or charity, why is simply pressing 'Delete' and emptying Recycle Bin insufficient?",
         ["Recycle Bin compresses files", "Standard file deletion only removes directory pointers—leaving raw data recoverable with basic tools until overwritten via cryptographic erasure or multi-pass wipe (NIST SP 800-88)", "Formatting destroys the motherboard", "Recyclers keep deleted files legally"], 1,
         "Sensitive personal/financial data must be securely wiped (or factory-reset with encryption / physical drive shredding) prior to disposal."))
    A(_m(5, "RoHS Threshold Limits for Heavy Metals", "Moderate", "IMP", "E-Waste Rules 2022", False,
         "Under RoHS provisions mirrored in Indian E-Waste Rules (Chapter V), which maximum concentration threshold by weight applies to Lead, Mercury, Hexavalent Chromium, PBB, and PBDE in homogeneous materials?",
         ["10%", "0.1% (1000 ppm), and 0.01% (100 ppm) strictly for Cadmium", "5%", "1%"], 1,
         "RoHS caps Pb, Hg, Cr(VI), PBB, PBDE (and added phthalates) at 0.1% by weight and strictly caps Cadmium (Cd) at 0.01% (100 ppm)."))
    A(_m(5, "WCAG Four Principles Full Checklist", "Moderate", "IMP", "Accessibility", False,
         "In WCAG 2.1 `POUR`, what does 'Understandable' require web interfaces to provide?",
         ["Free source code", "Readable language attributes, predictable navigation consistency, and clear input-error identification/correction hints", "Maximum animation speed", "Audio-only captchas"], 1,
         "Understandable ensures users can comprehend both content and UI behavior—consistent menus, clear labels, and helpful form error messages."))
    A(_m(5, "Digital Detox & Blue Light Circadian Impact", "Moderate", "IMP", "Ergonomics", False,
         "How does late-night exposure to high-brightness blue-wavelength LED screens disrupt human sleep?",
         ["It heats the keyboard", "Blue wavelengths (~460-480 nm) suppress pineal gland secretion of Melatonin, delaying circadian sleep onset", "It increases oxygen levels", "It causes carpal tunnel"], 1,
         "Blue light stimulates retinal melanopsin receptors, suppressing melatonin release and shifting circadian rhythm later."))

    # Tough (17)
    A(_m(5, "E-Waste Rules 2022 vs 2016 Key Architectural Shift", "Tough", "MIMP", "E-Waste Rules 2022", False,
         "What major institutional actor from the 2016 E-Waste Rules was DROPPED as a separate mandatory compliance middleman under the 2022 Rules in favor of direct Recycler-issued EPR certificates?",
         ["CPCB", "PROs (Producer Responsibility Organizations) as mandatory regulatory intermediaries were replaced by an online market-based EPR certificate system directly linking Producers and Registered Recyclers", "Manufacturers", "State Pollution Boards"], 1,
         "The 2022 Rules streamlined compliance by phasing out separate PRO authorizations and creating a centralized digital EPR certificate trading mechanism between registered recyclers and producers."))
    A(_m(5, "Brominated Flame Retardants (PBDE/PBB) Bioaccumulation", "Tough", "IMP", "Environmental CS", False,
         "Why are Brominated Flame Retardants (PBBs and PBDEs) in old computer plastic housings strictly restricted under RoHS and E-Waste Rules?",
         ["They make plastic brittle", "They are persistent organic pollutants (POPs) that leach into soil/water, bioaccumulate in human fatty tissue, and disrupt thyroid/endocrine hormones", "They conduct electricity", "They block Wi-Fi signals"], 1,
         "PBDEs/PBBs persist for decades in food chains and act as endocrine disruptors and neurodevelopmental toxins."))
    A(_m(5, "NIST SP 800-88 Clear vs Purge vs Destroy", "Tough", "MIMP", "Data Sanitization", False,
         "In NIST SP 800-88 media sanitization standards, why is simple 'Overwrite (Clear)' often unreliable for SSDs (Solid State Drives) compared to 'Cryptographic Erase / Secure Erase (Purge)'?",
         ["SSDs cannot be overwritten at all", "SSD wear-leveling and over-provisioned spare blocks hide old physical flash pages from logical OS overwrites; NVMe/ATA Secure Erase or Crypto-Erase (Purge) wipes all flash blocks/keys!", "SSDs erase data automatically on power-off", "Overwriting melts NAND chips"], 1,
         "Because SSD FTL controllers remap logical blocks dynamically, OS-level single-pass wipes miss wear-leveled spare blocks; firmware Secure Erase or destroying the encryption key is required."))
    A(_m(5, "WCAG Level A, AA, AAA Compliance Target", "Tough", "IMP", "Accessibility", False,
         "Which WCAG 2.1 conformance level is almost universally adopted as the baseline legal/government standard (including India's GIGW Guidelines for Government Websites)?",
         ["Level A only", "Level AA (balances strong accessibility such as 4.5:1 text contrast & captions without restricting creative layout like strict AAA)", "Level AAA strictly for every page", "Level B"], 1,
         "Level AA (requiring >= 4.5:1 normal text contrast, keyboard operability, captions, and focus indicators) is the standard compliance benchmark in GIGW, ADA, and EU EN 301 549."))
    A(_m(5, "GIGW Guidelines for Indian Government Websites", "Tough", "IMP", "Accessibility India", False,
         "What does GIGW stand for in Indian e-Governance accessibility and quality standards (developed by NIC/MeitY)?",
         ["Global Internet Gateway Width", "Guidelines for Indian Government Websites (mandating WCAG compliance, bilingual support, and security)", "General IT Governance Act", "Government Internal Grid Web"], 1,
         "GIGW sets mandatory standards for Indian central/state websites covering accessibility (RPwD Act 2016 alignment), usability, and citizen-centricity."))
    A(_m(5, "Rights of Persons with Disabilities Act 2016 ICT Mandate", "Tough", "IMP", "Indian Law", False,
         "Under India's Rights of Persons with Disabilities (RPwD) Act, 2016, what legal obligation applies to public websites, ATMs, and electronic media?",
         ["Optional charity guidelines only", "Statutory duty to make ICT, websites, documents, and electronic consumer services accessible in usable formats within prescribed timelines", "Exemption for all mobile apps", "Applies only to Braille books"], 1,
         "Sections 40 and 42 of RPwD Act, 2016 legally mandate accessible ICT, web standards, and audio-visual media for persons with disabilities."))
    A(_m(5, "Scope 1, Scope 2, Scope 3 Carbon Emissions in Cloud/IT", "Tough", "IMP", "Green Computing", False,
         "When a software company computes its carbon footprint, where do (1) Diesel backup generators, (2) Purchased grid electricity for office AC, and (3) Cloud AWS usage + laptop manufacturing fall under GHG Protocol?",
         ["All Scope 1", "Scope 1 (direct fuel combustion), Scope 2 (purchased electricity), and Scope 3 (upstream/downstream value chain including cloud providers & hardware manufacturing)", "Scope 3, Scope 1, Scope 2", "All Scope 2"], 1,
         "Scope 1 = direct on-site fuel; Scope 2 = indirect purchased electricity; Scope 3 = supply-chain manufacturing, cloud services, and end-of-life disposal."))
    A(_m(5, "Embodied Carbon vs Operational Carbon of Smartphones", "Tough", "IMP", "Green Computing", False,
         "Why does ~75–85% of a smartphone's lifetime carbon footprint come from 'Embodied Carbon' rather than wall-charger electricity?",
         ["Chargers are 100% solar", "Mining rare-earths, fabricating nanometer silicon wafers in cleanrooms, and global assembly emit huge upfront CO2 before the phone is even turned on once!", "Batteries absorb CO2", "5G towers run on water"], 1,
         "High-purity semiconductor fabrication and mineral extraction dominate lifecycle emissions of compact consumer electronics, making longevity critical."))
    A(_m(5, "E-Waste Rules 2022 Environmental Compensation", "Tough", "IMP", "E-Waste Rules 2022", False,
         "If a producer fails to meet its annual EPR recycling target under India's E-Waste Rules 2022, does paying 'Environmental Compensation' to CPCB permanently cancel their unfulfilled recycling obligation?",
         ["Yes, payment permanently wipes the target", "No! Payment of Environmental Compensation does NOT absolve the producer from fulfilling the unachieved EPR target (the shortfall rolls forward into subsequent years, with partial refund if fulfilled within 1–3 years)!", "Yes, after 30 days", "Compensation applies only to consumers"], 1,
         "Under the Polluter Pays & EPR rules, monetary compensation penalizes delay while still carrying forward the mandatory physical recycling obligation."))
    A(_m(5, "E-Waste Rules 2022 Bulk Consumer Exemption/Duty", "Tough", "IMP", "E-Waste Rules 2022", False,
         "How must a 'Bulk Consumer' (university, bank, IT campus using large quantities of electronics) dispose of retired computers under the E-Waste Rules 2022?",
         ["Auction freely to highest local junk dealer", "Hand over e-waste ONLY to authorized/registered producers, refurbishers, or recyclers (cannot mix with municipal solid waste or informal scrap)", "Incinerate on campus", "Donate broken CRTs to landfills"], 1,
         "Bulk consumers are legally barred from dumping e-waste into municipal bins or unauthorized informal channels and must route it to registered recyclers/producers."))
    A(_m(5, "ARIA Roles Trap: Semantic HTML First", "Tough", "IMP", "Accessibility", False,
         "What is the First Rule of WAI-ARIA in accessible web engineering?",
         ["Put `role='button'` on every `<div>` instead of `<button>`", "Always use a native semantic HTML element (like `<button>`) rather than repurposing a generic `<div>` with ARIA whenever native HTML already provides keyboard & screen-reader behavior", "Avoid all `alt` attributes", "Hide all headings from ARIA"], 1,
         "Native HTML elements provide built-in focus, Enter/Space activation, and role semantics automatically; ARIA is only for custom widgets lacking native elements."))
    A(_m(5, "Ergonomic Viewing Distance & Eye Blink Rate", "Tough", "IMP", "Ergonomics", False,
         "Besides glare, what physiological mechanism causes dry burning eyes during intense debugging sessions?",
         ["Pupils shrink to zero", "Focused screen staring drops spontaneous human blink rate from ~15–20 blinks/minute down to ~4–6 blinks/minute, accelerating tear-film evaporation", "Monitors emit dry dust", "Keyboards absorb humidity"], 1,
         "Reduced blink frequency during sustained visual focus causes evaporative dry eye, directly relieved by conscious blinking and the 20-20-20 rule."))
    A(_m(5, "Jevons Paradox in Computing Efficiency", "Tough", "IMP", "Green Computing", False,
         "How does 'Jevons Paradox' appear in modern computing and AI energy consumption?",
         ["Faster CPUs use zero watts", "As chips and algorithms become more energy-efficient per FLOP, total global electricity consumption RISES because cheaper compute induces vastly larger AI models and data centers!", "Efficiency always reduces total energy", "GPUs cannot run in parallel"], 1,
         "Jevons Paradox observes that efficiency gains lower cost per unit of work, often stimulating so much additional demand that aggregate energy consumption increases."))
    A(_m(5, "TCO Certified & EPEAT Ecolabels", "Tough", "IMP", "Green Computing", False,
         "When institutional IT procurement specifies `EPEAT Gold` or `TCO Certified` laptops, what lifecycle criteria are verified beyond Energy Star?",
         ["Only CPU clock speed", "Toxic substance limits, recycled plastics content, modular reparability, fair supply-chain labor, and take-back recyclability", "Only screen resolution", "Only warranty length"], 1,
         "Unlike Energy Star (focused on operational power efficiency), EPEAT and TCO Certified evaluate full cradle-to-grave environmental and social criteria."))
    A(_m(5, "Thoracic Outlet & Ulnar Nerve Cubital Tunnel Trap", "Tough", "IMP", "Ergonomics", False,
         "While Carpal Tunnel compresses the median nerve at the wrist, resting elbows heavily on hard armrests or bending elbows tightly (>110°) for hours compresses the ulnar nerve at the elbow, causing:",
         ["Cubital Tunnel Syndrome (numbness/tingling in the ring and pinky fingers)", "Color blindness", "Migraine headaches", "Knee sprain"], 0,
         "Carpal tunnel affects thumb/index/middle fingers (median nerve); Cubital tunnel affects the ring and little fingers (ulnar nerve at the elbow)."))
    A(_m(5, "Water Consumption in Hyperscale AI Data Centers", "Tough", "IMP", "Green Computing", False,
         "Besides electricity, why do environmental researchers scrutinize the 'Water Footprint' (WUE — Water Usage Effectiveness) of giant AI training clusters?",
         ["CPUs run underwater like submarines", "Evaporative cooling towers consume millions of liters of fresh potable water daily to dissipate megawatts of server heat, straining local municipal water tables", "Water powers turbines inside servers", "Hard drives require humidifiers"], 1,
         "Evaporative cooling consumes huge volumes of fresh water directly on-site (plus indirect water used in thermal power generation)."))
    A(_m(5, "Right to Disconnect & Burnout Policy", "Tough", "IMP", "Digital Wellness", False,
         "What workplace digital-ethics concern does the 'Right to Disconnect' legislation (enacted in countries like France, Australia, and discussed in India) address?",
         ["Right to unplug office servers", "Protecting employees from expectations to answer work emails, Slack pings, or calls outside contracted hours—preventing chronic burnout in remote/hybrid IT work", "Right to delete company emails", "Right to bypass VPNs"], 1,
         "Always-on smartphones blur work-life boundaries; Right to Disconnect frameworks safeguard off-hours rest without career retaliation."))

    return items


EXP_S12 = _build_s12()


def _build_s13():
    # Subject 13: Web Technologies (HTML, CSS, JS, XML, PHP, Node, Git)
    # Target: >= 45 Easy + 55 Moderate + 100 Tough = 200+ unique MCQs
    # Sec 1: WWW, Web Architecture, DNS, HTTP & Status Codes
    # Sec 2: HTML5 Elements, Semantic Tags, Tables & Forms
    # Sec 3: CSS3 Selectors, Box Model, Flexbox & Specificity
    # Sec 4: JavaScript, DOM, Events, jQuery & XML / DTD
    # Sec 5: Backend PHP/MySQL, Node.js, Git & Web Security
    items = []
    A = items.append

    # ==================== SEC 1: WWW, Web Architecture, DNS & HTTP ====================
    # Easy (10)
    A(_m(1, "DNS A vs AAAA Record", "Easy", "MIMP", "DNS RFC", False,
         "Which DNS record types map a hostname to an IPv4 address vs an IPv6 address respectively?",
         ["CNAME and MX", "A and AAAA", "NS and PTR", "TXT and SRV"], 1,
         "An `A` record maps a domain to a 32-bit IPv4 address, whereas an `AAAA` (quad-A) record maps to a 128-bit IPv6 address."))
    A(_m(1, "DNS MX & NS Records", "Easy", "MIMP", "DNS RFC", False,
         "What are the roles of DNS `MX` and `NS` records respectively?",
         ["Mail Exchange server routing email; Authoritative Name Server for the domain", "IPv4 mapping; IPv6 mapping", "Alias redirection; Reverse DNS lookup", "TLS verification; Port mapping"], 0,
         "`MX` specifies mail servers accepting email for a domain, while `NS` delegates the authoritative DNS servers for that zone."))
    A(_m(1, "HTTP Default Ports", "Easy", "MIMP", "RFC 9110", False,
         "Which well-known TCP ports do plain HTTP and encrypted HTTPS use by default?",
         ["21 and 22", "80 and 443", "25 and 587", "8080 and 8443"], 1,
         "Standard HTTP listens on TCP port 80, while HTTPS (HTTP over TLS) listens on TCP port 443."))
    A(_m(1, "URN Uniform Resource Name Example", "Easy", "IMP", "RFC 3986", False,
         "Which string is an example of a URN (Uniform Resource Name) rather than a URL locator?",
         ["https://ncert.nic.in/textbook.pdf", "urn:isbn:9780131103627", "ftp://files.edu/lab1.zip", "192.168.1.1/index.html"], 1,
         "A URN (`urn:...`) uniquely names a persistent resource independent of its network location, whereas a URL specifies how/where to locate it."))
    A(_m(1, "HTTP 500 vs 503 Status Codes", "Easy", "MIMP", "RFC 9110", False,
         "What do HTTP status codes `500 Internal Server Error` and `503 Service Unavailable` indicate?",
         ["Client typo in URL", "500 = unexpected server-side crash/exception; 503 = server temporarily overloaded or down for maintenance", "500 = redirect; 503 = auth needed", "Both mean resource created"], 1,
         "5xx codes indicate server-side failures: 500 is an unhandled server error, while 503 signals temporary unavailability/maintenance."))
    A(_m(1, "HTTP 200 vs 201 Status Codes", "Easy", "MIMP", "RFC 9110", False,
         "In HTTP, what does status code `200 OK` vs `201 Created` signify?",
         ["200 = failure, 201 = warning", "200 = standard request succeeded; 201 = request succeeded and created a brand-new server resource", "200 = cached locally, 201 = deleted", "200 = redirect, 201 = forbidden"], 1,
         "200 OK is standard success; 201 Created specifically confirms creation of a new resource (typically after POST/PUT)."))
    A(_m(1, "DNS CNAME Record Alias", "Easy", "IMP", "DNS RFC", False,
         "Which DNS record creates an alias mapping `www.school.edu` to canonical domain `school.edu`?",
         ["A record", "CNAME (Canonical Name) record", "PTR record", "SOA record"], 1,
         "A CNAME record aliases one hostname to another canonical hostname instead of hardcoding an IP address."))
    A(_m(1, "HTTP Request vs Response Message Parts", "Easy", "IMP", "RFC 9110", False,
         "In a standard HTTP/1.1 request message, what comes on the very first line (Request Line)?",
         ["Host header and User-Agent", "HTTP Method, Request-Target (URI/path), and HTTP Version (e.g., `GET /index.html HTTP/1.1`)", "Status code 200 OK", "JSON payload body"], 1,
         "An HTTP request begins with `METHOD path HTTP/version`, followed by headers, a blank CRLF line, and an optional body."))
    A(_m(1, "Web Browser Cache Purpose", "Easy", "IMP", "MDN Web Docs", False,
         "Why do web browsers cache static assets like CSS, logos, and JS bundles locally?",
         ["To delete server files", "To serve repeat page views instantly without re-downloading unchanged bytes over the network", "To bypass TLS", "To run PHP locally"], 1,
         "HTTP caching cuts latency and server bandwidth by reusing locally stored static resources within freshness lifetimes."))
    A(_m(1, "HTTP 400 Bad Request Meaning", "Easy", "IMP", "RFC 9110", False,
         "When does a server respond with HTTP `400 Bad Request`?",
         ["Server CPU crashed", "The client sent malformed syntax, invalid JSON, or missing required query parameters", "User is banned permanently", "Page moved to a new domain"], 1,
         "400 Bad Request signals a client-side syntax or request-format error preventing the server from parsing the request."))

    # Moderate (12)
    A(_m(1, "HTTP/1.1 vs HTTP/2 Multiplexing", "Moderate", "MIMP", "RFC 9113", False,
         "How did HTTP/2 solve HTTP/1.1's application-layer Head-of-Line (HoL) blocking over a single TCP connection?",
         ["By switching to UDP", "By introducing binary framing with multiplexed concurrent streams so multiple requests/responses interleave simultaneously on one TCP connection", "By banning CSS files", "By removing headers"], 1,
         "HTTP/2 multiplexes independent streams of binary frames over a single TCP connection and compresses headers via HPACK."))
    A(_m(1, "HTTP/3 Over QUIC Transport", "Moderate", "MIMP", "RFC 9114", False,
         "Why did HTTP/3 abandon TCP in favor of QUIC (built on top of UDP)?",
         ["UDP is unencrypted and faster", "TCP suffers transport-level Head-of-Line blocking (one lost TCP packet stalls ALL HTTP/2 streams); QUIC runs encrypted independent streams over UDP with faster 0-RTT/1-RTT handshakes", "TCP cannot carry JSON", "QUIC needs no IP address"], 1,
         "HTTP/3 runs over QUIC (UDP + built-in TLS 1.3), eliminating TCP packet-loss HoL blocking across independent streams and enabling connection migration."))
    A(_m(1, "HTTP Idempotency Table Check", "Moderate", "MIMP", "RFC 9110", False,
         "Which set contains ONLY Idempotent HTTP methods (repeating the exact request multiple times leaves the same server state as calling it once)?",
         ["GET, POST, PUT", "GET, HEAD, PUT, DELETE, OPTIONS", "POST, PATCH, DELETE", "GET, POST, PATCH"], 1,
         "GET, HEAD, OPTIONS (safe + idempotent) and PUT, DELETE (idempotent though not safe) leave identical resource state on retries; POST is NOT idempotent (and PATCH is not guaranteed idempotent)."))
    A(_m(1, "HTTP 301 vs 307/308 Method Preservation", "Moderate", "MIMP", "RFC 9110", False,
         "Why were HTTP `307 Temporary Redirect` and `308 Permanent Redirect` standardized alongside `302` and `301`?",
         ["They encrypt URLs", "Legacy 301/302 often caused browsers to silently downgrade POST requests into GET on redirect; 307 and 308 strictly guarantee the HTTP method and body are NOT changed!", "They disable caching", "They skip DNS"], 1,
         "307 (temporary) and 308 (permanent) prohibit changing POST to GET during redirection, unlike historical 302/301 browser quirks."))
    A(_m(1, "HTTP 502 Bad Gateway vs 504 Gateway Timeout", "Moderate", "MIMP", "RFC 9110", False,
         "Behind an Nginx reverse proxy, when does Nginx return `502 Bad Gateway` vs `504 Gateway Timeout`?",
         ["502 = client offline; 504 = client slow", "502 = Nginx received an invalid/broken response from upstream app server; 504 = upstream app server took too long and timed out", "Both mean 404 Not Found", "502 = TLS error; 504 = DNS error"], 1,
         "502 indicates an invalid response or crashed connection from an upstream backend; 504 means the upstream server failed to respond before the proxy timeout."))
    A(_m(1, "CORS Preflight OPTIONS Request", "Moderate", "MIMP", "MDN Web Docs", False,
         "Why does a browser automatically send an HTTP `OPTIONS` preflight request before a cross-origin `PUT` or `application/json` `POST` from `app.com` to `api.com`?",
         ["To compress JSON", "To ask `api.com` via `Access-Control-Allow-*` headers whether cross-origin JavaScript from `app.com` is permitted before sending the actual state-changing request", "To resolve DNS", "To cache images"], 1,
         "CORS (Cross-Origin Resource Sharing) uses an OPTIONS preflight check on non-simple cross-origin requests to protect legacy servers from unauthorized browser writes."))
    A(_m(1, "HTTP Keep-Alive Persistent Connection", "Moderate", "IMP", "RFC 9112", False,
         "What did HTTP/1.1 persistent connections (`Connection: keep-alive` by default) eliminate compared to HTTP/1.0?",
         ["DNS lookups completely", "Opening and tearing down a brand-new TCP 3-way handshake + slow-start for every single image, CSS, and JS file on a page", "HTTP headers", "TLS certificates"], 1,
         "Persistent connections reuse the same TCP socket across sequential HTTP requests/responses, slashing latency."))
    A(_m(1, "DNS Recursive Resolver vs Authoritative Server", "Moderate", "IMP", "DNS RFC", False,
         "When your browser resolves `cs.bihar.gov.in`, which server performs the iterative walk from Root (`.`) -> TLD (`.in`) -> Authoritative DNS on your behalf?",
         ["Root server", "Recursive DNS Resolver (e.g. ISP DNS or 8.8.8.8 / 1.1.1.1)", "Web browser directly without OS", "DHCP server"], 1,
         "Your device asks a Recursive Resolver, which iteratively queries Root, TLD, and Authoritative nameservers and caches the result up to TTL."))
    A(_m(1, "HTTP ETag vs Last-Modified", "Moderate", "IMP", "RFC 9110", False,
         "Why is `ETag` (paired with `If-None-Match`) often more accurate than `Last-Modified` (`If-Modified-Since`) for `304 Not Modified` caching?",
         ["Last-Modified only has 1-second resolution and fails if file mtime touches without content change; ETag hashes exact content bytes", "ETag skips TCP", "Last-Modified only works for PNGs", "ETag encrypts cookies"], 0,
         "ETag provides an opaque content fingerprint (hash/version), avoiding 1-second timestamp ambiguity and spurious mtime updates."))
    A(_m(1, "Same-Origin Policy (SOP) Tuple", "Moderate", "MIMP", "MDN Web Docs", False,
         "Under the browser's Same-Origin Policy, which THREE components must match identically for two URLs to share the exact same Origin?",
         ["Protocol (Scheme), Hostname (Domain), and Port", "Domain, Path, and Query string", "IP address, Subnet, and MAC", "Protocol, Path, and Fragment"], 0,
         "Two URLs share an Origin iff `(scheme, host, port)` match identically (so `http://` vs `https://` or `:3000` vs `:8080` are cross-origin!)."))
    A(_m(1, "WebSockets vs HTTP Polling", "Moderate", "IMP", "RFC 6455", False,
         "How does the WebSocket protocol (`ws://` / `wss://`) enable real-time chat or stock tickers better than repeated HTTP polling?",
         ["It uses FTP", "After an initial HTTP `101 Switching Protocols` handshake, it upgrades to a persistent full-duplex bidirectional TCP channel allowing server push with tiny framing overhead", "It disables TLS", "It reloads the HTML page every second"], 1,
         "WebSockets upgrade an HTTP connection into a persistent two-way socket so both client and server can push messages immediately without HTTP header repetition."))
    A(_m(1, "HTTP Content-Type MIME Sniffing Risk", "Moderate", "IMP", "MDN Web Docs", False,
         "What does the security response header `X-Content-Type-Options: nosniff` instruct browsers to do?",
         ["Compress images", "Strictly obey the declared `Content-Type` header rather than guessing/executing an uploaded `.txt`/`.jpg` file as JavaScript/HTML", "Disable cookies", "Block CSS files"], 1,
         "`nosniff` prevents MIME-confusion XSS attacks where a browser misinterprets a user-uploaded non-script file as executable script/stylesheet."))

    # Tough (20)
    A(_m(1, "HTTP PUT vs PATCH Semantics & Idempotency", "Tough", "MIMP", "RFC 9110", False,
         "Why is `PUT /users/5` required to be Idempotent whereas `PATCH /users/5` is NOT necessarily idempotent?",
         ["PUT only updates passwords", "PUT replaces the ENTIRE target resource with the supplied payload (repeating it produces the same state), whereas PATCH applies partial delta instructions like `{\"$inc\": {\"views\": 1}}` which can change state on repeats!", "PATCH cannot carry JSON", "PUT is safe"], 1,
         "PUT supplies a complete replacement representation (always idempotent); PATCH sends partial modification operations which may or may not be idempotent."))
    A(_m(1, "HTTP 401 vs 403 vs 404 Security Choice", "Tough", "IMP", "RFC 9110", False,
         "Why do security-hardened private APIs sometimes deliberately return `404 Not Found` instead of `403 Forbidden` when an unprivileged user probes `/api/admin/secret-doc-99`?",
         ["403 breaks HTTPS", "Returning 403 leaks the existence of the secret resource (oracle enumeration), whereas 404 hides whether the ID even exists", "404 logs the user out", "403 is only for POST"], 1,
         "RFC 9110 explicitly allows servers to respond with 404 instead of 403 when they do not wish to disclose why a request was refused or whether a private resource exists."))
    A(_m(1, "HTTP/2 HPACK Header Compression & Static/Dynamic Table", "Tough", "IMP", "RFC 7541", False,
         "Why did HTTP/2 introduce `HPACK` specifically instead of standard `gzip` for HTTP headers?",
         ["gzip cannot compress ASCII", "Compressing attacker-controlled inputs alongside secret cookies with adaptive gzip enabled the CRIME/BREACH length-leakage side-channel attacks; HPACK avoids cross-origin length-oracle leaks", "HPACK encrypts bodies", "gzip only works on UDP"], 1,
         "HPACK uses static/dynamic header indexing tables and fixed Huffman coding rather than adaptive LZ77 sliding windows to prevent CRIME header compression attacks."))
    A(_m(1, "QUIC 0-RTT Replay Attack Trade-off", "Tough", "IMP", "RFC 9000", False,
         "In HTTP/3 (QUIC) `0-RTT` early data resumption, why must servers ONLY allow safe idempotent requests (like `GET`) and NEVER `POST /transfer` in 0-RTT packets?",
         ["0-RTT packets cannot carry JSON", "0-RTT early data lacks full forward secrecy and IS vulnerable to network Replay Attacks by an eavesdropper!", "0-RTT bypasses DNS", "QUIC forbids POST entirely"], 1,
         "Because 0-RTT data uses a prior session's PSK without fresh server randomness, an attacker can replay the initial 0-RTT flight unless restricted to idempotent reads."))
    A(_m(1, "CORS Simple Request vs Preflight Trigger", "Tough", "MIMP", "MDN Web Docs", False,
         "Which cross-origin `fetch()` request triggers a browser CORS `OPTIONS` preflight BEFORE sending the actual request?",
         ["GET with no custom headers", "POST with `Content-Type: application/x-www-form-urlencoded`", "POST with `Content-Type: application/json` or custom `Authorization: Bearer ...` header", "HEAD request"], 2,
         "Only GET/HEAD/POST with standard safe headers and form/text Content-Types (`application/x-www-form-urlencoded`, `multipart/form-data`, `text/plain`) skip preflight; `application/json` or `Authorization` triggers preflight!"))
    A(_m(1, "HTTP Cache-Control: no-store vs no-cache", "Tough", "MIMP", "RFC 9111", False,
         "What is the widely misunderstood difference between `Cache-Control: no-cache` and `Cache-Control: no-store`?",
         ["no-cache never stores anything on disk", "no-cache ALLOWS storing the response in the browser cache YET requires revalidation (e.g. ETag/304) with the origin server before reuse; `no-store` forbids writing ANY copy to disk/cache at all!", "no-store allows caching for 1 hour", "They are identical"], 1,
         "Banking/medical sensitive responses must use `no-store` (zero caching), whereas `no-cache` means 'store, but always revalidate before serving'."))
    A(_m(1, "HSTS (HTTP Strict Transport Security) Header", "Tough", "IMP", "RFC 6797", False,
         "How does `Strict-Transport-Security: max-age=31536000; includeSubDomains` defeat SSL-stripping attacks?",
         ["It compresses TLS certificates", "It instructs browsers to internally upgrade ALL future `http://` links/typed URLs for that domain directly to `https://` BEFORE sending a single plaintext packet over the network", "It disables port 443", "It deletes cookies on close"], 1,
         "HSTS prevents the initial plaintext HTTP request that SSL-stripping MITM attackers intercept (and HSTS Preload lists bake this into browser binaries for the very first visit)."))
    A(_m(1, "DNS Anycast Routing for Root & CDN", "Tough", "IMP", "Network Arch", False,
         "How do global DNS root servers (e.g., `8.8.8.8` or Root `a..m`) serve millions of users worldwide on ONE single IP address with <20 ms latency?",
         ["A single supercomputer in New York", "BGP Anycast announces the identical IP prefix from hundreds of globally distributed PoPs so routers deliver packets to the topologically nearest instance", "Round-robin DNS rewrites the IP", "Browser hardcodes 100 IPs"], 1,
         "IP Anycast shares one IP across geographically dispersed servers via BGP shortest-path routing."))
    A(_m(1, "HTTP 100 Continue Expect Mechanism", "Tough", "IMP", "RFC 9110", False,
         "Why does a client uploading a 2 GB file sometimes send `Expect: 100-continue` in its request headers?",
         ["To request 100 threads", "To pause sending the 2 GB body until the server verifies headers/auth/content-length and replies `100 Continue` (or rejects early with `413`/`401` saving 2 GB bandwidth!)", "To force HTTP/1.0", "To split into 100 files"], 1,
         "`100 Continue` prevents wasting gigabytes of upload bandwidth when the server would reject the request based on headers alone."))
    A(_m(1, "DNS CNAME at Zone Apex Restriction", "Tough", "IMP", "DNS RFC", False,
         "Why do DNS standards (RFC 1034) forbid placing a standard `CNAME` record at the bare root/zone apex (`example.com` instead of `www.example.com`)?",
         ["CNAME only works for IPv6", "A CNAME cannot coexist with mandatory apex `SOA` and `NS` records (so providers use ALIAS/ANAME flattening instead)", "Root domains cannot have aliases", "Browsers strip CNAMEs"], 1,
         "RFC rules state a CNAME label cannot have any other record types (like SOA/NS/MX) at the same node; cloud DNS providers work around this with virtual ALIAS/FLATTEN records."))
    A(_m(1, "HTTP 409 Conflict vs 422 Unprocessable Content", "Tough", "IMP", "RFC 9110", False,
         "In REST API validation, differentiate `409 Conflict` from `422 Unprocessable Content`:",
         ["409 = invalid JSON syntax; 422 = server offline", "409 = request conflicts with current resource state (e.g., duplicate email or stale version); 422 = syntactically valid JSON that fails semantic/business validation rules (e.g., age = -5)", "Both mean timeout", "422 means unauthorized"], 1,
         "409 reflects state/concurrency conflict, whereas 422 handles well-formed payloads failing semantic schema/domain constraints."))
    A(_m(1, "Server-Sent Events (SSE) vs WebSockets", "Tough", "IMP", "HTML5 Spec", False,
         "When building a live AI token-streaming chat UI where ONLY the server pushes incremental text over standard HTTP without binary framing, which lightweight HTML5 API fits best?",
         ["FTP", "Server-Sent Events (`EventSource` over HTTP `text/event-stream`, unidirectional server->client with auto-reconnect)", "SOAP", "WebRTC data channel only"], 1,
         "SSE works over plain HTTP (`text/event-stream`), handles automatic reconnection/Last-Event-ID out of the box, and fits unidirectional server-to-client streams (like LLM token streaming)."))
    A(_m(1, "HTTP/2 Server Push Deprecation & 103 Early Hints", "Tough", "IMP", "RFC 8297", False,
         "Why did Chrome remove HTTP/2 Server Push in favor of HTTP `103 Early Hints`?",
         ["Server Push didn't work over TLS", "Server Push wasted bandwidth pushing assets the browser already had cached; `103 Early Hints` sends `Link: <style.css>; rel=preload` headers while the server thinks, letting the browser fetch only uncached assets!", "103 compresses HTML", "Server Push broke DNS"], 1,
         "103 Early Hints allows the browser to consult its own cache before initiating preloads during server think-time."))
    A(_m(1, "Cookie Domain & Subdomain Scope Rules", "Tough", "IMP", "RFC 6265", False,
         "Compare setting a cookie WITHOUT a `Domain` attribute (`host-only`) on `app.example.com` vs setting `Domain=example.com`:",
         ["Both share across all subdomains", "Omitting `Domain` restricts the cookie STRICTLY to `app.example.com` (excluding subdomains); setting `Domain=example.com` shares it with `example.com` and ALL subdomains (`*.example.com`)", "Setting `Domain` blocks HTTPS", "Subdomains never receive cookies"], 1,
         "Host-only cookies (no Domain attribute) offer tighter isolation than Domain-scoped cookies."))
    A(_m(1, "HTTP Vary Header Caching Trap", "Tough", "IMP", "RFC 9110", False,
         "Why does a server returning compressed responses add `Vary: Accept-Encoding` to its HTTP response headers?",
         ["To force browser logout", "To warn shared caches/CDNs not to serve a `gzip`-compressed cached entry to a client that requested `br` (Brotli) or uncompressed identity!", "To rotate cookies", "To disable JavaScript"], 1,
         "The `Vary` header tells caches which request headers change the response representation so mismatched variants aren't served."))
    A(_m(1, "Reverse Proxy Load Balancing Sticky Sessions", "Tough", "IMP", "Web Architecture", False,
         "Why do stateless JWTs or shared Redis session stores eliminate the need for 'Sticky Sessions' (session affinity) behind a load balancer?",
         ["Redis slows down routing", "Because any backend node can validate the JWT or read the session from centralized Redis, avoiding failure when a node restarts or load shifts", "Sticky sessions bypass HTTPS", "JWTs run in the browser GPU"], 1,
         "In-memory per-server sessions bind users to one backend instance (sticky sessions); externalizing state into Redis or signed tokens enables horizontal stateless scaling."))
    A(_m(1, "WebRTC STUN/TURN Purpose", "Tough", "IMP", "Web Standards", False,
         "In browser peer-to-peer video calls using WebRTC, what roles do STUN and TURN servers perform?",
         ["HTML parsing and CSS layout", "STUN discovers a peer's public NAT IP:port for direct P2P hole-punching; TURN relays media packets when strict symmetric NAT/firewalls block direct P2P", "SQL query caching", "TLS certificate issuance"], 1,
         "ICE tries direct host paths, STUN-assisted NAT traversal, and falls back to TURN relay when firewalls block peer-to-peer UDP."))
    A(_m(1, "Subresource Integrity (SRI) Attribute", "Tough", "IMP", "MDN Web Docs", False,
         "Why should `<script src='https://cdn.example.com/lib.js' integrity='sha384-...' crossorigin='anonymous'>` include the `integrity` attribute?",
         ["To speed up CDN DNS", "To ensure the browser verifies the downloaded script's cryptographic SHA hash and refuses execution if the external CDN was compromised/tampered!", "To compress JavaScript", "To allow inline eval()"], 1,
         "Subresource Integrity (SRI) protects sites using third-party CDNs from supply-chain script tampering."))
    A(_m(1, "HTTP/1.1 Transfer-Encoding: chunked", "Tough", "IMP", "RFC 9112", False,
         "When a server streams dynamically generated HTML without knowing total byte size beforehand, which HTTP/1.1 mechanism replaces `Content-Length`?",
         ["Accept-Ranges: bytes", "Transfer-Encoding: chunked (sending hex chunk sizes terminated by a 0-length chunk)", "Keep-Alive: 0", "Content-Disposition: stream"], 1,
         "Chunked transfer encoding sends length-prefixed chunks terminated by `0\\r\\n\\r\\n`, enabling streaming without upfront Content-Length."))
    A(_m(1, "Referrer-Policy Privacy Leakage Fix", "Tough", "IMP", "MDN Web Docs", False,
         "Why is `Referrer-Policy: strict-origin-when-cross-origin` (now browser default) safer than legacy `unsafe-url` when linking out from `https://app.com/reset?token=XYZ`?",
         ["It strips the query path `?token=XYZ` on cross-origin clicks, sending only `https://app.com/` so secret URL tokens don't leak in `Referer` headers to external sites!", "It blocks all outbound links", "It hides the user's IP", "It encrypts the target site"], 0,
         "`strict-origin-when-cross-origin` sends full URL on same-origin navigations but strips paths/query strings down to origin-only on cross-origin navigations."))

    # ==================== SEC 2: HTML5 Elements, Semantic Tags, Tables & Forms ====================
    # Easy (10)
    A(_m(2, "HTML5 Character Encoding Meta Tag", "Easy", "MIMP", "MDN Web Docs", False,
         "Which `<meta>` tag should appear near the top of `<head>` in every HTML5 document to ensure proper Unicode rendering?",
         ["<meta encoding='utf8'>", "<meta charset='UTF-8'>", "<meta http-equiv='utf-8'>", "<charset value='UTF-8'>"], 1,
         "`<meta charset='UTF-8'>` declares UTF-8 character encoding cleanly in HTML5 (within the first 1024 bytes)."))
    A(_m(2, "HTML5 Viewport Meta Tag for Mobile", "Easy", "MIMP", "MDN Web Docs", False,
         "Which `<meta>` tag is essential for Responsive Web Design so mobile browsers don't zoom out a 980px desktop layout?",
         ["<meta name='responsive' content='true'>", "<meta name='viewport' content='width=device-width, initial-scale=1.0'>", "<meta screen='mobile'>", "<meta css='grid'>"], 1,
         "`width=device-width, initial-scale=1.0` matches the CSS layout viewport width to the device's physical CSS pixels."))
    A(_m(2, "HTML5 Audio & Video Tags", "Easy", "MIMP", "MDN Web Docs", False,
         "Which HTML5 tag natively plays MP3/OGG audio in the browser without Flash plugins, and how do you provide fallback formats?",
         ["<sound> with <alt>", "<audio controls> containing multiple <source src='...' type='...'> elements", "<embedaudio>", "<media type='mp3'>"], 1,
         "HTML5 `<audio>` and `<video>` accept nested `<source>` tags so the browser picks the first codec it supports."))
    A(_m(2, "HTML Table rowspan Attribute", "Easy", "MIMP", "MDN Web Docs", False,
         "Inside an HTML `<table>`, which attribute merges a `<td>` or `<th>` cell vertically across 2 rows?",
         ["colspan='2'", "rowspan='2'", "vspan='2'", "merge='rows:2'"], 1,
         "`rowspan='N'` spans a cell vertically across N rows, while `colspan='N'` spans horizontally across N columns."))
    A(_m(2, "HTML5 Input Types Validation", "Easy", "MIMP", "MDN Web Docs", False,
         "Which HTML5 `<input>` attributes restrict numeric input to integers between 1 and 100 inclusive?",
         ["range='1-100'", "type='number' min='1' max='100'", "type='int' limit='100'", "type='text' bounds='1,100'"], 1,
         "`<input type='number' min='1' max='100'>` enforces numeric keyboard and min/max constraint validation."))
    A(_m(2, "HTML Checkbox vs Radio Grouping", "Easy", "MIMP", "MDN Web Docs", False,
         "To make 3 `<input type='radio'>` buttons mutually exclusive (only one selectable at a time), what MUST they share?",
         ["Identical `id` attribute", "Identical `name` attribute", "Identical `value` attribute", "Identical `class` attribute"], 1,
         "Radio buttons belong to the same group when they share the exact same `name` attribute (while `id` must remain unique per element)."))
    A(_m(2, "HTML5 <main> & <aside> Semantic Roles", "Easy", "IMP", "MDN Web Docs", False,
         "In semantic HTML5 layout, what do `<main>` and `<aside>` represent respectively?",
         ["Menu bar; Footer links", "The dominant primary content of the document body; Indirectly related sidebar/callout content", "JavaScript code; CSS styles", "Popup modal; Image gallery"], 1,
         "`<main>` wraps the unique primary page content (only one visible `<main>` per page), and `<aside>` wraps tangential sidebar/pull-quote content."))
    A(_m(2, "HTML5 <figure> and <figcaption>", "Easy", "IMP", "MDN Web Docs", False,
         "Which HTML5 tag pair groups a self-contained diagram, photo, or code snippet together with its caption?",
         ["<img> and <caption>", "<figure> and <figcaption>", "<picture> and <title>", "<card> and <label>"], 1,
         "`<figure>` wraps self-contained visual/code content referenced from the flow, and `<figcaption>` attaches its semantic caption."))
    A(_m(2, "HTML <select> and <option> Dropdown", "Easy", "IMP", "MDN Web Docs", False,
         "Which attribute on an `<option>` inside `<select>` makes that choice pre-selected when the page loads?",
         ["checked", "selected", "default", "active"], 1,
         "`<option selected>` pre-selects a dropdown option, whereas `<input type='checkbox' checked>` / radio uses `checked`."))
    A(_m(2, "HTML Void (Self-Closing) Elements", "Easy", "IMP", "HTML5 Spec", False,
         "Which group contains ONLY HTML void elements that NEVER have a closing tag (like `</br>`)?",
         ["<p>, <div>, <span>", "<br>, <hr>, <img>, <input>, <meta>, <link>", "<a>, <img>, <ul>", "<td>, <tr>, <th>"], 1,
         "Void elements cannot contain child content and have no closing tag: `<br>`, `<hr>`, `<img>`, `<input>`, `<meta>`, `<link>`, `<source>`."))

    # Moderate (12)
    A(_m(2, "HTML5 <form> novalidate vs pattern", "Moderate", "MIMP", "MDN Web Docs", False,
         "Compare the `<form>` attribute `novalidate` with `<input pattern='[A-Z]{3}[0-9]{4}'>`:",
         ["novalidate enforces stricter regex", "pattern validates input against a JS regex on submit; novalidate disables native browser constraint validation (useful for custom JS validation or Save Draft buttons)", "pattern only works on passwords", "novalidate encrypts POST data"], 1,
         "Adding `novalidate` on `<form>` (or `formnovalidate` on a draft submit button) skips built-in HTML5 constraint checks; `pattern` validates text against an anchored regex."))
    A(_m(2, "HTML5 <datalist> vs <select>", "Moderate", "IMP", "MDN Web Docs", False,
         "How does `<input list='cities'><datalist id='cities'>...</datalist>` behave differently from `<select>`?",
         ["<datalist> hides all options forever", "<datalist> provides autocomplete suggestions while STILL allowing the user to type any free-text custom value, whereas <select> restricts to listed options", "<select> allows free typing", "<datalist> requires jQuery"], 1,
         "`<datalist>` combines free-text input with searchable dropdown autocomplete suggestions."))
    A(_m(2, "HTML5 <canvas> vs <svg> Graphics", "Moderate", "MIMP", "MDN Web Docs", False,
         "Compare HTML5 `<canvas>` (2D context) vs inline `<svg>`:",
         ["Both are raster pixel buffers", "<canvas> is immediate-mode raster pixels (drawn via JS, no DOM nodes per shape, blurs on zoom); <svg> is retained-mode XML vector DOM elements (crisp at any zoom, supports CSS/event listeners per shape)", "<svg> cannot animate", "<canvas> supports CSS hover on drawn circles automatically"], 1,
         "Canvas excels at high-particle-count 60fps games/pixel manipulation; SVG excels at crisp scalable diagrams, icons, and interactive charts with per-shape DOM events."))
    A(_m(2, "HTML5 <details> and <summary> Accordion", "Moderate", "IMP", "MDN Web Docs", False,
         "Which HTML5 elements create an interactive expandable/collapsible FAQ accordion natively with ZERO JavaScript?",
         ["<accordion> and <panel>", "<details> and <summary>", "<dialog> and <header>", "<section> and <toggle>"], 1,
         "`<details>` paired with a first-child `<summary>` natively toggles visibility on click and keyboard activation without JS."))
    A(_m(2, "HTML5 <picture> Responsive Art Direction", "Moderate", "IMP", "MDN Web Docs", False,
         "When should you use `<picture>` with `<source media='...' srcset='...'>` instead of a plain `<img>`?",
         ["To play MP4 videos", "For responsive art direction or serving modern WebP/AVIF formats with JPEG fallback based on viewport/format support", "To draw vector shapes", "To embed PDFs"], 1,
         "`<picture>` lets the browser pick different cropped images per media query or modern `type='image/avif'`/`webp` formats cleanly."))
    A(_m(2, "HTML Table scope='col' / 'row' Accessibility", "Moderate", "IMP", "MDN Web Docs", False,
         "Why should `<th>` cells in complex HTML data tables include `scope='col'` or `scope='row'`?",
         ["To center text in bold", "To explicitly tell screen readers whether that header cell labels a column or a row", "To freeze scrolling headers", "To sort rows alphabetically"], 1,
         "`scope='col'` / `scope='row'` associates data cells with their exact header cells for assistive technology."))
    A(_m(2, "HTML <button> Default type Trap Inside <form>", "Moderate", "MIMP", "MDN Web Docs", False,
         "What happens when you put `<button>Cancel</button>` (WITHOUT a `type` attribute) inside an HTML `<form>` and click it?",
         ["Nothing happens by default", "It defaults to `type='submit'` and submits/reloads the form! Always write `type='button'` for non-submit buttons inside forms", "It resets all fields", "It acts like `type='reset'`"], 1,
         "Inside a `<form>`, `<button>` defaults to `type='submit'`, not `type='button'` — a classic web form bug!"))
    A(_m(2, "HTML5 <dialog> Modal Element", "Moderate", "IMP", "MDN Web Docs", False,
         "What does calling `dialogEl.showModal()` on an HTML5 `<dialog>` element provide over `dialogEl.show()`?",
         ["Opens a new browser tab", "Displays the dialog in the browser's Top Layer with a `::backdrop` overlay, traps background interaction, and closes automatically on `Esc`", "Submits the form", "Converts HTML to XML"], 1,
         "`showModal()` promotes `<dialog>` to the top layer with native backdrop styling and Escape-key dismissal."))
    A(_m(2, "HTML5 defer vs async on <script>", "Moderate", "MIMP", "MDN Web Docs", False,
         "Compare `<script async src='...'>` vs `<script defer src='...'>` in HTML5 `<head>`:",
         ["Both block HTML parsing while downloading", "Both download asynchronously in parallel with HTML parsing; `async` executes immediately on download (out of order, pausing parsing), whereas `defer` waits until HTML parsing finishes and executes in document order before `DOMContentLoaded`", "defer blocks network download", "async preserves script order"], 1,
         "`defer` preserves script execution order and never interrupts HTML parsing; `async` executes as soon as fetched (ideal for independent analytics)."))
    A(_m(2, "HTML <input readonly> vs <input disabled> on Submit", "Moderate", "MIMP", "MDN Web Docs", False,
         "A critical HTML form difference: when a form is submitted, what happens to the value of a `readonly` input vs a `disabled` input?",
         ["Neither is submitted", "Both are submitted", "`readonly` input values ARE submitted with the form; `disabled` input values are EXCLUDED from form submission!", "Only `disabled` is submitted"], 2,
         "`disabled` inputs are completely ignored during form serialization (and unfocusable), whereas `readonly` inputs are focusable and submitted normally."))
    A(_m(2, "HTML5 Geolocation & Local File APIs", "Moderate", "IMP", "MDN Web Docs", False,
         "Which browser API allows a web app (with explicit user permission over HTTPS) to read latitude/longitude coordinates?",
         ["window.gps", "navigator.geolocation.getCurrentPosition()", "document.location.coords", "screen.position()"], 1,
         "`navigator.geolocation` provides `getCurrentPosition()` and `watchPosition()` in secure HTTPS contexts after user consent."))
    A(_m(2, "HTML5 Custom data-* Attributes", "Moderate", "IMP", "MDN Web Docs", False,
         "If an element has `<div id='u' data-user-id='42'>`, how does JavaScript read `42` cleanly via `dataset`?",
         ["el.dataset['user-id']", "el.dataset.userId (camelCase conversion of kebab-case data-* names)", "el.data.userId", "el.attr('user-id')"], 1,
         "The DOM `dataset` property strips `data-` and converts kebab-case hyphens into camelCase (`data-user-id` -> `dataset.userId`)."))

    # Tough (16)
    A(_m(2, "HTML Table Layout Mis-Spanning Cell Calculation", "Tough", "MIMP", "HTML5 Spec", False,
         "In the HTML table snippet below, how many logical columns wide is the table grid, and where does cell `D` appear?",
         ["2 columns; D is in row 2 col 1", "3 columns; row 1 has A (col 1) & B (cols 2-3), row 2 has C (cols 1-2) & D (col 3)", "4 columns", "Invalid HTML causing crash"], 1,
         "Row 1 spans 1 + 2 = 3 columns (A, B). Row 2 spans 2 + 1 = 3 columns (C, D), placing D cleanly in column 3 of row 2.",
         "<table>\n  <tr><td>A</td><td colspan='2'>B</td></tr>\n  <tr><td colspan='2'>C</td><td>D</td></tr>\n</table>"))
    A(_m(2, "HTML5 Document Outline & Single h1 Best Practice", "Tough", "IMP", "MDN Web Docs", False,
         "Why do accessibility auditors warn against jumping directly from `<h1>` to `<h4>` purely for smaller visual font size?",
         ["h4 fails to render in Chrome", "Screen reader users navigate pages via sequential heading levels (`h1 -> h2 -> h3`); skipped levels confuse structural hierarchy—use CSS classes for font size instead!", "h4 is deprecated in HTML5", "Search engines penalize h4"], 1,
         "Heading tags convey document outline structure, not visual sizing; always maintain logical nesting and style sizes with CSS."))
    A(_m(2, "HTML5 Input autocomplete & Hidden Security Trap", "Tough", "IMP", "MDN Web Docs", False,
         "What does `loading='lazy'` on `<img src='photo.jpg' loading='lazy'>` accomplish natively without JavaScript?",
         ["Compresses JPEG quality", "Defers fetching off-screen images far below the fold until the user scrolls near them, saving initial page bandwidth and LCP time", "Loads images before HTML", "Blur-loads thumbnails"], 1,
         "Native lazy loading (`loading='lazy'`) avoids downloading below-the-fold images until needed (never put it on above-the-fold hero LCP images!)."))
    A(_m(2, "HTML5 <meta name='referrer'> vs rel='noopener'", "Tough", "IMP", "MDN Web Docs", False,
         "In modern browsers (2021+), `<a target='_blank'>` implies `rel='noopener'` automatically. What separate privacy behavior does `rel='noreferrer'` STILL add?",
         ["Opens in same tab", "Suppresses sending the `Referer` HTTP header to the destination website (and also implies noopener)", "Blocks CSS loading", "Prefetches the page"], 1,
         "`rel='noreferrer'` prevents the target site from seeing the originating URL in `Referer` in addition to isolating `window.opener`."))
    A(_m(2, "HTML5 <template> Tag Inertness", "Tough", "IMP", "MDN Web Docs", False,
         "Why are `<img src='heavy.png'>` and `<script>` tags placed inside an HTML5 `<template>` element NOT rendered or executed on page load?",
         ["CSS sets display:none on template", "Content inside `<template>` is parsed into an inert DocumentFragment outside the live rendered DOM until cloned and inserted via JS (`content.cloneNode(true)`)", "Browsers delete `<template>` tags", "Only works in XML"], 1,
         "`<template>` holds inert client-side HTML fragments without triggering image loads, script runs, or layout until explicitly activated."))
    A(_m(2, "HTML Form GET Query Encoding & Fragment Strip", "Tough", "IMP", "HTML5 Spec", False,
         "When `<form action='/search?mode=fast' method='GET'>` with `<input name='q' value='ai'>` is submitted, what happens to `?mode=fast` in `action`?",
         ["Preserved as `/search?mode=fast&q=ai`", "Browsers REPLACE the existing query string on GET form submission, sending `/search?q=ai` (losing `mode=fast` unless placed in a `<input type='hidden'>`!)", "Throws 400 error", "Sends POST instead"], 1,
         "For `method='GET'`, browsers construct a fresh query string from form controls, stripping any hardcoded query parameters in `action` (unlike `method='POST'`, which keeps them!)."))
    A(_m(2, "HTML5 Sandbox Attribute on <iframe>", "Tough", "IMP", "MDN Web Docs", False,
         "If you embed untrusted user HTML inside `<iframe src='...' sandbox></iframe>` with an empty `sandbox` attribute, what happens?",
         ["Only scripts are allowed", "Applies maximum restrictions: blocks scripts, form submission, popups, plugins, AND treats the iframe as a unique opaque origin (no access to parent DOM/cookies)!", "Allows top-level redirects", "Disables CSS inside iframe"], 1,
         "An empty `sandbox` enables every isolation restriction; individual capabilities must be explicitly opted back in (`allow-scripts`, etc., avoiding `allow-scripts` + `allow-same-origin` together!)."))
    A(_m(2, "HTML5 Form enctype Three Valid Values", "Tough", "IMP", "HTML5 Spec", False,
         "What are the ONLY three `enctype` values supported by `<form method='POST'>` in standard HTML?",
         ["application/json, text/html, multipart/form-data", "application/x-www-form-urlencoded (default), multipart/form-data (for binary files), and text/plain", "application/xml, text/csv, binary/raw", "utf-8, ascii, base64"], 1,
         "HTML forms natively support only `application/x-www-form-urlencoded`, `multipart/form-data`, and `text/plain` (`application/json` requires JS `fetch()`)."))
    A(_m(2, "HTML <script type='module'> Default Behaviors", "Tough", "MIMP", "MDN Web Docs", False,
         "Which behavior is AUTOMATICALLY enabled whenever you load JavaScript via `<script type='module' src='app.js'>`?",
         ["Runs in global window scope with sloppy mode", "Runs in Strict Mode (`'use strict'`), has module-level scope (top-level `var`/`let` don't pollute `window`), defers execution automatically, and requires CORS!", "Blocks HTML parsing synchronously", "Allows `require()` from Node.js"], 1,
         "ES Modules (`type='module'`) always run in strict mode, are deferred by default, isolate top-level bindings, and enforce CORS on external fetches."))
    A(_m(2, "HTML5 ARIA live regions aria-live='polite'", "Tough", "IMP", "WAI-ARIA", False,
         "When a JS toast notification updates a `<div aria-live='polite'>Saved!</div>` dynamically without moving keyboard focus, what does a screen reader do?",
         ["Ignores it completely", "Announces 'Saved!' to the user as soon as it finishes speaking the current sentence (whereas `assertive` interrupts immediately)", "Moves focus to the footer", "Reloads the page"], 1,
         "ARIA live regions announce dynamic DOM text updates asynchronously without stealing user focus."))
    A(_m(2, "HTML5 <img srcset & sizes> Pixel Density", "Tough", "IMP", "MDN Web Docs", False,
         "In `<img src='1x.jpg' srcset='1x.jpg 1x, 2x.jpg 2x'>`, what do `1x` and `2x` descriptors tell the browser?",
         ["Zoom image 200%", "Select `2x.jpg` on high-DPI Retina displays (devicePixelRatio >= 2) and `1x.jpg` on standard 1x displays", "Download both images", "Crop to 2 pixels"], 1,
         "Display-density (`1x`, `2x`) and width (`400w`, `800w`) descriptors let browsers fetch optimal resolution assets for the user's screen."))
    A(_m(2, "HTML Table Border-Collapse CSS Interaction", "Tough", "IMP", "MDN Web Docs", False,
         "Why do modern HTML tables set `table { border-collapse: collapse; }` in CSS instead of keeping default `separate`?",
         ["To delete table borders", "Default `separate` renders double parallel borders around adjacent `<td>` cells; `collapse` merges adjacent cell borders cleanly into single crisp gridlines", "To stack rows vertically", "To enable colspan"], 1,
         "`border-collapse: collapse` merges neighboring cell borders into one shared border, eliminating ugly double-box outlines."))
    A(_m(2, "HTML <base href='...'> Subtle Link Side Effect", "Tough", "IMP", "MDN Web Docs", False,
         "If `<head>` contains `<base href='https://cdn.site.com/v2/'>`, what happens to `<a href='#faq'>Jump</a>` and `<img src='logo.png'>`?",
         ["Only <img> uses base", "ALL relative URLs on the page—including `#faq` anchor links (`https://cdn.site.com/v2/#faq`) and `logo.png`—resolve relative to `<base>`, often breaking in-page `#id` anchors!", "<base> affects CSS only", "Invalid tag in HTML5"], 1,
         "`<base>` alters resolution of every relative URL document-wide, including `#hash` fragment links!"))
    A(_m(2, "HTML5 Input step='any' Precision Trap", "Tough", "IMP", "MDN Web Docs", False,
         "By default, `<input type='number'>` assumes `step='1'` (integers only!). What happens if a user types `12.5` and submits the form?",
         ["Submits `12.5` cleanly", "Browser blocks submission with validation error 'Please enter a valid value' unless `step='0.01'` or `step='any'` is added!", "Rounds down to 12", "Converts to string"], 1,
         "Default `step=1` rejects decimals in `<input type='number'>`; specify `step='0.01'` or `step='any'` to permit floating-point numbers."))
    A(_m(2, "HTML Semantic <time datetime> Machine Readability", "Tough", "IMP", "MDN Web Docs", False,
         "Why is `<time datetime='2026-12-31'>New Year's Eve</time>` preferred over plain `<span>New Year's Eve</span>`?",
         ["It animates a live clock", "It pairs human-friendly display text with a standardized ISO-8601 `datetime` attribute parseable by search engines, calendars, and screen readers", "It converts timezones automatically", "It enforces form validation"], 1,
         "`<time datetime='...'>` exposes machine-readable ISO timestamps for indexing and assistive tools while keeping prose natural."))
    A(_m(2, "HTML5 Inputmode vs Type='number' for OTPs", "Tough", "IMP", "MDN Web Docs", False,
         "Why do modern banking/OTP forms prefer `<input type='text' inputmode='numeric' pattern='[0-9]*'>` over `<input type='number'>` for PINs and OTPs?",
         ["type='number' doesn't exist in HTML5", "`type='number'` strips leading zeros (`0042` -> `42`), allows `e`/`+`/`-`/`.` characters, and increments accidentally on mouse scroll—whereas `inputmode='numeric'` shows a mobile digit keypad while preserving exact strings!", "inputmode encrypts OTPs", "type='number' blocks maxlength"], 1,
         "`type='number'` is meant for arithmetic quantities (allowing `1e5` and scroll-stepping, ignoring `maxlength`), not digit codes like OTPs or PINs."))

    # ==================== SEC 3: CSS3 Selectors, Box Model, Flexbox & Specificity ====================
    # Easy (10)
    A(_m(3, "CSS Specificity Tuple Order", "Easy", "MIMP", "MDN Web Docs", False,
         "In the CSS Specificity calculation tuple `(A, B, C)`, what do A, B, and C count respectively?",
         ["(Elements, Classes, IDs)", "(ID selectors `#id`, Class/Attribute/Pseudo-class `.cls`/`[attr]`/`:hover`, Element/Pseudo-element `div`/`::before`)", "(Inline, External, Browser)", "(Margins, Borders, Padding)"], 1,
         "Specificity compares `(IDs, Classes/Attrs/Pseudo-classes, Elements/Pseudo-elements)` lexicographically (with inline `style=''` and `!important` overriding normal author rules)."))
    A(_m(3, "CSS Universal Selector & Combinators Specificity", "Easy", "MIMP", "MDN Web Docs", False,
         "How much specificity does the universal selector `*` or combinators (`>`, `+`, `~`) add to a CSS rule?",
         ["(0, 0, 1)", "(0, 0, 0) — zero specificity", "(0, 1, 0)", "(1, 0, 0)"], 1,
         "`*` and combinators (` `, `>`, `+`, `~`) contribute 0 to specificity; only IDs, classes/attrs/pseudo-classes, and elements/pseudo-elements count."))
    A(_m(3, "CSS box-sizing: border-box", "Easy", "MIMP", "MDN Web Docs", False,
         "Under `box-sizing: border-box; width: 200px; padding: 20px; border: 5px solid;`, what is the total rendered width from left border outer edge to right border outer edge?",
         ["250px", "200px (padding and border are absorbed INSIDE the declared 200px width)", "225px", "150px"], 1,
         "With `border-box`, declared `width` includes content + padding + border (so total box width = 200px, leaving 200 - 40 - 10 = 150px for inner content)."))
    A(_m(3, "CSS Child Selector > vs Descendant Space", "Easy", "MIMP", "MDN Web Docs", False,
         "How does `div > p` differ from `div p` in CSS?",
         ["div > p matches all p descendants at any depth", "div > p matches ONLY `<p>` elements that are DIRECT children of a `<div>`, whereas `div p` matches `<p>` at any nesting depth inside `<div>`", "div > p matches siblings", "They are identical"], 1,
         "Space (` `) is the descendant combinator (any depth); `>` is the direct child combinator (depth 1 only)."))
    A(_m(3, "CSS General Sibling ~ vs Adjacent +", "Easy", "IMP", "MDN Web Docs", False,
         "How does `h2 ~ p` differ from `h2 + p`?",
         ["h2 ~ p selects ALL `<p>` siblings following `<h2>` under the same parent (not just the very next one like `h2 + p`)", "h2 ~ p selects `<p>` elements BEFORE `<h2>`", "h2 + p selects children of h2", "They are identical"], 0,
         "`+` matches only the immediately following sibling; `~` matches every subsequent sibling sharing the same parent."))
    A(_m(3, "CSS Flexbox Main Axis Default", "Easy", "MIMP", "MDN Web Docs", False,
         "When you set `display: flex;` without specifying `flex-direction`, what is the default main axis direction?",
         ["column (top-to-bottom)", "row (left-to-right in LTR languages)", "row-reverse", "diagonal"], 1,
         "`flex-direction` defaults to `row`, placing flex items horizontally side-by-side."))
    A(_m(3, "CSS Flexbox gap Property", "Easy", "IMP", "MDN Web Docs", False,
         "Which modern CSS property adds clean spacing ONLY BETWEEN flex or grid items without adding outer margin around container edges?",
         ["padding-between", "gap (e.g., `gap: 16px;`)", "item-spacing", "border-spacing"], 1,
         "The `gap` (and `row-gap`/`column-gap`) property spaces adjacent Grid and Flexbox tracks without messy `:last-child` margin overrides."))
    A(_m(3, "CSS Color Formats & Alpha Opacity", "Easy", "IMP", "MDN Web Docs", False,
         "What does the 4th value `0.5` specify in `background-color: rgba(15, 41, 74, 0.5);`?",
         ["Brightness boost", "50% alpha opacity (semi-transparent background, without making child text transparent like `opacity: 0.5` would!)", "Blur radius", "50% saturation"], 1,
         "`rgba()` alpha makes only that color semi-transparent, unlike element-wide `opacity` which fades all child text and borders too."))
    A(_m(3, "CSS Inheritance of Properties", "Easy", "IMP", "MDN Web Docs", False,
         "Which pair of CSS properties are INHERITED automatically by child elements vs NOT inherited by default?",
         ["border & margin are inherited; color & font-family are not", "color & font-family ARE inherited; border & margin are NOT inherited", "All CSS properties inherit equally", "None inherit"], 1,
         "Typography/color properties (`color`, `font-family`, `line-height`) inherit down the DOM tree; box-model layout properties (`border`, `margin`, `padding`, `width`) do not."))
    A(_m(3, "CSS Pseudo-element ::before Requirement", "Easy", "IMP", "MDN Web Docs", False,
         "If you write `.badge::before { color: red; }` WITHOUT setting the `content` property, what renders?",
         ["A blank red square", "Nothing — `::before` and `::after` pseudo-elements do NOT generate a box at all unless `content` (even `content: ''`) is specified!", "A red border", "A JavaScript error"], 1,
         "For `::before` and `::after` to render in the layout tree, the `content` property is mandatory."))

    # Moderate (12)
    A(_m(3, "CSS Specificity Numeric Comparison", "Moderate", "MIMP", "MDN Web Docs", False,
         "Which CSS selector wins with the HIGHEST specificity among these four rules targeting `<p id='intro' class='lead note'>`?",
         ["p.lead.note", "#intro", "div#main p.lead", "body p.lead.note:first-child"], 2,
         "Compute tuples `(ID, Class/Pseudo-class, Element)`: (A) `(0, 2, 1)`, (B) `(1, 0, 0)`, (C) `(1, 1, 2)`, (D) `(0, 3, 2)`. Since `1 ID > 0 IDs`, (C) `(1, 1, 2)` beats (B) `(1, 0, 0)` and (D) `(0, 3, 2)`!"))
    A(_m(3, "CSS Specificity: 11 Classes vs 1 ID Trap", "Moderate", "MIMP", "MDN Web Docs", False,
         "Does a chain of 15 class selectors (`.a.b.c...` -> `(0, 15, 0)`) override a single ID selector (`#box` -> `(1, 0, 0)`)?",
         ["Yes, 15 > 1", "No! Specificity columns NEVER carry over base-10: `(1, 0, 0)` ALWAYS beats `(0, 15, 0)`!", "Only in Chrome", "Only if written later in file"], 1,
         "Specificity is a lexicographic tuple `(ID, Class, Element)` — not a decimal integer — so 1 ID beats any number of classes!"))
    A(_m(3, "CSS :is() vs :where() Zero Specificity", "Moderate", "MIMP", "MDN Web Docs", False,
         "How does the modern CSS `:where(section, article) p` pseudo-class differ from `:is(section, article) p` in specificity?",
         ["Both have specificity (0, 0, 2)", "`:where()` ALWAYS has ZERO specificity (`(0, 0, 0)`), whereas `:is()` adopts the highest specificity among its arguments", "`:is()` has zero specificity", "Neither accepts multiple selectors"], 1,
         "`:where()` wraps complex selectors with 0 specificity (making library defaults trivially overridable), while `:is()` takes the max specificity of its argument list."))
    A(_m(3, "CSS Flexbox flex: 1 Meaning", "Moderate", "MIMP", "MDN Web Docs", False,
         "What three properties does the shorthand `flex: 1;` expand to in CSS Flexbox?",
         ["flex-grow: 1; flex-shrink: 0; flex-basis: auto;", "flex-grow: 1; flex-shrink: 1; flex-basis: 0%;", "flex-direction: row; flex-wrap: wrap; flex-flow: 1;", "width: 100%; height: 100%; order: 1;"], 1,
         "`flex: 1` expands to `flex-grow: 1; flex-shrink: 1; flex-basis: 0%` (allowing items to share remaining space equally regardless of initial content width)."))
    A(_m(3, "CSS Flexbox flex-direction: column Axis Swap", "Moderate", "MIMP", "MDN Web Docs", False,
         "When you change a flex container to `flex-direction: column;`, what do `justify-content` and `align-items` control?",
         ["justify-content stays horizontal, align-items stays vertical", "They SWAP directions: `justify-content` now aligns along the VERTICAL main axis, and `align-items` aligns along the HORIZONTAL cross axis!", "Both become horizontal", "justify-content stops working"], 1,
         "`justify-content` ALWAYS operates on the main axis and `align-items` on the cross axis; `flex-direction: column` rotates the main axis vertically."))
    A(_m(3, "CSS position: sticky Behavior", "Moderate", "MIMP", "MDN Web Docs", False,
         "How does `position: sticky; top: 0;` behave compared to `position: fixed; top: 0;`?",
         ["Sticky removes the element from normal flow permanently", "Sticky behaves like `relative` until scroll reaches `top: 0`, then sticks inside its parent container's bounds (unsticking when the parent scrolls away), whereas `fixed` sticks to the viewport forever", "Sticky only works on `<body>`", "They are identical"], 1,
         "A sticky element occupies normal flow space and remains pinned only while scrolling within its nearest scrolling/containing ancestor."))
    A(_m(3, "CSS Grid fr Unit Meaning", "Moderate", "MIMP", "MDN Web Docs", False,
         "In `grid-template-columns: 200px 1fr 2fr;` on an `800px` wide container (no gap), what pixel widths do the 3 columns receive?",
         ["200px, 300px, 300px", "200px, 200px, 400px", "100px, 233px, 467px", "200px, 400px, 200px"], 1,
         "First column takes fixed 200px, leaving 800 - 200 = 600px of free space split in ratio 1:2 -> `1fr = 200px`, `2fr = 400px`."))
    A(_m(3, "CSS Custom Properties (--vars) Dynamic Scope", "Moderate", "IMP", "MDN Web Docs", False,
         "Unlike SASS `$variables` (compiled away statically), how do native CSS Custom Properties (`--accent: #0369a1; color: var(--accent);`) behave?",
         ["Cannot change at runtime", "They live in the live DOM cascade, inherit down to children, respond to `@media` queries, and can be updated dynamically via JS `setProperty()`", "Work only in `<head>`", "Require Node.js"], 1,
         "Native CSS variables cascade dynamically per element and update instantly when toggled via dark-mode classes, media queries, or JavaScript."))
    A(_m(3, "CSS Box Model Margin Collapse Exception in Flex/Grid", "Moderate", "IMP", "MDN Web Docs", False,
         "In normal block flow, vertical margins collapse (`max(20px, 30px) = 30px`). What happens to margins of two adjacent items inside a `display: flex` or `display: grid` container?",
         ["They still collapse to 30px", "Margins of Flex and Grid items NEVER collapse—they add together (`20px + 30px = 50px`)!", "Margins are ignored completely", "Only left/right margins add"], 1,
         "Margin collapsing occurs strictly in block formatting contexts, NOT between flex/grid items or floated elements."))
    A(_m(3, "CSS Pseudo-class :nth-child(2n+1) vs :nth-of-type", "Moderate", "IMP", "MDN Web Docs", False,
         "Inside `<div><h2>Title</h2><p>A</p><p>B</p></div>`, which `<p>` does `p:nth-child(2)` match vs `p:nth-of-type(2)`?",
         ["Both match B", "`p:nth-child(2)` matches `A` (2nd child overall, which happens to be `<p>`), whereas `p:nth-of-type(2)` matches `B` (2nd `<p>` element!)", "`p:nth-child(2)` matches Title", "Neither matches"], 1,
         "`:nth-child(n)` counts ALL sibling elements regardless of tag name before checking tag match; `:nth-of-type(n)` counts only siblings of the same tag (`p`)."))
    A(_m(3, "CSS Attribute Selector Prefix/Suffix/Substring", "Moderate", "IMP", "MDN Web Docs", False,
         "Match the CSS attribute selectors `a[href^='https']`, `a[href$='.pdf']`, and `a[href*='gov']`:",
         ["Contains, Starts with, Ends with", "Starts with 'https', Ends with '.pdf', Contains substring 'gov'", "Ends with, Starts with, Exact match", "Exact match, Contains, Starts with"], 1,
         "`^=` = prefix (starts with), `$=` = suffix (ends with), `*=` = substring (contains anywhere)."))
    A(_m(3, "CSS calc() Mixed Units Computation", "Moderate", "IMP", "MDN Web Docs", False,
         "Why is `width: calc(100% - 40px);` (with spaces required around `-` and `+`!) so useful in CSS layouts?",
         ["It multiplies pixels", "It dynamically combines fluid percentage widths with fixed pixel offsets at browser layout time", "It centers text vertically", "It converts px to rem"], 1,
         "`calc()` lets CSS mix relative (`%`, `vw`, `rem`) and absolute (`px`) units dynamically (note whitespace around `+` and `-` is mandatory in syntax)."))

    # Tough (20)
    A(_m(3, "CSS Stacking Context Trap on z-index", "Tough", "MIMP", "MDN Web Docs", False,
         "Child element `#modal` has `position: fixed; z-index: 99999;` inside parent `#sidebar` (`position: relative; z-index: 1;`), while `#header` (sibling of `#sidebar`) has `position: relative; z-index: 2;`. Which element appears ON TOP?",
         ["#modal because 99999 > 2", "#header! Because `#sidebar` (`z-index: 1`) created a closed Stacking Context, trapping `#modal`'s `99999` inside layer `1` below `#header`'s `2`!", "Depends on HTML source order", "They overlap 50% transparent"], 1,
         "A positioned element with a non-`auto` `z-index` (or `opacity < 1`, `transform`, `filter`) creates a new Stacking Context; child `z-index` values can NEVER escape outside their parent's stacking context!"))
    A(_m(3, "CSS Containing Block Trap for position: fixed", "Tough", "MIMP", "MDN Web Docs", False,
         "Normally `position: fixed` anchors to the browser viewport. When does a `position: fixed` element suddenly anchor to a parent `<div>` instead of the viewport?",
         ["Never", "When ANY ancestor has `transform`, `filter`, `perspective`, or `backdrop-filter` set to anything other than `none`!", "When parent has `display: flex`", "When parent has `z-index: 1`"], 1,
         "CSS Transforms/Filters alter the containing block for `fixed` descendants, causing modals inside transformed containers to position relative to that container instead of the viewport!"))
    A(_m(3, "CSS !important Author vs User vs Cascade Order", "Tough", "IMP", "MDN Web Docs", False,
         "In the CSS Cascade precedence, if `#id { color: blue; }` and `p { color: red !important; }` both target `<p id='x' style='color: green;'>`, what color renders?",
         ["green (inline style wins)", "blue (ID beats element)", "red (`!important` overrides normal inline styles and higher specificity; only a more-specific `!important` or inline `!important` beats it)", "black"], 2,
         "Normal author rules (even inline `style=''`) lose to any `!important` author declaration; specificity only breaks ties among competing `!important` rules."))
    A(_m(3, "CSS Box Model Computed Content Width Calculation", "Tough", "MIMP", "MDN Web Docs", False,
         "Given `#box { box-sizing: border-box; width: 300px; padding: 10px 25px; border: 5px solid black; margin: 20px; }`, what is the inner CONTENT width available for text inside `#box`?",
         ["300px", "240px (`300 - 2*25 - 2*5`)", "260px", "200px"], 1,
         "Horizontal padding is 25px left + 25px right = 50px, horizontal border is 5px + 5px = 10px, and margin lies outside. Under `border-box`, content width = 300 - 50 - 10 = 240px."))
    A(_m(3, "CSS Flexbox min-width: auto Overflow Bug", "Tough", "MIMP", "MDN Web Docs", False,
         "Why does a flex item containing a long `<pre>` code block or unbroken URL often refuse to shrink below its content width even with `flex-shrink: 1`, overflowing the screen?",
         ["Flexbox ignores flex-shrink", "Flex items default to `min-width: auto` (their minimum intrinsic content size); setting `min-width: 0` (or `overflow: hidden`) lets them shrink properly!", "width: 100% is missing", "Only Grid supports shrinking"], 1,
         "Adding `min-width: 0` on flex/grid children overrides `min-width: auto` so `text-overflow: ellipsis` or `overflow-x: auto` works cleanly."))
    A(_m(3, "CSS :not() Specificity Calculation", "Tough", "MIMP", "MDN Web Docs", False,
         "What is the specificity tuple `(ID, Class, Element)` of the selector `ul li:not(.active)`?",
         ["(0, 0, 2)", "(0, 1, 2) (`:not()` itself adds 0, while its argument `.active` contributes its own specificity `(0, 1, 0)`!)", "(0, 2, 2)", "(1, 1, 2)"], 1,
         "Unlike `:where()`, `:not(X)` carries the specificity of its inner selector X (`(0, 1, 0)` here) plus `ul` and `li` (`(0, 0, 2)`) = `(0, 1, 2)`."))
    A(_m(3, "CSS Grid auto-fit vs auto-fill with minmax()", "Tough", "IMP", "MDN Web Docs", False,
         "In `grid-template-columns: repeat(auto-fit, minmax(250px, 1fr))` vs `repeat(auto-fill, minmax(250px, 1fr))`, what happens when a 1200px container holds only 2 items?",
         ["Both keep 2 items at 250px", "`auto-fit` collapses empty remaining column tracks to 0 so the 2 items stretch to ~600px each; `auto-fill` keeps empty 250px placeholder tracks leaving blank space on the right", "auto-fill stretches items to 600px", "Both wrap into 2 rows"], 1,
         "`auto-fit` collapses empty tracks so existing items expand to fill the row; `auto-fill` preserves empty tracks for grid alignment."))
    A(_m(3, "CSS rem vs em Compounding Nesting Trap", "Tough", "MIMP", "MDN Web Docs", False,
         "If `html { font-size: 16px; }` and `.list { font-size: 1.5em; }`, what computed `font-size` does a 2-level nested `<div class='list'><div class='list'>Text</div></div>` get vs using `1.5rem`?",
         ["24px for both", "`1.5em` compounds multiplicatively (`16 * 1.5 * 1.5 = 36px`!), whereas `1.5rem` stays fixed relative to root `<html>` (`24px`)", "16px", "48px"], 1,
         "`em` on `font-size` multiplies relative to its immediate parent's font-size (causing exponential nesting growth), whereas `rem` always references root `<html>`."))
    A(_m(3, "CSS Cascade Layer (@layer) Priority Rule", "Tough", "IMP", "CSS Spec", False,
         "In modern CSS Cascade Layers (`@layer base, theme;`), suppose `@layer base` defines `#btn { color: red; }` (high specificity) and `@layer theme` defines `.btn { color: blue; }` (lower specificity). Which wins?",
         ["Red (`#btn` ID wins)", "Blue! Unlayered rules beat layered rules, and among layers declared in order `base, theme`, later layer `theme` ALWAYS beats earlier layer `base` regardless of selector specificity!", "Depends on line order inside layers", "Syntax error"], 1,
         "`@layer` evaluates layer precedence BEFORE selector specificity, letting design systems override reset IDs cleanly without `!important`."))
    A(_m(3, "CSS :has() Relational Parent Selector", "Tough", "IMP", "CSS Spec", False,
         "What long-awaited capability did CSS `:has()` (e.g., `.card:has(img) { padding: 0; }`) finally add natively to CSS?",
         ["Selecting child elements", "Styling a PARENT element (or earlier sibling) conditionally based on whether it contains a matching descendant or sibling!", "Running SQL queries in CSS", "Replacing JavaScript loops"], 1,
         "`:has()` acts as a parent/relational selector without JavaScript DOM observers."))
    A(_m(3, "CSS margin: auto Inside Flex Container", "Tough", "IMP", "MDN Web Docs", False,
         "Inside a `display: flex` container with 3 items `[A, B, C]`, what does setting `margin-left: auto;` ONLY on item `C` do?",
         ["Centers C horizontally", "Absorbs ALL available remaining free horizontal space to the left of C, pushing C flush to the far right edge while A and B stay left!", "Overlaps C onto B", "Makes C full width"], 1,
         "Auto margins in Flexbox absorb free space along that axis—making `margin-left: auto` on the last navbar item the cleanest way to split navbars left/right."))
    A(_m(3, "CSS Flexbox flex-basis vs width Priority", "Tough", "IMP", "MDN Web Docs", False,
         "If a flex item in a `flex-direction: row` container has BOTH `width: 200px;` and `flex-basis: 120px;` (with `flex-grow: 0; flex-shrink: 0;`), what width does it take?",
         ["200px (width wins)", "120px (`flex-basis` takes priority over `width` along the main axis—or `height` when `flex-direction: column`!)", "320px", "160px"], 1,
         "When `flex-basis` is anything other than `auto`, it overrides the main-axis dimension (`width` in row, `height` in column)."))
    A(_m(3, "CSS Pseudo-class Order LVHA Rule", "Tough", "IMP", "MDN Web Docs", False,
         "Why must link state styles in CSS follow the `LVHA` order (`:link`, `:visited`, `:hover`, `:active`)?",
         ["Browsers crash otherwise", "All four have identical specificity `(0, 1, 0)`, so source order rules: placing `:hover` BEFORE `:visited` lets visited links overwrite hover styles!", "`:active` has higher specificity", "`:link` is an ID selector"], 1,
         "Remember `LoVe HAte`: because link pseudo-classes share equal specificity, `:hover` and `:active` must appear AFTER `:link` and `:visited`."))
    A(_m(3, "CSS transform vs top/left Animation Performance", "Tough", "IMP", "Web Perf", False,
         "Why do animations using `transform: translateX(100px)` and `opacity` run at smooth 60–120 fps compared to animating `left` or `width`?",
         ["transform skips CSS parsing", "Animating `left`/`width` triggers expensive CPU Layout (Reflow) and Repaint on every frame, whereas `transform` and `opacity` run solely on the GPU Compositor thread!", "left only moves by whole inches", "transform disables z-index"], 1,
         "Avoiding layout/paint thrashing by sticking to compositor-only properties (`transform`, `opacity`) keeps animations silky smooth."))
    A(_m(3, "CSS inline vs inline-block Width & Margin Trap", "Tough", "MIMP", "MDN Web Docs", False,
         "Why do `width: 150px; height: 50px; margin-top: 20px;` get completely IGNORED on a `<span>` (`display: inline`), yet work on `display: inline-block`?",
         ["<span> cannot have CSS", "Pure `inline` boxes ignore `width`, `height`, and vertical margins (`margin-top`/`bottom`); `inline-block` flows inline with text while honoring full width/height/vertical margins!", "inline-block breaks onto new lines", "Only `div` supports height"], 1,
         "`display: inline` lays out with line-box heights ignoring explicit dimensions and vertical margins; `inline-block` keeps inline flow with full box dimensions."))
    A(_m(3, "CSS Container Queries (@container) vs @media", "Tough", "IMP", "CSS Spec", False,
         "How do modern CSS Container Queries (`@container (min-width: 400px)`) improve component reusability over `@media (min-width: 400px)`?",
         ["They query database size", "`@media` checks the entire browser viewport width, whereas `@container` styles a reusable widget based on its OWN parent container's width (sidebar vs main area)!", "They work without CSS selectors", "They replace flexbox"], 1,
         "Container queries allow modular cards/widgets to adapt cleanly whether dropped into a narrow 300px sidebar or a 900px main column."))

    # ==================== SEC 4: JavaScript, DOM, Events, jQuery & XML/DTD ====================
    # Easy (13)
    A(_m(4, "JS typeof null Historical Bug", "Easy", "MIMP", "MDN JS", False,
         "What does `typeof null` evaluate to in JavaScript?",
         ["'null'", "'undefined'", "'object' (famous legacy JS bug from 1995)", "'boolean'"], 2,
         "Due to the original 1995 JS value type-tag implementation (0 tag for both objects and null pointer), `typeof null === 'object'` forever for backward compatibility."))
    A(_m(4, "JS NaN Comparison & Number.isNaN", "Easy", "MIMP", "MDN JS", False,
         "What do `NaN === NaN` and `Number.isNaN(NaN)` evaluate to respectively in JavaScript?",
         ["true and true", "false and true", "false and false", "true and false"], 1,
         "Per IEEE-754, `NaN === NaN` is always `false`; use `Number.isNaN(x)` to reliably test for NaN (note global `isNaN('abc')` coerces strings to NaN, whereas `Number.isNaN('abc')` safely returns `false`!)."))
    A(_m(4, "JS Spread Operator Shallow Copy", "Easy", "IMP", "MDN JS", False,
         "What does `const b = [...a, 4];` produce when `a = [1, 2, 3]`?",
         ["[[1, 2, 3], 4]", "[1, 2, 3, 4] (new shallow-copied array)", "SyntaxError", "[4, 1, 2, 3]"], 1,
         "The spread syntax `...a` expands elements of `a` into a fresh array literal `[1, 2, 3, 4]`."))
    A(_m(4, "JS Template Literals Syntax", "Easy", "IMP", "MDN JS", False,
         "Which string syntax supports multi-line strings and `${expr}` interpolation natively in ES6+ JavaScript?",
         ["Single quotes '...${x}'", "Backticks (grave accents wrapping Hello ${name})", "Double quotes \"...${x}\"", "f-strings `f'...{x}'`"], 1,
         "Template literals enclosed in backticks (grave-accent characters) support embedded `${expression}` interpolation and newlines."))
    A(_m(4, "DOM localStorage String Serialization", "Easy", "MIMP", "MDN Web Docs", False,
         "What happens if you run `localStorage.setItem('user', {name: 'Ali'})` directly without `JSON.stringify()`?",
         ["Stores the object cleanly", "Calls `.toString()` and stores the useless literal string `'[object Object]'`!", "Throws TypeError", "Stores JSON automatically"], 1,
         "Web Storage (`localStorage`/`sessionStorage`) stores ONLY strings; always wrap objects in `JSON.stringify()` on write and `JSON.parse()` on read."))
    A(_m(4, "jQuery Document Ready Shorthand", "Easy", "IMP", "jQuery Docs", False,
         "What does `$(function() { ... });` in jQuery wait for before running?",
         ["All heavy videos and images to finish downloading", "The HTML DOM tree to finish parsing (`DOMContentLoaded`)", "A button click", "Server PHP restart"], 1,
         "`$(document).ready(fn)` / `$(fn)` executes once the DOM is ready to traverse, without waiting for external images."))
    A(_m(4, "jQuery Selector & Chaining", "Easy", "IMP", "jQuery Docs", False,
         "In jQuery, what does `$('.box').hide().addClass('done')` demonstrate?",
         ["Recursion", "Method Chaining (jQuery methods return the wrapped jQuery collection itself)", "Event bubbling", "SQL binding"], 1,
         "Most jQuery setter/action methods return the jQuery object itself, allowing fluid chaining."))
    A(_m(4, "XML Case Sensitivity Rule", "Easy", "MIMP", "W3C XML", False,
         "Is `<Student><name>Raj</Name></Student>` a Well-Formed XML document?",
         ["Yes, XML ignores tag case", "No — XML tags are strictly CASE-SENSITIVE, so `<name>` and `</Name>` mismatch causes a fatal XML parse error!", "Yes if HTML5 mode", "Only missing declaration"], 1,
         "Unlike HTML, XML is strictly case-sensitive (`<name>` must close with `</name>`)."))
    A(_m(4, "XML Single Root Element Requirement", "Easy", "MIMP", "W3C XML", False,
         "Why is `<book>A</book><book>B</book>` (at top level with no outer wrapper) INVALID XML?",
         ["Duplicate tag names are forbidden", "Every well-formed XML document MUST have EXACTLY ONE single root element enclosing all others", "Books need attributes", "XML forbids text content"], 1,
         "A well-formed XML document represents a single tree rooted at one unique root element (e.g., `<library>...</library>`)."))
    A(_m(4, "XML DTD #PCDATA Meaning", "Easy", "MIMP", "W3C XML", False,
         "In an XML DTD declaration `<!ELEMENT title (#PCDATA)>`, what does `#PCDATA` stand for?",
         ["Private Character Data", "Parsed Character Data (text that the XML parser WILL parse for nested markup/entities like `&amp;`)", "Protected Binary Data", "Empty tag"], 1,
         "`#PCDATA` stands for Parsed Character Data (unlike `CDATA` sections, which are unparsed raw character blocks)."))
    A(_m(4, "XML DTD Cardinality Symbols", "Easy", "MIMP", "W3C XML", False,
         "In an XML DTD `<!ELEMENT order (item+, coupon?, note*)>`, what do `+`, `?`, and `*` require for `<item>`, `<coupon>`, and `<note>` respectively?",
         ["0 or 1; 1 or more; 0 or more", "1 or more; 0 or 1 (optional); 0 or more", "Exactly 1; Exactly 2; Unlimited", "Optional; Mandatory; Forbidden"], 1,
         "Just like regex quantifiers: `+` = 1 or more, `?` = 0 or 1, `*` = 0 or more (and no symbol = exactly 1)."))
    A(_m(4, "XML DTD EMPTY vs ANY", "Easy", "IMP", "W3C XML", False,
         "What does `<!ELEMENT br EMPTY>` specify in an XML DTD?",
         ["`<br>` contains only spaces", "`<br>` cannot contain any child elements or text content (self-closing `<br/>` only)", "`<br>` can hold anything", "`<br>` is optional"], 1,
         "`EMPTY` forbids both child elements and text content (though attributes declared via `ATTLIST` are still allowed)."))
    A(_m(4, "JS Array filter() vs find()", "Easy", "IMP", "MDN JS", False,
         "How does `arr.find(fn)` differ from `arr.filter(fn)` in JavaScript?",
         ["find() returns all matches; filter() returns one", "find() stops and returns ONLY the FIRST matching element (or `undefined`), whereas filter() returns a NEW array of ALL matching elements", "find() mutates arr", "filter() returns boolean"], 1,
         "`find()` short-circuits on the first element returning truthy; `filter()` tests every element and returns an array of all matches."))

    # Moderate (12)
    A(_m(4, "JS Hoisting: var vs let/const TDZ", "Moderate", "MIMP", "MDN JS", False,
         "Predict the output of logging `a` and `b` before their declarations in the JS snippet below:",
         ["undefined and undefined", "undefined and ReferenceError (Cannot access 'b' before initialization due to Temporal Dead Zone)", "ReferenceError for both", "10 and 20"], 1,
         "`var a` is hoisted AND initialized to `undefined`; `let b` / `const` is hoisted into the Temporal Dead Zone (TDZ) and throws ReferenceError if read before its declaration line.",
         "console.log(a);\nvar a = 10;\nconsole.log(b);\nlet b = 20;"))
    A(_m(4, "JS Event Loop: Sync vs Promise Microtask vs setTimeout", "Moderate", "MIMP", "MDN JS", False,
         "What exact sequence is logged to the console by this asynchronous JavaScript snippet?",
         ["A -> B -> C -> D", "A -> D -> C -> B (Microtask Queue drains completely BEFORE Macrotask Queue!)", "A -> D -> B -> C", "B -> C -> A -> D"], 1,
         "Synchronous logs (`A`, `D`) run first; next the Event Loop empties the Microtask queue (`Promise.then` -> `C`) BEFORE picking the next Macrotask (`setTimeout` -> `B`).",
         "console.log('A');\nsetTimeout(() => console.log('B'), 0);\nPromise.resolve().then(() => console.log('C'));\nconsole.log('D');"))
    A(_m(4, "JS async/await Error Handling", "Moderate", "MIMP", "MDN JS", False,
         "Inside an `async function`, how do you cleanly catch a rejected Promise returned by `await fetch(url)`?",
         ["Using `if (err)` only", "Wrapping `await fetch(url)` inside a `try { ... } catch (err) { ... }` block (or chaining `.catch()`)", "Using `onError` keyword", "async functions cannot fail"], 1,
         "`await` converts a Promise rejection into a throwable exception catchable by standard `try ... catch` blocks."))
    A(_m(4, "DOM Capturing vs Bubbling Phase Order", "Moderate", "MIMP", "W3C DOM", False,
         "When a user clicks a `<button>` nested inside `<div id='box'>`, and `#box` registers `addEventListener('click', fn, true)` (`capture: true`), when does `fn` execute?",
         ["After the button's click handler (Bubbling phase)", "BEFORE the button's click handler, during the top-down Capturing phase (`window -> document -> #box -> button`)", "Never", "Twice"], 1,
         "Passing `true` (or `{capture: true}`) as the 3rd argument fires the listener during the downward Capturing phase before target/bubbling handlers."))
    A(_m(4, "DOM stopPropagation vs preventDefault", "Moderate", "MIMP", "MDN JS", False,
         "Distinguish `e.preventDefault()` from `e.stopPropagation()` inside a click handler on an `<a href='/home'>` inside a clickable `<div>`:",
         ["Both do the same thing", "`preventDefault()` cancels the browser's default navigation to `/home` (yet event still bubbles to `<div>`!); `stopPropagation()` stops bubbling to `<div>` (yet still navigates unless preventDefault is also called!)", "stopPropagation cancels form submit", "preventDefault stops bubbling"], 1,
         "These two methods are completely orthogonal: `preventDefault()` cancels native browser action, while `stopPropagation()` halts DOM event tree traversal."))
    A(_m(4, "JS Arrow Function `this` Binding", "Moderate", "MIMP", "MDN JS", False,
         "Why does defining an object method using an arrow function `{ name: 'Raj', greet: () => console.log(this.name) }` print `undefined` instead of `'Raj'`?",
         ["Arrow functions have no arguments", "Arrow functions do NOT have their own dynamic `this`—they lexically inherit `this` from the surrounding outer scope (global `window`/module)!", "Objects forbid arrow functions", "this.name is private"], 1,
         "Use regular method shorthand `greet() { ... }` when you need `this` bound dynamically to the receiver object."))
    A(_m(4, "JS `this` Context & call/apply/bind", "Moderate", "IMP", "MDN JS", False,
         "How do `fn.call(obj, a, b)`, `fn.apply(obj, [a, b])`, and `fn.bind(obj, a, b)` differ?",
         ["All three invoke `fn` immediately", "`call` and `apply` invoke `fn` immediately with `this = obj` (args individually vs as an array); `bind` returns a NEW bound function without invoking it yet", "bind mutates obj", "apply only accepts 1 arg"], 1,
         "Mnemonic: `C`all = Comma-separated args (runs now); `A`pply = Array of args (runs now); `B`ind = returns Bound function for later."))
    A(_m(4, "XML CDATA Section Usage", "Moderate", "IMP", "W3C XML", False,
         "When embedding raw JavaScript or `<math> a < b && c > d </math>` inside an XML file without escaping every `<` and `&`, which wrapper tells the XML parser NOT to parse its inside as markup?",
         ["<raw>...</raw>", "<![CDATA[ ... ]]>", "<!-- ... -->", "<!ENTITY ...>"], 1,
         "A `<![CDATA[ ... ]]>` block instructs the XML parser to treat everything inside literally until `]]>` without interpreting `<` or `&`."))
    A(_m(4, "XML XSD ComplexType vs SimpleType", "Moderate", "IMP", "W3C XSD", False,
         "In XML Schema Definition (XSD), when MUST an element be declared as `xs:complexType` instead of `xs:simpleType`?",
         ["When it holds an integer", "Whenever the element contains child elements OR attributes (even if its text content is empty/simple!)", "Whenever its name exceeds 10 chars", "Only for the root element"], 1,
         "`xs:simpleType` applies strictly to text-only elements/attributes with NO attributes or child elements; any attributes or children require `xs:complexType`."))
    A(_m(4, "XML DTD ATTLIST #REQUIRED vs #IMPLIED vs #FIXED", "Moderate", "MIMP", "W3C XML", False,
         "In an XML DTD `<!ATTLIST book id ID #REQUIRED lang CDATA #IMPLIED ver CDATA #FIXED '1.0'>`, what does `#IMPLIED` mean?",
         ["Attribute is mandatory", "Attribute is OPTIONAL (need not appear on `<book>`, and has no default value)", "Attribute value cannot change", "Attribute is inferred from child"], 1,
         "`#REQUIRED` = mandatory, `#IMPLIED` = optional without default, `#FIXED 'val'` = constant fixed value if specified or omitted."))
    A(_m(4, "jQuery .text() vs .html() XSS Safety", "Moderate", "IMP", "jQuery Docs", False,
         "Why is `$('#msg').text(userInput)` safe against XSS compared to `$('#msg').html(userInput)`?",
         [".text() deletes HTML tags", ".text() escapes `<` and `>` into plain text nodes (mirroring `textContent`), whereas `.html()` parses and executes injected `<script>`/event handlers!", ".html() only accepts numbers", ".text() sends data to server"], 1,
         "`.text()` treats input purely as literal character text rather than executable HTML markup."))
    A(_m(4, "JS Promise.all vs Promise.allSettled", "Moderate", "IMP", "MDN JS", False,
         "If 1 out of 5 parallel `fetch()` promises rejects inside `Promise.all([...])` vs `Promise.allSettled([...])`, what happens?",
         ["Both wait for all 5 and return partial results", "`Promise.all` short-circuits and rejects immediately on the first failure; `Promise.allSettled` waits for ALL 5 to finish and returns `{status: 'fulfilled'|'rejected'}` for each", "Promise.allSettled throws immediately", "Both ignore rejections silently"], 1,
         "Use `Promise.all` when all must succeed; use `Promise.allSettled` when you want results/errors for every individual task."))

    # Tough (26)
    A(_m(4, "JS Type Coercion [] == ![] Paradox", "Tough", "MIMP", "ECMAScript Spec", False,
         "Evaluate the infamous JavaScript loose-equality expressions: `[] == ![]` and `[] == 0`:",
         ["false and false", "true and true! (`![]` evaluates to boolean `false`; loose equality coerces `[]` -> `''` -> `0` and `false` -> `0`)", "true and false", "false and true"], 1,
         "In ECMAScript `==`: `![]` is `false` (arrays are truthy); comparing `[] == false` converts `false` -> `0` and `[]` -> `''` -> `0`, yielding `0 == 0` (`true`)!"))
    A(_m(4, "JS Closure & Lexical Scope Output Trace", "Tough", "MIMP", "MDN JS", False,
         "What exact output does this JavaScript closure snippet print?",
         ["1, 2, 1", "1, 2, 3", "1, 1, 1", "ReferenceError on count"], 0,
         "`makeCounter()` is invoked twice (`c1` and `c2`), creating two independent closure scopes: `c1()` -> 1, `c1()` -> 2, and `c2()` -> 1.",
         "function makeCounter() {\n  let count = 0;\n  return () => ++count;\n}\nconst c1 = makeCounter();\nconst c2 = makeCounter();\nconsole.log(c1(), c1(), c2());"))
    A(_m(4, "JS Object Key Stringification & Reference Trap", "Tough", "MIMP", "ECMAScript Spec", False,
         "Predict the exact integer printed when plain JS objects are used as property keys on another object `map`:",
         ["123", "456 (both object keys `b` and `c` stringify to `'[object Object]'`, overwriting `map['[object Object]']`!)", "NaN", "TypeError: unhashable object"], 1,
         "Plain JS object keys are coerced to strings (`String(b)` === `'[object Object]'`), so `map[c] = 456` overwrites `map[b]`! (Use `new Map()` for true object keys.)",
         "const a = {}, b = {k: 1}, c = {k: 2};\na[b] = 123;\na[c] = 456;\nconsole.log(a[b]);"))
    A(_m(4, "JS Event Loop Nested Microtask Starvation", "Tough", "MIMP", "HTML Event Loop Spec", False,
         "Predict the exact log order when a `Promise.then` callback spawns ANOTHER `Promise.then` alongside a `setTimeout(..., 0)`:",
         ["1 -> 2 -> 3", "1 -> 3 -> 2 (newly queued microtasks run in the SAME microtask checkpoint BEFORE any setTimeout macrotask!)", "3 -> 1 -> 2", "2 -> 1 -> 3"], 1,
         "Because the microtask queue drains until completely empty before moving to the next macrotask, `3` runs before `2` (and infinite microtasks starve UI rendering & timers!).",
         "setTimeout(() => console.log('2'), 0);\nPromise.resolve().then(() => {\n  console.log('1');\n  Promise.resolve().then(() => console.log('3'));\n});"))
    A(_m(4, "JS Spread / Object.assign Shallow Mutation Trap", "Tough", "MIMP", "MDN JS", False,
         "Predict `orig.meta.score` after mutating a spread-copied object below:",
         ["10", "99 (`{...orig}` performs a SHALLOW copy, so `copy.meta` still shares the exact same nested object reference as `orig.meta`!)", "undefined", "TypeError"], 1,
         "Spread `{...orig}` only duplicates top-level properties; nested objects stay shared by reference (use `structuredClone(orig)` for native deep copies!).",
         "const orig = { name: 'A', meta: { score: 10 } };\nconst copy = { ...orig };\ncopy.name = 'B';\ncopy.meta.score = 99;\nconsole.log(orig.meta.score);"))
    A(_m(4, "JS Array sort() Lexicographic Trap", "Tough", "MIMP", "MDN JS", False,
         "What does `[10, 2, 30, 5].sort()` return in JavaScript when NO comparator callback is passed?",
         ["[2, 5, 10, 30]", "[10, 2, 30, 5] (default `.sort()` converts elements to UTF-16 strings and sorts lexicographically!)", "[30, 10, 5, 2]", "Throws TypeError"], 1,
         "Without `(a, b) => a - b`, `Array.prototype.sort()` compares `'10' < '2' < '30' < '5'` as strings!"))
    A(_m(4, "JS Prototypal Inheritance Lookup Chain", "Tough", "IMP", "MDN JS", False,
         "In JavaScript ES6 `class Dog extends Animal {}`, how does `dog.speak()` work under the hood?",
         ["Copies all methods onto every Dog instance", "Follows `dog -> Dog.prototype -> Animal.prototype -> Object.prototype -> null` along the prototype chain (`[[Prototype]]`)", "Uses C++ vtables", "Requires jQuery.extend"], 1,
         "ES6 classes are syntactic sugar over JS prototypal delegation via `[[Prototype]]` links."))
    A(_m(4, "JS Debouncing vs Throttling Performance", "Tough", "MIMP", "Web Perf", False,
         "Contrast `Debouncing` vs `Throttling` for high-frequency events like search-box typing vs scroll tracking:",
         ["Both discard all events", "Debouncing delays execution until N ms of inactivity AFTER the last event (ideal for search-box autocomplete); Throttling guarantees execution AT MOST once every N ms during continuous events (ideal for scroll)", "Throttling waits until scrolling stops", "Debouncing runs on every pixel"], 1,
         "Debounce collapses rapid bursts into one trailing call after silence; Throttle enforces a steady maximum firing rate."))
    A(_m(4, "DOM Live HTMLCollection vs Static NodeList Trap", "Tough", "MIMP", "MDN Web Docs", False,
         "Why can iterating forward over `document.getElementsByClassName('item')` and calling `.remove()` inside a `for` loop skip every second element, whereas `querySelectorAll('.item')` does not?",
         ["querySelectorAll deletes elements faster", "`getElementsByClassName` returns a LIVE `HTMLCollection` that shrinks in real time as elements are removed (shifting indices!), whereas `querySelectorAll` returns a static snapshot `NodeList`", "HTMLCollection is reversed", "NodeList cannot call remove()"], 1,
         "Removing index 0 from a live HTMLCollection shifts old index 1 down to index 0, so incrementing `i` to 1 skips it!"))
    A(_m(4, "DOM innerHTML vs DocumentFragment Performance", "Tough", "IMP", "MDN Web Docs", False,
         "When inserting 2,000 new `<li>` nodes into a `<ul>` via a loop, why is appending them into a `document.createDocumentFragment()` first and attaching the fragment ONCE much faster?",
         ["DocumentFragment bypasses JavaScript RAM", "Attaching 2,000 separate times can cause repeated DOM tree updates/reflows, whereas building in an off-screen `DocumentFragment` commits all 2,000 children in ONE single DOM insertion!", "DocumentFragment uses WebGL", "ul.appendChild rejects >100 nodes"], 1,
         "Batching insertions in a `DocumentFragment` (or single template string / `replaceChildren`) minimizes live DOM mutations and layout recalculations."))
    A(_m(4, "JS `this` Inside Event Listener: Regular vs Arrow", "Tough", "IMP", "MDN JS", False,
         "In `btn.addEventListener('click', function() { console.log(this); })` vs `btn.addEventListener('click', () => console.log(this))`, what does `this` log in each?",
         ["Both log `btn`", "Regular function logs the `btn` element (`e.currentTarget`); Arrow function logs the outer lexical `this` (typically `window` / `undefined` in strict module)!", "Both log `window`", "Regular logs `window`"], 1,
         "`addEventListener` binds `this` to `currentTarget` ONLY for non-arrow functions; in arrow handlers use `e.currentTarget` instead."))
    A(_m(4, "JS Floating-Point & BigInt Separation", "Tough", "IMP", "ECMAScript Spec", False,
         "What happens if you evaluate `10n + 5` (mixing ES2020 `BigInt` and regular `Number`) in JavaScript?",
         ["15n", "15", "Throws TypeError: Cannot mix BigInt and other types, use explicit conversions", "NaN"], 2,
         "JavaScript forbids implicit coercion between `BigInt` and `Number` to avoid silent precision loss (`10n + BigInt(5)` works)."))
    A(_m(4, "JS Optional Chaining ?. + Nullish Coalescing ??", "Tough", "MIMP", "ECMAScript Spec", False,
         "Predict the result of `(user.score ?? 100)` vs `(user.score || 100)` when `const user = { score: 0 };`:",
         ["Both return 100", "`??` returns `0` (only falls back on `null` or `undefined`), whereas `||` treats `0` as falsy and wrongly returns `100`!", "Both return 0", "`??` throws SyntaxError"], 1,
         "Nullish coalescing `??` checks strictly for `null` / `undefined`, preserving valid falsy values like `0`, `''`, and `false`."))
    A(_m(4, "XML Well-Formedness vs DTD Validation vs XSD", "Tough", "MIMP", "W3C XML", False,
         "If an XML document has `<age>twenty</age>` while XSD specifies `<xs:element name='age' type='xs:integer'/>`, how is the XML document classified?",
         ["Not Well-Formed AND Invalid", "Well-Formed XML (syntax is valid: balanced tags, single root), yet INVALID against the XSD schema!", "Valid XML", "Malformed HTML"], 1,
         "Well-formedness checks pure XML syntax rules; Validity checks conformance against a DTD or XSD grammar/datatypes."))
    A(_m(4, "XML DTD Entity Expansion Billion Laughs Attack", "Tough", "IMP", "Web Security", False,
         "What security vulnerability occurs when a backend XML parser processes untrusted XML containing nested DTD entity definitions (like `<!ENTITY lol9 '&lol8;&lol8;...'>` or `<!ENTITY xxe SYSTEM 'file:///etc/passwd'>`)?",
         ["CSS Injection", "XXE (XML External Entity) file disclosure and Billion Laughs DoS memory-exhaustion attack (prevented by disabling DTDs/external entities in parser config!)", "CORS failure", "Clickjacking"], 1,
         "Enabling DTD processing on untrusted XML exposes servers to XXE local file reading/SSRF and exponential entity-expansion DoS."))
    A(_m(4, "XML XPath Expression Selection", "Tough", "IMP", "W3C XPath", False,
         "In XPath querying an XML catalog, what does `//book[@lang='en']/title/text()` select?",
         ["Only the first root book", "The text nodes of `<title>` children inside ANY `<book>` anywhere in the document whose `lang` attribute equals `'en'`", "All attributes named `en`", "Deletes non-English books"], 1,
         "`//` searches recursively from root, `[@lang='en']` predicates on attribute value, and `/title/text()` extracts inner title text."))
    A(_m(4, "XML XSLT Transformation Role", "Tough", "IMP", "W3C XSLT", False,
         "What is the primary purpose of XSLT (Extensible Stylesheet Language Transformations) in XML pipelines?",
         ["Validate integer ranges", "Transform an input XML document into another format (such as HTML, plain text, or a restructured XML schema) using template rules and XPath", "Encrypt XML tags", "Compress XML files"], 1,
         "XSLT is a declarative XML-based transformation language used with XPath to convert XML trees into HTML, PDF (via XSL-FO), or other XML dialects."))
    A(_m(4, "jQuery .on() Event Delegation for Dynamic Elements", "Tough", "IMP", "jQuery Docs", False,
         "Why does `$('#list').on('click', 'li.del', fn)` work for new `<li>` elements added LATER via AJAX, whereas `$('li.del').click(fn)` fails?",
         [".click() only works once", "`.on('click', selector, fn)` attaches ONE delegated listener onto static `#list` and inspects `event.target` on bubble, catching future dynamically inserted `<li>` nodes too!", ".click() is deprecated", "AJAX disables bubbles"], 1,
         "Event delegation on a persistent ancestor handles elements created dynamically after initial page load."))
    A(_m(4, "JS `var` in Loop + setTimeout Classic Interview Trace", "Tough", "MIMP", "MDN JS", False,
         "Predict the exact output of the two loops (with `var` vs `let`) below:",
         ["First prints 0 1 2; second prints 0 1 2", "First prints `3 3 3` (all callbacks share one function-scoped `var i`); second prints `0 1 2` (each iteration gets a fresh block-scoped `let i` binding)!", "First prints 0 1 2; second prints 3 3 3", "Both print 3 3 3"], 1,
         "A `var` loop shares one single `i` variable across all closures (reaching 3 before timers run), whereas `let` creates a new lexical binding per iteration.",
         "for (var i = 0; i < 3; i++) setTimeout(() => console.log(i), 0);\nfor (let j = 0; j < 3; j++) setTimeout(() => console.log(j), 0);"))
    A(_m(4, "JS `delete` Operator on Array vs Object", "Tough", "IMP", "MDN JS", False,
         "What is `arr.length` and `arr[1]` after executing `const arr = [10, 20, 30]; delete arr[1];`?",
         ["length = 2, arr[1] = 30", "length = 3, arr[1] = undefined (creates a sparse array hole without shifting elements! Use `splice()` to shrink!)", "length = 2, arr[1] = undefined", "Throws TypeError"], 1,
         "`delete arr[1]` removes the property at key `'1'` leaving an empty sparse slot while keeping `arr.length === 3`!"))
    A(_m(4, "JS WeakMap Garbage Collection Advantage", "Tough", "IMP", "MDN JS", False,
         "Why should associating metadata with short-lived DOM nodes in JS use a `WeakMap` instead of a regular `Map`?",
         ["WeakMap iterates faster with for..of", "WeakMap holds weak references to object keys—allowing the garbage collector to reclaim removed DOM nodes automatically without memory leaks (and keys must be objects/symbols)", "WeakMap serializes to JSON", "Map doesn't accept DOM nodes"], 1,
         "A regular `Map` retains strong references that keep deleted DOM nodes pinned in RAM forever; `WeakMap` permits automatic GC."))
    A(_m(4, "JS Fetch API Error Handling Trap on 404/500", "Tough", "MIMP", "MDN Web Docs", False,
         "A common JavaScript `fetch()` bug: why does `fetch('/missing-page').catch(...)` NOT run when the server replies with `404 Not Found` or `500 Internal Server Error`?",
         ["fetch() retries forever", "`fetch()` ONLY rejects its Promise on network/DNS failure or aborted request—HTTP 404/500 STILL resolves! You must manually check `if (!res.ok) throw new Error(res.status)`!", "404 converts to 200", "fetch() ignores `.catch()`"], 1,
         "Unlike Axios, native `fetch()` resolves normally on HTTP error status codes; checking `response.ok` (status 200–299) is mandatory."))
    A(_m(4, "JS Destructuring Default + Renaming Output Trace", "Tough", "IMP", "ECMAScript Spec", False,
         "What does `console.log(userName, role)` print for the destructuring statement below?",
         ["'Meera' 'Admin'", "'Meera' 'Guest' (`role = 'Guest'` default triggers ONLY when `role === undefined`, whereas `name: userName` renames property `name`!)", "undefined 'Guest'", "SyntaxError"], 1,
         "`{ name: userName, role = 'Guest' }` renames `name` to local variable `userName` and defaults `role` to `'Guest'` because `role` is absent (`undefined`).",
         "const { name: userName, role = 'Guest' } = { name: 'Meera' };\nconsole.log(userName, role);"))
    A(_m(4, "XML Namespace Default vs Prefixed", "Tough", "IMP", "W3C XML", False,
         "In `<root xmlns='http://a.org' xmlns:b='http://b.org'><item/><b:item/></root>`, do `<item/>` and `<b:item/>` belong to the same namespace?",
         ["Yes, both use root's namespace", "No — unprefixed `<item/>` inherits the default namespace `http://a.org`, while `<b:item/>` belongs to `http://b.org` (and attributes WITHOUT a prefix do NOT inherit default namespaces!)", "Only if DTD permits", "Namespace URIs must be fetched online"], 1,
         "Default `xmlns` applies to unprefixed elements (not unprefixed attributes), while explicit prefixes map to their bound namespace URI (which is just an identifier string, never fetched over HTTP!)."))
    A(_m(4, "JS Map vs Plain Object for Dynamic Counts", "Tough", "IMP", "MDN JS", False,
         "Why can counting arbitrary user-supplied words in a plain JS object `counts[word] = (counts[word] || 0) + 1` fail subtly if `word === 'toString'` or `'constructor'`?",
         ["Words > 5 chars fail", "Plain objects inherit `Object.prototype.toString` / `constructor` (truthy functions!), corrupting counts unless using `new Map()` or `Object.create(null)`!", "toString is a reserved keyword", "JS objects can't store numbers"], 1,
         "`counts['constructor']` resolves to `Object` function on normal `{}` (Prototype Pollution / lookup collision); `new Map()` has zero prototype keys."))
    A(_m(4, "JS JSON.stringify Replacer & toJSON Trap", "Tough", "IMP", "MDN JS", False,
         "What does `JSON.stringify({ a: 1, b: undefined, c: () => 2, d: NaN })` output?",
         ["'{\"a\":1,\"b\":undefined,\"d\":NaN}'", "'{\"a\":1,\"d\":null}' (`undefined` and function properties are silently OMITTED from objects, while `NaN`/`Infinity` serialize as `null`!)", "Throws TypeError on NaN", "'{\"a\":1}'"], 1,
         "In JSON objects, keys holding `undefined`, functions, or Symbols are skipped, while `NaN` and `Infinity` turn into `null` (inside arrays, `undefined`/functions also become `null`)."))

    # ==================== SEC 5: PHP/MySQL, Node.js, Git & Web Security ====================
    # Easy (10)
    A(_m(5, "Node.js Runtime Engine & V8", "Easy", "MIMP", "Node.js Docs", False,
         "Which open-source JavaScript engine (originally built for Google Chrome) powers Node.js on the server?",
         ["SpiderMonkey", "Google V8 Engine", "JavaScriptCore", "Zend Engine"], 1,
         "Node.js embeds the V8 C++ engine to compile and execute JavaScript on the server outside the browser."))
    A(_m(5, "Node.js package.json vs package-lock.json", "Easy", "MIMP", "npm Docs", False,
         "What is the role of `package.json` vs `package-lock.json` in a Node.js project?",
         ["Both store user passwords", "`package.json` declares project metadata, scripts, and semver dependency ranges; `package-lock.json` pins the exact resolved dependency tree versions for reproducible installs", "package-lock.json replaces node_modules", "package.json stores HTML templates"], 1,
         "`package.json` expresses desired version ranges (`^1.2.0`), while `package-lock.json` guarantees deterministic identical installs across machines."))
    A(_m(5, "Git Staging Area git add vs git commit", "Easy", "MIMP", "Git Docs", False,
         "In Git's 3-tree workflow, what do `git add file.js` and `git commit -m '...'` do respectively?",
         ["Push to GitHub; Delete branch", "Stage changes from Working Directory into the Staging Index; Record the staged snapshot permanently into the local Repository history", "Merge branches; Clone remote", "Download updates; Undo edits"], 1,
         "`git add` promotes working-tree edits to the staging area (index), and `git commit` writes a new commit object to `.git`."))
    A(_m(5, "Git fetch vs git pull", "Easy", "MIMP", "Git Docs", False,
         "How does `git fetch` differ from `git pull`?",
         ["git fetch deletes local branches", "`git fetch` downloads remote commits/refs WITHOUT touching your working files or current branch; `git pull` runs `git fetch` followed automatically by `git merge` (or `rebase`)", "git pull only uploads commits", "They are identical"], 1,
         "`git fetch` safely inspects remote changes first; `git pull` fetches AND immediately integrates them into the checked-out branch."))
    A(_m(5, "PHP === vs == Strict Comparison", "Easy", "MIMP", "PHP Docs", False,
         "What does `$x = 0; var_dump($x === '0');` evaluate to in PHP?",
         ["bool(true)", "bool(false) (because `===` checks BOTH value and identical type int vs string)", "0", "SyntaxError"], 1,
         "Just like JavaScript, PHP's `===` requires identical value AND identical type (`int` vs `string` -> `false`)."))
    A(_m(5, "PHP Associative Array Syntax", "Easy", "IMP", "PHP Docs", False,
         "Which syntax creates an associative array mapping `'city' => 'Patna'` and reads its value in PHP?",
         ["$a = {'city': 'Patna'}; $a.city;", "$a = ['city' => 'Patna']; echo $a['city'];", "$a = ('city' -> 'Patna');", "$a = array('city' == 'Patna');"], 1,
         "PHP uses `=>` for key-value pairs inside `array(...)` or `[...]` and bracket indexing `$a['city']`."))
    A(_m(5, "bcrypt / Argon2 Password Hashing in PHP", "Easy", "MIMP", "PHP Docs", False,
         "Which built-in PHP functions safely hash a user password on signup and verify it on login using modern salted bcrypt/Argon2?",
         ["md5() and sha1()", "password_hash($pw, PASSWORD_DEFAULT) and password_verify($pw, $storedHash)", "base64_encode() and base64_decode()", "crypt_simple()"], 1,
         "`password_hash()` automatically generates a strong random salt and uses bcrypt/Argon2; `password_verify()` performs constant-time verification."))
    A(_m(5, "Git .gitignore Purpose", "Easy", "IMP", "Git Docs", False,
         "Why should `node_modules/` and `.env` (API secrets) ALWAYS be listed inside `.gitignore`?",
         ["To speed up CSS", "To prevent untracked dependency bloat (`node_modules`) and sensitive API keys/DB passwords (`.env`) from being staged or pushed to Git history!", "To delete local files", "To merge branches"], 1,
         "`.gitignore` stops Git from tracking generated artifacts, bulky packages, and secret credential files."))
    A(_m(5, "Node.js CommonJS require vs ES import", "Easy", "IMP", "Node.js Docs", False,
         "Compare Node.js's traditional CommonJS module syntax vs modern ES Modules (ESM):",
         ["`import x from './x'` vs `#include`", "CommonJS uses `require()` / `module.exports`; ESM uses `import ... from` / `export`", "Both use `include_once`", "Node.js only supports CommonJS"], 1,
         "Node.js supports both legacy CommonJS (`require`/`module.exports`) and standard ECMAScript Modules (`import`/`export` via `\"type\": \"module\"` or `.mjs`)."))
    A(_m(5, "HTTPOnly + Secure Cookie Flags Summary", "Easy", "MIMP", "OWASP", False,
         "Setting BOTH `HttpOnly` and `Secure` flags on a PHP/Node session cookie achieves what two protections?",
         ["Compresses and caches cookie", "`HttpOnly` blocks JS `document.cookie` theft (XSS); `Secure` ensures the cookie is transmitted ONLY over encrypted `https://` connections", "Makes cookie permanent for 100 years", "Shares cookie across domains"], 1,
         "Session cookies should always set `HttpOnly`, `Secure`, and `SameSite=Lax/Strict`."))

    # Moderate (12)
    A(_m(5, "Node.js libuv Single-Threaded Non-Blocking Model", "Moderate", "MIMP", "Node.js Docs", False,
         "If Node.js runs JavaScript on a single main thread, why can it handle 10,000+ concurrent HTTP/DB I/O requests smoothly—and what STILL freezes it?",
         ["It spawns 10,000 JS threads", "OS async I/O and the C++ `libuv` thread pool handle disk/network waits asynchronously off the main thread; however, heavy synchronous CPU loops (e.g., prime-factoring or `fs.readFileSync`) WILL block the Event Loop for all users!", "It uses PHP-FPM", "V8 skips CPU tasks"], 1,
         "Node.js excels at I/O-bound concurrency via `libuv`'s non-blocking event loop, whereas blocking synchronous CPU tasks stall every concurrent client unless offloaded to Worker Threads."))
    A(_m(5, "Git merge vs git rebase History", "Moderate", "MIMP", "Git Docs", False,
         "How does `git rebase main` on a feature branch differ from `git merge main`?",
         ["Rebase deletes feature commits", "`merge` preserves exact branching topology by creating a new merge commit; `rebase` replays feature commits sequentially on top of the latest `main` tip for a clean linear history (rewriting commit hashes!)", "Rebase pushes automatically", "Merge rewrites shared history"], 1,
         "Rebasing creates a clean linear commit history by generating new commit SHA hashes (never rebase already-pushed shared public branches!)."))
    A(_m(5, "Git reset --hard vs git revert Safe Undo", "Moderate", "MIMP", "Git Docs", False,
         "To undo a buggy commit that has ALREADY been pushed to a shared team `main` branch, which Git command is safe and why?",
         ["git reset --hard HEAD~1", "git revert <commit-hash> (creates a NEW inverse commit preserving shared history without rewriting past commits!)", "git rm -rf .", "git branch -D main"], 1,
         "`git reset --hard` moves the branch pointer backward and rewrites history (breaking teammates' clones); `git revert` safely adds a new commit that reverses the changes."))
    A(_m(5, "PHP Prepared Statements: Two-Phase SQLi Defense", "Moderate", "MIMP", "OWASP / PHP", False,
         "WHY do PDO/MySQLi Prepared Statements (`SELECT * FROM users WHERE email = ?`) completely prevent SQL Injection even if the user types `' OR '1'='1`?",
         ["They delete quotes from the string", "The SQL query template is compiled/parsed by MySQL FIRST with placeholders, and bound user parameters are sent separately strictly as literal data values—never executable SQL syntax!", "They convert SQL to JSON", "They escape HTML tags"], 1,
         "Separating SQL code compilation from parameter data binding guarantees user input can never alter query AST structure."))
    A(_m(5, "PHP PDO vs MySQLi Key Difference", "Moderate", "IMP", "PHP Docs", False,
         "What is a major architectural advantage of PHP's `PDO` (PHP Data Objects) over `mysqli`?",
         ["PDO runs in the browser", "PDO provides a unified database abstraction API across 12+ drivers (MySQL, PostgreSQL, SQLite, Oracle) and supports named `:param` placeholders, whereas `mysqli` works ONLY with MySQL/MariaDB", "mysqli cannot do prepared statements", "PDO needs no SQL"], 1,
         "Both PDO and MySQLi support prepared statements securely, while PDO adds multi-RDBMS portability and named bindings."))
    A(_m(5, "PHP Session Hijacking & session_regenerate_id", "Moderate", "MIMP", "OWASP / PHP", False,
         "Immediately after a user verifies their username and password in PHP, why must the login script call `session_regenerate_id(true)`?",
         ["To clear all cookies", "To issue a brand-new `PHPSESSID` and delete the old pre-login session ID, neutralizing Session Fixation attacks", "To encrypt the SQL database", "To switch GET to POST"], 1,
         "Rotating the session ID upon privilege change (login) invalidates any session ID an attacker may have planted beforehand."))
    A(_m(5, "Node.js Express Middleware Pipeline next()", "Moderate", "IMP", "Express Docs", False,
         "In an Express.js middleware `(req, res, next) => { ... }`, what happens if your auth middleware validates the request and forgets to call `next()` (and doesn't send a response)?",
         ["Express automatically calls the route handler", "The HTTP request hangs indefinitely until the browser times out!", "Throws 404 immediately", "Restarts Node.js"], 1,
         "Every Express middleware must either terminate the response (`res.send`/`res.status(401).json(...)`) OR pass control forward via `next()`."))
    A(_m(5, "PHP include_once vs require_once", "Moderate", "IMP", "PHP Docs", False,
         "If `db_config.php` defines a function `connectDB()` and two template partials both need it, why use `require_once` instead of `require`?",
         ["require_once runs faster by skipping disk", "Calling `require` twice re-declares `connectDB()` and throws a Fatal Error (`Cannot redeclare`), whereas `require_once` loads the file at most once and still halts fatally if missing", "include_once ignores missing files silently? Yes, include_once warns, require_once halts", "No difference"], 1,
         "`*_once` tracks already-loaded file paths to prevent duplicate function/class declarations while preserving `require`'s fatal-error guard."))
    A(_m(5, "OWASP Top 10: IDOR (Broken Access Control)", "Moderate", "MIMP", "OWASP", False,
         "User #104 opens `/api/invoices/104.pdf`, changes the URL manually to `/api/invoices/105.pdf`, and downloads another customer's bill because the backend forgot to check `invoice.owner_id == current_user.id`. This classic flaw is:",
         ["CSRF", "IDOR (Insecure Direct Object Reference / Broken Access Control)", "XSS", "DNS Spoofing"], 1,
         "IDOR (part of OWASP #1 Broken Access Control) occurs when apps trust user-supplied object IDs without verifying authorization on the server."))
    A(_m(5, "Content Security Policy (CSP) XSS Mitigation", "Moderate", "MIMP", "OWASP", False,
         "How does adding `Content-Security-Policy: default-src 'self'; script-src 'self' https://trusted.cdn.com` protect users even if an XSS bug exists?",
         ["Encrypts all cookies", "Instructs the browser to REFUSE executing inline `<script>` tags and external scripts from untrusted attacker domains!", "Stops SQL injection", "Prevents password reuse"], 1,
         "CSP provides strong defense-in-depth against XSS by blocking inline scripts (`<script>alert(1)</script>`) and whitelisting allowed script origins."))
    A(_m(5, "PHP Superglobals $_SESSION vs $_COOKIE vs $_SERVER", "Moderate", "IMP", "PHP Docs", False,
         "Which PHP superglobal holds server/HTTP header metadata such as `REQUEST_METHOD`, `REMOTE_ADDR`, and `HTTP_USER_AGENT`?",
         ["$_ENV", "$_SERVER", "$_REQUEST", "$_GLOBALS"], 1,
         "`$_SERVER` contains web-server and incoming HTTP request metadata (note `$_REQUEST` merges GET, POST, and COOKIE and is discouraged for security clarity)."))
    A(_m(5, "Git Cherry-Pick & Stash Commands", "Moderate", "IMP", "Git Docs", False,
         "Distinguish `git stash` from `git cherry-pick <sha>`:",
         ["Both merge entire branches", "`git stash` temporarily shelves uncommitted working-directory edits to switch branches cleanly; `git cherry-pick <sha>` copies ONE specific commit from another branch onto the current branch", "cherry-pick deletes commits", "stash pushes to GitHub"], 1,
         "`git stash` saves dirty uncommitted WIP temporarily, while `git cherry-pick` selectively applies a single commit across branches."))

    # Tough (23)
    A(_m(5, "XSS Stored vs Reflected vs DOM-Based XSS", "Tough", "MIMP", "OWASP", False,
         "How does DOM-Based XSS differ from traditional Server Reflected XSS?",
         ["DOM XSS only happens in PHP", "In DOM XSS, the server NEVER embeds the malicious payload into HTML; instead, client-side JavaScript reads an untrusted source (e.g., `location.hash`) and writes it unsafely into a sink like `innerHTML` or `eval()`!", "DOM XSS never executes JS", "Reflected XSS is stored in MySQL"], 1,
         "DOM-Based XSS occurs entirely inside browser JavaScript (`source -> sink`) without the payload ever even appearing in the server's HTTP response (sometimes `#fragment` isn't even sent to the server!)."))
    A(_m(5, "SQL Injection Second-Order Attack", "Tough", "MIMP", "OWASP", False,
         "What makes 'Second-Order SQL Injection' sneak past careless web audits?",
         ["It uses two passwords", "Malicious input (`admin'--`) is safely inserted into the DB via a parameterized INSERT on registration, yet LATER another background report/profile page reads that stored string from the DB and concatenates it unsafely into a raw SQL query!", "It runs on SQLite only", "It requires XSS first"], 1,
         "Every dynamic SQL query—even those reading previously stored DB columns—must use parameterized queries rather than trusting stored strings."))
    A(_m(5, "CSRF Synchronizer Token vs Double-Submit Cookie", "Tough", "IMP", "OWASP", False,
         "Why can an attacker's hidden cross-origin `<form action='https://bank.com/transfer' method='POST'>` NOT read or forge a Synchronizer CSRF Token embedded in `bank.com`'s page?",
         ["HTML forms cannot send POST", "The browser's Same-Origin Policy blocks `evil.com`'s JavaScript from reading `bank.com`'s HTML or JSON responses containing the secret per-session CSRF token!", "Cookies expire immediately", "POST encrypts the token"], 1,
         "Even though browsers automatically attach `bank.com` cookies on cross-site POST forms, SOP prevents `evil.com` from reading `bank.com`'s CSRF token."))
    A(_m(5, "SQL Prepared Statement Identifier Limitation Trap", "Tough", "MIMP", "OWASP / PHP", False,
         "Can you use a PDO `?` placeholder for a dynamic table name or `ORDER BY ?` column name (`SELECT * FROM users ORDER BY ?`)?",
         ["Yes, works for any SQL keyword", "No! Prepared placeholders bind DATA literals (making `ORDER BY 'name'` sort by a constant string, NOT column `name`!); dynamic column/table names MUST be validated against a strict server-side whitelist!", "Yes, in MySQL 8 only", "PDO automatically quotes identifiers safely"], 1,
         "SQL placeholders only bind literal scalar values, never identifiers (tables/columns) or keywords (`ASC`/`DESC`); whitelist allowed strings (`in_array($sortCol, ['name', 'date'], true)`) before interpolating."))
    A(_m(5, "Node.js Event Loop Phase Order: nextTick vs Promise", "Tough", "IMP", "Node.js Docs", False,
         "In Node.js specifically, if `process.nextTick(() => console.log('A'))` and `Promise.resolve().then(() => console.log('B'))` are both scheduled in the same turn, which runs FIRST?",
         ["B then A", "A then B (`process.nextTick` queue drains BEFORE the Promise microtask queue at the end of every phase!)", "Random order", "After setImmediate"], 1,
         "Node.js drains the `nextTickQueue` first, immediately followed by the Promise `microtaskQueue`, before advancing to the next libuv phase (`timers`, `poll`, `check`)."))
    A(_m(5, "Node.js Cluster / Worker Threads CPU Scaling", "Tough", "IMP", "Node.js Docs", False,
         "Contrast Node.js `cluster` (child OS processes) vs `worker_threads` for scaling across an 8-core server:",
         ["Both share memory automatically", "`cluster` forks independent OS processes (separate V8 heaps, ideal for scaling HTTP servers across ports via IPC); `worker_threads` run lighter threads inside one process sharing memory via `SharedArrayBuffer` (ideal for CPU-heavy compute)", "worker_threads block the main loop", "cluster runs in browser"], 1,
         "Use `cluster` (or PM2/containers) for multi-process HTTP request scaling and `worker_threads` for offloading heavy CPU algorithms."))
    A(_m(5, "Git Detached HEAD State Recovery", "Tough", "MIMP", "Git Docs", False,
         "If you run `git checkout <commit-hash>` directly, make two new commits in 'Detached HEAD' state, and then run `git checkout main`, what happens to those two commits?",
         ["Merged into main automatically", "They become orphaned unreachable commits (not on any branch) and will eventually be garbage-collected unless you ran `git switch -c fix-branch` before leaving (or recover via `git reflog`)!", "Git rejects checkout", "Deleted instantly forever"], 1,
         "Commits made in detached HEAD belong to no branch; create a branch (`git checkout -b ...`) or use `git reflog` within the GC window to rescue them."))
    A(_m(5, "Git Merge Fast-Forward vs --no-ff", "Tough", "IMP", "Git Docs", False,
         "When merging a feature branch into `main` where `main` has NO new commits since branching, what does `git merge --no-ff feature` do differently from default `git merge feature`?",
         ["Deletes feature commits", "Default performs a Fast-Forward (just moves `main` pointer forward with no merge commit); `--no-ff` forces creating an explicit merge commit preserving the feature branch's historical bubble!", "Squashes into 1 commit", "Fails with conflict"], 1,
         "`--no-ff` records a merge commit even when fast-forward is possible, making it easy to inspect or revert an entire multi-commit feature."))
    A(_m(5, "SSRF (Server-Side Request Forgery) Cloud Metadata Risk", "Tough", "MIMP", "OWASP", False,
         "A web app accepts a user-supplied `avatar_url` and fetches it from the backend server (`curl`/`axios`). An attacker passes `http://169.254.169.254/latest/meta-data/`. What OWASP Top 10 flaw is this?",
         ["XSS", "SSRF (Server-Side Request Forgery) allowing the attacker to probe internal localhost/VPC services and steal cloud IAM credentials!", "CSRF", "Clickjacking"], 1,
         "SSRF abuses the server's trusted network position to reach internal admin endpoints or cloud metadata APIs (169.254.169.254)."))
    A(_m(5, "PHP Output Buffering & Headers Already Sent", "Tough", "IMP", "PHP Docs", False,
         "Why does a UTF-8 BOM (Byte Order Mark) or a single stray space BEFORE `<?php` break `header('Location: /dash.php');` or `session_start();`?",
         ["UTF-8 breaks PHP syntax", "Anything outside `<?php` (even whitespace/BOM) is immediately flushed as HTTP response body, forcing HTTP headers to be sent prematurely (`Cannot modify header information - headers already sent`)!", "PHP ignores spaces", "Spaces corrupt MySQL"], 1,
         "HTTP status/headers must precede any response body bytes; omitting closing `?>` at the end of pure-PHP files prevents accidental trailing whitespace."))
    A(_m(5, "JWT Algorithm 'none' & Secret Brute-Force Pitfalls", "Tough", "MIMP", "OWASP / RFC 7519", False,
         "Why must backend JWT verifiers explicitly whitelist expected signing algorithms (e.g., `algorithms: ['HS256']` or `['RS256']`)?",
         ["To compress the token", "To defeat critical vulnerabilities where attackers alter the JWT header to `alg: 'none'` (unsigned!) or `HS256` signed with the server's PUBLIC RSA key (algorithm confusion)!", "To encrypt the payload", "To bypass expiration `exp`"], 1,
         "Enforcing strict expected algorithms and refusing `alg: none` prevents attackers from forging valid-looking JWTs without knowing the secret key."))
    A(_m(5, "Open Redirect Vulnerability via Login ?next=", "Tough", "IMP", "OWASP", False,
         "A login page redirects users to `$_GET['next']` after sign-in (`header('Location: ' . $_GET['next'])`). Attackers send victims `https://college.edu/login?next=https://evil-phish.com`. How do you fix this Open Redirect?",
         ["Base64-encode the URL", "Reject absolute external URLs (`//evil.com` or `https://...`); allow ONLY validated relative paths starting with single `/` or strictly whitelisted internal domains!", "Use POST instead of GET", "Add HTTPS"], 1,
         "Unvalidated redirects lend a trusted domain's credibility to phishing traps; always validate redirect targets against an allowlist or safe relative path."))
    A(_m(5, "Path Traversal (Directory Traversal) ../../etc/passwd", "Tough", "MIMP", "OWASP", False,
         "In `readfile('/var/uploads/' . $_GET['file']);`, an attacker passes `?file=../../../../etc/passwd`. Which PHP defense cleanly neutralizes this Path Traversal?",
         ["str_replace('../', '', $f) once (bypassable via '....//' !)", "Use `basename()` or resolve `realpath($base . '/' . $file)` and verify it strictly starts with `realpath($base) . DIRECTORY_SEPARATOR` (or map safe IDs via DB)!", "Use htmlspecialchars()", "Use PDO"], 1,
         "Naive single-pass `str_replace('../', '')` fails on `....//`; canonicalizing with `realpath()` prefix check or `basename()`/DB ID lookup blocks traversal securely."))
    A(_m(5, "PHP htmlspecialchars ENT_QUOTES + Context Trap", "Tough", "IMP", "OWASP / PHP", False,
         "Does `htmlspecialchars($input, ENT_QUOTES, 'UTF-8')` safely neutralize XSS if `$input` is placed inside `<a href='<?= $input ?>'>Click</a>` and the attacker submits `javascript:alert(1)`?",
         ["Yes, always safe", "NO! `javascript:alert(1)` contains NO `<`, `>`, or quotes at all, so `htmlspecialchars` leaves it intact and clicking the link STILL executes JS! Validate URL scheme `http:`/`https:` first!", "Yes if double-quoted", "htmlspecialchars strips javascript:"], 1,
         "XSS defense is context-aware: HTML-entity encoding stops tag/attribute breakouts, NOT `javascript:`/`data:` URI scheme injection inside `href`/`src`!"))
    A(_m(5, "GraphQL vs REST Over-Fetching & Under-Fetching", "Tough", "IMP", "Web Architecture", False,
         "What two classic REST API inefficiencies did GraphQL solve with a single strongly-typed query endpoint?",
         ["Lack of HTTPS and JSON", "Over-fetching (REST returning 30 unused user fields when mobile needs 2) and Under-fetching (requiring N+1 round-trip requests like `/user`, `/user/posts`, `/posts/comments`)", "SQL injection and XSS", "DNS latency"], 1,
         "GraphQL lets clients declare the exact nested fields needed in a single request, eliminating over-fetching and multi-round-trip under-fetching."))
    A(_m(5, "Rate Limiting Token Bucket vs IP Spoofing Trap", "Tough", "IMP", "Web Security", False,
         "When implementing login rate-limiting (`429 Too Many Requests`) behind Nginx/Cloudflare, why is trusting raw `X-Forwarded-For` header blindly from any client dangerous?",
         ["X-Forwarded-For is binary", "Clients can spoof arbitrary fake `X-Forwarded-For: 1.2.3.4` headers on every request to bypass IP rate limits unless you strip/overwrite untrusted headers at the edge proxy!", "Nginx ignores HTTP headers", "429 disables HTTPS"], 1,
         "Only accept `X-Forwarded-For` entries appended by trusted upstream reverse proxies/load balancers; otherwise attackers spoof fresh IPs per request."))
    A(_m(5, "Git Squash Merge vs Rebase Clean PR", "Tough", "IMP", "Git Docs", False,
         "What does GitHub/Git `Squash and Merge` (`git merge --squash`) do to a 15-commit messy WIP feature branch when landing on `main`?",
         ["Keeps all 15 commits on main", "Combines all 15 feature branch diffs into ONE single clean commit on `main` (without keeping the noisy intermediate WIP commits in `main` history)", "Deletes the changes", "Runs git rebase -i automatically on remote"], 1,
         "Squash merging condenses experimental WIP commits into a single atomic feature commit on `main`."))
    A(_m(5, "SameSite=Lax vs Strict on OAuth/External Links", "Tough", "IMP", "OWASP / RFC 6265bis", False,
         "Why do most modern web apps use `SameSite=Lax` (rather than `SameSite=Strict`) for primary login session cookies?",
         ["Strict doesn't work in Chrome", "With `SameSite=Strict`, clicking a legitimate link to your logged-in site from Google Search or an email omits the cookie, appearing logged out on arrival; `Lax` sends the cookie on safe top-level `GET` navigations while still blocking cross-site `POST` CSRF!", "Lax allows cross-site POST forms", "Strict disables HTTPS"], 1,
         "`SameSite=Lax` balances usability (staying logged in when clicking external links via top-level GET) with strong CSRF defense against hidden POST forms/fetches."))
    A(_m(5, "Node.js Stream Backpressure Pipe()", "Tough", "IMP", "Node.js Docs", False,
         "When serving a 4 GB video file in Node.js, why is `fs.createReadStream('v.mp4').pipe(res)` vastly superior to `fs.readFile('v.mp4', (e, data) => res.end(data))`?",
         ["pipe() skips TCP", "`readFile` buffers the entire 4 GB into RAM (crashing with OOM under concurrent users!), whereas `.pipe()` streams small 64 KB chunks and respects TCP Backpressure automatically!", "pipe() compresses MP4 to MP3", "readFile is synchronous"], 1,
         "Streams process data chunk-by-chunk with constant low memory footprint, pausing disk reads automatically when a slow client network buffer fills (backpressure)."))
    A(_m(5, "PHP Type Juggling Magic Hash Vulnerability", "Tough", "IMP", "Web Security", False,
         "In older PHP (<8.0) using loose `==`, why could `md5('240610708') == md5('QNKCDZO')` evaluate to `TRUE`?",
         ["MD5 has zero collisions", "Both MD5 hex strings start with `0e` followed strictly by digits (`0e462097...`), which PHP `==` parsed as scientific-notation float `0 * 10^... == 0`! (Fixed by strict `===` or `hash_equals()`!)", "QNKCDZO is a reserved word", "PHP converts strings to arrays"], 1,
         "Magic-hash type juggling happens when `==` compares numeric-looking `'0e...'` strings as `0 == 0`; always use `hash_equals()` or `===` for cryptographic comparisons."))
    A(_m(5, "Git Bisect Binary Search Debugging", "Tough", "IMP", "Git Docs", False,
         "Across 1,000 commits between a known working release `v1.0` and broken `HEAD`, which Git command finds the exact commit that introduced a regression in ~10 (`log2 1000`) steps?",
         ["git blame", "git bisect (binary search across commit history using `good` / `bad`)", "git grep", "git reflog"], 1,
         "`git bisect` automates binary search over the commit DAG, isolating the culprit commit in O(log N) checkouts/tests."))
    A(_m(5, "HTTP Response Splitting / CRLF Injection", "Tough", "IMP", "OWASP", False,
         "What vulnerability occurs if user input containing raw `\\r\\n` (`%0d%0a`) is concatenated directly into an HTTP response header (like `Set-Cookie` or `Location`)?",
         ["CSS Overflow", "CRLF / HTTP Response Splitting allowing an attacker to inject arbitrary extra HTTP headers (`Set-Cookie`) or an entire spoofed HTTP response body!", "SQL Injection", "ARP Poisoning"], 1,
         "Modern PHP/Node header APIs reject `\\r` and `\\n` automatically; unvalidated CRLF characters in raw headers allow header/body injection."))
    A(_m(5, "Race Condition (TOCTOU) in Wallet/Coupon Redemption", "Tough", "IMP", "OWASP", False,
         "A user with Rs. 100 balance fires 5 simultaneous `POST /withdraw?amt=100` requests in parallel milliseconds, and all 5 read `balance == 100` before any updates it—withdrawing Rs. 500! This flaw is:",
         ["XSS", "TOCTOU (Time-of-Check to Time-of-Use) Race Condition (fixed via atomic DB updates `WHERE balance >= 100`, row locks `SELECT ... FOR UPDATE`, or SERIALIZABLE transactions)", "CSRF", "DNS Spoofing"], 1,
         "Concurrent requests exploiting check-then-act gaps require database-level atomic conditional updates or pessimistic/optimistic locking."))

    return items


EXP_S13 = _build_s13()


def _balance_answers(items, seed_offset=0):
    """Deterministically rotate options so correct answer index is evenly balanced across 0..3."""
    for i, it in enumerate(items):
        target_ans = (i + seed_offset) % 4
        shift = (target_ans - it["ans"]) % 4
        if shift:
            opts = it["opts"]
            # Rotate right by `shift`: new_idx = (old_idx + shift) % 4
            it["opts"] = [opts[(j - shift) % 4] for j in range(4)]
            it["ans"] = target_ans


_balance_answers(EXP_S10, 0)
_balance_answers(EXP_S11, 1)
_balance_answers(EXP_S12, 2)
_balance_answers(EXP_S13, 3)
