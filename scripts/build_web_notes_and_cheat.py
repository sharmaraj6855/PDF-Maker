"""
Master Builder for BPSC TRE 4.0 Web Technologies (13.Web_Technologies/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/13.Web_Technologies/
  1. Web_Notes.pdf  (Compact ~28-29 full pages: Page-1 2-Column Clickable Portal TOC +
                     Modules 01-11 [1p each] + Module 12 Exam Prep [CH 12 Master Matrices,
                     CH 13 30 Solved Output/Box/HTTP Drills, CH 14 Verified PYQs & MDN/W3C Refs,
                     CH 15 100 Topic MCQs, CH 16 2 Full Mock Tests [100 Qs + Keys]])
  2. Web_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book covering M01-M12 + SVGs)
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
from build_web_modules import build_web_module_jobs
from web_notes_engine import (
    TEMP_DIR,
    WEB_DIR,
    _stamp_top_right,
    codeblk,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from web_question_bank import generate_web_code_output_drills, generate_web_mcq_suite
from web_svgs import (
    svg_css_box_model,
    svg_dom_and_events,
    svg_rest_soap_security,
    svg_web_arch_and_http,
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
        src_h = f"{srcbadge(src)} " if ("TRE" in src.upper() or "MDN" in src.upper() or "PYQ" in src.upper()) else f"<span style='font-size:6.7pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_expl else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1px'><strong>Q{qn}.</strong> {pb(prio)} {src_h}"
            f"<span style='font-size:6.5pt;color:#0369A1'>({html.escape(bkt)})</span><br>"
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return "".join(cards)


def _exam_prep_jobs() -> list[tuple[str, str, dict]]:
    drills = generate_web_code_output_drills()
    topic_100, mock1_50, mock2_50 = generate_web_mcq_suite()
    jobs: list[tuple[str, str, dict]] = []

    # ── CH 12: Master HTML/CSS/JS/HTTP/Security Comparison Matrix & Exam Traps ─
    ch12_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.1 Master Web Reference: HTTP, CSS Box/Specificity, DOM, XML/JSON &amp; Security</h2>
    <div class="hdr-badges">{pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Domain</th><th>High-Frequency Comparison / Rule</th><th>Exact Exam Trigger / Formula</th><th>Priority</th></tr>
    <tr><td><b>HTTP Verbs &amp; Ports</b></td><td>GET (Safe+Idemp) vs POST (Neither) vs PUT/DELETE (Idemp)</td><td>Ports: HTTP <b>80</b>, HTTPS <b>443</b>, MySQL <b>3306</b>; Codes: <b>201, 204, 301, 401/403, 404, 503</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>CSS Box Model &amp; Specificity</b></td><td>`content-box` vs `border-box`; Specificity `(a,b,c,d)`</td><td>Total W = `w + 2*pad + 2*bdr`; <b>Inline(1000) &gt; #id(100) &gt; .cls(10) &gt; tag(1) &gt; *(0)</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>JavaScript Quirks &amp; Scope</b></td><td>`var` (function, hoisted) vs `let/const` (block, TDZ)</td><td>`5 == '5'` (`true`), `5 === '5'` (`false`), `'5'+2='52'`, `'5'-2=3`, `typeof null='object'`</td><td>{pcluster()}</td></tr>
    <tr><td><b>DOM &amp; Event Model</b></td><td>`getElementById` vs `querySelectorAll`; Capture vs Bubble</td><td>Default listener = <b>Bubble (Child -&gt; Parent)</b>; `textContent` stops XSS vs `innerHTML`</td><td>{pcluster()}</td></tr>
    <tr><td><b>XML/JSON &amp; REST/SOAP</b></td><td>XML (DTD/XSD, 1 root, closed) vs JSON (compact, 6 types)</td><td>REST (JSON/Stateless HTTP) vs SOAP (XML Envelope + WSDL); no single quotes in JSON!</td><td>{pcluster()}</td></tr>
    <tr><td><b>State &amp; Web Security</b></td><td>Cookies (~4KB client, auto-sent) vs Sessions (server)</td><td>`HttpOnly+Secure+SameSite`; SQLi -&gt; <b>Prepared Stmt</b>; XSS -&gt; <b>Encoding+CSP</b>; CSRF -&gt; <b>Token</b></td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="grid2">
  <div class="box box-navy" style="margin-bottom:0">
    <h3>12.2 Official BPSC TRE / STET Syllabus Alignment</h3>
    <ul class="pts">
      <li><b>[SYLLABUS — Verified TRE &amp; STET]:</b> Internet vs WWW, Client-Server, HTML5 tables/forms/semantics, CSS3 selectors &amp; Box Model, JS operators/loops/events/validation, DOM manipulation, XML/DTD/JSON, PHP `$_GET/$_POST` &amp; MySQL, Sessions/Cookies, REST/SOAP &amp; HTTPS/SQLi/XSS security (M01–M11).</li>
      <li><b>Zero Skipped Subtopics:</b> Every item across Modules 1–12 of the curriculum JSON is explicitly covered with executable syntax &amp; verification.</li>
    </ul>
  </div>
  <div class="box box-amber" style="margin-bottom:0">
    <h3>12.3 Top 5 Web Exam Traps to Avoid</h3>
    <ul class="pts">
      <li><b>Trap 1 (`margin` in Box Width):</b> Margins add outer spacing — border-box width stops at Border!</li>
      <li><b>Trap 2 (`==` vs `===` &amp; `Boolean([])`):</b> Empty `[]` and `'false'` are TRUTHY; `0`, `''`, `null`, `undefined`, `NaN` are falsy!</li>
      <li><b>Trap 3 (`401` vs `403`):</b> `401` = Unauthenticated (missing login); `403` = Forbidden (logged in, denied)!</li>
      <li><b>Trap 4 (`JSON` single quotes):</b> `{{'a': 1}}` throws `SyntaxError` in `JSON.parse()` — must use `"a"`.</li>
      <li><b>Trap 5 (Client-only validation):</b> HTML `required` &amp; JS checks are bypassable — validate on Server + use PDO!</li>
    </ul>
  </div>
</div>"""
    jobs.append(("12. Master Matrix & Exam Traps", "CH12_Master", {
        "out_pdf": os.path.join(TEMP_DIR, "ch12.pdf"), "module_label": "MODULE 12 • EXAM PREP — MASTER MATRICES",
        "doc_title": "Chapter 12: Master Web Tech Matrix, Differences & Exam Traps",
        "subtitle": "HTML5, CSS3 Box/Specificity, JS Coercion, HTTP Codes, XML/JSON, PHP/Sessions & Security Summary",
        "header_short": "BPSC TRE 4.0  |  Web Technologies  |  CH 12: Master Web Matrix",
        "pill": "HIGH-YIELD REVISION", "ch_tag": "CH 12", "ch_prio": "MIMP", "body_html": ch12_html,
    }))

    # ── CH 13: 30 Solved Output, Code, CSS-Box & HTTP Drills ──────────────────
    cards13 = []
    curr_mod = ""
    grp_names = {
        "M04 CSS Box": "Group A: CSS3 Box Model, Specificity & HTML5 Semantic Drills (Q1–Q8)",
        "M05 JS Coercion": "Group B: JavaScript Coercion, Scope, Hoisting & Array Outputs (Q9–Q14)",
        "M06 DOM Select": "Group C: DOM Selection, Event Bubbling, XML Well-Formedness & JSON (Q15–Q20)",
        "M02 HTTP": "Group D: HTTP Methods/Codes, PHP, Cookies/Sessions, REST & Security (Q21–Q30)",
    }
    for num, mod_tag, prio, prompt, sol in drills:
        bar_key = mod_tag if mod_tag in grp_names else ""
        if bar_key and bar_key != curr_mod:
            curr_mod = bar_key
            cards13.append(f"<div class='grp-bar'>{html.escape(grp_names[bar_key])}</div>")
        cards13.append(
            f"<div class='num-card'>"
            f"<div style='margin-bottom:1.2px'><strong>Drill {num}.</strong> {pb(prio)} "
            f"<span style='font-size:6.6pt;color:#6D28D9;font-weight:700'>[{html.escape(mod_tag)}]</span><br>"
            f"<b>Problem:</b> {html.escape(prompt)}</div>"
            f"<div style='color:#0F294A'><b>Solution:</b> {html.escape(sol)}</div></div>"
        )
    ch13_html = f"<div class='num-2col'>{''.join(cards13)}</div>"
    jobs.append(("13. 30 Solved Output & Code Drills", "CH13_Drills", {
        "out_pdf": os.path.join(TEMP_DIR, "ch13.pdf"), "module_label": "MODULE 12 • EXAM PREP — 30 CODE DRILLS",
        "doc_title": "Chapter 13: 30 Solved Code, CSS Box Model, Specificity & Output Drills",
        "subtitle": "Step-by-step solved numerical & code traces covering HTML5, CSS, JS, DOM, XML, JSON, PHP & Security",
        "header_short": "BPSC TRE 4.0  |  Web Technologies  |  CH 13: 30 Solved Output Drills",
        "pill": "30 SOLVED DRILLS", "ch_tag": "CH 13", "ch_prio": "IMP", "body_html": ch13_html,
    }))

    # ── CH 14: Verified PYQs, Revision Checklist & Authentic Web Sources ──────
    ch14_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>14.1 Verified Previous-Year Focus Concepts (BPSC TRE / STET / MDN Standards)</h2>
    <div class="hdr-badges">{pb('PYQ')} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Source / Phase Tag</th><th>Verified High-Frequency Web Concept</th><th>Exact Exam Formula / Distinction</th><th>Priority</th></tr>
    <tr><td><b>BPSC TRE (Web Basics)</b></td><td>HTML Tables (`colspan`/`rowspan`), Form `GET` vs `POST`, Semantic HTML5</td><td>`colspan` merges cols horizontally; `rowspan` rows vertically; radio buttons share `name`</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE (Markup/Data)</b></td><td>HTML vs XML (`Well-Formed` vs `Valid`) &amp; JSON syntax rules</td><td>XML = custom tags, 1 root, DTD/XSD; HTML = predefined display; JSON uses double quotes</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC STET (App Dev)</b></td><td>CSS Specificity (`#id &gt; .cls &gt; tag`), JS `===` vs `==`, DOM Bubbling</td><td>Inline `(1000)` &gt; ID `(100)` &gt; Class `(10)`; `===` compares type + value; Bubble default up</td><td>{pcluster()}</td></tr>
    <tr><td><b>Web Security &amp; State</b></td><td>Cookies vs Sessions, HTTPS TLS, SQL Injection &amp; XSS Prevention</td><td>Sessions keep secrets on server; Prepared Statements block SQLi; Output Encoding + CSP block XSS</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Zero-Fabrication Notice:</b> Verified TRE/STET thematic priorities match `Master_Syllabus.pdf` &amp; `BPSC_TRE_4.0_Strategy.pdf`. All HTTP/HTML/CSS/JS specs align strictly with MDN, WHATWG &amp; W3C. Full-length Mock &amp; Chapter questions labeled `[Practice]` are original syllabus-complete drills.</div>
