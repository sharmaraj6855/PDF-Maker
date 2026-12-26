"""Generate BPSC TRE 4.0 MarksAnalysis & Cheat PDFs for Subjects 5-8 + DEMO sample materials."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_tre4_engine import BASE_CSS, ROOT, build_cheat_pdf, build_marks_analysis_pdf, render_html_to_pdf

BASE_OUT = os.path.join(ROOT, "BPSC TRE 4.0")
DEMO_DIR = os.path.join(ROOT, "DEMO")


def run_part2():
    # =========================================================================
    # 5. Database_Management_and_SQL
    # =========================================================================
    s5 = "Database_Management_and_SQL"
    d5 = os.path.join(BASE_OUT, s5)
    p = build_marks_analysis_pdf(
        os.path.join(d5, f"{s5}_MarksAnalysis.pdf"),
        s5,
        "Database Management & Structured Query Language",
        "Syllabus Scope: Relational Model & Keys, DDL/DML/Constraints, Joins, GROUP BY/HAVING, Math/Text/Date/Aggregate SQL Functions & Python-SQL",
        (14, 12, 12, 12),
        "Stable 12–14 Questions (~15% of Core CS)! BPSC consistently pairs basic Relational Model definitions (Degree/Cardinality, Candidate vs Primary Keys) with practical SQL output traps (`COUNT(*)` vs `COUNT(col)`, `WHERE` vs `HAVING`, `SUBSTR`/`INSTR` 1-based indexing in MySQL, and Natural Join column elimination).",
        [
            ("SQL Queries: Clauses, GROUP BY & Joins", 4, 4, 4, 4, "High", "WHERE/IN/BETWEEN/LIKE, NULL, Cartesian/Equi/Natural Join, GROUP BY, HAVING"),
            ("SQL Functions (Math, Text, Date, Agg)", 3, 3, 3, 3, "High", "POWER/ROUND/MOD, UPPER/MID/INSTR/TRIM, NOW/MONTHNAME, COUNT(*) vs COUNT(col)"),
            ("Relational Data Model & Keys", 3, 2, 2, 2, "High", "Relation, Tuple, Attribute, Domain, Degree, Cardinality, Primary/Candidate/FK"),
            ("DDL, DML & Integrity Constraints", 2, 2, 2, 2, "Medium", "CREATE/ALTER/DROP, INSERT/UPDATE/DELETE, NOT NULL/UNIQUE/PRIMARY KEY"),
            ("Python–SQL Database Connectivity", 2, 1, 1, 1, "Medium", "mysql.connector, cursor(), execute(), fetchone/fetchall, rowcount, commit()"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "14 Qs — Focused on Relational Key definitions, DDL vs DML classification, and basic SELECT-WHERE syntax."),
            ("TRE 2.0 (Dec 2023)", "12 Qs — Shifted to `HAVING` vs `WHERE`, `CHAR(n)` vs `VARCHAR(n)`, and Join degree/cardinality calculations!"),
            ("TRE 3.0 (Jul 2024)", "12 Qs — Tested MySQL `MID()/SUBSTR()/INSTR()` 1-indexed outputs, `COUNT(*)` NULL handling, and `fetchall()` list-of-tuples return type."),
        ],
        [
            "Cardinality of Cartesian Product A × B = `rows(A) × rows(B)`, Degree = `cols(A) + cols(B)`; Natural Join eliminates duplicate join columns!",
            "PG-Depth SQL: `COUNT(*)` counts rows INCLUDING NULLs, whereas `COUNT(col)`, `SUM(col)`, `AVG(col)` IGNORE NULL values cleanly!",
            "MySQL strings in `MID()/SUBSTR()/LEFT()/INSTR()` are **1-indexed** (`SUBSTR('COMPUTER', 4, 3)` → `'PUT'`, NOT `'MPUT'`!).",
        ],
        [
            "Practice Degree & Cardinality math on 2-table Joins & Cartesian Products daily.",
            "Know exact clause execution order: `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY`.",
            "Never forget `conn.commit()` after `INSERT/UPDATE/DELETE` in Python-SQL connectivity questions!",
        ],
    )
    print("Built:", p)

    c5_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Relational Model, Degree, Cardinality &amp; Keys</h2>
        <ul class="pts">
          <li><strong>Terms:</strong> Table = <em>Relation</em> | Row = <em>Tuple/Record</em> | Column = <em>Attribute/Field</em> | Allowed Values = <em>Domain</em>.</li>
          <li><strong>Degree:</strong> Number of <strong>Columns</strong> (attributes). &nbsp;|&nbsp; <strong>Cardinality:</strong> Number of <strong>Rows</strong> (tuples).</li>
          <li><strong>Super Key:</strong> Any col set uniquely identifying rows. <strong>Candidate Key:</strong> Minimal Super Key (all eligible PKs).</li>
          <li><strong>Primary Key:</strong> Chosen unique + NOT NULL key (1 per table). <strong>Alternate Key:</strong> Candidate Keys − Primary Key.</li>
          <li><strong>Foreign Key:</strong> References PK/Unique of parent table (enforces Referential Integrity; CAN contain NULL/duplicates!).</li>
        </ul>
        <div class="formula-strip"><strong>Join Size Formula:</strong> For Table R (m rows, c1 cols) &amp; S (n rows, c2 cols):<br>
          Cartesian Product (R × S): <strong>Rows = m × n</strong>, <strong>Degree = c1 + c2</strong> | Natural Join removes 1 shared col!</div>
      </div>
      <div class="card cheat-sec">
        <h2>2. SQL Sublanguages, `CHAR` vs `VARCHAR` &amp; Clauses</h2>
        <ul class="pts">
          <li><strong>DDL (Auto-commit, Structure):</strong> `CREATE`, `ALTER`, `DROP`, `TRUNCATE`.</li>
          <li><strong>DML (Data):</strong> `INSERT`, `UPDATE`, `DELETE` | <strong>DQL:</strong> `SELECT` | <strong>TCL:</strong> `COMMIT`, `ROLLBACK`.</li>
          <li><strong>`CHAR(n)` vs `VARCHAR(n)`:</strong> `CHAR(10)` fixed length (pads spaces); `VARCHAR(10)` variable length (saves space).</li>
          <li><strong>Wildcards (`LIKE`):</strong> `%` = zero or more chars | `_` = <strong>exact 1 single character</strong> (`'A_'` = 2-letter starting with A).</li>
          <li><strong>NULL Rule:</strong> NEVER write `col = NULL` (always Unknown)! Always use **`IS NULL`** or **`IS NOT NULL`**.</li>
        </ul>
        <div class="trap-box"><strong>WHERE vs HAVING:</strong> <code>WHERE</code> filters individual rows BEFORE grouping (no aggregate fns allowed); <code>HAVING</code> filters groups AFTER <code>GROUP BY</code>!</div>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. MySQL Functions Cheat Matrix (1-Indexed Strings!)</h2>
        <table class="cheat-tbl">
          <tr><th>Category</th><th>Functions &amp; Exact Output Examples</th></tr>
          <tr><td><strong>Math</strong></td><td><code>POWER(2,3)→8</code> | <code>ROUND(15.768, 1)→15.8</code> | <code>ROUND(156, -1)→160</code> | <code>MOD(17,5)→2</code></td></tr>
          <tr><td><strong>Text</strong></td><td><code>UCASE/UPPER('ai')→'AI'</code> | <code>LCASE/LOWER()</code> | <code>LENGTH('hi')→2</code> | <code>TRIM(' x ')→'x'</code><br><code>MID/SUBSTR('PYTHON', 3, 2)→'TH'</code> | <code>LEFT('AI',1)→'A'</code> | <code>INSTR('PROGRAM','OG')→3</code></td></tr>
          <tr><td><strong>Date</strong></td><td><code>NOW()</code> (datetime) | <code>DATE(NOW())</code> | <code>YEAR('2024-07-19')→2024</code> | <code>MONTH()→7</code><br><code>MONTHNAME()→'July'</code> | <code>DAY()→19</code> | <code>DAYNAME()→'Friday'</code></td></tr>
          <tr><td><strong>Aggregate</strong></td><td><code>MAX(), MIN(), SUM(), AVG(), COUNT(col)</code> ignore NULLs!<br><strong><code>COUNT(*)</code> counts ALL rows INCLUDING NULL rows!</strong></td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. Python–SQL Interface (`mysql.connector`)</h2>
        <pre class="code">import mysql.connector as mc
con = mc.connect(host="localhost", user="root",
                 passwd="pw", database="school")
cur = con.cursor()
cur.execute("SELECT name FROM stu WHERE marks &gt;= %s", (80,))
row1 = cur.fetchone()       # Returns 1 tuple (or None)
rest = cur.fetchall()       # Returns list of tuples [...]
print("Rows fetched:", cur.rowcount)
cur.execute("INSERT INTO stu VALUES (105, 'Asha', 91)")
con.commit()                # MANDATORY for INSERT/UPDATE/DELETE!
con.close()</pre>
        <ul class="pts">
          <li><code>fetchone()</code> → single tuple; <code>fetchmany(n)</code> → list of `n` tuples; <code>fetchall()</code> → list of all remaining tuples.</li>
        </ul>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d5, f"{s5}_Cheat.pdf"), s5,
        "Database Management & Structured Query Language",
        "Cheat Sheet: Keys, Degree/Cardinality, Clauses, MySQL 1-Indexed Functions & Python Connector",
        c5_html,
        [
            ("Column marks = [10, NULL, 20, NULL]: COUNT(*) vs COUNT(marks)?", "COUNT(*) = 4 | COUNT(marks) = 2 | AVG(marks) = 30/2 = 15!"),
            ("Output of ROUND(456.78, -2) in SQL?", "500 (negative 2nd arg rounds left of decimal point!)"),
            ("Output of INSTR('INFORMATICS', 'MAT')?", "6 (MySQL string positions ALWAYS start at 1!)"),
            ("Can a relation have multiple Primary Keys?", "NO — 1 Primary Key per table (can be composite), multiple Candidate Keys!"),
            ("DELETE vs DROP vs TRUNCATE?", "DELETE = DML (rows, rollbackable); TRUNCATE = DDL (all rows fast); DROP = removes schema!"),
            ("In SQL query order, which runs first: WHERE or GROUP BY?", "FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY"),
        ],
    )
    print("Built:", p)

    # =========================================================================
    # 6. Computer_Networks
    # =========================================================================
    s6 = "Computer_Networks"
    d6 = os.path.join(BASE_OUT, s6)
    p = build_marks_analysis_pdf(
        os.path.join(d6, f"{s6}_MarksAnalysis.pdf"),
        s6,
        "Computer Networks & Web Services",
        "Syllabus Scope: ARPANET, Media & Switching, Devices, PAN/LAN/MAN/WAN, Topologies, Protocols, HTML/XML, DNS & Browsers",
        (12, 10, 10, 10),
        "Consistent 10–12 Questions (~12.5% of Part III)! TRE 1.0 focused on basic LAN/WAN definitions and topologies; TRE 2.0 & 3.0 aggressively tested Port Numbers (HTTP 80, HTTPS 443, FTP 20/21, SMTP 25, POP3 110, Telnet 23), OSI Layer vs Device mapping (Switch=L2 MAC, Router=L3 IP), Cable limits/bandwidth, and Circuit vs Packet Switching.",
        [
            ("Network Protocols & Port Numbers", 3, 3, 3, 3, "High", "HTTP/HTTPS, FTP, PPP, SMTP, POP3, TCP/IP, TELNET, VoIP, GSM/GPRS/WLL"),
            ("Devices, OSI Layers & Switching", 3, 3, 3, 3, "High", "Hub (L1), Switch (L2 MAC), Router (L3 IP), Gateway (L7), Circuit vs Packet"),
            ("Web Services, HTML/XML & Browsers", 2, 2, 2, 2, "High", "WWW, HTML vs XML, DNS resolution, URL anatomy, Static vs Dynamic, Cookies"),
            ("Transmission Media, Networks & Topologies", 3, 1, 1, 1, "Medium", "Twisted Pair, Coaxial, Fiber-Optic, Microwave/RF, PAN/LAN/MAN/WAN, Star/Bus/Mesh"),
            ("Evolution & Data Comm Basics", 1, 1, 1, 1, "Low", "ARPANET (1969), NSFNET, bps vs Baud, Bandwidth, IP Address basics"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "12 Qs — Emphasized network types (PAN/LAN/MAN/WAN), Mesh cable formula n(n-1)/2, and Hub vs Switch basics."),
            ("TRE 2.0 (Dec 2023)", "10 Qs — Shifted to protocol pairs (`SMTP` send vs `POP3` receive), RJ45 connector pins (8 pins), and Optical Fiber Total Internal Reflection."),
            ("TRE 3.0 (Jul 2024)", "10 Qs — Tested PG depth on TCP vs UDP, Classful IPv4 ranges, MAC 48-bit vs IPv4 32-bit vs IPv6 128-bit, and XML vs HTML differences!"),
        ],
        [
            "Know exact Port Numbers & Layer mapping cold — nearly every BPSC paper pairs 2–3 protocols against port numbers.",
            "Mesh Topology formula: Links = `n(n-1)/2`, Ports per node = `n - 1` (highest fault tolerance & highest cost).",
            "Distinguish **Gateway** (connects two dissimilar protocols/architectures) vs **Router** (routes packets across IP networks) vs **Bridge/Switch** (filters LAN frames via MAC).",
        ],
        [
            "Memorize the full Port Table: FTP(20/21), SSH(22), Telnet(23), SMTP(25), DNS(53), HTTP(80), POP3(110), IMAP(143), HTTPS(443).",
            "Practice IPv4 Class A (1–126), B (128–191), C (192–223) + Private ranges (10.x, 172.16–31.x, 192.168.x).",
            "Review HTML (fixed tags, presentation) vs XML (user-defined tags, data transport/storage, case-sensitive).",
        ],
    )
    print("Built:", p)

    c6_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Evolution, Switching &amp; Transmission Media</h2>
        <ul class="pts">
          <li><strong>Timeline:</strong> <strong>ARPANET</strong> (1969 DoD) → <strong>NSFNET</strong> (1980s academic backbone) → <strong>INTERNET</strong> (TCP/IP global network).</li>
          <li><strong>Bandwidth vs Data Rate:</strong> Bandwidth in Hz (analog) / bps (channel capacity); Baud = signal changes/sec.</li>
          <li><strong>Circuit Switching:</strong> Dedicated physical path BEFORE talk (PSTN phone call; fixed delay, wastes idle bandwidth).</li>
          <li><strong>Packet Switching:</strong> Splits data into discrete packets routed dynamically (Internet; store-and-forward, shares links!).</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Media Type</th><th>Key Physics &amp; Exam Fact</th></tr>
          <tr><td><strong>Twisted Pair (UTP/STP)</strong></td><td>Cheap LAN cabling (Cat5e/6, RJ45 8-pin, ~100m max, EMI sensitive)</td></tr>
          <tr><td><strong>Coaxial Cable</strong></td><td>Copper core + braided shield; Cable TV &amp; thicknet; moderate EMI resist</td></tr>
          <tr><td><strong>Fiber-Optic</strong></td><td><strong>Total Internal Reflection</strong> of light; Gbps–Tbps, immune to EMI, ~km span!</td></tr>
          <tr><td><strong>Wireless</strong></td><td><strong>Radio Waves</strong> (omni, walls pass) | <strong>Microwave</strong> (Line-of-Sight dishes) | <strong>Infrared</strong> (TV remote, short LoS)</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>2. Network Devices, Types &amp; Topologies</h2>
        <table class="cheat-tbl">
          <tr><th>Device</th><th>Layer / Address</th><th>Core Role</th></tr>
          <tr><td><strong>Repeater</strong></td><td>Physical (L1)</td><td>Regenerates weak signal cleanly</td></tr>
          <tr><td><strong>Hub</strong></td><td>Physical (L1)</td><td>Dumb multi-port repeater — broadcasts to ALL ports!</td></tr>
          <tr><td><strong>Switch / Bridge</strong></td><td>Data Link (L2 MAC)</td><td>Smart unicast forwarding using MAC table (48-bit)</td></tr>
          <tr><td><strong>Router</strong></td><td>Network (L3 IP)</td><td>Best-path routing between LANs via IP tables (32/128-bit)</td></tr>
          <tr><td><strong>Gateway</strong></td><td>All Layers (L7)</td><td>Translates between dissimilar network protocols</td></tr>
          <tr><td><strong>Modem / NIC / RJ45</strong></td><td>L1 / L2</td><td>Modulator-Demodulator; Ethernet card (MAC); 8-pin jack</td></tr>
        </table>
        <ul class="pts">
          <li><strong>Types (Scale):</strong> <strong>PAN</strong> (Bluetooth &lt;10m) &lt; <strong>LAN</strong> (&lt;1–5km) &lt; <strong>MAN</strong> (City, Cable TV) &lt; <strong>WAN</strong> (Country/Internet).</li>
          <li><strong>Topologies:</strong> <strong>Bus</strong> (single backbone + terminators), <strong>Star</strong> (central Switch; easy debug), <strong>Tree</strong> (hierarchical), <strong>Mesh</strong> (`n(n-1)/2` links).</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Essential Protocols, Ports &amp; Mobile Tech</h2>
        <table class="cheat-tbl">
          <tr><th>Protocol</th><th>Port</th><th>Role &amp; Transport</th></tr>
          <tr><td><strong>FTP</strong></td><td>20 / 21 (TCP)</td><td>File upload/download (20 Data, 21 Control)</td></tr>
          <tr><td><strong>TELNET / SSH</strong></td><td>23 / 22 (TCP)</td><td>Remote terminal login (SSH encrypts!)</td></tr>
          <tr><td><strong>SMTP</strong></td><td>25 (TCP)</td><td><strong>SEND / Push</strong> Email (Client→Server / Server→Server)</td></tr>
          <tr><td><strong>DNS</strong></td><td>53 (UDP/TCP)</td><td>Translates Domain Name (`google.com`) → IP</td></tr>
          <tr><td><strong>HTTP / HTTPS</strong></td><td>80 / 443 (TCP)</td><td>Web pages (HTTPS uses SSL/TLS encryption)</td></tr>
          <tr><td><strong>POP3 / IMAP</strong></td><td>110 / 143 (TCP)</td><td><strong>RECEIVE / Pull</strong> Email (IMAP syncs folders on server)</td></tr>
        </table>
        <ul class="pts">
          <li><strong>PPP:</strong> Point-to-Point serial link protocol | <strong>VoIP:</strong> Voice calls over IP packets | <strong>GSM/GPRS/WLL:</strong> 2G TDMA cellular, packet data, Wireless Local Loop.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Web Services, HTML vs XML &amp; Browsers</h2>
        <ul class="pts">
          <li><strong>URL Anatomy:</strong> `https://www.bpsc.bih.nic.in:443/home.html` → `Scheme://Domain:Port/Path`.</li>
          <li><strong>HTML vs XML:</strong> <strong>HTML</strong> displays data (predefined tags, case-insensitive); <strong>XML</strong> stores/transports data (user-defined tags, strict nesting, case-sensitive!).</li>
          <li><strong>Static vs Dynamic Web:</strong> Static serves fixed `.html` files as stored; Dynamic builds HTML per request using Python/PHP/DB!</li>
          <li><strong>Browsers, Cookies &amp; Add-ons:</strong> <strong>Cookie</strong> = tiny text file stored on client for session/preferences; <strong>Add-on/Extension</strong> adds browser features cleanly.</li>
        </ul>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d6, f"{s6}_Cheat.pdf"), s6,
        "Computer Networks & Web Services",
        "Cheat Sheet: Switching, Media, Devices vs OSI Layers, Port Numbers, HTML vs XML & DNS",
        c6_html,
        [
            ("Links needed for 6 nodes in Full Mesh topology?", "n(n−1)/2 = 6×5/2 = 15 cables (5 ports per node)!"),
            ("Protocol used to SEND mail vs DOWNLOAD mail?", "Send = SMTP (Port 25); Download = POP3 (110) / IMAP (143)"),
            ("Switch vs Hub collision domain?", "Hub = 1 shared collision domain (broadcast); Switch = 1 per port!"),
            ("MAC address size vs IPv4 vs IPv6?", "MAC = 48 bits (6 Bytes Hex) | IPv4 = 32 bits | IPv6 = 128 bits"),
            ("HTML vs XML — which enforces closing tags strictly?", "XML is case-sensitive & strictly requires balanced closing tags!"),
            ("127.0.0.1 is reserved for what purpose?", "Loopback address (localhost self-testing without NIC hardware)"),
        ],
    )
    print("Built:", p)

    # =========================================================================
    # 7. Society_Law_and_Ethics
    # =========================================================================
    s7 = "Society_Law_and_Ethics"
    d7 = os.path.join(BASE_OUT, s7)
    p = build_marks_analysis_pdf(
        os.path.join(d7, f"{s7}_MarksAnalysis.pdf"),
        s7,
        "Society, Law and Ethics (Societal Impacts)",
        "Syllabus Scope: Digital Footprints, Netiquettes, IPR (Copyright/Patent/Trademark), FOSS Licenses, Cybercrime, Malware, E-Waste & Indian IT Act",
        (5, 6, 6, 5),
        "High accuracy scoring booster (~5–6 Qs, ~6.3% of Part III)! Virtually zero numerical calculation — points are won by cleanly distinguishing **Copyright vs Patent vs Trademark**, **GPL vs MIT/Apache**, **Active vs Passive Footprints**, **Phishing vs Ransomware vs Trojan**, and **Indian IT Act 2000 Sections**!",
        [
            ("IPR, Plagiarism & FOSS Licenses", 2, 2, 2, 2, "High", "Copyright (70/60 yrs), Patent (20 yrs), Trademark (10 yrs), GPL vs Apache vs CC"),
            ("Cybercrime, Safety & Malware", 1, 2, 2, 1, "High", "Phishing, Ransomware, Eavesdropping, Virus vs Worm vs Trojan vs Adware"),
            ("Indian IT Act 2000 & E-Waste", 1, 1, 1, 1, "Medium", "IT Act 2000 (amended 2008), Digital Signatures, Sec 66, E-Waste 3R disposal"),
            ("Digital Footprints, Netizen & Ethics", 1, 1, 1, 1, "Medium", "Active vs Passive Footprints, Cyberbullying/Trolls, Gender & Disability inclusion"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "5 Qs — Direct definitions on Phishing, Plagiarism, and Copyright vs Trademark."),
            ("TRE 2.0 (Dec 2023)", "6 Qs — Added FOSS license distinctions (GPL copyleft vs Apache permissive) and Active vs Passive Digital Footprints."),
            ("TRE 3.0 (Jul 2024)", "6 Qs — Tested IT Act 2000 enactment date (17 Oct 2000), Trojan vs Worm replication, and E-Waste heavy metal hazards (Lead/Mercury/Cadmium)."),
        ],
        [
            "India IPR Durations: **Copyright** = Lifetime + 60 years (India); **Patent** = 20 years; **Trademark** = 10 years (renewable indefinitely!).",
            "GPL (GNU General Public License) requires derivative works to stay **Open Source (Copyleft)**, whereas Apache/MIT permit proprietary closed-source reuse!",
            "Worm replicates standalone over networks; Virus needs a host executable file; Trojan disguises itself as useful software!",
        ],
        [
            "Keep a 1-page side-by-side comparison table of IPR + Malware + IT Act sections — easy 5/5 marks in under 2 minutes!",
            "Know exact definitions of Active Digital Footprint (posts/emails you share) vs Passive (cookies/IP logs recorded silently).",
        ],
    )
    print("Built:", p)

    c7_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Digital Footprints, Netizen &amp; Ethical Inclusion</h2>
        <ul class="pts">
          <li><strong>Active Digital Footprint:</strong> Data intentionally shared online (social posts, filling forms, sending emails).</li>
          <li><strong>Passive Digital Footprint:</strong> Data collected automatically without active action (browser cookies, IP logs, search tracking).</li>
          <li><strong>Net Etiquettes:</strong> No ALL CAPS (shouting), respect privacy, avoid spam/fake news, cite authors before reposting.</li>
          <li><strong>Gender &amp; Disability Inclusion:</strong> Provide assistive tech (screen readers, Braille displays, voice input) &amp; inclusive STEM access.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. IPR (Intellectual Property) &amp; FOSS Licensing</h2>
        <table class="cheat-tbl">
          <tr><th>IPR / License</th><th>Protects What?</th><th>Duration / Core Rule</th></tr>
          <tr><td><strong>Copyright</strong></td><td>Books, code text, music, art</td><td>Life + 60 yrs (India); auto-granted on creation</td></tr>
          <tr><td><strong>Patent</strong></td><td>New technical inventions</td><td><strong>20 Years</strong> from filing; must disclose publicly</td></tr>
          <tr><td><strong>Trademark</strong></td><td>Logos, brand names, slogans (™/®)</td><td><strong>10 Years</strong> (renewable forever)</td></tr>
          <tr><td><strong>GPL License</strong></td><td>Copyleft FOSS</td><td>Modified code MUST stay open source under GPL</td></tr>
          <tr><td><strong>Apache / MIT</strong></td><td>Permissive FOSS</td><td>Allows commercial closed-source derivatives with credit</td></tr>
          <tr><td><strong>Creative Commons</strong></td><td>Creative content sharing</td><td>CC-BY (credit), NC (non-commercial), ND, SA</td></tr>
        </table>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Cybercrime &amp; Malware Classification</h2>
        <ul class="pts">
          <li><strong>Phishing:</strong> Fake bank/govt emails or look-alike URLs tricking victims into revealing passwords/OTPs.</li>
          <li><strong>Eavesdropping:</strong> Secretly sniffing unencrypted network traffic (MITM).</li>
          <li><strong>Ransomware:</strong> Encrypts victim files &amp; demands payment (Bitcoin/ransom) for decryption key.</li>
          <li><strong>Identity Theft / Cyberbullying / Trolling:</strong> Impersonation or intentional online harassment.</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Malware</th><th>Key Mechanism</th></tr>
          <tr><td><strong>Virus</strong></td><td>Attaches to host program/doc; needs user action to spread</td></tr>
          <tr><td><strong>Worm</strong></td><td><strong>Standalone self-replicating</strong> across network (no host!)</td></tr>
          <tr><td><strong>Trojan Horse</strong></td><td>Disguises as legitimate freeware/game; opens backdoor</td></tr>
          <tr><td><strong>Adware / Spyware</strong></td><td>Floods pop-up ads / secretly logs keystrokes &amp; data</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. E-Waste Management &amp; Indian IT Act</h2>
        <ul class="pts">
          <li><strong>E-Waste Toxic Hazards:</strong> <strong>Lead</strong> (CRT solder → brain/kidney), <strong>Mercury</strong> (switches/LCD), <strong>Cadmium</strong> (batteries), <strong>BFRs</strong>.</li>
          <li><strong>3Rs Disposal:</strong> Reduce → Reuse (donate working PCs) → Recycle via authorized CPCB dismantlers (NEVER burn or landfill!).</li>
          <li><strong>Indian IT Act, 2000 (Amended 2008):</strong>
            <ul>
              <li>Enacted: Passed June 2000, effective <strong>17 Oct 2000</strong>.</li>
              <li>Legally recognizes electronic records &amp; Digital Signatures.</li>
              <li>Key Offences: Sec 65 (Tampering source docs), Sec 66 (Hacking/Computer offences), Sec 66C (Identity theft), Sec 66D (Cheating by impersonation), Sec 66F (Cyber terrorism).</li>
            </ul>
          </li>
        </ul>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d7, f"{s7}_Cheat.pdf"), s7,
        "Society, Law and Ethics (Societal Impacts)",
        "Cheat Sheet: Active/Passive Footprints, IPR Terms, GPL vs Apache, Malware, E-Waste & IT Act 2000",
        c7_html,
        [
            ("Plagiarism vs Copyright Infringement?", "Plagiarism = ethical theft (uncredited work); Copyright = legal crime!"),
            ("Validity duration of a Patent vs Trademark in India?", "Patent = 20 years (non-renewable) | Trademark = 10 years (renewable)"),
            ("Which malware self-replicates WITHOUT needing a host file?", "Worm (Virus needs a host file; Trojan looks benign & doesn't self-replicate)"),
            ("Which FOSS license forces derivatives to remain open source?", "GNU GPL (Strong Copyleft) — unlike MIT/Apache!"),
            ("Main legal framework in India governing cybercrime?", "Information Technology Act, 2000 (amended in 2008)"),
            ("Best safe way to dispose broken PCs / batteries?", "Certified E-waste recycling center (prevents Lead/Mercury soil leach)"),
        ],
    )
    print("Built:", p)

    # =========================================================================
    # 8. Emerging_Trends
    # =========================================================================
    s8 = "Emerging_Trends"
    d8 = os.path.join(BASE_OUT, s8)
    p = build_marks_analysis_pdf(
        os.path.join(d8, f"{s8}_MarksAnalysis.pdf"),
        s8,
        "Emerging Trends (AI, IoT, Cloud & Blockchain)",
        "Syllabus Scope: AI/ML/NLP, AR vs VR, Robotics, Big Data 5Vs, IoT/Sensors/Smart Cities, Cloud SaaS/IaaS/PaaS, Grid & Blockchain",
        (4, 5, 6, 6),
        "Fast-growing modern syllabus block rising from 4 Qs (TRE 1.0) → 6 Qs (TRE 3.0 & TRE 4.0)! Questions emphasize **SaaS vs PaaS vs IaaS ownership distinctions**, **AR vs VR**, **Big Data 5 Vs**, **Cloud vs Grid Computing**, and **Blockchain immutability & IoT sensors**.",
        [
            ("Cloud Computing (SaaS/PaaS/IaaS) & Grid", 1, 2, 2, 2, "High", "Service models, Private/Public/Hybrid cloud, Data vs Compute Grid"),
            ("AI, Machine Learning, NLP & Robotics", 1, 1, 2, 2, "High", "Supervised/Unsupervised/RL, NLP tokenization/translation, Actuators/Sensors"),
            ("IoT, Smart Cities & AR/VR Immersive Tech", 1, 1, 1, 1, "Medium", "WoT (Web of Things), Sensor types, Augmented vs Virtual Reality"),
            ("Big Data Characteristics & Blockchain", 1, 1, 1, 1, "Medium", "5 Vs (Volume, Velocity, Variety, Veracity, Value), Distributed Ledger/Blocks"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "4 Qs — Direct cloud service acronym matching (SaaS vs IaaS) and VR headset basics."),
            ("TRE 2.0 (Dec 2023)", "5 Qs — Added Big Data 5 Vs identification and Supervised vs Unsupervised ML examples."),
            ("TRE 3.0 (Jul 2024)", "6 Qs — Tested Blockchain cryptographic block linking, IoT vs Web of Things (WoT), and Grid vs Cloud architecture!"),
        ],
        [
            "Cloud Responsibility Ladder: **IaaS** gives VMs/Storage (AWS EC2); **PaaS** gives OS+Runtime for devs (Google App Engine, Heroku); **SaaS** gives ready software in browser (Gmail, Google Docs)!",
            "NLP sits at the intersection of AI + Linguistics (speech-to-text, sentiment, chatbots, translation).",
            "Blockchain links blocks via cryptographic hashes (`Prev_Hash`) in a decentralized append-only P2P ledger.",
        ],
        [
            "Memorize concrete real-world examples for IaaS, PaaS, and SaaS — BPSC loves 'Identify the Cloud model for Google Colab / AWS EC2 / MS Office 365'.",
            "Know all 5 Vs of Big Data AND distinguish AR (adds digital overlay onto real world — Pokemon Go) from VR (100% synthetic simulated world).",
        ],
    )
    print("Built:", p)

    c8_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. AI, ML, NLP, AR/VR &amp; Robotics</h2>
        <ul class="pts">
          <li><strong>Artificial Intelligence (AI):</strong> Simulating human intelligence using Knowledge Bases &amp; inference rules.</li>
          <li><strong>Machine Learning (ML):</strong> Learning patterns from data:
            <ul>
              <li><strong>Supervised:</strong> Labeled `(X, y)` pairs (Regression, Classification).</li>
              <li><strong>Unsupervised:</strong> Unlabeled data (K-Means Clustering, Association).</li>
              <li><strong>Reinforcement:</strong> Trial-and-error rewards/penalties (Game AI, Robots).</li>
            </ul>
          </li>
          <li><strong>NLP:</strong> Text/speech understanding (Siri, Google Translate, Sentiment Analysis).</li>
          <li><strong>AR vs VR:</strong> <strong>AR (Augmented)</strong> overlays virtual graphics onto REAL view (Snapchat filters, HUD); <strong>VR (Virtual)</strong> immerses 100% inside computer-built 3D world (Oculus headset).</li>
          <li><strong>Robotics:</strong> Mechanical body + <strong>Sensors</strong> (input) + Controller + <strong>Actuators</strong> (motors/action).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Cloud Models (SaaS / PaaS / IaaS) &amp; Grid</h2>
        <table class="cheat-tbl">
          <tr><th>Model</th><th>Provider Manages</th><th>Real-World Examples</th></tr>
          <tr><td><strong>IaaS</strong></td><td>Servers, Storage, VMs, Networking</td><td>AWS EC2, Google Compute Engine, Azure VM</td></tr>
          <tr><td><strong>PaaS</strong></td><td>IaaS + OS + Runtime + DB Tools</td><td>Google App Engine, Heroku, Firebase</td></tr>
          <tr><td><strong>SaaS</strong></td><td>Entire App (ready for end users)</td><td>Gmail, Google Docs, Microsoft 365, Canva</td></tr>
        </table>
        <ul class="pts">
          <li><strong>Cloud vs Grid Computing:</strong> <strong>Cloud</strong> = Elastic on-demand pay-per-use commercial services (centralized data centers); <strong>Grid</strong> = Loosely coupled heterogeneous PCs pooling idle CPU for 1 scientific task!</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Big Data (The 5 Vs) &amp; Blockchain</h2>
        <ul class="pts">
          <li><strong>Big Data 5 Vs:</strong>
            <ul>
              <li><strong>Volume:</strong> Massive scale (Terabytes → Zettabytes).</li>
              <li><strong>Velocity:</strong> High ingestion speed (live IoT/social streams).</li>
              <li><strong>Variety:</strong> Structured (SQL), Semi (JSON/XML), Unstructured (Video).</li>
              <li><strong>Veracity:</strong> Trustworthiness / noise / messy missing values.</li>
              <li><strong>Value:</strong> Business insights extracted from raw data!</li>
            </ul>
          </li>
          <li><strong>Blockchain:</strong> Shared <strong>immutable distributed ledger</strong>. Each block stores `[Data + Timestamp + Prev_Block_Hash]`; tampering breaks downstream hashes!</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. IoT, Sensors &amp; Smart Cities</h2>
        <ul class="pts">
          <li><strong>IoT (Internet of Things):</strong> Physical devices embedded with microcontrollers, <strong>Sensors</strong> (Temp, Ultrasonic, LDR, PIR) &amp; internet connectivity exchanging data automatically.</li>
          <li><strong>WoT (Web of Things):</strong> Lets IoT devices talk over standard Web HTTP/REST APIs in one browser interface.</li>
          <li><strong>Smart Cities:</strong> Smart Traffic (adaptive signals), Smart Grids (automated meters), Smart Waste bins (fill sensors), Smart Parking!</li>
        </ul>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d8, f"{s8}_Cheat.pdf"), s8,
        "Emerging Trends (AI, IoT, Cloud & Blockchain)",
        "Cheat Sheet: AI/ML/NLP, AR vs VR, Big Data 5Vs, SaaS/PaaS/IaaS, Grid & Blockchain",
        c8_html,
        [
            ("Google Docs & Gmail belong to which Cloud service model?", "SaaS (Software as a Service)"),
            ("Heroku / Google App Engine belong to which model?", "PaaS (Platform as a Service)"),
            ("AWS EC2 virtual machines belong to which model?", "IaaS (Infrastructure as a Service)"),
            ("Key difference between AR and VR?", "AR enhances real world with overlays; VR replaces reality with simulated 3D!"),
            ("Why is Blockchain tamper-proof?", "Each block stores the cryptographic hash of the previous block + P2P consensus"),
            ("Which V of Big Data refers to data accuracy & noise?", "Veracity (Volume=size, Velocity=speed, Variety=formats, Value=insight)"),
        ],
    )
    print("Built:", p)


def build_demo_folder():
    """Create completely standalone DEMO/ sample materials outside output/."""
    os.makedirs(DEMO_DIR, exist_ok=True)

    # 1. Master Weightage & Study Sample PDF
    master_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>DEMO SAMPLE PACKAGE  •  FRESH TEMPLATE</span>
      <span class="pill">BPSC TRE 4.0 SAMPLE MATERIAL</span>
    </div>
    <h1>BPSC TRE 4.0 PGT CS — Master Weightage &amp; Prep Sample</h1>
    <p>Sample Executive Roadmap across all 8 NCERT/PG CS Subjects (80-Marks Technical Section)</p>
  </div>
  <div class="kpi-row">
    <div class="kpi"><div class="k-lbl">Total Exam</div><div class="k-val">150 Marks</div></div>
    <div class="kpi orange"><div class="k-lbl">Core CS (Part III)</div><div class="k-val">80 Marks</div></div>
    <div class="kpi green"><div class="k-lbl">Core Subjects</div><div class="k-val">8 Units</div></div>
    <div class="kpi"><div class="k-lbl">Target Cutoff Goal</div><div class="k-val">62+ / 80 CS</div></div>
  </div>
  <div class="card">
    <h2>Complete 80-Mark Subject Distribution (TRE 1.0 → Expected TRE 4.0)</h2>
    <table>
      <tr><th>#</th><th>Subject Folder Name</th><th style="text-align:center">TRE 1.0</th><th style="text-align:center">TRE 2.0</th><th style="text-align:center">TRE 3.0</th><th style="text-align:center">TRE 4.0 Exp</th><th>Top Focus Area</th></tr>
      <tr><td>1</td><td><strong>Computer_Systems_and_Organisation</strong></td><td style="text-align:center">14</td><td style="text-align:center">14</td><td style="text-align:center">13</td><td style="text-align:center;color:#EA580C;font-weight:800">14 (17.5%)</td><td>Boolean Laws, Number Conversions, Memory/OS</td></tr>
      <tr><td>2</td><td><strong>Computational_Thinking_and_Programming</strong></td><td style="text-align:center">18</td><td style="text-align:center">17</td><td style="text-align:center">16</td><td style="text-align:center;color:#EA580C;font-weight:800">16 (20.0%)</td><td>Python Output Snippets, Slicing, Lists/Dicts</td></tr>
      <tr><td>3</td><td><strong>Computational_Thinking_and_Programming_2</strong></td><td style="text-align:center">9</td><td style="text-align:center">10</td><td style="text-align:center">10</td><td style="text-align:center;color:#EA580C;font-weight:800">10 (12.5%)</td><td>Scope/Args, Text Modes, Seek/Tell, Pickle/CSV</td></tr>
      <tr><td>4</td><td><strong>Data_Handling_using_Pandas</strong></td><td style="text-align:center">4</td><td style="text-align:center">6</td><td style="text-align:center">7</td><td style="text-align:center;color:#EA580C;font-weight:800">7 (8.8%)</td><td>loc vs iloc, Series NaN alignment, Matplotlib</td></tr>
      <tr><td>5</td><td><strong>Database_Management_and_SQL</strong></td><td style="text-align:center">14</td><td style="text-align:center">12</td><td style="text-align:center">12</td><td style="text-align:center;color:#EA580C;font-weight:800">12 (15.0%)</td><td>Keys, Joins, GROUP BY/HAVING, 1-idx SQL Fns</td></tr>
      <tr><td>6</td><td><strong>Computer_Networks</strong></td><td style="text-align:center">12</td><td style="text-align:center">10</td><td style="text-align:center">10</td><td style="text-align:center;color:#EA580C;font-weight:800">10 (12.5%)</td><td>Ports, Router vs Switch, Media, HTML vs XML</td></tr>
      <tr><td>7</td><td><strong>Society_Law_and_Ethics</strong></td><td style="text-align:center">5</td><td style="text-align:center">6</td><td style="text-align:center">6</td><td style="text-align:center;color:#EA580C;font-weight:800">5 (6.3%)</td><td>IPR Terms, GPL vs Apache, Malware, IT Act 2000</td></tr>
      <tr><td>8</td><td><strong>Emerging_Trends</strong></td><td style="text-align:center">4</td><td style="text-align:center">5</td><td style="text-align:center">6</td><td style="text-align:center;color:#EA580C;font-weight:800">6 (7.5%)</td><td>SaaS/PaaS/IaaS, Big Data 5Vs, IoT, Blockchain</td></tr>
      <tr style="background:#EEF2FF;font-weight:800"><td colspan="2">TOTAL CORE COMPUTER SCIENCE (PART III)</td><td style="text-align:center">80 Q</td><td style="text-align:center">80 Q</td><td style="text-align:center">80 Q</td><td style="text-align:center;color:#1E1B4B">80 Q (100%)</td><td>Top 4 Subjects ≈ 65% of Technical Score!</td></tr>
    </table>
  </div>
  <div class="callout"><strong>Sample Folder Notice:</strong> This <code>DEMO/</code> folder demonstrates standalone, fresh exam-analytics formatting completely separate from <code>output/</code> rules.</div>
</body></html>"""
    p1 = render_html_to_pdf(
        master_html,
        os.path.join(DEMO_DIR, "Sample_Master_Syllabus_Overview.pdf"),
        "DEMO Sample Material  |  Standalone Exam Analytics Template",
        "demo_master",
    )
    print("Built DEMO PDF 1:", os.path.join(DEMO_DIR, "Sample_Master_Syllabus_Overview.pdf"), f"({p1} pg)")

    # 2. Sample Quick Revision Card PDF
    card_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>
  <div class="banner cheat">
    <div class="banner-top">
      <span>DEMO SAMPLE CARD  •  1-PAGE FORMAT</span>
      <span class="pill">RAPID PRACTICE SAMPLE</span>
    </div>
    <h1>Sample Daily Practice &amp; Last-Minute Formula Card</h1>
    <p>Example layout showing clean tables, code snippet box, and high-yield exam trap callouts</p>
  </div>
  <div class="two-col">
    <div class="card cheat-sec">
      <h2>Sample Key Formulas &amp; Facts</h2>
      <ul class="pts">
        <li><strong>Memory Rule:</strong> <code>1 PB = 1024 TB = 2⁵⁰ Bytes</code>.</li>
        <li><strong>Mesh Links:</strong> <code>n(n - 1) / 2</code> bidirectional links for <code>n</code> nodes.</li>
        <li><strong>SQL Null Trap:</strong> <code>COUNT(*)</code> counts NULLs; <code>COUNT(col)</code> skips them.</li>
      </ul>
      <div class="formula-strip"><strong>De Morgan Quick Check:</strong> <code>(A + B)' = A' · B'</code> | <code>(A · B)' = A' + B'</code></div>
    </div>
    <div class="card cheat-sec">
      <h2>Sample Dry-Run Snippet</h2>
      <pre class="code">x = [10, 20, 30]
