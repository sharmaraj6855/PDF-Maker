"""
Module Builders (Modules 01 to 11) for BPSC TRE 4.0 Web Technologies.
Strictly engineered to fit 1 full crisp A4 page per module without overflowing into sparse pages.
Covers 100% of Modules 1-11 in the syllabus JSON + verified BPSC TRE / STET topics.
"""
from __future__ import annotations

import os
from web_notes_engine import (
    TEMP_DIR,
    codeblk,
    pbadge as pb,
    pcluster,
    syn_badge as sb,
)
from web_svgs import (
    svg_css_box_model,
    svg_dom_and_events,
    svg_rest_soap_security,
    svg_web_arch_and_http,
)


def build_web_module_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # ── MODULE 01: Introduction to Internet & Web Technologies (1 Page) ────────
    m01_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.1 Internet Evolution, WWW, Internet vs WWW &amp; Network Scopes</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Internet vs. World Wide Web (WWW):</b> The <b>Internet</b> (born from ARPANET 1969 -&gt; TCP/IP 1983) is the global physical network of interconnected routers/cables carrying email, FTP, VoIP, and web packets. The <b>WWW</b> (invented by <b>Tim Berners-Lee</b> at CERN, 1989–1991) is the hypertext document/application system running <i>on top</i> of the Internet via URL, HTTP, and HTML.</div>
  <table>
    <tr><th>Scope / Concept</th><th>Access Audience &amp; Core Purpose</th><th>Real-Life Example</th><th>Priority</th></tr>
    <tr><td><b>Internet</b></td><td>Public global TCP/IP network open to everyone worldwide</td><td>Public websites, Gmail, YouTube</td><td>{pcluster()}</td></tr>
    <tr><td><b>Intranet</b></td><td>Private internal web network restricted ONLY to organization staff</td><td>Company HR leave portal / campus LAN ERP</td><td>{pcluster()}</td></tr>
    <tr><td><b>Extranet</b></td><td>Part of Intranet securely opened to trusted external partners/suppliers</td><td>University alumni job board / B2B vendor login</td><td>{pcluster()}</td></tr>
    <tr><td><b>Web Portal</b></td><td>Single unified gateway aggregating personalized services, mail &amp; forms</td><td>India.gov.in, SWAYAM, university portal</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.2 Static vs Dynamic Websites, Browsers, Search Engines &amp; Web Servers</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Static Website vs. Dynamic Web Application</h3>
      <ul class="pts">
        <li><b>Static:</b> Pre-written fixed HTML/CSS files served identically to every user; ultra-fast, zero server DB needed (portfolios, docs).</li>
        <li><b>Dynamic:</b> Server runs PHP/Node/JSP + MySQL to build custom HTML per user/login in real time (IRCTC, Amazon cart, Banking).</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Core Components &amp; Internet Pros/Limits</h3>
      <ul class="pts">
        <li><b>Web Browser:</b> Client rendering engine (Blink/Gecko) + JS engine (V8) requesting pages (Chrome, Firefox, Safari).</li>
        <li><b>Search Engine:</b> <b>Crawls</b> links -&gt; builds inverted <b>Index</b> -&gt; <b>Ranks</b> results.</li>
        <li><b>Web Server:</b> Listens on ports 80/443 (Apache, Nginx, IIS) answering clients.</li>
        <li><b>Pros/Limits:</b> 24x7 global access &amp; automation vs cyber threats, overload, divide.</li>
      </ul>
    </div>
  </div>
  <div class="ex-box"><b>Client-Server Recap:</b> Browser = Active Client (initiates request); Server = Passive Listener on TCP Port `80` (HTTP) / `443` (HTTPS) returning HTML/CSS/JS/JSON assets!</div>
