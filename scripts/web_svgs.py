"""
Clean Cambria Vector SVG Diagrams for Web Technologies (BPSC TRE 4.0).
NOTE: Zero backticks anywhere inside SVG XML strings!
"""


def svg_web_arch_and_http() -> str:
    return """<svg viewBox="0 0 740 144" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="wArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
    <marker id="wArrG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#059669"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="136" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="20" text-anchor="middle" fill="#0F294A" font-size="11.0" font-weight="700">3-Tier Web Architecture &amp; HTTP/HTTPS Request-Response Lifecycle</text>

  <rect x="18" y="32" width="150" height="96" rx="7" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="93" y="48" text-anchor="middle" fill="#1E3A8A" font-size="10.0" font-weight="700">Tier 1: Client (Browser)</text>
  <text x="93" y="63" text-anchor="middle" fill="#334155" font-size="8.4">HTML5 + CSS3 + JS/DOM</text>
  <text x="93" y="77" text-anchor="middle" fill="#0369A1" font-size="8.3" font-weight="700">1. DNS Lookup -&gt; IP</text>
  <text x="93" y="90" text-anchor="middle" fill="#0369A1" font-size="8.3" font-weight="700">2. TCP + TLS Handshake</text>
  <text x="93" y="103" text-anchor="middle" fill="#475569" font-size="8.1">Port 80 HTTP / 443 HTTPS</text>
  <text x="93" y="117" text-anchor="middle" fill="#6D28D9" font-size="8.1" font-weight="700">Renders DOM + Cache</text>

  <line x1="170" y1="62" x2="232" y2="62" stroke="#0369A1" stroke-width="1.7" marker-end="url(#wArr)"/>
  <text x="201" y="55" text-anchor="middle" fill="#0369A1" font-size="7.7" font-weight="700">HTTP GET/POST</text>
  <line x1="232" y1="95" x2="170" y2="95" stroke="#059669" stroke-width="1.7" marker-end="url(#wArrG)"/>
  <text x="201" y="110" text-anchor="middle" fill="#059669" font-size="7.7" font-weight="700">200 OK / JSON</text>

  <rect x="236" y="32" width="234" height="96" rx="7" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="353" y="48" text-anchor="middle" fill="#0F294A" font-size="10.0" font-weight="700">Tier 2: Web &amp; App Server</text>
  <text x="353" y="63" text-anchor="middle" fill="#0D7377" font-size="8.4" font-weight="700">Web Server: Nginx / Apache (Static + Proxy)</text>
  <text x="353" y="77" text-anchor="middle" fill="#1E293B" font-size="8.4">App Server: PHP / Node.js / JSP / ASP.NET</text>
  <text x="353" y="92" text-anchor="middle" fill="#1E293B" font-size="8.2">Runs Auth, Business Logic, Sessions</text>
  <text x="353" y="106" text-anchor="middle" fill="#B45309" font-size="8.2" font-weight="700">Status Codes: 2xx OK | 3xx Redir | 4xx Client | 5xx Err</text>
  <text x="353" y="119" text-anchor="middle" fill="#475569" font-size="7.9">Proxy/CDN caches static assets at edge</text>

  <line x1="472" y1="68" x2="528" y2="68" stroke="#0369A1" stroke-width="1.7" marker-end="url(#wArr)"/>
  <text x="500" y="60" text-anchor="middle" fill="#0369A1" font-size="7.7" font-weight="700">SQL Query</text>
  <line x1="528" y1="92" x2="472" y2="92" stroke="#059669" stroke-width="1.7" marker-end="url(#wArrG)"/>
  <text x="500" y="106" text-anchor="middle" fill="#059669" font-size="7.7" font-weight="700">Rows / Set</text>

  <rect x="532" y="32" width="190" height="96" rx="7" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="627" y="48" text-anchor="middle" fill="#92400E" font-size="10.0" font-weight="700">Tier 3: Database Server</text>
  <text x="627" y="64" text-anchor="middle" fill="#1E293B" font-size="8.5" font-weight="700">MySQL / PostgreSQL / MongoDB</text>
  <text x="627" y="79" text-anchor="middle" fill="#334155" font-size="8.2">Persistent Tables, User Passwords</text>
  <text x="627" y="93" text-anchor="middle" fill="#334155" font-size="8.2">(bcrypt/Argon2 Hash) &amp; ACID</text>
  <text x="627" y="112" text-anchor="middle" fill="#C41414" font-size="8.1" font-weight="700">Prepared Statements stop SQLi!</text>
</svg>"""