</div>

<div class="grid2">
  <div class="box box-green" style="margin-bottom:0">
    <h3>14.2 Last-Minute 10-Point Revision Checklist</h3>
    <ol class="pts">
      <li>Internet = physical TCP/IP network; WWW = hypertext app over HTTP(S).</li>
      <li><b>HTTP:</b> `GET` (Safe+Idemp) | `POST` (Unsafe+Non-Idemp) | `PUT/DELETE` (Idemp).</li>
      <li><b>HTML5:</b> `&lt;!DOCTYPE html&gt;`, `&lt;header/nav/main/article/footer&gt;`, `&lt;dl/dt/dd&gt;`.</li>
      <li><b>CSS Box (`content-box`):</b> `W = w + 2*pad + 2*bdr` (`border-box` fixes total).</li>
      <li><b>JS:</b> `var` fn-scoped, `let/const` block-scoped; `slice` copies, `splice` mutates.</li>
      <li><b>DOM:</b> `getElementById`, `querySelectorAll` (static), Capture -&gt; Target -&gt; Bubble.</li>
      <li><b>XML/JSON:</b> XSD is typed XML; JSON forbids comments, `'single'`, &amp; `undefined`.</li>
      <li><b>PHP:</b> `$var`, `.` joins strings, `include` warns vs `require` fatal, PDO prepared.</li>
      <li><b>State:</b> `HttpOnly + Secure + SameSite` cookies; `localStorage` vs tab `sessionStorage`.</li>
      <li><b>Security:</b> SQLi -&gt; Prepared Stmt; XSS -&gt; Encode + CSP; CSRF -&gt; Token + SameSite.</li>
    </ol>
  </div>
  <div class="box box-blue" style="margin-bottom:0">
    <h3>14.3 Authoritative Technical &amp; Academic References</h3>
    <ul class="pts">
      <li><b>MDN Web Docs (HTTP, HTML, CSS, JS, DOM, Security):</b> developer.mozilla.org</li>
      <li><b>WHATWG HTML Living Standard:</b> html.spec.whatwg.org</li>
      <li><b>W3C Specifications (CSS, XML, XSD, WCAG):</b> w3.org</li>
      <li><b>W3Schools (HTML/CSS/JS/PHP/XML Quick Syntax):</b> w3schools.com</li>
      <li><b>GeeksforGeeks Web Technology Notes:</b> geeksforgeeks.org/web-technology</li>
      <li><b>Programiz JavaScript &amp; JSON Guides:</b> programiz.com/javascript</li>
      <li><b>TutorialsPoint Web Services / PHP / Security:</b> tutorialspoint.com</li>
      <li><b>Official BPSC Computer Science Syllabus:</b> bpsc.bihar.gov.in</li>
    </ul>
  </div>