</div>"""
    jobs.append(("01. Intro to Internet & Web Tech", "M01_Intro", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"), "module_label": "MODULE 01 • INTERNET & WEB FUNDAMENTALS",
        "doc_title": "Module 01: Internet, WWW, Intranet/Extranet & Web Fundamentals",
        "subtitle": "Internet vs WWW, Static vs Dynamic Sites, Browsers, Search Engines, Web Servers & Portals",
        "pill": "FOUNDATION • TRE BASICS", "ch_tag": "CH 01", "ch_prio": "MIMP", "body_html": m01_html,
    }))

    # ── MODULE 02: Web Architecture & Internet Fundamentals (1 Page) ───────────
    m02_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.1 Client-Server Tiers (2-Tier vs 3-Tier), Frontend/Backend &amp; Hosting/DNS</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_web_arch_and_http()}</div>
  <ul class="pts">
    <li><b>2-Tier vs 3-Tier Architecture:</b> <b>2-Tier</b> talks Client directly to DB (tight coupling, less secure). <b>3-Tier</b> inserts an <b>Application/Business Tier</b> (Web Server + App Server like Nginx + PHP/Node/JSP) between Frontend UI (HTML/CSS/JS) and Database Tier (MySQL), adding security, scalability &amp; Web Caching/Proxy CDN!</li>
    <li><b>URL, URI, URN, Domain, IP &amp; DNS:</b> Every <b>URL</b> (`https://site.in:443/a/b?x=1#top` -> Scheme, Host, Port, Path, Query, Fragment [client-only!]) and <b>URN</b> (`urn:isbn:0451450523`) is a <b>URI</b>. <b>DNS</b> translates domains into IP addresses (`Root -&gt; TLD .in -&gt; Authoritative NS`). <b>Web Hosting</b> (Shared, VPS, Cloud) stores site files on public-IP servers.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.2 HTTP vs HTTPS, Request-Response Cycle, Methods &amp; Status Codes</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>HTTP Method</th><th>Primary Purpose</th><th>Safe?</th><th>Idempotent?</th><th>Priority</th></tr>
    <tr><td><b>GET</b></td><td>Retrieve resource (params in URL, cacheable)</td><td>YES</td><td>YES</td><td>{pcluster()}</td></tr>
    <tr><td><b>POST</b></td><td>Submit/create new resource (payload in request body)</td><td>NO</td><td>NO</td><td>{pcluster()}</td></tr>
    <tr><td><b>PUT / DELETE</b></td><td><b>PUT:</b> Full replace/create | <b>DELETE:</b> Remove resource</td><td>NO</td><td><b>YES</b></td><td>{pcluster()}</td></tr>
  </table>
  <table>
    <tr><th>Status Family</th><th>High-Yield Codes &amp; Exact Exam Meanings (MDN Verified)</th></tr>
    <tr><td><b>2xx Success</b></td><td>`200 OK` (fetched/updated) · `201 Created` (POST created resource) · `204 No Content` (DELETE ok, empty body)</td></tr>
    <tr><td><b>3xx Redirect</b></td><td>`301 Moved Permanently` (SEO transfers to `Location`) · `302 Found` (Temporary redirect) · `304 Not Modified` (Cached)</td></tr>
    <tr><td><b>4xx Client / 5xx Server</b></td><td>`400 Bad Request` · `401 Unauthorized` (unauthenticated) · `403 Forbidden` (no permission) · `404 Not Found` · `500 Internal Server Error` · `503 Service Unavailable`</td></tr>
  </table>
</div>"""
    jobs.append(("02. Web Architecture & HTTP", "M02_Arch", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"), "module_label": "MODULE 02 • WEB ARCHITECTURE & HTTP",
        "doc_title": "Module 02: Web Architecture, DNS, URL/URI, HTTP Methods & Codes",
        "subtitle": "2-Tier vs 3-Tier, TCP/TLS/HTTPS, Proxy/Cache, Safe vs Idempotent & 2xx/3xx/4xx/5xx Codes",
        "pill": "CORE PROTOCOL • PYQ FOCUS", "ch_tag": "CH 02", "ch_prio": "MIMP", "body_html": m02_html,
    }))

    # ── MODULE 03: HTML & HTML5 (1 Page) ───────────────────────────────────────
    m03_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.1 HTML Document Structure, Block vs Inline, Lists, Links, Images &amp; Entities</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Core Elements, Lists &amp; Block vs Inline</h3>
      <ul class="pts">
        <li><b>HTML5 Structure:</b> `&lt;!DOCTYPE html&gt;` -&gt; `&lt;html&gt;` -&gt; `&lt;head&gt;` (`&lt;meta&gt;`, `&lt;title&gt;`) + `&lt;body&gt;`. Comments: `&lt;!-- note --&gt;`.</li>
        <li><b>Block vs Inline:</b> Block takes 100% row width (`&lt;div&gt;`, `&lt;p&gt;`, `&lt;h1&gt;–&lt;h6&gt;`, `&lt;ul&gt;`, `&lt;table&gt;`). Inline flows side-by-side (`&lt;span&gt;`, `&lt;a&gt;`, `&lt;strong&gt;`, `&lt;em&gt;`, `&lt;img&gt;`).</li>
        <li><b>3 List Types:</b> `&lt;ol type="I"&gt;` (Ordered), `&lt;ul&gt;` (Unordered), `&lt;dl&gt;&lt;dt&gt;Term&lt;/dt&gt;&lt;dd&gt;Def&lt;/dd&gt;&lt;/dl&gt;` (Description).</li>
        <li><b>Links, Media &amp; Entities:</b> `&lt;a href="..." target="_blank"&gt;`, `&lt;img src="..." alt="..."&gt;`, `&lt;iframe src="..."&gt;`, Entities: `&amp;lt;` (`&lt;`), `&amp;gt;` (`&gt;`), `&amp;amp;` (`&amp;`), `&amp;nbsp;`.</li>
      </ul>
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>HTML vs HTML5 &amp; Semantic Elements</h3>
      <ul class="pts">
        <li><b>HTML4 vs HTML5:</b> Long DOCTYPE vs short `&lt;!DOCTYPE html&gt;`; Flash plugins vs native `&lt;video controls&gt;`, `&lt;audio&gt;`, `&lt;canvas&gt;`, `localStorage`, Geolocation.</li>
        <li><b>HTML5 Semantic Layout Tags (SEO + Screen Readers):</b> `&lt;header&gt;`, `&lt;nav&gt;`, `&lt;main&gt;`, `&lt;section&gt;`, `&lt;article&gt;`, `&lt;aside&gt;`, `&lt;footer&gt;`.</li>
      </ul>
      {codeblk('<table border="1">\n  <thead><tr><th colspan="2">BPSC Marks</th></tr></thead>\n  <tbody><tr><td rowspan="2">Web</td><td>HTML</td></tr>\n         <tr><td>CSS</td></tr></tbody>\n</table>', 'Header spans 2 cols; Web cell spans 2 rows vertically.')}
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.2 HTML5 Tables, Forms &amp; Complete Form Control Examples</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('<form action="/save.php" method="POST">\n  <label for="u">User:</label>\n  <input id="u" type="text" name="user" required>\n  <input type="radio" name="g" value="M">M\n  <input type="radio" name="g" value="F">F\n  <input type="checkbox" name="ok" checked>Agree\n  <select name="city"><option>Patna</option></select>\n  <textarea rows="2" name="bio"></textarea>\n  <button type="submit">Send</button>\n</form>')}
    </div>
    <div>
      <table>
        <tr><th>Control / Input Type</th><th>Key Exam Behavior / Attributes</th></tr>
        <tr><td>`text`, `password`, `email`, `number`</td><td>Single line; `password` masks; `email` validates `@`</td></tr>
        <tr><td>`radio` vs `checkbox`</td><td><b>Same `name`</b> on radio = mutually exclusive 1 choice!</td></tr>
        <tr><td>`select` / `textarea` / `file`</td><td>Dropdown `&lt;option&gt;`; multiline notes; file needs `multipart/form-data`</td></tr>
        <tr><td>`colspan` / `rowspan`</td><td>Horizontal col merge vs Vertical row merge in `&lt;table&gt;`</td></tr>
      </table>
    </div>
  </div>