def svg_css_box_model() -> str:
    return """<svg viewBox="0 0 740 142" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="134" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="195" y="19" text-anchor="middle" fill="#0F294A" font-size="10.5" font-weight="700">CSS Box Model (Layers Inside Out)</text>

  <rect x="20" y="25" width="350" height="106" rx="6" fill="#FEF3C7" stroke="#D97706" stroke-dasharray="4 2" stroke-width="1.3"/>
  <text x="195" y="37" text-anchor="middle" fill="#92400E" font-size="8.5" font-weight="700">MARGIN (Transparent Outer Spacing between Elements)</text>

  <rect x="52" y="42" width="286" height="82" rx="5" fill="#1E293B" stroke="#0F172A" stroke-width="1.2"/>
  <text x="195" y="53" text-anchor="middle" fill="#FCD34D" font-size="8.2" font-weight="700">BORDER (Visible Edge: width style color)</text>

  <rect x="82" y="58" width="226" height="58" rx="4" fill="#CCFBF1" stroke="#0D7377" stroke-width="1.2"/>
  <text x="195" y="70" text-anchor="middle" fill="#065F46" font-size="8.2" font-weight="700">PADDING (Inner Space inside Border — takes bg color)</text>

  <rect x="116" y="75" width="158" height="32" rx="4" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="195" y="95" text-anchor="middle" fill="#1E3A8A" font-size="9.0" font-weight="700">CONTENT (width x height)</text>

  <rect x="388" y="18" width="334" height="113" rx="7" fill="#FFFFFF" stroke="#0369A1" stroke-width="1.2"/>
  <rect x="388" y="18" width="334" height="22" rx="5" fill="#0F294A"/>
  <text x="555" y="33" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">Box-Sizing Math &amp; CSS Specificity Ranking</text>
  <text x="555" y="54" text-anchor="middle" fill="#C41414" font-size="8.4" font-weight="700">content-box (Default): Total W = width + 2*pad + 2*border</text>
  <text x="555" y="68" text-anchor="middle" fill="#059669" font-size="8.4" font-weight="700">border-box: width INCLUDES content + pad + border!</text>
  <line x1="402" y1="77" x2="708" y2="77" stroke="#E2E8F0"/>
  <text x="555" y="92" text-anchor="middle" fill="#0F294A" font-size="8.6" font-weight="700">Specificity: !important &gt; Inline (1000) &gt; #id (100)</text>
  <text x="555" y="106" text-anchor="middle" fill="#0369A1" font-size="8.5" font-weight="700">&gt; .class / [attr] / :hover (10) &gt; div / ::before (1) &gt; * (0)</text>
  <text x="555" y="121" text-anchor="middle" fill="#475569" font-size="7.9">Shortcut Order: margin: Top Right Bottom Left (TRouBLe)</text>
</svg>"""


