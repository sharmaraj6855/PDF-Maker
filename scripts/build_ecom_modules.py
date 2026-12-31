"""
Module Builders (Modules 01 to 10) for BPSC TRE 4.0 E-Commerce.
Strictly engineered to fit 1 full crisp A4 page per module without overflowing into sparse pages.
Covers 100% of Modules 1-10 in the syllabus JSON + BPSC TRE / STET Unit 14 verified topics.
"""
from __future__ import annotations

import os
from ecom_notes_engine import (
    TEMP_DIR,
    codeblk,
    pbadge as pb,
    pcluster,
    syn_badge as sb,
)
from ecom_svgs import (
    svg_ecom_models_matrix,
    svg_edi_and_protocols,
    svg_framework_and_3tier,
    svg_marketing_checkout_funnel,
    svg_payment_gateway_flow,
    svg_ssl_vs_set_security,
)


def build_ecom_module_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # ── MODULE 01: Introduction to E-Commerce (1 Page) ────────────────────────
    m01_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.1 Meaning, History (EDI/NSFNET), Core Features &amp; Scope in India</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Electronic Commerce (E-Commerce):</b> Buying and selling goods/services or transmitting funds &amp; data over an electronic network, primarily the Internet. Evolved from <b>1960s–70s EDI &amp; EFT</b> -&gt; <b>1991–95 NSFNET commercialization</b> (Amazon 1994, eBay 1995) -&gt; <b>Mobile/UPI &amp; ONDC era in India</b> (Flipkart, Amazon India, JioMart, NPCI UPI).</div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>7 Unique Characteristics of E-Commerce</h3>
      <ul class="pts">
        <li><b>Ubiquity &amp; Global Reach:</b> Shop 24x7 anywhere beyond borders (virtual <b>Marketspace</b>).</li>
        <li><b>Universal Standards:</b> Shared <b>TCP/IP &amp; HTTP</b> lower market-entry costs.</li>
        <li><b>Richness &amp; Interactivity:</b> Video, AR &amp; two-way chats/reviews boost trust.</li>
        <li><b>Information Density &amp; Personalization:</b> Live price transparency &amp; tailored recs.</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Advantages vs Limitations</h3>
      <ul class="pts">
        <li><b>Pros:</b> Lower overhead, wider catalog, zero queue, easy price comparison, automated billing.</li>
        <li><b>Limits:</b> No physical touch/feel of goods, delivery lag, digital divide, cyber fraud &amp; tech downtime.</li>
        <li><b>Role of IT &amp; Internet:</b> Cloud, APIs, UPI, DBMS &amp; broadband turn local shops into national sellers (ONDC).</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.2 Traditional Commerce vs E-Commerce &amp; E-Commerce vs E-Business</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Comparison Axis</th><th>Traditional Commerce</th><th>E-Commerce</th><th>E-Business (Broader!)</th></tr>
    <tr><td><b>Scope &amp; Boundary</b></td><td>Physical store, face-to-face cash/POS</td><td><b>External monetary buy/sell</b> over Internet</td><td><b>ALL digital enterprise ops</b> (SCM, HR, ERP + E-Com)</td></tr>
    <tr><td><b>Availability &amp; Reach</b></td><td>Fixed hours, local neighborhood catchment</td><td><b>24x7x365 Global reach</b> (Flipkart/Amazon)</td><td>Internal Intranet + Partner Extranet + Public Web</td></tr>
    <tr><td><b>Cost &amp; Documentation</b></td><td>High rent/staff; manual paper invoices</td><td>Automated cart/UPI; marginal cost near zero</td><td>Full ERP/CRM integration eliminates silos</td></tr>
    <tr><td><b>Exam Verdict</b></td><td>Inspection before buying (instant handover)</td><td><b>Subset of E-Business</b> (commerce transactions)</td><td><b>Superset:</b> E-Business &gt; E-Commerce</td></tr>
  </table>
  <div class="ex-box"><b>Real-Life Indian Example:</b> When a student buys textbooks on Flipkart (`E-Commerce`), Flipkart's internal warehouse robotics, HR portal, and supplier ERP scheduling run as `E-Business`. Today India's <b>UPI + ONDC + 4G/5G</b> empowers small kiranas across Bihar &amp; Tier-3 towns to join digital retail effortlessly.</div>