</div>"""
    jobs.append(("03. HTML & HTML5", "M03_HTML", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"), "module_label": "MODULE 03 • HTML & HTML5 MARKUP",
        "doc_title": "Module 03: HTML5 Structure, Tables, Forms, Media & Semantics",
        "subtitle": "Block vs Inline, Lists, Entities, colspan/rowspan, Form Controls, Semantic Tags & HTML vs HTML5",
        "pill": "HIGH YIELD • TAGS & FORMS", "ch_tag": "CH 03", "ch_prio": "MIMP", "body_html": m03_html,
    }))

    # ── MODULE 04: CSS & CSS3 (1 Page) ─────────────────────────────────────────
    m04_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.1 CSS Insertion, Selectors, Specificity, Cascading &amp; Box Model</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_css_box_model()}</div>
  <table>
    <tr><th>Selector Type</th><th>Example Syntax</th><th>Meaning / Weight `(a,b,c,d)`</th><th>Priority</th></tr>
    <tr><td><b>Universal / Element / `::pseudo`</b></td><td>`* {{ }}` · `p {{ }}` · `p::first-line`</td><td>Matches all (`0,0,0,0`) / Tag (`0,0,0,1`) / sub-part</td><td>{pcluster()}</td></tr>
    <tr><td><b>Class / `[attr]` / `:pseudo`</b></td><td>`.btn` · `input[type=text]` · `a:hover`</td><td>Reusable class, attribute or state (`0,0,1,0`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>ID / Inline Style</b></td><td>`#header` (`0,1,0,0`) · `style=""` (`1,0,0,0`)</td><td>Unique ID beats all classes; Inline beats ID!</td><td>{pcluster()}</td></tr>
    <tr><td><b>Combinators &amp; Grouping</b></td><td>`h1,h2` (group) · `div p` (desc) · `div&gt;p` (child)</td><td>Space = any nested descendant; `&gt;` = direct child only!</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.2 Layout (Display, Position, Float, Flexbox, Grid) &amp; Responsive CSS3</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <ul class="pts" style="margin-bottom:0">
      <li><b>3 CSS Ways:</b> Inline (`style=""`), Internal (`&lt;style&gt;`), External (`&lt;link rel="stylesheet" href="s.css"&gt;`).</li>
      <li><b>Display:</b> `block` | `inline` | `inline-block` (keeps width/height!) | `none` (removes layout space vs `visibility:hidden` keeps blank space!).</li>
      <li><b>Position:</b> `static` (default) | `relative` | `absolute` (to nearest positioned parent) | `fixed` (viewport) | `sticky` | `z-index` + `float/clear`.</li>
    </ul>
    <ul class="pts" style="margin-bottom:0">
      <li><b>Flexbox (1D) vs Grid (2D):</b> `display:flex; justify-content:center; align-items:center;` vs `display:grid; grid-template-columns:repeat(3,1fr);`.</li>
      <li><b>CSS Units:</b> Fixed `px`; Relative `em` (parent font), `rem` (root `&lt;html&gt;` font), `%`, `vw/vh` (1% viewport).</li>
      <li><b>CSS3 &amp; Responsive:</b> `@media (max-width:768px){{...}}`, `border-radius`, gradients, transitions, flexbox/grid!</li>
    </ul>
  </div>
</div>"""
    jobs.append(("04. CSS & CSS3 Styling", "M04_CSS", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"), "module_label": "MODULE 04 • CSS & CSS3 LAYOUTS",
        "doc_title": "Module 04: CSS3 Selectors, Specificity, Box Model, Flexbox & Grid",
        "subtitle": "Inline/Internal/External CSS, Combinators, Content-Box vs Border-Box, Position & Media Queries",
        "pill": "GUARANTEED TRAP • BOX & SPECIFICITY", "ch_tag": "CH 04", "ch_prio": "MIMP", "body_html": m04_html,
    }))

    # ── MODULE 05: JavaScript Programming (1 Page) ─────────────────────────────
    m05_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.1 JavaScript vs Java, Variables (var/let/const), Types, Coercion &amp; Scope</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>JavaScript (Brendan Eich, 1995):</b> High-level, single-threaded, dynamically typed scripting language making web pages interactive (`Inline onclick`, Internal `&lt;script&gt;`, External `&lt;script src="app.js"&gt;`). Unlike statically typed JVM OOP <b>Java</b>, JS uses dynamic prototype objects &amp; runs natively in browsers (plus Node.js).</div>
  <table>
    <tr><th>Keyword / Concept</th><th>Key Rules &amp; Output Traps</th><th>Example / Exam Value</th><th>Priority</th></tr>
    <tr><td><b>`var` vs `let` vs `const`</b></td><td>`var`: function-scoped, hoisted (`undefined`); `let/const`: block-scoped (TDZ), `const` no reassign</td><td>`let x = 5; const PI = 3.14;`</td><td>{pcluster()}</td></tr>
    <tr><td><b>Primitive vs Non-Prim</b></td><td>7 Primitives (`string, number, boolean, undefined, null, symbol, bigint`) vs `Object / Array / Function`</td><td>`typeof null === 'object'` quirk!</td><td>{pcluster()}</td></tr>
    <tr><td><b>`==` vs `===` &amp; Ops</b></td><td>`==` coerces type (`5 == '5'` is `true`); `===` strict checks value + type (`false`!)</td><td>`'5' + 2 = '52'` | `'5' - 2 = 3`</td><td>{pcluster()}</td></tr>
    <tr><td><b>Falsy &amp; Error Handling</b></td><td>Only 8 falsy (`false, 0, -0, 0n, '', null, undefined, NaN`); use `try/catch/finally`</td><td>`Boolean('false')` &amp; `Boolean([])` = `true`!</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.2 Functions, Arrow Functions, Arrays, Strings, Objects, Events &amp; Validation</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk("const nums = [10, 20, 30];\nconst dbl = nums.map(x => x * 2);\nlet msg = 'HTML,CSS'.split(',');\nconsole.log(dbl, msg[1]);", "[20, 40, 60]  'CSS'")}
      <ul class="pts">
        <li><b>Loops &amp; Flow:</b> `for`, `while`, `do-while`, `if/else`, `switch`, `break`, `continue`.</li>
        <li><b>Outputs &amp; Comments:</b> `console.log()`, `alert()`, `innerHTML`, `//` &amp; `/*...*/`.</li>
      </ul>
    </div>
    <div>
      {codeblk("document.getElementById('f').addEventListener('submit', e => {\n  const val = document.getElementById('mail').value.trim();\n  if (!val.includes('@')) { e.preventDefault(); alert('Invalid!'); }\n});", "Cancels submit if '@' is missing via preventDefault().")}
      <ul class="pts">
        <li><b>Array Methods:</b> `push/pop` (end), `shift/unshift` (start), `slice` (safe copy), `splice` (mutates), `map/filter/reduce`.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("05. JavaScript Programming", "M05_JS", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"), "module_label": "MODULE 05 • JAVASCRIPT PROGRAMMING",
        "doc_title": "Module 05: JavaScript Variables, Coercion, Functions, Arrays & Events",
        "subtitle": "var/let/const, == vs ===, Arrow Functions, map/filter/slice/splice, Objects & Form Validation",
        "pill": "HIGH WEIGHTAGE • OUTPUTS", "ch_tag": "CH 05", "ch_prio": "MIMP", "body_html": m05_html,
    }))

    # ── MODULE 06: Document Object Model (DOM) (1 Page) ────────────────────────
    m06_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.1 DOM Tree, DOM vs BOM, Window/Document &amp; Element Selection</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_dom_and_events()}</div>
  <table>
    <tr><th>DOM Selector Method</th><th>Argument Format</th><th>Return Type</th><th>Live vs Static / Iteration</th></tr>
    <tr><td><b>`getElementById('id')`</b></td><td>ID string (no `#`)</td><td>Single `Element` or `null`</td><td>Fastest unique element lookup</td></tr>
    <tr><td><b>`getElementsByClassName()` / `ByTagName()`</b></td><td>Class/tag string</td><td><b>Live `HTMLCollection`</b></td><td>Auto-updates on DOM edit; index access</td></tr>
    <tr><td><b>`querySelector(sel)` / `querySelectorAll(sel)`</b></td><td>Any CSS selector (`#a .b`)</td><td>First `Element` / <b>Static `NodeList`</b></td><td>Supports `.forEach()` directly!</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.2 Modifying Content, Styles, Attributes, Nodes &amp; Event Bubbling/Capturing</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk("const ul = document.querySelector('#list');\nconst li = document.createElement('li');\nli.textContent = 'Safe Text'; // stops XSS!\nli.classList.add('hi');\nli.setAttribute('data-id', '7');\nul.appendChild(li); // later: li.remove();")}
    </div>
    <div>
      <ul class="pts">
        <li><b>Content Security:</b> `textContent` parses as safe raw text (stops XSS); `innerHTML` parses HTML markup.</li>
        <li><b>Styles &amp; Attrs:</b> `el.style.color='red'` vs clean `el.classList.toggle('open')`; `getAttribute / setAttribute`.</li>
        <li><b>Propagation:</b> `1. Capture` (down, `addEventListener(e, fn, true)`) -&gt; `2. Target` -&gt; `3. Bubble` (up, default `false`!). Use `e.stopPropagation()` &amp; <b>Event Delegation</b> via `e.target`.</li>
        <li><b>DOM vs BOM:</b> `document` tree = DOM; `window`, `location`, `history`, `navigator`, `screen` = BOM.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("06. Document Object Model (DOM)", "M06_DOM", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"), "module_label": "MODULE 06 • DOM & EVENT PROPAGATION",
        "doc_title": "Module 06: DOM Tree, Selectors, Node Manipulation, BOM & Events",
        "subtitle": "querySelector vs getElementById, createElement/remove, textContent vs innerHTML & Bubbling/Capturing",
        "pill": "ESSENTIAL API • JS DOM", "ch_tag": "CH 06", "ch_prio": "MIMP", "body_html": m06_html,
    }))

    # ── MODULE 07: XML and JSON (1 Page) ───────────────────────────────────────
    m07_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.1 XML Syntax Rules, Well-Formed vs Valid, DTD, XSD &amp; Namespaces</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>XML (eXtensible Markup Language):</b> Platform-independent markup designed to <b>store &amp; transport structured data</b> (self-descriptive custom tags), unlike HTML (displays data with predefined tags). Rules: <b>1 root element</b>, strictly closed/nested tags, <b>case-sensitive</b> (`&lt;Tag&gt; != &lt;/tag&gt;`), quoted attributes, and escaped `&amp;lt; &amp;amp;`.</div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Well-Formed vs Valid XML, DTD &amp; XSD</h3>
      <ul class="pts">
        <li><b>Well-Formed XML:</b> Obeys core XML syntax rules cleanly.</li>
        <li><b>Valid XML:</b> Well-Formed PLUS passes schema validation via <b>DTD</b> (basic structure, `? * +`) or <b>XSD (XML Schema)</b> (XML-based, supports types like `xs:integer`, ranges &amp; namespaces!).</li>
        <li><b>Namespaces (`xmlns:h=...`):</b> Avoid tag collisions (`&lt;h:table&gt;` vs `&lt;f:table&gt;`). XML DOM parses tree (`getElementsByTagName`).</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Valid XML + Namespace Sample</h3>
      {codeblk('<?xml version="1.0" encoding="UTF-8"?>\n<b:book xmlns:b="http://edu.in/bk" id="101">\n  <b:title>Web &amp; HTTP</b:title>\n  <b:price>299</b:price>\n</b:book>')}
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.2 JSON Syntax, Data Types, Parsing (`parse`/`stringify`) &amp; JSON vs XML</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('const txt = \'{"user":"Riya","scores":[92,98],"ok":true,"err":null}\';\nconst obj = JSON.parse(txt); // String -> JS Object\nconsole.log(obj.scores[1]);   // 98\nconst back = JSON.stringify(obj); // Object -> JSON String', '98  |  Valid keys & strings MUST use double quotes!')}
      <ul class="pts">
        <li><b>6 Valid JSON Types:</b> String (`"a"`), Number, Boolean, `null`, Object `{{ }}`, Array `[ ]`. <b>FORBIDDEN:</b> Functions, Comments, `undefined`, trailing commas!</li>
      </ul>
    </div>
    <table>
      <tr><th>Feature</th><th>JSON</th><th>XML</th></tr>
      <tr><td><b>Syntax Verbosity</b></td><td>Compact `{{k:v}}` / `[ ]`</td><td>Verbose open/close tags</td></tr>
      <tr><td><b>Data Types</b></td><td>Native numbers/booleans/arrays</td><td>All text unless typed by XSD</td></tr>
      <tr><td><b>Schema &amp; Comments</b></td><td>No comments; JSON Schema</td><td>DTD / XSD + `&lt;!-- comment --&gt;`</td></tr>
      <tr><td><b>Best Use Case</b></td><td>REST APIs, AJAX, Configs</td><td>SOAP, Enterprise Docs, Office</td></tr>
    </table>
  </div>
