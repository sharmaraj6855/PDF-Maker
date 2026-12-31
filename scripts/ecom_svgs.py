"""
Clean Cambria Vector SVG Diagrams for E-Commerce (BPSC TRE 4.0).
NOTE: Zero backticks anywhere inside SVG XML strings!
"""


def svg_ecom_models_matrix() -> str:
    return """<svg viewBox="0 0 740 128" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="ecArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="120" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="195" y="19" text-anchor="middle" fill="#0F294A" font-size="10.2" font-weight="700">6 Core E-Commerce Models (Indian Examples)</text>

  <rect x="16" y="27" width="114" height="40" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="73" y="41" text-anchor="middle" fill="#1E3A8A" font-size="9.0" font-weight="700">B2B (~80% Vol!)</text>
  <text x="73" y="53" text-anchor="middle" fill="#334155" font-size="7.5">IndiaMART, Udaan</text>
  <text x="73" y="63" text-anchor="middle" fill="#059669" font-size="7.1" font-weight="700">Bulk Supply / EDI</text>

  <rect x="138" y="27" width="114" height="40" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="195" y="41" text-anchor="middle" fill="#065F46" font-size="9.0" font-weight="700">B2C (Retail)</text>
  <text x="195" y="53" text-anchor="middle" fill="#334155" font-size="7.5">Amazon, Flipkart</text>
  <text x="195" y="63" text-anchor="middle" fill="#0369A1" font-size="7.1" font-weight="700">Direct Shopper Orders</text>

  <rect x="260" y="27" width="114" height="40" rx="5" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.3"/>
  <text x="317" y="41" text-anchor="middle" fill="#4C1D95" font-size="9.0" font-weight="700">C2C (Peer)</text>
  <text x="317" y="53" text-anchor="middle" fill="#334155" font-size="7.5">OLX, Quikr, eBay</text>
  <text x="317" y="63" text-anchor="middle" fill="#6D28D9" font-size="7.1" font-weight="700">Used Goods / Auctions</text>

  <rect x="16" y="74" width="114" height="40" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="73" y="88" text-anchor="middle" fill="#92400E" font-size="9.0" font-weight="700">C2B (Reverse)</text>
  <text x="73" y="100" text-anchor="middle" fill="#334155" font-size="7.5">Upwork, Shutterstock</text>
  <text x="73" y="110" text-anchor="middle" fill="#B45309" font-size="7.1" font-weight="700">User Quotes to Firm</text>

  <rect x="138" y="74" width="114" height="40" rx="5" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.3"/>
  <text x="195" y="88" text-anchor="middle" fill="#9F1239" font-size="9.0" font-weight="700">D2C (Brand)</text>
  <text x="195" y="100" text-anchor="middle" fill="#334155" font-size="7.5">boAt, Lenskart</text>
  <text x="195" y="110" text-anchor="middle" fill="#C41414" font-size="7.1" font-weight="700">Zero Middlemen</text>

  <rect x="260" y="74" width="114" height="40" rx="5" fill="#F0FDF4" stroke="#15803D" stroke-width="1.3"/>
  <text x="317" y="88" text-anchor="middle" fill="#14532D" font-size="9.0" font-weight="700">G2C / B2G / B2E</text>
  <text x="317" y="100" text-anchor="middle" fill="#334155" font-size="7.5">IRCTC, GeM, UMANG</text>
  <text x="317" y="110" text-anchor="middle" fill="#15803D" font-size="7.1" font-weight="700">e-Gov &amp; Staff Portals</text>

  <rect x="388" y="16" width="336" height="100" rx="6" fill="#FFFFFF" stroke="#0F294A" stroke-width="1.2"/>
  <rect x="388" y="16" width="336" height="20" rx="4" fill="#0F294A"/>
  <text x="556" y="29" text-anchor="middle" fill="#FFFFFF" font-size="9.0" font-weight="700">Mercantile Process Model (Consumer vs Merchant)</text>

  <rect x="398" y="44" width="96" height="36" rx="4" fill="#EFF6FF" stroke="#0369A1" stroke-width="1.1"/>
  <text x="446" y="57" text-anchor="middle" fill="#0F294A" font-size="8.0" font-weight="700">1. Pre-Purchase</text>
  <text x="446" y="69" text-anchor="middle" fill="#334155" font-size="7.1">Search, Compare, RFP</text>
  <line x1="496" y1="62" x2="508" y2="62" stroke="#0369A1" stroke-width="1.5" marker-end="url(#ecArr)"/>

  <rect x="510" y="44" width="100" height="36" rx="4" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.1"/>
  <text x="560" y="57" text-anchor="middle" fill="#065F46" font-size="8.0" font-weight="700">2. Consummation</text>
  <text x="560" y="69" text-anchor="middle" fill="#334155" font-size="7.1">Order, Pay, Fulfil</text>
  <line x1="612" y1="62" x2="624" y2="62" stroke="#0369A1" stroke-width="1.5" marker-end="url(#ecArr)"/>

  <rect x="626" y="44" width="88" height="36" rx="4" fill="#FFFBEB" stroke="#D97706" stroke-width="1.1"/>
  <text x="670" y="57" text-anchor="middle" fill="#92400E" font-size="8.0" font-weight="700">3. Post-Purchase</text>
  <text x="670" y="69" text-anchor="middle" fill="#334155" font-size="7.1">Support, Returns</text>

  <text x="556" y="96" text-anchor="middle" fill="#475569" font-size="7.5" font-weight="700">Platform Types: Marketplace (Zero Inventory) | Inventory-Led (Warehouse)</text>
  <text x="556" y="109" text-anchor="middle" fill="#6D28D9" font-size="7.3">Revenue: Commission, Subscription (Prime), Ads, Freemium, Auction</text>
</svg>"""