</div>"""
    jobs.append(("14. Verified PYQs & References", "CH14_PYQ_Refs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch14.pdf"), "module_label": "MODULE 12 • EXAM PREP — PYQ & REFERENCES",
        "doc_title": "Chapter 14: Verified PYQ Focus, Last-Minute Checklist & References",
        "subtitle": "BPSC TRE/STET Syllabus Map, 10-Point Exam Checklist & MDN/W3C/WHATWG Sources",
        "header_short": "BPSC TRE 4.0  |  Web Technologies  |  CH 14: PYQs & References",
        "pill": "PYQ VERIFIED • REFS", "ch_tag": "CH 14", "ch_prio": "PYQ", "body_html": ch14_html,
    }))

    # ── CH 15: 100 Unique Topic-Wise Solved MCQs ───────────────────────────────
    sec_blocks = []
    curr_mod_tag = ""
    mod_titles = {
        "M01": "M01: Internet, WWW, Intranet/Extranet & Web Fundamentals",
        "M02": "M02: Web Architecture, DNS, URL/URI, HTTP Methods & Status Codes",
        "M03": "M03: HTML & HTML5 Elements, Forms, Tables & Semantics",
        "M04": "M04: CSS & CSS3 Selectors, Box Model, Flexbox, Grid & Media Queries",
        "M05": "M05: JavaScript Variables, Coercion, Functions, Arrays & Events",
        "M06": "M06: Document Object Model (DOM), BOM & Event Propagation",
        "M07": "M07: XML Rules, DTD/XSD, Namespaces & JSON Parsing",
        "M08": "M08: Server-Side Scripting (PHP, MySQL PDO, ASP.NET & JSP)",
        "M09": "M09: Cookies, Sessions, Web Storage & Authentication",
        "M10": "M10: Web Services, RESTful APIs & SOAP Comparison",
        "M11": "M11: Web Application Security (HTTPS/TLS, SQLi, XSS, CSRF, WAF)",
    }
    buf = []
    q_counter = 1
    for q in topic_100:
        mtag = q[1]
        if mtag != curr_mod_tag:
            if buf:
                sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div>" + _mcq_cards(buf, q_counter - len(buf), True))
                buf = []
            curr_mod_tag = mtag
        buf.append(q)
        q_counter += 1
    if buf:
        sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div>" + _mcq_cards(buf, q_counter - len(buf), True))
    ch15_html = (
        "<style>.mcq-card{padding:3.0px 5.8px;margin-bottom:2.8px;font-size:7.35pt;line-height:1.18}.mcq-ans{font-size:7.1pt}</style>"
        f"<div class='mcq-2col'>{''.join(sec_blocks)}</div>"
    )
    jobs.append(("15. 100 Topic-Wise MCQs", "CH15_MCQs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch15.pdf"), "module_label": "MODULE 12 • EXAM PREP — 100 TOPIC MCQS",
        "doc_title": "Chapter 15: 100 Topic-Wise Solved MCQs (40% Easy · 40% Mod · 20% Hard)",
        "subtitle": "100 Solved Conceptual, Tag, CSS-Box & JavaScript Output MCQs across Modules 01–11",
        "header_short": "BPSC TRE 4.0  |  Web Technologies  |  CH 15: 100 Topic MCQs",
        "pill": "100 SOLVED MCQS", "ch_tag": "CH 15", "ch_prio": "MIMP", "body_html": ch15_html,
    }))

    # ── CH 16: 2 Full-Length Mock Tests (50 Qs each = 100 Exam MCQs) ───────────
    def _mock_page(mock_items: list[tuple], title: str) -> str:
        cards = _mcq_cards(mock_items, start_q=1, show_expl=False)
        ans_cells = []
        for idx, q in enumerate(mock_items, 1):
            ans_i = q[7]
            ans_txt = str(q[6][ans_i]).replace("`", "")
            if len(ans_txt) > 26:
                ans_txt = ans_txt[:26].rsplit(" ", 1)[0] + "..."
            ans_cells.append(f"<div class='ans-cell'>Q{idx}: {LETTERS[ans_i]} ({html.escape(ans_txt)})</div>")
        return (
            f"<div class='grp-bar'>{html.escape(title)}</div>"
            f"<div class='mcq-2col'>{cards}</div>"
            f"<div class='grp-bar' style='margin-top:6px'>Answer Key — {html.escape(title)}</div>"
            f"<div class='ans-grid'>{''.join(ans_cells)}</div>"
        )

    ch16_html = (
        _mock_page(mock1_50, "Mock Test 01 (50 Exam-Level Questions — Full Web Syllabus)")
        + "<div style='page-break-before:always'></div>"
        + _mock_page(mock2_50, "Mock Test 02 (50 Exam-Level Questions — Full Web Syllabus)")
    )
    jobs.append(("16. 2 Full Mock Tests (100 Qs)", "CH16_Mocks", {
        "out_pdf": os.path.join(TEMP_DIR, "ch16.pdf"), "module_label": "MODULE 12 • EXAM PREP — 2 MOCK TESTS",
        "doc_title": "Chapter 16: 2 Full-Length BPSC TRE 4.0 Mock Tests (100 Qs + Keys)",
        "subtitle": "Two 50-Question Simulated Full-Syllabus Papers + Verified 5-Column Answer Keys",
        "header_short": "BPSC TRE 4.0  |  Web Technologies  |  CH 16: Mock Tests & Keys",
        "pill": "2 x 50 MOCK TESTS", "ch_tag": "CH 16", "ch_prio": "MIMP", "body_html": ch16_html,
    }))
    return jobs


def _build_cheat_pdf(out_cheat_pdf: str) -> None:
    """Render strictly 2 full A4 pages Rapid Revision Cheat Sheet covering M01-M12 + SVGs + Top MCQs."""
    cheat_css_override = """
    <style>
      body { font-size: 7.2pt; line-height: 1.15; }
      .banner { padding: 5px 10px; margin-bottom: 3.5px; }
      .banner h1 { font-size: 12.6pt; }
      .banner p { font-size: 7.1pt; }
      .sec-card { padding: 3px 5.8px; margin-bottom: 3px; }
      .sec-hdr h2 { font-size: 8.5pt; }
      table { font-size: 6.6pt; margin: 1.5px 0; }
      th, td { padding: 1.4px 3px; }
      ul.pts { margin: 1px 0 1.4px 12px; }
      ul.pts li { margin-bottom: 0.7px; }
      .grid2 { gap: 4px; margin-bottom: 3px; }
      .box { padding: 3px 5px; margin-bottom: 2.5px; }
      .box h3 { font-size: 7.8pt; margin-bottom: 1px; }
      .svg-box { padding: 1.2px; margin: 1.4px 0; }
      pre.code-blk { font-size: 6.8pt; padding: 2px 5px; margin: 1px 0; line-height: 1.14; }
      .mcq-card { padding: 2.2px 4.8px; margin-bottom: 2.3px; font-size: 6.55pt; line-height: 1.13; }
      .mcq-ans { font-size: 6.4pt; }
    </style>"""

    p1_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M01 &amp; M02: Internet, WWW, 3-Tier &amp; HTTP</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>Internet vs WWW:</b> Physical TCP/IP network vs HTTP/HTML app (Tim Berners-Lee). <b>Intranet</b> (staff) vs <b>Extranet</b> (partners).</li>
      <li><b>Static vs Dynamic:</b> Fixed HTML files vs PHP/Node/JSP + DB. <b>URL</b> + URN &sub; <b>URI</b> (`#frag` is client-only!).</li>
      <li><b>HTTP:</b> `GET` (Safe+Idemp) · `POST` (Neither) · `PUT/DELETE` (Idemp). Codes: `200/201/204`, `301/302/304`, `400/401/403/404`, `500/503`.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M03: Essential HTML5 Tags &amp; Attributes</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>Structure:</b> `&lt;!DOCTYPE html&gt;`; Block (`div,p,h1,table`) vs Inline (`span,a,strong,img`). Lists: `ol`, `ul`, `dl/dt/dd`.</li>
      <li><b>Tables/Forms:</b> `colspan` (horiz) / `rowspan` (vert). Radio buttons share `name`; file needs `enctype="multipart/form-data"`.</li>
      <li><b>HTML5 Semantics:</b> `&lt;header&gt;, &lt;nav&gt;, &lt;main&gt;, &lt;section&gt;, &lt;article&gt;, &lt;footer&gt;`, `&lt;video controls&gt;`, `&lt;iframe&gt;`, `&amp;lt; &amp;amp; &amp;nbsp;`.</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M04: CSS3 Box Model, Selectors, Specificity, Flexbox &amp; Grid</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_css_box_model()}</div>
  <ul class="pts">
    <li><b>Selectors:</b> `*` (0) · `div p` (desc) · `div&gt;p` (child) · `h2+p` (adj) · `input[type=email]` · `:hover` (pseudo-class) · `::before` (pseudo-elem).</li>
    <li><b>Layout:</b> `display:none` (collapses space) vs `visibility:hidden` (keeps space). <b>Flexbox (1D):</b> `justify-content`/`align-items`. <b>Grid (2D):</b> `repeat(3,1fr)`. <b>Units:</b> `em` (parent), `rem` (root), `vw/vh`, `@media`.</li>
  </ul>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>M05 &amp; M06: JavaScript Syntax, Output Traps &amp; DOM Tree / Events</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_dom_and_events()}</div>
  <div class="grid2" style="margin-bottom:0">
    {codeblk("console.log('5'+2, '5'-2, 5=='5', 5==='5'); // '52' 3 true false\n[1,2,3].map(x=>x*2).filter(x=>x>2); // [4, 6]\nlet x=[10,20,30]; x.splice(1,1,99); // mutates -> [10,99,30]")}
    <ul class="pts" style="margin-bottom:0">
      <li><b>`var` vs `let/const`:</b> `var` fn-scoped hoisted `undefined`; `let/const` block-scoped (TDZ). <b>8 Falsy:</b> `false,0,-0,0n,'',null,undefined,NaN`.</li>
      <li><b>DOM API:</b> `getElementById`, `getElementsByClassName` (live), `querySelectorAll` (static `.forEach`), `createElement/appendChild/remove`, `textContent` (XSS-safe!) vs `innerHTML`.</li>
    </ul>
  </div>
</div>"""

    p2_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M07: XML (DTD/XSD) &amp; JSON Syntax</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>XML vs HTML:</b> Data storage/transport (custom strict closed case-sensitive tags, 1 root) vs display markup.</li>
      <li><b>Well-Formed vs Valid:</b> Valid = Well-Formed + DTD (`? * +`) or <b>XSD</b> (XML Schema with `xs:integer` + namespaces `xmlns`).</li>
      <li><b>JSON:</b> Double quotes ONLY, no trailing comma/`undefined`/comments! `JSON.parse(str)` -&gt; Obj; `JSON.stringify(obj)` -&gt; Str.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M08 &amp; M09: PHP, Sessions &amp; Storage</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>PHP/Backend:</b> `$var`, `.` joins strings, `"$v"` interpolates (`'$v'` literal), `include` warns vs `require` fatal. `$_GET`/`$_POST` + <b>PDO Prepared Stmt</b>.</li>
      <li><b>Cookies vs Sessions:</b> Client (`~4KB`, auto-sent; flags: `HttpOnly`, `Secure`, `SameSite`) vs Server (`PHPSESSID`, `session_start()`).</li>
      <li><b>Web Storage (~5–10MB, NOT auto-sent):</b> `localStorage` (persists) vs `sessionStorage` (tab close). AuthN (401) vs AuthZ (403); `bcrypt`/`Argon2` + MFA.</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M10 &amp; M11: REST vs SOAP APIs &amp; Web Security Controls</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_rest_soap_security()}</div>
  <table>
    <tr><th>Contrast Pair</th><th>Left Side Key Features</th><th>Right Side Key Features</th><th>Priority</th></tr>
    <tr><td><b>REST vs SOAP</b></td><td>Architectural style, JSON/XML, stateless HTTP, cacheable GET</td><td>Strict W3C XML Envelope protocol + WSDL + WS-Security</td><td>{pcluster()}</td></tr>
    <tr><td><b>Client vs Server Script</b></td><td>Browser JS/DOM; source visible; fast UX validation</td><td>PHP/Node/JSP/ASP.NET on server; hidden source; DB &amp; auth</td><td>{pcluster()}</td></tr>
    <tr><td><b>XSS vs SQLi vs CSRF</b></td><td><b>XSS:</b> JS injection (`textContent`/encode + CSP) · <b>SQLi:</b> Prepared Stmts</td><td><b>CSRF:</b> Forged cookie action (Anti-CSRF token + `SameSite`) + WAF/TLS</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>Top 6 High-Yield Output &amp; Concept Exam MCQs (Quick Self-Test)</h2>{pb('PYQ')}</div>
  <div class="mcq-2col">
    <div class="mcq-card"><b>Q1.</b> {pb('MIMP')} {srcbadge('CSS Output')} Element has `width:100px; padding:10px; border:5px solid; margin:20px;` (`content-box`). Border-box width?<br>A) 100px &nbsp; <b>B) 130px (`100+20+10`)</b> &nbsp; C) 170px &nbsp; D) 120px<div class="mcq-ans">[OK] B) Margins stay outside border; `100 + 2*10 + 2*5 = 130px`.</div></div>
    <div class="mcq-card"><b>Q2.</b> {pb('MIMP')} {srcbadge('JS Output')} Output of `console.log(1 + '2' + 3, 5 === '5', Boolean('false'));`?<br><b>A) `'123' false true`</b> &nbsp; B) `6 true false` &nbsp; C) `'6' false false` &nbsp; D) `123 true true`<div class="mcq-ans">[OK] A) Left-to-right `+` stringifies `'123'`; strict `===` false; non-empty string `'false'` truthy!</div></div>
    <div class="mcq-card"><b>Q3.</b> {pb('MIMP')} {srcbadge('BPSC TRE')} Specificity order from HIGHEST to LOWEST?<br>A) `.cls &gt; #id &gt; p` &nbsp; <b>B) `style="" &gt; #id &gt; .cls &gt; tag`</b> &nbsp; C) `* &gt; #id` &nbsp; D) All equal<div class="mcq-ans">[OK] B) Inline `(1000) &gt; ID (100) &gt; Class/Attr (10) &gt; Element (1)`.</div></div>
    <div class="mcq-card"><b>Q4.</b> {pb('MIMP')} {srcbadge('MDN HTTP')} Which HTTP verbs are Idempotent vs `POST` AND what are `401` vs `403`?<br><b>A) GET/PUT/DELETE Idemp; 401 AuthN, 403 AuthZ</b> &nbsp; B) POST Idemp &nbsp; C) 401=404 &nbsp; D) PUT=POST<div class="mcq-ans">[OK] A) Repeating GET/PUT/DELETE leaves same server state; 401 = login needed, 403 = forbidden.</div></div>
    <div class="mcq-card"><b>Q5.</b> {pb('MIMP')} {srcbadge('Security')} Primary coding defenses for SQL Injection vs XSS vs CSRF respectively?<br><b>A) Prepared Stmts · Output Encode/CSP · Anti-CSRF Token</b> &nbsp; B) JS `alert()` only &nbsp; C) CSS `none` &nbsp; D) Plain HTTP<div class="mcq-ans">[OK] A) Parameterize SQL, encode DOM output (`textContent`/CSP), verify CSRF tokens + `SameSite`.</div></div>
    <div class="mcq-card"><b>Q6.</b> {pb('MIMP')} {srcbadge('BPSC TRE')} Difference between Well-Formed XML vs Valid XML &amp; HTML `colspan`/`rowspan`?<br><b>A) Valid = Well-Formed + DTD/XSD; colspan=cols, rowspan=rows</b> &nbsp; B) JSON=XML &nbsp; C) DTD uses JSON &nbsp; D) None<div class="mcq-ans">[OK] A) XSD adds strong typing to well-formed XML; `colspan`/`rowspan` merge table cells.</div></div>
  </div>