def svg_dom_and_events() -> str:
    return """<svg viewBox="0 0 740 138" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="130" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="198" y="20" text-anchor="middle" fill="#0F294A" font-size="10.4" font-weight="700">HTML DOM Tree (window &gt; document &gt; Nodes)</text>

  <rect x="148" y="26" width="100" height="20" rx="4" fill="#0F294A"/>
  <text x="198" y="39" text-anchor="middle" fill="#FFFFFF" font-size="8.5" font-weight="700">document (root)</text>
  <line x1="198" y1="46" x2="198" y2="54" stroke="#475569" stroke-width="1.3"/>
  <rect x="158" y="54" width="80" height="19" rx="4" fill="#0369A1"/>
  <text x="198" y="67" text-anchor="middle" fill="#FFFFFF" font-size="8.4" font-weight="700">&lt;html&gt;</text>

  <line x1="175" y1="73" x2="96" y2="85" stroke="#475569" stroke-width="1.2"/>
  <line x1="221" y1="73" x2="292" y2="85" stroke="#475569" stroke-width="1.2"/>

  <rect x="56" y="85" width="80" height="19" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="96" y="98" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">&lt;head&gt; -&gt; title</text>

  <rect x="252" y="85" width="80" height="19" rx="4" fill="#F0FDFA" stroke="#0D7377"/>
  <text x="292" y="98" text-anchor="middle" fill="#065F46" font-size="8.2" font-weight="700">&lt;body&gt;</text>

  <line x1="274" y1="104" x2="225" y2="114" stroke="#475569" stroke-width="1.1"/>
  <line x1="310" y1="104" x2="345" y2="114" stroke="#475569" stroke-width="1.1"/>
  <rect x="176" y="114" width="90" height="16" rx="3" fill="#DCFCE7" stroke="#15803D"/>
  <text x="221" y="125" text-anchor="middle" fill="#14532D" font-size="7.7" font-weight="700">&lt;h1&gt; "Text Node"</text>
  <rect x="280" y="114" width="110" height="16" rx="3" fill="#DCFCE7" stroke="#15803D"/>
  <text x="335" y="125" text-anchor="middle" fill="#14532D" font-size="7.7" font-weight="700">&lt;button&gt; onclick</text>

  <rect x="404" y="16" width="320" height="110" rx="7" fill="#FFFFFF" stroke="#6D28D9" stroke-width="1.2"/>
  <rect x="404" y="16" width="320" height="22" rx="5" fill="#6D28D9"/>
  <text x="564" y="31" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">DOM Event Propagation Phases (W3C Model)</text>
  <text x="564" y="52" text-anchor="middle" fill="#0369A1" font-size="8.4" font-weight="700">1. CAPTURING (Trickle Down): window -&gt; document -&gt; parent</text>
  <text x="564" y="67" text-anchor="middle" fill="#C41414" font-size="8.4" font-weight="700">2. TARGET PHASE: Reaches clicked &lt;button&gt; element</text>
  <text x="564" y="82" text-anchor="middle" fill="#059669" font-size="8.4" font-weight="700">3. BUBBLING (Default Up!): child -&gt; parent -&gt; document</text>
  <text x="564" y="99" text-anchor="middle" fill="#475569" font-size="8.0">e.stopPropagation() stops bubble | e.preventDefault() cancels submit</text>
  <text x="564" y="113" text-anchor="middle" fill="#0F294A" font-size="8.0" font-weight="700">BOM = window, navigator, location, history, screen</text>
</svg>"""


def svg_rest_soap_security() -> str:
    return """<svg viewBox="0 0 740 138" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="130" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="20" text-anchor="middle" fill="#0F294A" font-size="10.8" font-weight="700">Web Services (REST vs SOAP) &amp; Top Web Application Security Controls</text>

  <rect x="16" y="28" width="332" height="98" rx="6" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="182" y="44" text-anchor="middle" fill="#1E3A8A" font-size="9.5" font-weight="700">REST Architectural Style vs SOAP Protocol</text>
  <text x="182" y="59" text-anchor="middle" fill="#059669" font-size="8.2" font-weight="700">REST: Architectural style | JSON / XML | Stateless HTTP</text>
  <text x="182" y="72" text-anchor="middle" fill="#334155" font-size="8.0">Lightweight, cacheable GET, mobile/SPA API standard</text>
  <line x1="28" y1="80" x2="336" y2="80" stroke="#BFDBFE"/>
  <text x="182" y="94" text-anchor="middle" fill="#B45309" font-size="8.2" font-weight="700">SOAP: Strict W3C Protocol | XML Envelope ONLY + WSDL</text>
  <text x="182" y="107" text-anchor="middle" fill="#334155" font-size="8.0">Built-in WS-Security &amp; ACID retries; heavier banking legacy</text>

  <rect x="362" y="28" width="362" height="98" rx="6" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.2"/>
  <text x="543" y="44" text-anchor="middle" fill="#991B1B" font-size="9.5" font-weight="700">Critical Web Attacks &amp; Primary Defenses</text>
  <text x="543" y="59" text-anchor="middle" fill="#7F1D1D" font-size="8.2" font-weight="700">XSS (Inject JS in DOM) -&gt; Output Encoding + CSP Header</text>
  <text x="543" y="73" text-anchor="middle" fill="#7F1D1D" font-size="8.2" font-weight="700">SQL Injection (SQLi) -&gt; Parameterized Prepared Statements</text>
  <text x="543" y="87" text-anchor="middle" fill="#7F1D1D" font-size="8.2" font-weight="700">CSRF (Forced User Action) -&gt; Anti-CSRF Token + SameSite Cookie</text>
  <text x="543" y="101" text-anchor="middle" fill="#0F294A" font-size="8.2" font-weight="700">Session Hijacking -&gt; HTTPS TLS + HttpOnly/Secure Flags</text>
  <text x="543" y="115" text-anchor="middle" fill="#475569" font-size="7.9">WAF (Web App Firewall) filters L7 malicious payloads</text>
</svg>"""