def svg_framework_and_3tier() -> str:
    return """<svg viewBox="0 0 740 128" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="fwArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="120" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="188" y="19" text-anchor="middle" fill="#0F294A" font-size="10.0" font-weight="700">Kalakota-Whinston 4-Layer Framework</text>

  <rect x="18" y="25" width="336" height="17" rx="3" fill="#0F294A"/>
  <text x="186" y="37" text-anchor="middle" fill="#FFFFFF" font-size="8.0" font-weight="700">E-Commerce Applications (B2C Retail, E-Banking, SCM, EDI)</text>

  <rect x="18" y="45" width="120" height="72" rx="4" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.1"/>
  <text x="78" y="59" text-anchor="middle" fill="#1E3A8A" font-size="7.8" font-weight="700">Public Policy</text>
  <text x="78" y="72" text-anchor="middle" fill="#334155" font-size="7.2">Tax, Privacy, IPR,</text>
  <text x="78" y="83" text-anchor="middle" fill="#334155" font-size="7.2">IT Act, ISOC/ICANN</text>
  <text x="78" y="96" text-anchor="middle" fill="#0369A1" font-size="7.1" font-weight="700">Tech Standards</text>
  <text x="78" y="108" text-anchor="middle" fill="#334155" font-size="7.1">(IETF, W3C, HTML)</text>

  <rect x="144" y="45" width="210" height="21" rx="3" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.1"/>
  <text x="249" y="59" text-anchor="middle" fill="#065F46" font-size="7.8" font-weight="700">4. Common Business Services (SET, SSL, e-Pay)</text>

  <rect x="144" y="70" width="210" height="21" rx="3" fill="#FFFBEB" stroke="#D97706" stroke-width="1.1"/>
  <text x="249" y="84" text-anchor="middle" fill="#92400E" font-size="7.8" font-weight="700">3. Messaging &amp; Info Dist (EDI, HTTP, SMTP)</text>

  <rect x="144" y="95" width="210" height="22" rx="3" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.1"/>
  <text x="249" y="109" text-anchor="middle" fill="#9F1239" font-size="7.8" font-weight="700">1-2. Multimedia &amp; I-Way Network (NSFNET, Fiber)</text>

  <rect x="374" y="16" width="348" height="102" rx="6" fill="#FFFFFF" stroke="#0369A1" stroke-width="1.2"/>
  <rect x="374" y="16" width="348" height="20" rx="4" fill="#0369A1"/>
  <text x="548" y="29" text-anchor="middle" fill="#FFFFFF" font-size="9.0" font-weight="700">3-Tier E-Commerce System Architecture</text>

  <rect x="386" y="45" width="96" height="48" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="434" y="61" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">Tier 1: Client</text>
  <text x="434" y="74" text-anchor="middle" fill="#334155" font-size="7.3">Browser / App UI</text>
  <text x="434" y="85" text-anchor="middle" fill="#0369A1" font-size="7.0">(HTML / CSS / JS)</text>

  <line x1="484" y1="69" x2="500" y2="69" stroke="#0369A1" stroke-width="1.6" marker-end="url(#fwArr)"/>

  <rect x="502" y="45" width="102" height="48" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="553" y="61" text-anchor="middle" fill="#065F46" font-size="8.2" font-weight="700">Tier 2: App Server</text>
  <text x="553" y="74" text-anchor="middle" fill="#334155" font-size="7.3">Business Logic, Cart</text>
  <text x="553" y="85" text-anchor="middle" fill="#059669" font-size="7.0">(REST API / Auth)</text>

  <line x1="606" y1="69" x2="622" y2="69" stroke="#0369A1" stroke-width="1.6" marker-end="url(#fwArr)"/>

  <rect x="624" y="45" width="88" height="48" rx="5" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="668" y="61" text-anchor="middle" fill="#4C1D95" font-size="8.2" font-weight="700">Tier 3: Data</text>
  <text x="668" y="74" text-anchor="middle" fill="#334155" font-size="7.3">Catalog &amp; ACID</text>
  <text x="668" y="85" text-anchor="middle" fill="#6D28D9" font-size="7.0">(SQL + Cache)</text>

  <text x="548" y="109" text-anchor="middle" fill="#475569" font-size="7.3" font-weight="700">5 Pillars: People | Public Policy | Marketing | Support Services | Partnerships</text>
</svg>"""