</div>"""

    c_p1 = os.path.join(TEMP_DIR, "cheat_p1.pdf")
    c_p2 = os.path.join(TEMP_DIR, "cheat_p2.pdf")
    hdr = "BPSC TRE 4.0  |  Web Technologies — Rapid Revision Cheat Book"
    render_batch([
        {
            "out_pdf": c_p1, "module_label": "RAPID REVISION CHEAT BOOK • PART 1 (M01–M06)",
            "doc_title": "Web Technologies — 2-Page Master Cheat Sheet",
            "subtitle": "Internet/HTTP, HTML5 Forms/Tables, CSS3 Box Model SVG, JavaScript Coercion & DOM Events SVG",
            "pill": "PAGE 1 OF 2 • QUICK REV", "ch_tag": "CH 01", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p1_html,
        },
        {
            "out_pdf": c_p2, "module_label": "RAPID REVISION CHEAT BOOK • PART 2 (M07–M12 & PYQs)",
            "doc_title": "XML/JSON, PHP/Sessions, REST vs SOAP, Web Security & Top MCQs",
            "subtitle": "DTD/XSD, Cookies vs Sessions vs localStorage, XSS/SQLi/CSRF SVG & High-Yield Output Checks",
            "pill": "PAGE 2 OF 2 • QUICK REV", "ch_tag": "CH 02", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p2_html,
        },
    ], max_workers=2)

    merged = pymupdf.open()
    for path in (c_p1, c_p2):
        with pymupdf.open(path) as d:
            assert len(d) == 1, f"Cheat page {path} overflowed to {len(d)} pages!"
            merged.insert_pdf(d)

    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    for pi, pg in enumerate(merged, 1):
        r = pg.rect
        if pi > 1:
            sh = pg.new_shape()
            sh.draw_rect(pymupdf.Rect(30.0, 2.0, 424.0, 25.0))
            sh.finish(fill=(1.0, 1.0, 1.0), color=None)
            sh.commit(overlay=True)
            pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
            tw_h = pymupdf.TextWriter(r)
            tw_h.append((32, 19.5), hdr[:85], font=f_reg, fontsize=7.6)
            tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
        _stamp_top_right(pg, f_bld, f"CH 0{pi}", "MIMP")
        sh_bot = pg.new_shape()
        sh_bot.draw_rect(pymupdf.Rect(420.0, r.height - 25.0, r.width - 28.0, r.height - 4.0))
        sh_bot.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_bot.commit(overlay=True)
        p_str = f"Page {pi} of 2"
        pw = f_bld.text_length(p_str, fontsize=7.8)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
        tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.set_toc([
        [1, "Part 1: Internet, HTTP, HTML5, CSS3 Box Model, JS & DOM", 1],
        [1, "Part 2: XML/JSON, PHP, Sessions, REST/SOAP, Security & MCQs", 2],
    ])
    tmp_c = out_cheat_pdf + ".tmp.pdf"
    merged.save(tmp_c, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_c, out_cheat_pdf)


def main() -> None:
    os.makedirs(WEB_DIR, exist_ok=True)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_web_module_jobs()
    prep_jobs = _exam_prep_jobs()
    all_specs = mod_jobs + prep_jobs
    render_res = render_batch([j[2] for j in all_specs], max_workers=4)

    part_pages: list[tuple[str, str, str, int, int]] = []
    merged_body = pymupdf.open()
    merged_body.new_page()  # Reserve index 0 for Page-1 Clickable Portal
    for (toc_title, key, spec_dict), (pdf_path, npg) in zip(all_specs, render_res):
        if key.startswith("M") and int(key[1:3]) <= 11 and npg != 1:
            raise RuntimeError(f"Module {key} rendered to {npg} pages instead of 1 page!")
        start_page_1based = 1 + len(merged_body)
        with pymupdf.open(pdf_path) as d:
            merged_body.insert_pdf(d)
        part_pages.append((toc_title, key, spec_dict["out_pdf"], start_page_1based, npg))

    body_tmp = os.path.join(TEMP_DIR, "web_body_tmp.pdf")
    merged_body.save(body_tmp, garbage=4, deflate=True)
    merged_body.close()

    total_pages = 1 + sum(x[4] for x in part_pages)
    bdoc = pymupdf.open(body_tmp)

    def b_y(p_final: int, *needles: str, fallback: float = 0.0) -> float:
        return _find_y(bdoc, p_final, *needles, fallback=fallback)

    p_map = {x[1]: x[3] for x in part_pages}

    left_mods = [
        TocModule("01. Intro to Internet & Web", "1p", [
            TocLink("Internet vs WWW, Intranet & Extranet", p_map["M01_Intro"], 0.0),
            TocLink("Static vs Dynamic, Browsers & Portals", p_map["M01_Intro"], b_y(p_map["M01_Intro"], "1.2 static"), True),
        ], "left"),
        TocModule("02. Web Arch & HTTP", "1p", [
            TocLink("2/3-Tier Arch, URL/URI, DNS & Caching", p_map["M02_Arch"], 0.0),
            TocLink("HTTP Verbs (GET/POST/PUT/DEL) & Codes", p_map["M02_Arch"], b_y(p_map["M02_Arch"], "2.2 http"), True),
        ], "left"),
        TocModule("03. HTML & HTML5 Markup", "1p", [
            TocLink("Structure, Block/Inline, Lists & Entities", p_map["M03_HTML"], 0.0),
            TocLink("Tables (colspan/rowspan) & HTML5 Forms", p_map["M03_HTML"], b_y(p_map["M03_HTML"], "3.2 html5"), True),
        ], "left"),
        TocModule("04. CSS & CSS3 Styling", "1p", [
            TocLink("Selectors, Specificity & Box Model", p_map["M04_CSS"], 0.0),
            TocLink("Position, Flexbox, Grid & Media Queries", p_map["M04_CSS"], b_y(p_map["M04_CSS"], "4.2 layout"), True),
        ], "left"),
        TocModule("05. JavaScript Programming", "1p", [
            TocLink("var/let/const, == vs ===, Types & Scope", p_map["M05_JS"], 0.0),
            TocLink("Arrays, Arrow Fn, Events & Validation", p_map["M05_JS"], b_y(p_map["M05_JS"], "5.2 functions"), True),
        ], "left"),
        TocModule("06. Document Object Model (DOM)", "1p", [
            TocLink("DOM Tree, Selectors & NodeList vs HTMLColl", p_map["M06_DOM"], 0.0),
            TocLink("Manipulation, Bubbling/Capturing & BOM", p_map["M06_DOM"], b_y(p_map["M06_DOM"], "6.2 modifying"), True),
        ], "left"),
        TocModule("07. XML & JSON Formats", "1p", [
            TocLink("XML Well-Formed/Valid, DTD, XSD & Namespaces", p_map["M07_XML_JSON"], 0.0),
            TocLink("JSON Syntax, parse/stringify & vs XML", p_map["M07_XML_JSON"], b_y(p_map["M07_XML_JSON"], "7.2 json"), True),
        ], "left"),
    ]
    right_mods = [
        TocModule("08. Server-Side Web Tech", "1p", [
            TocLink("Client vs Server & PHP Fundamentals", p_map["M08_Server"], 0.0),
            TocLink("$_GET/$_POST, MySQL PDO, ASP.NET & JSP", p_map["M08_Server"], b_y(p_map["M08_Server"], "8.2 php"), True),
        ], "right"),
        TocModule("09. Cookies, Sessions & Auth", "1p", [
            TocLink("Cookies, Sessions, localStorage/sessionStorage", p_map["M09_Sessions"], 0.0),
            TocLink("AuthN vs AuthZ, MFA, Passwords & Hijacking", p_map["M09_Sessions"], b_y(p_map["M09_Sessions"], "9.2 authentication"), True),
        ], "right"),
        TocModule("10. Web Services & APIs", "1p", [
            TocLink("REST Architecture, Verbs & JSON Payloads", p_map["M10_APIs"], 0.0),
            TocLink("SOAP Envelope/WSDL & REST vs SOAP", p_map["M10_APIs"], b_y(p_map["M10_APIs"], "10.2 soap"), True),
        ], "right"),
        TocModule("11. Web Application Security", "1p", [
            TocLink("HTTPS/TLS, SQLi, XSS, CSRF & Session Hijack", p_map["M11_Security"], 0.0),
            TocLink("Validation, Output Encoding, WAF & Headers", p_map["M11_Security"], b_y(p_map["M11_Security"], "11.2 defense"), True),
        ], "right"),
        TocModule("12. Exam Prep & 200-MCQ Suite", f"{total_pages - p_map['CH12_Master'] + 1}p", [
            TocLink("CH 12: Master Web Matrix & Exam Traps", p_map["CH12_Master"], 0.0),
            TocLink("CH 13: 30 Solved Output & Box Drills", p_map["CH13_Drills"], 0.0),
            TocLink("CH 14: Verified PYQs, Checklist & Refs", p_map["CH14_PYQ_Refs"], 0.0),
            TocLink("CH 15: 100 Topic-Wise Solved MCQs", p_map["CH15_MCQs"], 0.0),
            TocLink("CH 16: 2 Full Mock Tests (100 Qs + Keys)", p_map["CH16_Mocks"], 0.0),
        ], "right"),
    ]

    spec = TocSpec(
        subject_tag="SUBJECT PRIORITY #13  •  WEB TECHNOLOGIES",
        priority_label="TIER 3 • 2/80 Qs TRE & ~5M STET",
        doc_title="BPSC TRE 4.0 — Web Technologies Complete Study Material",
        subtitle="HTML5, CSS3 Box Model & Flexbox/Grid, JavaScript, DOM, XML/JSON, PHP/MySQL, REST/SOAP & Security",
        summary_title="VERIFIED SYLLABUS SCOPE & COMPLETE EXAM ROADMAP",
        summary_body=(
            "Covers all 12 Web Technologies modules: 3-Tier HTTP/S & Status Codes, HTML5 Forms/Tables, CSS Specificity "
            "& Box Model, JS Outputs & Validation, DOM Bubbling, XML DTD/XSD & JSON, PHP $_GET/$_POST & Sessions, "
            "REST vs SOAP, XSS/SQLi/CSRF Defenses, plus 30 Solved Drills & 200 Unique MCQs."
        ),
        footer_subject="Web Technologies",
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=7.15,
        compact=False,
    )

    toc_pdf = os.path.join(TEMP_DIR, "web_portal_toc.pdf")
    build_portal_toc_pdf(spec, total_pages=total_pages, out_toc_pdf=toc_pdf, top_right_tag="CH 01 • MIMP")

    bookmarks: list[list] = [[1, "Syllabus Portal & Clickable Navigation", 1]]
    for title, key, _, p_start, _ in part_pages:
        bookmarks.append([1, title, p_start])
    for mod in left_mods + right_mods:
        for lk in mod.links:
            if lk.is_subtopic:
                bookmarks.append([2, lk.label, lk.page_1based])

    bdoc.close()

    out_notes = os.path.join(WEB_DIR, "Web_Notes.pdf")
    stats = splice_portal_and_bookmarks(body_tmp, toc_pdf, bookmarks, out_pdf=out_notes)

    out_cheat = os.path.join(WEB_DIR, "Web_Cheat.pdf")
    _build_cheat_pdf(out_cheat)

    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print(f"DONE Web_Notes -> {out_notes}: {stats}")
    with pymupdf.open(out_cheat) as cd:
        print(f"DONE Web_Cheat -> {out_cheat}: pages={len(cd)}, toc={len(cd.get_toc())}")


if __name__ == "__main__":
    main()