</div>"""
    jobs.append(("07. XML & JSON Data Formats", "M07_XML_JSON", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"), "module_label": "MODULE 07 • XML, DTD/XSD & JSON",
        "doc_title": "Module 07: XML Rules, DTD/XSD, Namespaces & JSON Parsing",
        "subtitle": "XML vs HTML, Well-Formed vs Valid, XML Schema Types, JSON.parse/stringify & JSON vs XML",
        "pill": "FREQUENT PYQ • XML & JSON", "ch_tag": "CH 07", "ch_prio": "MIMP", "body_html": m07_html,
    }))

    # ── MODULE 08: Server-Side Web Technologies (1 Page) ───────────────────────
    m08_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.1 Client-Side vs Server-Side Scripting, PHP Fundamentals &amp; Flow</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Dimension</th><th>Client-Side Scripting (JS)</th><th>Server-Side Scripting (PHP, Node, JSP, ASP.NET)</th></tr>
    <tr><td><b>Execution Host</b></td><td>User's Web Browser (Chrome V8)</td><td>Remote Web / Application Server (Apache, IIS, Tomcat)</td></tr>
    <tr><td><b>Source Code Visibility</b></td><td>Visible via View Source / DevTools</td><td>Hidden on server; browser receives ONLY generated HTML/JSON!</td></tr>
    <tr><td><b>Database &amp; Auth Security</b></td><td>No direct DB credentials; UX validation</td><td>Direct MySQL/Postgres access + authoritative Auth/Validation!</td></tr>
  </table>
  <div class="grid2" style="margin-top:3px">
    <div>
      {codeblk('<?php\n$user = htmlspecialchars($_POST["user"] ?? "", ENT_QUOTES);\n$marks = [88, 94];\necho "Hi $user! Count: " . count($marks);\n?>', 'Double quotes "$user" interpolate; "." joins strings; single quotes literal!')}
    </div>
    <ul class="pts" style="margin-bottom:0">
      <li><b>PHP Basics:</b> Inside `&lt;?php ... ?&gt;`; variables start with `$` (`$x=5;`); types: int, float, string, bool, array, object, null; `===` checks value + type!</li>
      <li><b>Control &amp; Functions:</b> `if/elseif/switch`, `for`, `while`, `foreach($arr as $k =&gt; $v)`, `function add($a,$b){{return $a+$b;}}`.</li>
      <li><b>`include` vs `require`:</b> Missing file -&gt; `include` gives Warning &amp; continues; `require` throws Fatal Error &amp; stops cleanly!</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.2 PHP Form Handling (`$_GET`/`$_POST`), MySQL Connectivity &amp; ASP.NET / JSP</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('$pdo = new PDO("mysql:host=localhost;dbname=app", $u, $p);\n$stmt = $pdo->prepare("SELECT name FROM users WHERE id = ?");\n$stmt->execute([$_GET["id"]]); // Safe against SQLi!')}
    </div>
    <ul class="pts" style="margin-bottom:0">
      <li><b>`$_GET` vs `$_POST`:</b> `$_GET` reads visible URL query strings (search, bookmarks); `$_POST` reads hidden HTTP body (logins, uploads).</li>
      <li><b>MySQL Role:</b> Stores persistent relational records cleanly accessed via <b>PDO</b> or `mysqli` Prepared Statements (`mysql_*` removed in PHP 7!).</li>
      <li><b>ASP.NET &amp; JSP:</b> <b>ASP.NET</b> (Microsoft C#/CLR, `.aspx`/Razor, IIS); <b>JSP</b> (Java EE compiled to Servlets, `.jsp`, Apache Tomcat).</li>
    </ul>
  </div>
</div>"""
    jobs.append(("08. Server-Side (PHP/MySQL/JSP)", "M08_Server", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"), "module_label": "MODULE 08 • SERVER-SIDE TECHNOLOGIES",
        "doc_title": "Module 08: PHP Syntax, $_GET/$_POST, MySQL PDO, ASP.NET & JSP",
        "subtitle": "Client vs Server Scripting, Variables/Interpolation, Prepared Statements & Dynamic Generation",
        "pill": "BACKEND CORE • STET & TRE", "ch_tag": "CH 08", "ch_prio": "MIMP", "body_html": m08_html,
    }))

    # ── MODULE 09: Cookies, Sessions & Web Authentication (1 Page) ───────────────
    m09_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.1 Cookies, Web Storage (localStorage/sessionStorage) &amp; Server Sessions</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Mechanism</th><th>Storage Location &amp; Limit</th><th>Sent Automatically on HTTP Req?</th><th>Lifetime &amp; Best Use Case</th><th>Priority</th></tr>
    <tr><td><b>Session Cookie</b></td><td>Client Browser (~4 KB)</td><td><b>YES</b> (every matching domain req)</td><td>Cleared on browser close (`PHPSESSID` token)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Persistent Cookie</b></td><td>Client Disk (~4 KB)</td><td><b>YES</b> (until `Expires`/`Max-Age`)</td><td>"Remember Me", theme preference</td><td>{pcluster()}</td></tr>
    <tr><td><b>Server Session</b></td><td>Server RAM/Disk/Redis</td><td>NO (only opaque Session ID cookie passes)</td><td>Stores trusted `$_SESSION['role']`, login state</td><td>{pcluster()}</td></tr>
    <tr><td><b>`localStorage` / `sessionStorage`</b></td><td>Client Browser (~5–10 MB)</td><td><b>NO</b> (JS-accessible only)</td><td>`local`: persists forever | `session`: tab close!</td><td>{pcluster()}</td></tr>
  </table>
  <div class="grid2" style="margin-top:3px">
    <div>
      {codeblk('setcookie("theme", "dark", time()+3600, "/", "", true, true); // Secure+HttpOnly\nsession_start(); // MUST run before any HTML output!\n$_SESSION["uid"] = 42;\nsession_unset(); session_destroy(); // clean logout')}
    </div>
    <ul class="pts" style="margin-bottom:0">
      <li><b>Cookie Security Flags:</b> `HttpOnly` blocks `document.cookie` JS theft (stops XSS theft!); `Secure` forces HTTPS only; `SameSite=Lax/Strict` blocks CSRF!</li>
      <li><b>Session vs Cookie Rule:</b> Never put `isAdmin=true` inside a user-editable cookie; store role inside server-side Session!</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.2 Authentication vs Authorization, MFA, Passwords &amp; Session Security</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Authentication (AuthN) vs Authorization (AuthZ):</b> <b>AuthN</b> proves <i>WHO you are</i> via login/MFA (`401` on fail); <b>AuthZ</b> checks <i>WHAT you may access</i> via roles (`403` on fail).</li>
    <li><b>Password &amp; MFA Best Practices:</b> Hash passwords with salted adaptive algorithms (`bcrypt`, `Argon2`, `password_hash()` in PHP) — never plaintext/unsalted MD5. Enforce <b>MFA</b> (Know = Password + Have = TOTP/OTP + Are = Biometrics).</li>
    <li><b>Session Hijacking &amp; Fixation Defense:</b> Protect tokens with TLS + `HttpOnly; Secure; SameSite` and call `session_regenerate_id(true)` immediately after login + expire idle timeouts!</li>
  </ul>