def svg_edi_and_protocols() -> str:
    return """<svg viewBox="0 0 740 124" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="edArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#059669"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="116" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="19" text-anchor="middle" fill="#0F294A" font-size="10.2" font-weight="700">Electronic Data Interchange (EDI): Automated Computer-to-Computer Workflow (Zero Manual Re-Keying)</text>

  <rect x="18" y="31" width="114" height="44" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="75" y="48" text-anchor="middle" fill="#1E3A8A" font-size="8.6" font-weight="700">Buyer ERP</text>
  <text x="75" y="61" text-anchor="middle" fill="#334155" font-size="7.4">Generates Purchase</text>
  <text x="75" y="71" text-anchor="middle" fill="#334155" font-size="7.4">Order (PO File)</text>

  <line x1="134" y1="53" x2="156" y2="53" stroke="#059669" stroke-width="1.7" marker-end="url(#edArr)"/>

  <rect x="158" y="31" width="136" height="44" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="226" y="47" text-anchor="middle" fill="#065F46" font-size="8.5" font-weight="700">EDI Translator + Envelope</text>
  <text x="226" y="60" text-anchor="middle" fill="#C41414" font-size="7.6" font-weight="700">ANSI X12 (US) /</text>
  <text x="226" y="70" text-anchor="middle" fill="#C41414" font-size="7.6" font-weight="700">UN-EDIFACT (Global)</text>

  <line x1="296" y1="53" x2="318" y2="53" stroke="#059669" stroke-width="1.7" marker-end="url(#edArr)"/>

  <rect x="320" y="31" width="122" height="44" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="381" y="47" text-anchor="middle" fill="#92400E" font-size="8.5" font-weight="700">Secure Transport</text>
  <text x="381" y="60" text-anchor="middle" fill="#334155" font-size="7.5">VAN (Value-Added Net)</text>
  <text x="381" y="70" text-anchor="middle" fill="#0369A1" font-size="7.3" font-weight="700">or AS2 / SFTP / HTTPS</text>

  <line x1="444" y1="53" x2="466" y2="53" stroke="#059669" stroke-width="1.7" marker-end="url(#edArr)"/>

  <rect x="468" y="31" width="114" height="44" rx="5" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.3"/>
  <text x="525" y="48" text-anchor="middle" fill="#4C1D95" font-size="8.5" font-weight="700">Receiver Translator</text>
  <text x="525" y="61" text-anchor="middle" fill="#334155" font-size="7.4">Parses &amp; Maps to</text>
  <text x="525" y="71" text-anchor="middle" fill="#334155" font-size="7.4">Seller Format</text>

  <line x1="584" y1="53" x2="606" y2="53" stroke="#059669" stroke-width="1.7" marker-end="url(#edArr)"/>

  <rect x="608" y="31" width="114" height="44" rx="5" fill="#F0FDF4" stroke="#15803D" stroke-width="1.3"/>
  <text x="665" y="48" text-anchor="middle" fill="#14532D" font-size="8.5" font-weight="700">Seller ERP</text>
  <text x="665" y="61" text-anchor="middle" fill="#334155" font-size="7.4">Auto-Invoice &amp;</text>
  <text x="665" y="71" text-anchor="middle" fill="#334155" font-size="7.4">Dispatch Notice</text>

  <rect x="18" y="84" width="704" height="27" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
  <text x="370" y="96" text-anchor="middle" fill="#0F294A" font-size="7.9" font-weight="700">Key Protocols &amp; Data Formats:  HTTP (80) | HTTPS+TLS (443) | FTP (20 Data, 21 Ctrl) | SMTP (25/587) | DNS (53)</text>
  <text x="370" y="107" text-anchor="middle" fill="#475569" font-size="7.5">XML (verbose strict tags, SOAP/EDI) vs JSON (lightweight REST APIs) | EFT (Electronic Fund Transfer) | Corporate Digital Library</text>
</svg>"""