</div>"""
    jobs.append(("01. Intro to E-Commerce", "M01_Intro", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"), "module_label": "MODULE 01 • INTRO TO E-COMMERCE",
        "doc_title": "Module 01: E-Commerce Evolution, Features & Comparisons",
        "subtitle": "History (EDI to ONDC), 7 Characteristics, Traditional vs E-Commerce & E-Commerce vs E-Business",
        "pill": "FOUNDATION • INDIA CONTEXT", "ch_tag": "CH 01", "ch_prio": "MIMP", "body_html": m01_html,
    }))

    # ── MODULE 02: Types & Business Models (1 Page) ──────────────────────────
    m02_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.1 E-Commerce Business Models (B2B to B2E) &amp; Mercantile Process</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_ecom_models_matrix()}</div>
  <table>
    <tr><th>Model</th><th>Participants &amp; Direction</th><th>Signature Exam Trait &amp; Real Examples</th><th>Priority</th></tr>
    <tr><td><b>B2B</b></td><td>Business -&gt; Business</td><td><b>Highest global revenue share (~80%)!</b> Bulk contracts, EDI (`IndiaMART, Udaan, SAP Ariba`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>B2C</b></td><td>Business -&gt; Consumer</td><td>Highest public familiarity; direct retail carts (`Amazon, Flipkart, Nykaa, BigBasket`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>C2C</b></td><td>Consumer -&gt; Consumer</td><td>Peer resale/auctions; platform earns listing/escrow fee (`OLX, Quikr, eBay`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>C2B</b></td><td>Consumer -&gt; Business</td><td>Reverse value: individuals bid/sell skills/stock to firms (`Upwork, Fiverr, Shutterstock`)</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>D2C / B2E</b></td><td>Brand -&gt; Buyer / Firm -&gt; Staff</td><td><b>D2C:</b> No middlemen (`boAt, Lenskart`) · <b>B2E:</b> Intranet payroll/leave portals</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>B2G / G2B / G2C</b></td><td>Govt &lt;-&gt; Firms / Citizens</td><td><b>B2G/G2B:</b> `GeM` e-Tender, GST Portal · <b>G2C:</b> `IRCTC, DigiLocker, UMANG, Passport Seva`</td><td>{pb('MIMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.2 Platform Strategies &amp; Digital Revenue Models</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Marketplace vs Inventory-Led:</b> <b>Marketplace</b> connects third-party sellers charging commission without owning goods (`Amazon India, Flipkart, Zomato` — 100% FDI allowed in India); <b>Inventory-Led</b> buys &amp; stocks goods directly in own warehouse (`BigBasket` owned stock, `Myntra` hybrid brands).</li>
    <li><b>Revenue Models:</b> <b>Commission / Transaction Fee</b> (% per sale), <b>Subscription</b> (recurring `Prime, Netflix`), <b>Subscription + Freemium</b> (free base + paid Pro: `Spotify, LinkedIn`), <b>Advertising / Portal</b> (`Yahoo, Google Shopping`), <b>Auction</b> (forward bid up `eBay` vs B2B reverse bid down), and <b>Dropshipping</b> (supplier ships straight to shopper; zero inventory cost).</li>
  </ul>
</div>"""
    jobs.append(("02. Business & Revenue Models", "M02_Models", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"), "module_label": "MODULE 02 • BUSINESS & REVENUE MODELS",
        "doc_title": "Module 02: E-Commerce Models (B2B/B2C/C2C/D2C) & Revenue",
        "subtitle": "Mercantile Process Phases, Marketplace vs Inventory FDI, Subscription, Freemium & Dropshipping",
        "pill": "HIGH-WEIGHTAGE PYQ", "ch_tag": "CH 02", "ch_prio": "MIMP", "body_html": m02_html,
    }))

    # ── MODULE 03: E-Commerce Framework, I-Way & Architecture (1 Page) ─────────
    m03_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.1 E-Commerce Framework, 5 Pillars, I-Way &amp; 3-Tier Architecture</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_framework_and_3tier()}</div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Ecosystem Actors &amp; Support Pillars</h3>
      <ul class="pts">
        <li><b>People:</b> Buyers, sellers, admins, intermediaries.</li>
        <li><b>Public Policy:</b> Taxes (GST), cyber laws, IPR, privacy.</li>
        <li><b>Marketing &amp; Ads:</b> SEO/SEM, catalog search, promos.</li>
        <li><b>Support Services &amp; Partnerships:</b> Couriers, CAs, Cloud, Payment Gateways &amp; affiliate networks.</li>
        <li><b>I-Way &amp; Governance:</b> Converged telecom/fiber backbone; governed by <b>ISOC, IETF (RFCs), ICANN (DNS/IPs)</b>; started via <b>NSFNET</b>.</li>
      </ul>
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Client-Server vs 3-Tier Web &amp; Order Flow</h3>
      <ul class="pts">
        <li><b>2-Tier Client-Server:</b> Direct UI-to-DB connection (poor scaling &amp; security exposure at web scale).</li>
        <li><b>3-Tier Architecture (Industry Standard):</b> <b>Tier 1</b> UI (Browser/App) -&gt; <b>Tier 2</b> Web/App Server (Nginx + REST Cart/Auth logic) -&gt; <b>Tier 3</b> DBMS (ACID SQL stock locks + Redis cache).</li>
        <li><b>End-to-End Transaction Flow:</b> Browse Catalog -&gt; Reserve Cart -&gt; Gateway Auth -&gt; ACID Order Commit -&gt; OMS Dispatch -&gt; Track &amp; Settle.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.2 Web Servers, Databases &amp; Online Marketplace Scaling</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Role of Web Servers (`Nginx / Apache`) &amp; App Servers:</b> Terminate TLS (`HTTPS`), serve static assets via CDN, balance flash-sale traffic across stateless microservice nodes (`Docker/Kubernetes`), and enforce input validation/session tokens before hitting databases.</li>
    <li><b>Role of Databases &amp; ACID Consistency:</b> Relational SQL stores guarantee atomic inventory decrement during concurrent checkouts (preventing double-selling the last smartphone in stock), while NoSQL/Search indexes (`Elasticsearch`) power fast product filters &amp; personalized catalogs.</li>
  </ul>