</div>"""
    jobs.append(("09. Cookies, Sessions & Auth", "M09_Sessions", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"), "module_label": "MODULE 09 • STATE & AUTHENTICATION",
        "doc_title": "Module 09: Cookies, Sessions, Web Storage & Authentication Security",
        "subtitle": "Cookies vs Sessions vs localStorage, HttpOnly/Secure/SameSite, AuthN vs AuthZ, MFA & Hijacking",
        "pill": "STATEFUL WEB • SECURITY", "ch_tag": "CH 09", "ch_prio": "MIMP", "body_html": m09_html,
    }))

    # ── MODULE 10: Web Services & APIs (1 Page) ────────────────────────────────
    m10_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.1 APIs, Web Services, REST Architecture &amp; HTTP Resource Verbs</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>API vs. Web Service:</b> An <b>API</b> (Application Programming Interface) is any contract letting two software modules talk (local OS, Browser DOM, or network). A <b>Web Service</b> is specifically a network-accessible API communicating over HTTP/Web standards. API Types: Open/Public, Partner, Internal/Private, Composite.</div>
  <div class="svg-box">{svg_rest_soap_security()}</div>
  <ul class="pts">
    <li><b>REST (Representational State Transfer — Roy Fielding):</b> Resources named as plural nouns (`/api/v1/students/12`), manipulated cleanly via stateless HTTP verbs: `GET` (Read -> `200`), `POST` (Create -> `201`), `PUT` (Full Replace -> `200`), `PATCH` (Partial Update -> `200`), `DELETE` (`204 No Content`), plus `400/401/403/404/429/500`.</li>
    <li><b>Content Negotiation:</b> Client sends `Accept: application/json`; server replies `Content-Type: application/json` + JSON payload.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.2 SOAP Protocol Basics &amp; REST vs SOAP Comparison</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Dimension</th><th>REST (RESTful Web Services)</th><th>SOAP (Simple Object Access Protocol)</th><th>Priority</th></tr>
    <tr><td><b>Nature &amp; Contract</b></td><td>Architectural style (OpenAPI / Swagger optional)</td><td>Strict W3C XML Protocol + mandatory <b>WSDL</b> contract</td><td>{pcluster()}</td></tr>
    <tr><td><b>Data Format</b></td><td>JSON (dominant), XML, Plain Text, HTML</td><td><b>XML Envelope ONLY</b> (`Header` + `Body` + `Fault`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Speed &amp; Caching</b></td><td>Lightweight, fast mobile/SPA payloads; HTTP GET cacheable</td><td>Heavier XML parsing; non-cacheable POST by default</td><td>{pcluster()}</td></tr>
    <tr><td><b>Security &amp; Use</b></td><td>HTTPS TLS + OAuth2 / JWT tokens (Modern APIs/Cloud)</td><td>Built-in <b>WS-Security</b> &amp; ACID reliability (Banking/Legacy)</td><td>{pcluster()}</td></tr>
  </table>
</div>"""
    jobs.append(("10. Web Services & APIs", "M10_APIs", {
        "out_pdf": os.path.join(TEMP_DIR, "m10.pdf"), "module_label": "MODULE 10 • WEB SERVICES & REST APIS",
        "doc_title": "Module 10: APIs, RESTful Web Services, Endpoints & REST vs SOAP",
        "subtitle": "Stateless REST Verbs/Endpoints, JSON Payloads, Status Codes, SOAP Envelope/WSDL & Modern APIs",
        "pill": "MODERN WEB • INTERVIEW & TRE", "ch_tag": "CH 10", "ch_prio": "MIMP", "body_html": m10_html,
    }))

    # ── MODULE 11: Web Security (1 Page) ───────────────────────────────────────
    m11_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.1 HTTPS (SSL/TLS), Digital Certificates &amp; Major Web Vulnerabilities</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>HTTP vs HTTPS (TLS):</b> Plain HTTP sends headers, cookies, and passwords in cleartext. <b>HTTPS</b> wraps HTTP inside <b>TLS (successor to SSL)</b> using an X.509 <b>Digital Certificate</b> signed by a trusted <b>Certificate Authority (CA)</b> -> Asymmetric PKI verifies server identity &amp; exchanges key, then fast Symmetric AES encrypts data (Confidentiality + Integrity + Authenticity).</div>
  <table>
    <tr><th>Vulnerability / Attack</th><th>Exact Mechanism &amp; Impact</th><th>#1 Mandatory Coding &amp; Server Defense</th><th>Priority</th></tr>
    <tr><td><b>SQL Injection (SQLi)</b></td><td>Attacker injects `' OR 1=1--` into unsanitized string queries to dump/drop DB</td><td><b>Parameterized Queries / Prepared Statements</b> (PDO/MySQLi `?`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Cross-Site Scripting (XSS)</b></td><td>Injects `&lt;script&gt;` into DOM (Reflected link or Stored DB) stealing cookies/DOM</td><td><b>Context Output Encoding</b> (`htmlspecialchars` / `textContent`) + <b>CSP</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>CSRF (Request Forgery)</b></td><td>Evil site makes logged-in victim browser silently submit state-change form</td><td><b>Anti-CSRF Secret Token</b> + `SameSite=Lax/Strict` cookies</td><td>{pcluster()}</td></tr>
    <tr><td><b>Session Hijacking &amp; Phishing</b></td><td>Stealing `SESSIONID` token over HTTP / XSS or spoofing bank login pages</td><td>HTTPS + `HttpOnly`/`Secure` flags + `session_regenerate_id()` + MFA</td><td>{pcluster()}</td></tr>
    <tr><td><b>Password Attacks</b></td><td>Brute-force, Dictionary &amp; Rainbow Table credential stuffing</td><td>Salted slow hashing (`bcrypt`/`Argon2`), Rate Limit, Lockout &amp; MFA</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.2 Defense-in-Depth: Input Validation, Output Encoding, WAF &amp; Safe Browsing</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Input Validation + Output Encoding:</b> Always validate expected types/ranges strictly on the <b>Server Side</b> (never rely on HTML/JS checks alone), and escape dynamically rendered output according to HTML/Attr/JS context.</li>
    <li><b>Web Application Firewall (WAF) &amp; Security Headers:</b> WAF inspects Layer-7 HTTP payloads blocking SQLi/XSS bots; add `Content-Security-Policy (CSP)`, `X-Frame-Options: DENY` (stops Clickjacking), and `Strict-Transport-Security (HSTS)`.</li>
    <li><b>Secure Browsing:</b> Verify exact domain spelling + padlock icon, keep browser patched, never submit credentials over public HTTP Wi-Fi, enable MFA!</li>
  </ul>
</div>"""
    jobs.append(("11. Web Security & Attacks", "M11_Security", {
        "out_pdf": os.path.join(TEMP_DIR, "m11.pdf"), "module_label": "MODULE 11 • WEB APPLICATION SECURITY",
        "doc_title": "Module 11: HTTPS/TLS, SQLi, XSS, CSRF, WAF & Secure Coding",
        "subtitle": "SSL/TLS Certificates, Prepared Statements, Output Encoding, SameSite/Anti-CSRF & Defense-in-Depth",
        "pill": "MOST IMPORTANT • OWASP CORE", "ch_tag": "CH 11", "ch_prio": "MIMP", "body_html": m11_html,
    }))

    return jobs