def svg_payment_gateway_flow() -> str:
    return """<svg viewBox="0 0 740 124" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="pgArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#1D4ED8"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="116" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="19" text-anchor="middle" fill="#0F294A" font-size="10.2" font-weight="700">Electronic Payment Gateway Authorization, Authentication &amp; T+1 Settlement Flow</text>

  <rect x="16" y="30" width="102" height="46" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="67" y="46" text-anchor="middle" fill="#1E3A8A" font-size="8.4" font-weight="700">1. Customer</text>
  <text x="67" y="59" text-anchor="middle" fill="#334155" font-size="7.3">Enters Card / UPI</text>
  <text x="67" y="69" text-anchor="middle" fill="#334155" font-size="7.3">on Merchant Site</text>
  <line x1="120" y1="53" x2="138" y2="53" stroke="#1D4ED8" stroke-width="1.6" marker-end="url(#pgArr)"/>

  <rect x="140" y="30" width="114" height="46" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="197" y="46" text-anchor="middle" fill="#065F46" font-size="8.4" font-weight="700">2. Payment Gateway</text>
  <text x="197" y="59" text-anchor="middle" fill="#334155" font-size="7.3">TLS Encrypts &amp; Routes</text>
  <text x="197" y="69" text-anchor="middle" fill="#0D7377" font-size="7.2" font-weight="700">(Razorpay / PayU)</text>
  <line x1="256" y1="53" x2="274" y2="53" stroke="#1D4ED8" stroke-width="1.6" marker-end="url(#pgArr)"/>

  <rect x="276" y="30" width="108" height="46" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="330" y="46" text-anchor="middle" fill="#92400E" font-size="8.4" font-weight="700">3. Processor / Acq</text>
  <text x="330" y="59" text-anchor="middle" fill="#334155" font-size="7.3">Merchant Acquiring</text>
  <text x="330" y="69" text-anchor="middle" fill="#334155" font-size="7.3">Bank Validates Token</text>
  <line x1="386" y1="53" x2="404" y2="53" stroke="#1D4ED8" stroke-width="1.6" marker-end="url(#pgArr)"/>

  <rect x="406" y="30" width="108" height="46" rx="5" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.3"/>
  <text x="460" y="46" text-anchor="middle" fill="#4C1D95" font-size="8.4" font-weight="700">4. Card Network</text>
  <text x="460" y="59" text-anchor="middle" fill="#334155" font-size="7.3">Visa / Mastercard /</text>
  <text x="460" y="69" text-anchor="middle" fill="#6D28D9" font-size="7.3" font-weight="700">RuPay / NPCI (UPI)</text>
  <line x1="516" y1="53" x2="534" y2="53" stroke="#1D4ED8" stroke-width="1.6" marker-end="url(#pgArr)"/>

  <rect x="536" y="30" width="186" height="46" rx="5" fill="#F0FDF4" stroke="#15803D" stroke-width="1.3"/>
  <text x="629" y="46" text-anchor="middle" fill="#14532D" font-size="8.4" font-weight="700">5. Issuing Bank (Auth + Settle)</text>
  <text x="629" y="59" text-anchor="middle" fill="#334155" font-size="7.3">3D Secure OTP / CVV / UPI PIN</text>
  <text x="629" y="69" text-anchor="middle" fill="#15803D" font-size="7.2" font-weight="700">Approve -&gt; Capture -&gt; Settle (T+1)</text>

  <rect x="16" y="84" width="706" height="27" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
  <text x="370" y="96" text-anchor="middle" fill="#0F294A" font-size="7.8" font-weight="700">UPI (NPCI, VPA/QR, 24x7 Instant, Rs 1L) | IMPS (Instant, Rs 5L) | NEFT (24x7 Half-Hour Batches, No Min) | RTGS (Real-Time, Min Rs 2L)</text>
  <text x="370" y="107" text-anchor="middle" fill="#475569" font-size="7.4">Digital Token / e-Cash (Chaum Blind Signature anonymity) | Smart Card (EMV chip stores offline key) | e-Cheque (Digital Signature)</text>
</svg>"""