</div>"""
    jobs.append(("03. Framework & Architecture", "M03_Framework", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"), "module_label": "MODULE 03 • FRAMEWORK & ARCHITECTURE",
        "doc_title": "Module 03: E-Commerce Framework, I-Way & 3-Tier System Design",
        "subtitle": "Kalakota-Whinston 4 Layers, ISOC/IETF/ICANN Governance, 3-Tier Servers, ACID & Order Flow",
        "pill": "ARCHITECTURE • SYL", "ch_tag": "CH 03", "ch_prio": "MIMP", "body_html": m03_html,
    }))

    # ── MODULE 04: Infrastructure, Protocols, EDI & Corporate Library (1 Page) ─
    m04_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.1 Electronic Data Interchange (EDI), EFT &amp; Web Protocols</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_edi_and_protocols()}</div>
  <table>
    <tr><th>Technology / Protocol</th><th>Core Function in E-Commerce</th><th>Key Standard / Port / Distinction</th><th>Priority</th></tr>
    <tr><td><b>HTTP vs HTTPS</b></td><td>Web page &amp; checkout transport</td><td>HTTP = Port `80` (Plaintext) | <b>HTTPS = Port `443`</b> (TLS + X.509 Cert)</td><td>{pcluster()}</td></tr>
    <tr><td><b>FTP &amp; SMTP &amp; DNS</b></td><td>Catalog file sync, Order emails, Domain lookup</td><td>FTP `20/21` (SFTP `22`) · SMTP `25/587` · DNS `53` (`URL -&gt; IP`)</td><td>{pb('MIMP')}</td></tr>
    <tr><td><b>EDI (X12 / EDIFACT)</b></td><td>Computer-to-computer PO/Invoice exchange</td><td><b>ANSI X12</b> (North America) · <b>UN/EDIFACT</b> (Global) · VAN / AS2</td><td>{pcluster()}</td></tr>
    <tr><td><b>XML vs JSON / APIs</b></td><td>Data interchange &amp; REST API integration</td><td>XML = verbose tags (`SOAP/UBL`) | <b>JSON = compact lightweight REST</b></td><td>{pb('IMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.2 Intranet/Extranet, Cloud, Mobile APIs &amp; Corporate Digital Library</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Internet, Intranet, Extranet &amp; Cloud/APIs</h3>
      <ul class="pts">
        <li><b>Internet:</b> Public WWW; <b>Intranet:</b> Private employee net; <b>Extranet:</b> VPN/partner access for suppliers.</li>
        <li><b>Cloud &amp; Mobile:</b> Auto-scaling servers survive festive sales; mobile SDKs call payment/shipping <b>REST APIs</b>.</li>
        <li><b>EFT (Electronic Fund Transfer):</b> Paperless digital money routing across bank clearing houses.</li>
      </ul>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Corporate Digital Library &amp; EDI Legal Security</h3>
      <ul class="pts">
        <li><b>Corporate Digital Library (`Syllabus`):</b> Structured enterprise warehouse indexing PDFs, contracts, specs &amp; catalog metadata for instant internal search.</li>
        <li><b>EDI Legal/Security (`Syllabus`):</b> Trading Partner Agreements (TPA) + AS2 S/MIME encryption &amp; signed MDN non-repudiation receipts prevent spoofing.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("04. Infrastructure, Protocols & EDI", "M04_Infra", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"), "module_label": "MODULE 04 • INFRASTRUCTURE, PROTOCOLS & EDI",
        "doc_title": "Module 04: Internet Protocols, EDI (X12/EDIFACT), XML/JSON & APIs",
        "subtitle": "HTTP/HTTPS, FTP/SMTP/DNS, TCP/IP, VAN vs AS2, EFT, Cloud & Corporate Digital Library",
        "pill": "EDI STANDARDS • PYQ", "ch_tag": "CH 04", "ch_prio": "MIMP", "body_html": m04_html,
    }))

    # ── MODULE 05: Electronic Payment Systems & Gateway Flow (1 Page) ─────────
    m05_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.1 Electronic Payment Instruments &amp; Gateway Processing Pipeline</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_payment_gateway_flow()}</div>
  <table>
    <tr><th>Payment System</th><th>Settlement Speed &amp; Hours</th><th>Transaction Limit &amp; Key Exam Feature</th><th>Priority</th></tr>
    <tr><td><b>UPI (NPCI)</b></td><td>Instant Real-Time (`24x7`)</td><td>Rs `1 Lakh` normal (Tax/IPO/Edu `5L`); VPA &amp; interoperable QR; UPI Lite offline PIN-less</td><td>{pcluster()}</td></tr>
    <tr><td><b>IMPS (NPCI)</b></td><td>Instant Real-Time (`24x7`)</td><td>Up to <b>Rs `5 Lakh`</b> per tx via Account+IFSC or MMID</td><td>{pcluster()}</td></tr>
    <tr><td><b>NEFT (RBI)</b></td><td>Half-Hour Batches (`24x7`, 48/day)</td><td><b>No minimum &amp; no RBI ceiling</b>; ideal for varied retail/corporate payouts</td><td>{pcluster()}</td></tr>
    <tr><td><b>RTGS (RBI)</b></td><td>Real-Time Gross (`24x7`)</td><td><b>Minimum Rs `2 Lakh`!</b> Zero upper cap — high-value B2B treasury settlements</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.2 Cards, Digital Cash Tokens, Wallets, Gateway Auth &amp; COD</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Cards, Digital Cash &amp; Wallets</h3>
      <ul class="pts">
        <li><b>Credit vs Debit:</b> Credit = revolving bank credit billed monthly; Debit = instant bank balance deduction.</li>
        <li><b>Smart Card (EMV):</b> Embedded IC chip &amp; memory (Metro card, SIM) stores encrypted offline cash/keys.</li>
        <li><b>Digital Cash / Tokens:</b> Anonymous e-cash via <b>Chaum's Blind Signature</b> preventing double-spending.</li>
        <li><b>e-Cheque &amp; Wallets:</b> Digital-signed cheque; Wallets (Paytm/PhonePe Full-KYC PPI vs closed brand wallet).</li>
      </ul>
    </div>
    <div class="box box-green" style="margin-bottom:0">
      <h3>Gateway vs Processor, Auth vs Settlement &amp; COD</h3>
      <ul class="pts">
        <li><b>Gateway vs Processor:</b> Gateway captures/encrypts UI checkout (`Razorpay`); Processor routes clearing via card networks (`Visa/RuPay`) between <b>Acquiring &amp; Issuing Banks</b>.</li>
        <li><b>Auth vs Settle:</b> <b>Authorization</b> checks balance/3DS OTP in seconds; <b>Settlement</b> moves funds (`T+1`).</li>
        <li><b>Cash on Delivery (COD):</b> Boosts buyer trust in India, but creates high <b>RTO</b> cancellation &amp; cash-handling cost.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("05. Electronic Payment Systems", "M05_Payments", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"), "module_label": "MODULE 05 • ELECTRONIC PAYMENT SYSTEMS",
        "doc_title": "Module 05: UPI, NEFT/RTGS/IMPS, Smart Cards, e-Cash & Gateways",
        "subtitle": "Payment Gateway Pipeline, RBI/NPCI Limits, Chaum Blind Tokens, EMV, 3D Secure & COD",
        "pill": "PAYMENTS • GATEWAY", "ch_tag": "CH 05", "ch_prio": "MIMP", "body_html": m05_html,
    }))

    # ── MODULE 06: E-Commerce Security, SSL vs SET & Firewalls (1 Page) ───────
    m06_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.1 CIA Triad, PKI Digital Signatures, SSL/TLS vs SET &amp; Firewalls</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_ssl_vs_set_security()}</div>
  <table>
    <tr><th>Security Concept</th><th>How It Works / Formula</th><th>Exact Exam / Practical Guarantee</th><th>Priority</th></tr>
    <tr><td><b>Symmetric Encryption</b></td><td>1 shared secret key (`AES`, `DES`, `3DES`); `N(N-1)/2` keys</td><td>Ultra-fast bulk payload encryption; <b>NO Non-Repudiation</b> alone!</td><td>{pcluster()}</td></tr>
    <tr><td><b>Asymmetric (PKI)</b></td><td>Public + Private key pair (`RSA`, `ECC`); `2N` keys</td><td>Encrypt with Receiver Public Key (`Confidentiality`); Sign with Sender Private Key!</td><td>{pcluster()}</td></tr>
    <tr><td><b>Digital Signature + CA</b></td><td>`Sign = E_Priv(Hash(Msg))` · <b>X.509 Cert</b> by CA</td><td>Provides <b>Authentication + Integrity + Non-Repudiation</b>!</td><td>{pcluster()}</td></tr>
    <tr><td><b>SSL/TLS vs SET (`PYQ`)</b></td><td>TLS secures Client&lt;-&gt;Server | <b>SET uses Dual Signature</b></td><td>TLS lets merchant see card no.; <b>SET hides card from merchant &amp; order from bank!</b></td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.2 Cyber Threats, Firewalls, PCI-DSS &amp; Safe Online Shopping</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Core 6 Requirements:</b> <b>Confidentiality</b> (Encryption), <b>Integrity</b> (Hashes/HMAC), <b>Availability</b> (DDoS CDN protection), <b>Authentication</b> (MFA/OTP — who you are), <b>Authorization</b> (RBAC — what you can do), and <b>Non-Repudiation</b> (Digital Signature).</li>
    <li><b>Major Frauds &amp; Client-Server Threats:</b> <b>Phishing</b> (email), <b>Smishing</b> (SMS), <b>Vishing</b> (voice) stealing OTPs; <b>Identity Theft</b>; <b>MitM</b> eavesdropping; <b>Card Skimming</b>; <b>Data Theft</b> (SQLi). Defenses: <b>Packet Filter</b>, <b>Stateful</b>, &amp; <b>Application Proxy/WAF</b> inside <b>DMZ</b>, <b>PCI-DSS</b> card tokenization (never store CVV), Antivirus, and verifying `https://` padlock.</li>
  </ul>
</div>"""
    jobs.append(("06. E-Commerce Security & SET", "M06_Security", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"), "module_label": "MODULE 06 • E-COMMERCE SECURITY",
        "doc_title": "Module 06: Symmetric/Asymmetric PKI, SSL vs SET & DMZ Firewalls",
        "subtitle": "CIA + Non-Repudiation, Dual Signature Math, X.509 Certs, Phishing/MitM, WAF & PCI-DSS",
        "pill": "SSL vs SET • PYQ", "ch_tag": "CH 06", "ch_prio": "MIMP", "body_html": m06_html,
    }))

    # ── MODULE 07: Applications, E-Governance, SCM & CRM (1 Page) ─────────────
    m07_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.1 Major E-Commerce Domains &amp; Real-World Indian Applications</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <table>
    <tr><th>Application Domain</th><th>Key Operational Workflow</th><th>Prominent Indian / Global Platforms</th></tr>
    <tr><td><b>E-Retailing &amp; Digital Goods</b></td><td>Catalog, filter, cart, instant digital download vs courier dispatch</td><td>Flipkart, Amazon, Nykaa, Kindle, Hotstar, Steam</td></tr>
    <tr><td><b>E-Banking &amp; FinTech</b></td><td>24x7 account ledger, UPI/NEFT, loans, mutual funds</td><td>SBI YONO, HDFC NetBanking, Zerodha, BHIM</td></tr>
    <tr><td><b>E-Auction &amp; E-Procurement</b></td><td>Forward auction (bids up) vs Reverse B2B auction (suppliers bid down + 3-way PO/GRN/Invoice)</td><td>eBay, MSTC, GeM (Govt e-Marketplace), Ariba</td></tr>
    <tr><td><b>E-Ticketing, Travel &amp; Food</b></td><td>Real-time seat/hotel API locks &amp; hyperlocal GPS dispatch</td><td>IRCTC, MakeMyTrip, RedBus, Zomato, Swiggy</td></tr>
    <tr><td><b>E-Learning &amp; E-Governance</b></td><td>MOOCs, assessments; G2C RTI, Aadhaar/PAN, DigiLocker</td><td>SWAYAM, NPTEL, Coursera; UMANG, MCA21</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.2 Supply Chain (SCM), CRM, Inventory, Tracking &amp; Returns</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Supply Chain Management (SCM)</h3>
      <ul class="pts">
        <li><b>Goal:</b> Synchronize raw material -&gt; manufacturing -&gt; warehouse -&gt; buyer delivery at lowest cost.</li>
        <li><b>Bullwhip Effect:</b> Small retail swings amplify upstream; solved via real-time <b>EDI &amp; POS sharing</b>.</li>
        <li><b>JIT &amp; Inventory Mgmt:</b> Automated low-stock reorder alerts prevent stockouts &amp; overstocking.</li>
      </ul>
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>CRM, Order Tracking &amp; Reverse Logistics</h3>
      <ul class="pts">
        <li><b>CRM Types:</b> <b>Operational</b> (tickets/helpdesk), <b>Analytical</b> (churn &amp; CLV mining), <b>Collaborative</b> (shared omnichannel notes).</li>
        <li><b>Order Tracking &amp; Returns:</b> Courier webhooks update live buyer SMS; <b>Reverse Logistics</b> picks up defects, verifies QC, and issues automated wallet/bank refunds.</li>
      </ul>
    </div>
  </div>
  <div class="tip-box"><b>Operational Chain Summary:</b> Electronic Support combines 24x7 self-service FAQs, AI chatbots, and live CRM escalation tickets to preserve buyer retention even when return/refund events occur.</div>