y = x[:]          # Shallow copy (new id!)
y.append(40)
print(len(x), len(y))   # Output: 3 4</pre>
      <div class="trap-box"><strong>Option E Trap:</strong> Remember <code>y = x</code> mutates BOTH lists, whereas <code>x[:]</code> copies!</div>
    </div>
  </div>
</body></html>"""
    p2 = render_html_to_pdf(
        card_html,
        os.path.join(DEMO_DIR, "Sample_QuickRevision_Card.pdf"),
        "DEMO Sample Material  |  Quick Revision Card Layout",
        "demo_card",
    )
    print("Built DEMO PDF 2:", os.path.join(DEMO_DIR, "Sample_QuickRevision_Card.pdf"), f"({p2} pg)")

    with open(os.path.join(DEMO_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write(
            "# DEMO — Standalone Sample Materials\n\n"
            "This folder is an independent sample workspace outside `output/`.\n\n"
            "## Contents\n"
            "- `Sample_Master_Syllabus_Overview.pdf`: Sample cross-subject weightage dashboard template (BPSC TRE 1.0–4.0).\n"
            "- `Sample_QuickRevision_Card.pdf`: Sample 1-page rapid revision card showing formula strips, syntax boxes, and MCQ trap callouts.\n"
        )
    print("Built DEMO README.md")


if __name__ == "__main__":
    run_part2()
    build_demo_folder()