def svg_ssl_vs_set_security() -> str:
    return """<svg viewBox="0 0 740 128" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="scArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#C41414"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="120" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="190" y="19" text-anchor="middle" fill="#0F294A" font-size="10.0" font-weight="700">SSL/TLS vs SET Dual Digital Signature (PYQ!)</text>

  <rect x="16" y="27" width="348" height="39" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="190" y="41" text-anchor="middle" fill="#1E3A8A" font-size="8.4" font-weight="700">SSL / TLS (Transport Layer Security — Port 443)</text>
  <text x="190" y="53" text-anchor="middle" fill="#334155" font-size="7.4">Encrypts link Client &lt;-&gt; Merchant ONLY; NO 3-party isolation</text>
  <text x="190" y="62" text-anchor="middle" fill="#C41414" font-size="7.2" font-weight="700">Merchant CAN read customer Card No! Fast, Universal HTTPS</text>

  <rect x="16" y="72" width="348" height="44" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="190" y="86" text-anchor="middle" fill="#065F46" font-size="8.4" font-weight="700">SET (Secure Electronic Transaction — Visa / Mastercard)</text>
  <text x="190" y="98" text-anchor="middle" fill="#334155" font-size="7.3">Uses Dual Digital Signature: H(H(PI) || H(OI)) signed with Private Key</text>
  <text x="190" y="109" text-anchor="middle" fill="#059669" font-size="7.2" font-weight="700">Merchant sees Order ONLY (No Card!) | Bank sees Card ONLY (No Order!)</text>

  <rect x="378" y="16" width="346" height="100" rx="6" fill="#FFFFFF" stroke="#C41414" stroke-width="1.2"/>
  <rect x="378" y="16" width="346" height="20" rx="4" fill="#0F294A"/>
  <text x="551" y="29" text-anchor="middle" fill="#FFFFFF" font-size="8.9" font-weight="700">Network Defense: Dual Firewall + DMZ Topology</text>

  <rect x="388" y="47" width="66" height="36" rx="4" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.1"/>
  <text x="421" y="63" text-anchor="middle" fill="#9F1239" font-size="7.9" font-weight="700">Internet</text>
  <text x="421" y="74" text-anchor="middle" fill="#475569" font-size="6.9">MitM / DDoS</text>
  <line x1="455" y1="65" x2="467" y2="65" stroke="#C41414" stroke-width="1.4" marker-end="url(#scArr)"/>

  <rect x="469" y="47" width="76" height="36" rx="4" fill="#FFFBEB" stroke="#D97706" stroke-width="1.1"/>
  <text x="507" y="62" text-anchor="middle" fill="#92400E" font-size="7.8" font-weight="700">DMZ Zone</text>
  <text x="507" y="74" text-anchor="middle" fill="#334155" font-size="7.0">Public Web Srv</text>
  <line x1="546" y1="65" x2="558" y2="65" stroke="#C41414" stroke-width="1.4" marker-end="url(#scArr)"/>

  <rect x="560" y="47" width="74" height="36" rx="4" fill="#EFF6FF" stroke="#0369A1" stroke-width="1.1"/>
  <text x="597" y="62" text-anchor="middle" fill="#1E3A8A" font-size="7.8" font-weight="700">Firewall 2</text>
  <text x="597" y="74" text-anchor="middle" fill="#334155" font-size="7.0">Stateful / Proxy</text>
  <line x1="635" y1="65" x2="647" y2="65" stroke="#C41414" stroke-width="1.4" marker-end="url(#scArr)"/>

  <rect x="649" y="47" width="66" height="36" rx="4" fill="#F0FDF4" stroke="#15803D" stroke-width="1.1"/>
  <text x="682" y="62" text-anchor="middle" fill="#14532D" font-size="7.8" font-weight="700">Internal DB</text>
  <text x="682" y="74" text-anchor="middle" fill="#15803D" font-size="6.9">Card / ERP</text>

  <text x="551" y="101" text-anchor="middle" fill="#334155" font-size="7.3" font-weight="700">PKI: Hash + Sender Private Key = Digital Signature (Integrity + Non-Repudiation)</text>
  <text x="551" y="111" text-anchor="middle" fill="#6D28D9" font-size="7.1">X.509 Certificate issued by CA binds User Identity to Public Key</text>
</svg>"""