</div>"""
    jobs.append(("07. Apps, SCM, CRM & Fulfilment", "M07_Apps", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"), "module_label": "MODULE 07 • APPLICATIONS, SCM & CRM",
        "doc_title": "Module 07: E-Retailing, E-Gov, Procurement, SCM, CRM & Returns",
        "subtitle": "Forward vs Reverse Auctions, Bullwhip Effect, JIT, Operational/Analytical CRM & Reverse Logistics",
        "pill": "APPLICATIONS • SCM/CRM", "ch_tag": "CH 07", "ch_prio": "IMP", "body_html": m07_html,
    }))

    # ── MODULE 08: Marketing, Conversion Funnel & Operations (1 Page) ─────────
    m08_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.1 Digital Marketing Channels, Funnel &amp; Fulfilment Pipeline</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="svg-box">{svg_marketing_checkout_funnel()}</div>
  <table>
    <tr><th>Marketing Channel</th><th>Core Mechanism</th><th>Cost / Exam Distinction</th><th>Priority</th></tr>
    <tr><td><b>SEO vs SEM (`PYQ`)</b></td><td><b>SEO:</b> Keywords, backlinks, fast CWV | <b>SEM:</b> Sponsored search ads</td><td>SEO = <b>Free organic rank</b>; SEM = <b>Paid PPC clicks</b></td><td>{pb('MIMP')}</td></tr>
    <tr><td><b>Social &amp; Content Mktg</b></td><td>Reels/influencer posts; buying guides &amp; comparison blogs</td><td>Drives high-intent brand discovery &amp; organic backlinks</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>Affiliate &amp; Email Mktg</b></td><td>Tracked referral links; automated cart-recovery &amp; promo drips</td><td>Affiliates paid commission (`CPA/CPS`) ONLY on verified sales!</td><td>{pb('IMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.2 Personalization, Cart Abandonment, Last-Mile &amp; Retention</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Shopping Cart &amp; Abandonment Control</h3>
      <ul class="pts">
        <li><b>Top Abandonment Causes:</b> Unexpected hidden shipping/platform fees, forced registration, slow OTP/checkout, lack of UPI/COD.</li>
        <li><b>Fixes:</b> Guest checkout, transparent upfront fees, 1-click UPI intent, &amp; 1-hour recovery emails.</li>
        <li><b>Recs &amp; AOV:</b> <b>Collaborative Filtering</b> (`bought together`), Upselling &amp; Cross-selling.</li>
      </ul>
    </div>
    <div class="box box-green" style="margin-bottom:0">
      <h3>Fulfilment, CSAT &amp; ORM</h3>
      <ul class="pts">
        <li><b>Order Fulfilment:</b> Warehouse Pick -&gt; Pack -&gt; Dispatch -&gt; <b>Last-Mile Delivery</b> (most expensive leg!).</li>
        <li><b>Customer Retention:</b> Cheaper than new acquisition (`CLV &gt;= 3 * CAC`); driven by loyalty points &amp; easy returns.</li>
        <li><b>ORM (Online Reputation Mgmt):</b> Verified reviews &amp; Q&amp;A act as critical social proof.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("08. Marketing & Business Ops", "M08_Marketing", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"), "module_label": "MODULE 08 • MARKETING & OPERATIONS",
        "doc_title": "Module 08: SEO/SEM, Affiliate Marketing, Checkout & Fulfilment",
        "subtitle": "Personalization, Cart Abandonment Causes, Last-Mile Logistics, AOV/Conversion KPIs & ORM",
        "pill": "FUNNEL • KPI MATH", "ch_tag": "CH 08", "ch_prio": "IMP", "body_html": m08_html,
    }))

    # ── MODULE 09: Legal, Ethical, Tax & Regulatory Framework (1 Page) ────────
    m09_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.1 IT Act 2000, Consumer Rules 2020 &amp; DPDP Act 2023 (India)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Indian Statute / Rule</th><th>Exact Core Sections &amp; Provisions</th><th>Exam &amp; E-Commerce Impact</th><th>Priority</th></tr>
    <tr><td><b>IT Act, 2000</b><br>(Amended 2008)</td><td><b>Sec 4:</b> Electronic records · <b>Sec 5:</b> Digital Signatures · <b>Sec 10A:</b> Valid e-Contracts · <b>Sec 66C:</b> ID Theft · <b>Sec 66D:</b> Cheating · <b>Sec 79:</b> Safe Harbour</td><td>Foundation making online contracts &amp; OTP/PKI signatures legally binding in India!</td><td>{pcluster()}</td></tr>
    <tr><td><b>Consumer Protection Act 2019 &amp; Rules 2020</b></td><td>Mandatory <b>Country of Origin</b>, total price disclosure, <b>Grievance Officer (48h ack / 1-month resolve)</b>, CCPA bans <b>Dark Patterns</b></td><td>Bans hidden cancellation fees, drip pricing &amp; fake seller reviews!</td><td>{pcluster()}</td></tr>
    <tr><td><b>DPDP Act, 2023</b></td><td><b>Data Principal</b> (User) vs <b>Data Fiduciary</b> (Platform); explicit consent + withdrawal; Data Protection Board penalties</td><td>Protects customer PII, addresses &amp; order profiling against unauthorized sharing!</td><td>{pcluster()}</td></tr>
    <tr><td><b>CGST Sec 52 (Tax)</b></td><td><b>TCS (Tax Collected at Source)</b> deducted by E-Commerce Operator (`0.5%` rate) on net taxable third-party seller supplies + HSN invoice</td><td>Brings marketplace seller tax compliance inside GST portal automatically.</td><td>{pb('IMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.2 E-Contracts, IPR Issues &amp; Ethical Practices in E-Commerce</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Types of E-Contracts (Enforceability)</h3>
      <ul class="pts">
        <li><b>Clickwrap (`Strongest`):</b> Active `'I Agree'` click/tick required before checkout.</li>
        <li><b>Browsewrap (`Weak`):</b> Passive footer link (`terms of use`); hard to prove buyer notice.</li>
        <li><b>Shrinkwrap:</b> Terms printed inside sealed software/hardware packaging opened by buyer.</li>
      </ul>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>IPR &amp; Business Ethics</h3>
      <ul class="pts">
        <li><b>Copyright &amp; Patents:</b> Protects UI code, product images, logos (`Trademark`) &amp; algorithms.</li>
        <li><b>Cybersquatting / Typosquatting:</b> Bad-faith lookalike domains (`amaz0n.in`) cheating buyers.</li>
        <li><b>Ethics:</b> No counterfeit listings, paid fake 5-star reviews, or misleading urgency countdowns.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("09. Legal, Tax & Ethics (India)", "M09_Legal", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"), "module_label": "MODULE 09 • LEGAL, TAX & ETHICAL FRAMEWORK",
        "doc_title": "Module 09: IT Act 2000, CPA Rules 2020, DPDP 2023, E-Contracts & GST",
        "subtitle": "Sec 4/5/10A/66C/79, Clickwrap vs Browsewrap, Dark Patterns, TCS & IPR/Cybersquatting",
        "pill": "INDIAN LAWS • PYQ", "ch_tag": "CH 09", "ch_prio": "MIMP", "body_html": m09_html,
    }))

    # ── MODULE 10: Mobile Commerce & Emerging Trends (1 Page) ─────────────────
    m10_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.1 Mobile Commerce (M-Commerce) vs Desktop E-Commerce</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Dimension</th><th>E-Commerce (Desktop / Web)</th><th>M-Commerce (Smartphones / Apps)</th></tr>
    <tr><td><b>Mobility &amp; Ubiquity</b></td><td>Fixed office/home PC or laptop</td><td><b>Pocket-ready anywhere-anytime</b> (instant push alerts)</td></tr>
    <tr><td><b>Localization</b></td><td>Broad city/IP level</td><td><b>GPS &amp; Geofencing (LBS)</b> for exact hyperlocal delivery/coupons</td></tr>
    <tr><td><b>Payments &amp; Auth</b></td><td>Card digits + OTP password</td><td><b>Biometric Face/Fingerprint + 1-tap UPI Intent / QR</b></td></tr>
    <tr><td><b>Challenges</b></td><td>Requires broadband/Wi-Fi desktop</td><td>Tiny screen UI, battery drain &amp; variable mobile networks</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.2 Social/Voice Commerce, AI, Big Data, Cloud, Blockchain &amp; Omnichannel</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Next-Gen Shopping Channels</h3>
      <ul class="pts">
        <li><b>Social Commerce:</b> Buying inside WhatsApp Catalogs, Instagram Shops &amp; Meesho resellers.</li>
        <li><b>Voice Commerce:</b> Hands-free reorders via Alexa/Google Assistant/Siri (`NLP`).</li>
        <li><b>Omnichannel (`BOPIS`):</b> Unified app + web + physical store cart (`Buy Online Pick-up In Store`) vs siloed Multichannel.</li>
        <li><b>AR Virtual Try-On:</b> Lenskart frames / furniture camera placement lowers return rates.</li>
      </ul>
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Core Tech Enablers &amp; Challenges</h3>
      <ul class="pts">
        <li><b>AI &amp; Chatbots:</b> Personalized feeds, dynamic pricing, real-time fraud scoring &amp; 24x7 L1 support.</li>
        <li><b>Big Data &amp; Cloud:</b> Clickstream funnel analytics + elastic cloud scaling for festive sales.</li>
        <li><b>Blockchain:</b> Tamper-proof supply chain provenance &amp; auto-executing <b>Smart Contract</b> escrows.</li>
        <li><b>Challenges:</b> Data privacy, deepfake ads, skill gaps &amp; legacy ERP integration cost.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("10. M-Commerce & Emerging Trends", "M10_Trends", {
        "out_pdf": os.path.join(TEMP_DIR, "m10.pdf"), "module_label": "MODULE 10 • M-COMMERCE & EMERGING TRENDS",
        "doc_title": "Module 10: M-Commerce, Omnichannel (BOPIS), AI, Cloud & Blockchain",
        "subtitle": "LBS Geofencing, Social & Voice Commerce, Big Data Clickstreams, AR Try-On & Smart Contracts",
        "pill": "M-COMMERCE • TRENDS", "ch_tag": "CH 10", "ch_prio": "MIMP", "body_html": m10_html,
    }))

    return jobs