def svg_marketing_checkout_funnel() -> str:
    return """<svg viewBox="0 0 740 108" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="mkArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0D7377"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="19" text-anchor="middle" fill="#0F294A" font-size="10.0" font-weight="700">E-Commerce Digital Marketing, Conversion Funnel &amp; Order Fulfilment Pipeline</text>

  <rect x="16" y="30" width="124" height="44" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="78" y="45" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">1. Traffic &amp; Ads</text>
  <text x="78" y="57" text-anchor="middle" fill="#334155" font-size="7.2">SEO (Organic), SEM</text>
  <text x="78" y="68" text-anchor="middle" fill="#0369A1" font-size="7.1">Affiliate, Social, Email</text>
  <line x1="142" y1="52" x2="158" y2="52" stroke="#0D7377" stroke-width="1.5" marker-end="url(#mkArr)"/>

  <rect x="160" y="30" width="124" height="44" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="222" y="45" text-anchor="middle" fill="#065F46" font-size="8.2" font-weight="700">2. Personalization</text>
  <text x="222" y="57" text-anchor="middle" fill="#334155" font-size="7.2">AI Recommendations</text>
  <text x="222" y="68" text-anchor="middle" fill="#059669" font-size="7.1">Catalog &amp; Reviews</text>
  <line x1="286" y1="52" x2="302" y2="52" stroke="#0D7377" stroke-width="1.5" marker-end="url(#mkArr)"/>

  <rect x="304" y="30" width="132" height="44" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.2"/>
  <text x="370" y="45" text-anchor="middle" fill="#92400E" font-size="8.2" font-weight="700">3. Cart &amp; Checkout</text>
  <text x="370" y="57" text-anchor="middle" fill="#C41414" font-size="7.2" font-weight="700">Cart Abandonment Risk!</text>
  <text x="370" y="68" text-anchor="middle" fill="#334155" font-size="7.1">Hidden Fees / Slow UX</text>
  <line x1="438" y1="52" x2="454" y2="52" stroke="#0D7377" stroke-width="1.5" marker-end="url(#mkArr)"/>

  <rect x="456" y="30" width="128" height="44" rx="5" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="520" y="45" text-anchor="middle" fill="#4C1D95" font-size="8.2" font-weight="700">4. Fulfilment &amp; SCM</text>
  <text x="520" y="57" text-anchor="middle" fill="#334155" font-size="7.2">Warehouse Pick-Pack</text>
  <text x="520" y="68" text-anchor="middle" fill="#6D28D9" font-size="7.1">Last-Mile Delivery / Track</text>
  <line x1="586" y1="52" x2="602" y2="52" stroke="#0D7377" stroke-width="1.5" marker-end="url(#mkArr)"/>

  <rect x="604" y="30" width="120" height="44" rx="5" fill="#F0FDF4" stroke="#15803D" stroke-width="1.2"/>
  <text x="664" y="45" text-anchor="middle" fill="#14532D" font-size="8.2" font-weight="700">5. CRM &amp; Retention</text>
  <text x="664" y="57" text-anchor="middle" fill="#334155" font-size="7.2">Returns / Reverse Log</text>
  <text x="664" y="68" text-anchor="middle" fill="#15803D" font-size="7.1">Loyalty, CSAT &amp; ORM</text>

  <text x="370" y="92" text-anchor="middle" fill="#0F294A" font-size="7.5" font-weight="700">KPI Formulas: Conversion Rate = (Orders/Visits)*100  |  Cart Abandon = 1 - (Paid/Carts)  |  AOV = Revenue/Orders</text>
</svg>"""
