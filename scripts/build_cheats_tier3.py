"""
Tier 3 Comprehensive 5-8 Page Cheat Book Builder (BPSC TRE 4.0):
  12. 13.Web_Technologies/Web_Cheat.pdf          (5 Pages)
  13. 14.IoT_and_Emerging_Trends/IoT_Cheat.pdf   (5 Pages)
  14. 15.Artificial_Intelligence/AI_Cheat.pdf    (6 Pages)
  15. 16.E_Commerce/ECom_Cheat.pdf               (5 Pages)
  16. 17.Multimedia/Multimedia_Cheat.pdf         (5 Pages)
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_cheat_engine import (
    BPSC_ROOT,
    card,
    codeblk,
    mcq_block,
    pb,
    pcluster,
    render_cheat_batch,
)
import web_svgs
import iot_svgs
import ai_svgs
import ecom_svgs
import mm_svgs


def spec_web() -> dict:
    # 5 full A4 pages for 13.Web_Technologies/Web_Cheat.pdf
    p1 = (
        card("1.1 Internet Architecture, HTTP vs HTTPS, Methods & Status Codes", "MIMP",
             f"<div class='svg-box'>{web_svgs.svg_web_arch_and_http()}</div>"
             f"<table><tr><th>HTTP Method / Code</th><th>Behavior &amp; Idempotency (`PYQ`!)</th><th>Critical Exam Distinction</th><th>Priority</th></tr>"
             f"<tr><td><b>`GET` vs `POST`</b></td><td>`GET`: reads via URL query (cacheable, Idempotent) · `POST`: submits body (non-idemp!)</td><td>Use `POST` for passwords/forms; `PUT` updates full resource idempotently!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Status Codes</b></td><td>`200 OK` · `301 Moved` · <b>`401 Unauth` vs `403 Forbid`</b> · `404 Not Found` · `500 Server Err`</td><td>`4xx` = Client Error; `5xx` = Backend Server Failure!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>DNS, URL &amp; 3-Tier Web</b></td><td>Domain -&gt; IP via DNS (`Port 53`); `HTTP (80)` vs `HTTPS+TLS (443)`</td><td>2-Tier (Client-Server) vs 3-Tier (UI -&gt; App Server -&gt; DB)</td><td>{pb('MIMP')}</td></tr></table>",
             sub="Internet vs WWW, HTTP Request-Response, GET vs POST & 200/401/403/404/500")
    )

    p2 = (
        card("2.1 HTML5 Elements, Forms, Semantic Tags & CSS3 Box Model / Flexbox / Grid", "MIMP",
             f"<div class='svg-box'>{web_svgs.svg_css_box_model()}</div>"
             f"<div class='grid2'>"
             f"<div class='box box-navy'><h3>HTML5 Elements &amp; Semantic Structure</h3><ul class='pts'>"
             f"<li><b>Block vs Inline:</b> `&lt;div, p, h1&gt;` take full width; `&lt;span, a, img&gt;` wrap inline.</li>"
             f"<li><b>HTML5 Semantics:</b> `&lt;header, nav, main, article, section, footer&gt;` + native `&lt;audio&gt;, &lt;video&gt;, &lt;canvas&gt;`.</li>"
             f"<li><b>Forms &amp; Tables:</b> `input types (email/date/radio/checkbox)`, `&lt;select&gt;`, `rowspan` vs `colspan`.</li></ul></div>"
             f"<div class='box box-teal'><h3>CSS3 Specificity, Box Model &amp; Layout</h3><ul class='pts'>"
             f"<li><b>Specificity (`PYQ`!):</b> Inline `style` (`1000`) &gt; <b>`#id` (`100`)</b> &gt; `.class` / `:hover` (`10`) &gt; `tag` (`1`)!</li>"
             f"<li><b>Box Model (`Inside-&gt;Out`):</b> Content -&gt; Padding -&gt; Border -&gt; Margin. (`box-sizing: border-box`!).</li>"
             f"<li><b>Flexbox (1D Row/Col) vs Grid (2D Rows x Cols)</b> + Media Queries (`@media`)!</li></ul></div></div>",
             sub="HTML5 Semantics, rowspan/colspan, CSS Specificity #id > .class & Box Model")
    )

    p3 = (
        card("3.1 JavaScript Fundamentals, DOM Manipulation, Events & Async (`ES6`)", "MIMP",
             f"<div class='svg-box'>{web_svgs.svg_dom_and_events()}</div>"
             f"<table><tr><th>JS Feature</th><th>Exact Rule &amp; Worked Trap (`PYQ`!)</th><th>Priority</th></tr>"
             f"<tr><td><b>`var` vs `let` vs `const`</b></td><td>`var` = Function-scoped &amp; hoisted (`undefined`) · <b>`let/const` = Block-scoped (`TDZ`)!</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>`==` vs `===` (`PYQ`)</b></td><td>`5 == '5'` is `true` (coerces type!) · <b>`5 === '5'` is `false` (strict value+type!)</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>DOM &amp; Event Propagation</b></td><td>`getElementById`, `querySelector`, `addEventListener` · <b>Bubbling (`Target -&gt; Root` default)</b> vs Capture</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Callbacks, Promises &amp; Event Loop</b></td><td>Sync Call Stack -&gt; Microtasks (`Promise.then / async-await`) -&gt; Macrotasks (`setTimeout`)!</td><td>{pb('MIMP')}</td></tr></table>",
             sub="var/let/const Hoisting, Strict ===, DOM Bubbling & Async Promises")
    )

    p4 = (
        card("4.1 Backend APIs (REST/JSON vs XML), Sessions/Cookies & Web Security", "MIMP",
             f"<div class='svg-box'>{web_svgs.svg_rest_soap_security()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Cookies vs `localStorage` vs Sessions:</b> Cookies (`~4 KB`, sent with every HTTP request via headers, `HttpOnly/Secure`) vs `localStorage` (`~5 MB`, persists in browser, NOT sent to server) vs Server Session (`session_id` only in cookie!).</li>"
             f"<li><b>REST (JSON, stateless HTTP verbs `GET/POST/PUT/DELETE`) vs SOAP (verbose XML envelopes).</b></li>"
             f"<li><b>Top Web Security Attacks (`PYQ`):</b> <b>XSS</b> (malicious JS script injection -&gt; escape output), <b>CSRF</b> (forged cross-site cookie action -&gt; SameSite + CSRF token), <b>SQL Injection</b> (use Prepared Statements `?`!), <b>CORS</b> (origin security headers).</li>"
             f"</ul>",
             sub="Cookies vs localStorage vs Session, REST/JSON & XSS/CSRF/SQLi Defenses")
    )

    p5 = (
        card("5.1 Hosting, SEO Basics & Top BPSC TRE Web Technologies PYQs", "PYQ",
             mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "CSS Specificity order from HIGHEST priority to LOWEST (`which style wins on conflict`)?",
                  "<b>A) Inline `style` &gt; `#id` &gt; `.class` &gt; `element`</b> &nbsp; B) `element` &gt; `#id` &gt; `.class` &nbsp; C) `.class` &gt; `#id` &nbsp; D) Equal always",
                  "A) `1000 &gt; 100 &gt; 10 &gt; 1` specificity tuple resolution rule (`!important` overrides)."),
                 ("MIMP", "BPSC TRE PYQ", "Output of JavaScript `console.log(5 == '5', 5 === '5', typeof null)`?",
                  "<b>A) `true false 'object'`</b> &nbsp; B) `true true 'null'` &nbsp; C) `false false 'undefined'` &nbsp; D) Error",
                  "A) Strict `===` skips type coercion; `typeof null === 'object'` is a famous legacy JS quirk!"),
                 ("MIMP", "HTTP / REST", "Which HTTP status code specifically indicates 'Authenticated forbidden / No Permission' vs 'Not Found'?",
                  "<b>A) `403` vs `404`</b> &nbsp; B) `200` vs `500` &nbsp; C) `401` vs `301` &nbsp; D) `502` vs `201`",
                  "A) `401` = Unauthenticated (`login missing`), `403` = Forbidden (`logged in, denied`), `404` = Not Found."),
                 ("MIMP", "Security", "Inserting `HttpOnly` flag on a browser session cookie defends primarily against which attack stealing `document.cookie`?",
                  "<b>A) XSS (Cross-Site Scripting)</b> &nbsp; B) DDoS &nbsp; C) CSS overflow &nbsp; D) SEO crawl",
                  "A) Blocks client-side JavaScript from reading sensitive auth cookies!"),
                 ("IMP", "HTML5 / CSS", "Inside CSS Box Model (`width: 100px; padding: 10px; border: 5px;`), default `content-box` total rendered width?",
                  "<b>A) `130 px` (`100 + 2*10 + 2*5`)</b> &nbsp; B) `100 px` &nbsp; C) `115 px` &nbsp; D) `105 px`",
                  "A) Set `box-sizing: border-box;` so `100px` includes padding and border cleanly!"),
                 ("IMP", "JS Scope", "Difference between `let x` and `var x` inside an `if (true) { ... }` block:",
                  "<b>A) `let` is strictly block-scoped inside `{}`; `var` leaks out to enclosing function/global scope</b> &nbsp; B) Both block-scoped &nbsp; C) `let` compiles to C &nbsp; D) Identical",
                  "A) Modern ES6 prefers `const` by default and `let` for reassignables."),
             ]),
             sub="Verified Web Technologies PYQs (CSS Specificity, JS ===, HTTP Codes & XSS)")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "13.Web_Technologies", "Web_Cheat.pdf"),
        "subject": "Web Technologies",
        "priority_label": "TIER 3 • FULL STACK + SECURITY PYQ",
        "title": "Web Technologies (HTML5, CSS3, JS, REST & Security) — Revision Cheat Book",
        "subtitle": "HTTP Methods/Codes, DNS/3-Tier, Semantic HTML5, CSS Box/Flex/Grid, JS DOM/Promises, REST & XSS/CSRF/SQLi",
        "sections": [
            ("1. Web Architecture, HTTP & Status Codes", "1. HTTP & Arch", "MIMP", p1),
            ("2. HTML5 Semantics & CSS3 Specificity/Box", "2. HTML5 & CSS3", "MIMP", p2),
            ("3. JavaScript DOM, Closures & Async", "3. JS & Async", "MIMP", p3),
            ("4. REST/JSON, Storage & XSS/CSRF/SQLi", "4. API & Sec", "MIMP", p4),
            ("5. Hosting, SEO & Top Web Tech PYQs", "5. Top PYQs", "PYQ", p5),
        ],
    }


def spec_iot() -> dict:
    # 5 full A4 pages for 14.IoT_and_Emerging_Trends/IoT_Cheat.pdf
    p1 = (
        card("1.1 IoT Fundamentals, Industry 4.0, 4 Pillars & 5-Layer Architecture", "MIMP",
             f"<div class='def-box'><b>Internet of Things (Kevin Ashton, 1999):</b> Network of physical smart devices embedded with <b>Sensors, Actuators, Microcontrollers &amp; Connectivity</b> exchanging telemetry autonomously (`M2M` + Web). Powered by <b>4 Pillars: RFID, WSN, M2M &amp; SCADA</b> (`Industry 4.0` cyber-physical factories!).</div>"
             f"<div class='svg-box'>{iot_svgs.svg_iot_5layer_arch()}</div>"
             f"<table><tr><th>3-Layer vs 5-Layer IoT</th><th>Core Responsibilities</th><th>Representative Tech / Hardware</th></tr>"
             f"<tr><td><b>1. Perception (Physical)</b></td><td>Senses environment &amp; triggers physical motion</td><td>DHT11 Temp, Ultrasonic, IR, RFID tags, Stepper/Relay</td></tr>"
             f"<tr><td><b>2. Network / Transport</b></td><td>Routes telemetry packets reliably via Gateways</td><td>Wi-Fi, BLE, Zigbee (`802.15.4`), LoRaWAN, 5G/NB-IoT</td></tr>"
             f"<tr><td><b>3-5. Middleware / App / Biz</b></td><td>Data filtering, Cloud analytics, Dashboards &amp; ROI</td><td>MQTT Broker, AWS IoT, Smart Home / Agri / Grid</td></tr></table>",
             sub="Ashton 1999, Industry 4.0, 3-Layer vs 5-Layer & Perception/Middleware")
    )

    p2 = (
        card("2.1 IoT Communication & Industrial Protocols (`MQTT, CoAP, Zigbee, LoRa`)", "MIMP",
             f"<div class='svg-box'>{iot_svgs.svg_zigbee_protocol_stack()}</div>"
             f"<table><tr><th>Protocol</th><th>Transport &amp; Pattern (`PYQ`!)</th><th>Range / Power / Core Application</th><th>Priority</th></tr>"
             f"<tr><td><b>MQTT</b></td><td><b>TCP (`1883/8883 TLS`) · Publish / Subscribe Broker</b></td><td>Ultra-light `2B` header; telemetry sensors (`QoS 0/1/2`)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>CoAP</b></td><td><b>UDP (`5683/DTLS`) · REST Request/Response</b></td><td>HTTP-like `GET/POST/PUT` on constrained tiny RAM nodes!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>IEEE 802.15.4 / Zigbee</b></td><td>PHY/MAC + Mesh Network (`250 kbps`, `2.4 GHz`)</td><td>10–100m ultra-low-power Smart Home bulbs/meters</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>LoRaWAN / BLE / RFID</b></td><td>Sub-GHz (`10–15 km` LPWAN) / Personal / Passive Tag</td><td>Smart Farms (`LoRa`), Wearables (`BLE`), Toll FASTag (`RFID`)</td><td>{pb('MIMP')}</td></tr>"
             f"<tr><td><b>BACnet / Modbus / SCADA</b></td><td>Industrial RS-485/TCP building &amp; PLC automation</td><td>HVAC buildings (`BACnet`), Factory PLCs (`Modbus/SCADA`)</td><td>{pb('IMP')}</td></tr></table>",
             sub="MQTT Pub/Sub (TCP) vs CoAP REST (UDP), Zigbee Mesh & LPWAN/SCADA")
    )

    p3 = (
        card("3.1 Hardware Nodes (`Arduino vs Raspberry Pi`), Sensors & Web of Things", "MIMP",
             f"<div class='grid2'>"
             f"<div class='box box-navy'><h3>Arduino Uno vs Raspberry Pi (`PYQ`)</h3><ul class='pts'>"
             f"<li><b>Arduino (`ATmega328P` MCU):</b> No OS, runs single C loop, built-in <b>Analog ADC pins</b>, real-time low-power sensor reading.</li>"
             f"<li><b>Raspberry Pi (`ARM SoC` SBC):</b> Full Linux OS, Python/C++, Wi-Fi/HDMI, Digital GPIO ONLY (needs external MCP3008 ADC!), great for Edge gateways!</li></ul></div>"
             f"<div class='box box-teal'><h3>IoT vs Web of Things (`WoT`)</h3><ul class='pts'>"
             f"<li><b>IoT:</b> Hardware + diverse network protocols (`BLE/Zigbee`).</li>"
             f"<li><b>WoT:</b> Exposes every smart thing via standard <b>Web REST APIs, JSON-LD &amp; Thing Descriptions</b> (`W3C`), unifying heterogeneous silos!</li>"
             f"<li><b>Actuators:</b> Convert electrical signal -&gt; physical action (`Servo, Solenoid Valve, DC Motor, Buzzer`).</li></ul></div></div>",
             sub="MCU vs SBC, Analog vs Digital Pins, Actuators & W3C Web of Things")
    )

    p4 = (
        card("4.1 Cloud (`IaaS/PaaS/SaaS`), Edge vs Fog, Big Data (5Vs) & Blockchain", "MIMP",
             f"<div class='svg-box'>{iot_svgs.svg_cloud_models_and_5vs()}</div>"
             f"<div class='svg-box'>{iot_svgs.svg_blockchain_chain()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Edge / Fog vs Cloud Computing:</b> Processing locally on sensor gateway (`Edge/Fog`) slashes latency (`&lt;5 ms` for self-driving braking!) &amp; saves WAN bandwidth vs sending all raw bytes to distant Cloud!</li>"
             f"<li><b>5 Vs of Big Data &amp; Cloud Models:</b> Volume, Velocity, Variety, Veracity, Value | `IaaS` (AWS EC2 VM), `PaaS` (Heroku/AppEngine), `SaaS` (Gmail/Docs).</li>"
             f"<li><b>Blockchain (`Sha-256 + Merkle + PoW/PoS`):</b> Immutable tamper-evident distributed ledger securing IoT supply-chain &amp; Smart Contracts!</li>"
             f"</ul>",
             sub="Edge/Fog Low Latency, Cloud IaaS/PaaS/SaaS, Big Data 5Vs & Blockchain")
    )

    p5 = (
        card("5.1 IoT Security, Smart Grid/5G/Quantum & Top Emerging Tech PYQs", "PYQ",
             mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Lightweight IoT messaging protocol using Publish/Subscribe Broker over TCP (`port 1883`) vs RESTful UDP (`port 5683`):",
                  "<b>A) MQTT (TCP) &amp; CoAP (UDP)</b> &nbsp; B) HTTP &amp; FTP &nbsp; C) Zigbee &amp; SMTP &nbsp; D) DNS &amp; ARP",
                  "A) `MQTT` minimizes overhead via central Broker (`Pub/Sub`); `CoAP` mirrors HTTP over lightweight UDP!"),
                 ("MIMP", "IoT Arch", "Underlying IEEE radio/MAC physical standard beneath Zigbee wireless sensor mesh networks?",
                  "<b>A) IEEE 802.15.4</b> &nbsp; B) IEEE 802.3 Ethernet &nbsp; C) IEEE 802.11ax &nbsp; D) IEEE 754",
                  "A) Zigbee adds Mesh routing (`NWK`) &amp; Application layers atop low-power `IEEE 802.15.4`."),
                 ("MIMP", "Hardware", "True distinction between Arduino Uno and Raspberry Pi 4:",
                  "<b>A) Arduino is a Microcontroller (no OS, built-in Analog input); Raspberry Pi is a Linux SBC (digital GPIO)</b> &nbsp; B) RPi runs no OS &nbsp; C) Arduino runs Windows 11 &nbsp; D) Identical",
                  "A) Match real-time analog sensor nodes to MCU and multi-service edge gateways to RPi!"),
                 ("MIMP", "Computing", "Why do Autonomous Cars run obstacle-braking inference on Edge/Fog nodes instead of remote Cloud servers?",
                  "<b>A) Sub-millisecond ultra-low latency &amp; offline survival</b> &nbsp; B) Higher disk cost &nbsp; C) More network hops &nbsp; D) Slower response",
                  "A) Round-trip WAN cloud latency cannot meet safety-critical braking timelines."),
                 ("IMP", "Trends", "Which 5 characteristics define Big Data (`5 Vs`)?",
                  "<b>A) Volume, Velocity, Variety, Veracity, Value</b> &nbsp; B) Vision, Voice, Video, Vector, Virtual &nbsp; C) RAM, ROM, CPU, GPU, NIC &nbsp; D) SQL, CSV, JSON, XML, HTML",
                  "A) Huge volume streaming at high velocity in mixed formats requiring verified value!"),
                 ("IMP", "Security", "Top IoT botnet threat exploiting unchanged default device passwords (`admin/admin` -> Mirai DDoS)?",
                  "<b>A) Weak Factory Credentials &amp; Unpatched Firmware</b> &nbsp; B) Fiber speed &nbsp; C) HTML5 Canvas &nbsp; D) RGB glow",
                  "A) Enforce unique keys, TLS/DTLS encryption, and signed OTA firmware updates!"),
             ]),
             sub="5G/Digital Twins/Quantum Intro & Verified IoT/Emerging Tech PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "14.IoT_and_Emerging_Trends", "IoT_Cheat.pdf"),
        "subject": "IoT and Emerging Trends",
        "priority_label": "TIER 3 • PROTOCOLS & CLOUD PYQ",
        "title": "IoT & Emerging Engineering Trends — Complete Revision Cheat Book",
        "subtitle": "5-Layer IoT, MQTT vs CoAP, Zigbee (802.15.4), LoRaWAN, Arduino vs RPi, Edge/Fog, Cloud, 5Vs & Blockchain",
        "sections": [
            ("1. IoT Basics, Industry 4.0 & 5-Layer Arch", "1. IoT Layers", "MIMP", p1),
            ("2. Protocols: MQTT, CoAP, Zigbee, LoRa & SCADA", "2. Protocols", "MIMP", p2),
            ("3. Arduino vs RPi, Sensors & Web of Things", "3. HW & WoT", "MIMP", p3),
            ("4. Cloud (IaaS/PaaS/SaaS), Fog, 5Vs & Blockchain", "4. Cloud & Chain", "MIMP", p4),
            ("5. IoT Security, 5G/AI & Top Exam PYQs", "5. Sec & PYQs", "PYQ", p5),
        ],
    }


def spec_ai() -> dict:
    # 6 full A4 pages for 15.Artificial_Intelligence/AI_Cheat.pdf
    p1 = (
        card("1.1 AI Foundations, Turing Test, Chinese Room & Intelligent Agents (M01–M02)", "MIMP",
             f"<div class='def-box'><b>Artificial Intelligence (`John McCarthy, 1956 Dartmouth`):</b> Building rational programs/machines that perceive, reason, learn &amp; act intelligently. <b>Turing Test (`1950`):</b> Operational test of conversational indistinguishability. <b>Chinese Room (`Searle 1980`):</b> Distinguishes <b>Weak AI</b> (symbol simulation) from <b>Strong AI</b> (true conscious understanding).</div>"
             f"<div class='svg-box'>{ai_svgs.svg_agent_and_peas()}</div>"
             f"<ul class='pts'>"
             f"<li><b>ANI (`Narrow`) &lt; AGI (`Human-level`) &lt; ASI (`Super`); Traditional Code vs ML:</b> Rules+Data -&gt; Ans vs Data+Ans -&gt; Learned Model.</li>"
             f"<li><b>PEAS + 5 Agent Types (`PYQ`):</b> Performance, Environment, Actuators, Sensors | (1) Simple Reflex (`current only`), (2) Model-Based (`internal state`), (3) Goal-Based, (4) Utility-Based (`happiness scale`), (5) Learning (`Critic + Problem Generator`).</li>"
             f"<li><b>6 Environment Axes:</b> Observable, Deterministic/Stochastic, Episodic/Sequential, Static/Dynamic, Discrete/Continuous, Single/Multi.</li>"
             f"</ul>",
             sub="1956 Dartmouth, Weak vs Strong AI, PEAS & 5 Agent Architectures")
    )

    p2 = (
        card("2.1 State Space, Uninformed Search (`BFS, DFS, IDDFS, UCS`) & A* Heuristic (M03–M05)", "MIMP",
             f"<table><tr><th>Search Strategy</th><th>Data Structure</th><th>Complete?</th><th>Optimal?</th><th>Time / Space (`b, d, m`)</th><th>Priority</th></tr>"
             f"<tr><td><b>BFS</b></td><td>FIFO Queue</td><td><b>YES</b> (`b&lt;inf`)</td><td><b>YES (`unit`)</b></td><td>`O(b^d)` / <b>`O(b^d)`</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>DFS</b></td><td>LIFO Stack</td><td>NO (loops!)</td><td>NO</td><td>`O(b^m)` / <b>`O(b*m)` Linear!</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>IDDFS (`PYQ`)</b></td><td>Iterative DLS</td><td><b>YES</b></td><td><b>YES (`unit`)</b></td><td>`O(b^d)` / <b>`O(b*d)` Linear!</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>UCS &amp; A* (`PYQ`)</b></td><td>Priority Queue</td><td><b>YES</b> (`+cost`)</td><td><b>YES!</b></td><td>UCS=`g(n)`; <b>A*: `f(n)=g(n)+h(n)`</b></td><td>{pcluster()}</td></tr></table>"
             f"<div class='svg-box'>{ai_svgs.svg_astar_and_search_tree()}</div>"
             f"<ul class='pts'><li><b>A* Optimality (`PYQ`):</b> Tree Search optimal when <b>Admissible `0 &lt;= h(n) &lt;= h*(n)`</b> (never overestimates!); Graph Search optimal when <b>Consistent (`h(u) &lt;= c(u,v)+h(v)`)</b>. <b>Hill Climbing</b> traps (Local Max/Plateau/Ridge) fixed via <b>Simulated Annealing (`exp(-DeltaE/T)`)</b>! <b>AO*</b> solves AND-OR graphs.</li></ul>",
             sub="Complexity Table, IDDFS vs BFS/DFS, A* Admissibility & Hill Climbing")
    )

    p3 = (
        card("3.1 Game Trees (Minimax, Alpha-Beta Pruning) & CSP (M06)", "MIMP",
             f"<div class='svg-box'>{ai_svgs.svg_minimax_alphabeta()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Minimax (`Two-Player Zero-Sum`):</b> MAX maximizes root utility, MIN minimizes it (`O(b^m)` time).</li>"
             f"<li><b>Alpha-Beta Pruning (`PYQ`):</b> Cuts useless branches whenever <b>`alpha &gt;= beta`</b>! Slashes branching time cleanly to <b>`O(b^(m/2))`</b> while ALWAYS returning the <b>EXACT same optimal Root move!</b></li>"
             f"<li><b>CSP (`Variables, Domains, Constraints`):</b> Solved via Backtracking + MRV, Forward Checking &amp; AC-3 Arc Consistency (`Map Coloring, N-Queens, Sudoku`).</li>"
             f"</ul>",
             sub="Zero-Sum Games, alpha >= beta Cutoff Rule & Constraint Satisfaction")
    )

    p4 = (
        card("4.1 Knowledge Representation, FOL Logic, Chaining & Expert Systems (M07–M08)", "MIMP",
             f"<div class='svg-box'>{ai_svgs.svg_kr_and_expert_system()}</div>"
             f"<table><tr><th>Logic / KR / ES Concept</th><th>Core Formula / Direction</th><th>Classic Case / Rule</th><th>Priority</th></tr>"
             f"<tr><td><b>FOL &amp; Inference Rules</b></td><td>`ForAll(x)`, `Exists(x)` · `P-&gt;Q == ~P v Q`</td><td>Modus Ponens (`P-&gt;Q, P =&gt; Q`); Tollens (`~Q =&gt; ~P`); <b>Resolution (CNF refute)</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Forward vs Backward Chaining</b></td><td><b>Forward:</b> Data -&gt; Goal · <b>Backward:</b> Goal -&gt; Facts</td><td><b>XCON</b> (Forward) vs <b>MYCIN</b> (Medical Backward + Certainty Factors)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>KR &amp; Expert Sys Arch</b></td><td>Semantic Nets, Frames (`Slots/Fillers`), Scripts</td><td>ES = <b>KB + Inference Engine + Working Memory + Explanation (`HOW/WHY`)</b>; DENDRAL</td><td>{pcluster()}</td></tr></table>",
             sub="FOL Quantifiers, Resolution CNF, MYCIN/DENDRAL & Frames/Scripts")
    )

    p5 = (
        card("5.1 Machine Learning, Confusion Matrix Metrics, ANNs & Deep Learning (M09–M10)", "MIMP",
             f"<div class='svg-box'>{ai_svgs.svg_ann_activations_and_cm()}</div>"
             f"<div class='fml-box'>Eval Formulas (`PYQ`!): `Acc = (TP+TN)/N` · `Prec = TP/(TP+FP)` · `Recall = TP/(TP+FN)` · <b>`F1 = 2*P*R/(P+R)`</b> | Neuron: `z = sum(wi*xi) + b`</div>"
             f"<ul class='pts'>"
             f"<li><b>ML Paradigms &amp; Traps:</b> Supervised (`KNN, SVM, Trees, Naive Bayes, Logistic Regression = Binary Classification!`) · Unsupervised (`K-Means clustering`) · Reinforcement Learning (`Reward maximization`). <b>Overfitting</b> = High train, Low test (`fix via Regularization/Dropout/Cross-Val`).</li>"
             f"<li><b>ANN &amp; DL:</b> Single Perceptron CANNOT solve non-linear <b>XOR</b> -&gt; needs Multi-Layer Perceptron (`MLP`) + Backpropagation + Gradient Descent! <b>CNN</b> = Images (`Conv + Pool`); <b>RNN/LSTM</b> = Sequences/Text; Activations: `Sigmoid (0,1)`, `Tanh (-1,1)`, `ReLU max(0,z)`, `Softmax`.</li>"
             f"</ul>",
             sub="Supervised/Unsup/RL, Confusion Matrix F1, Perceptron XOR & CNN/RNN")
    )

    p6 = (
        card("6.1 NLP, GenAI (LLMs/RAG), Responsible AI & Top BPSC TRE AI PYQs (M11–M14)", "PYQ",
             f"<ul class='pts'><li><b>NLP (`NLU + NLG`):</b> Tokenize -&gt; Stop-words -&gt; <b>Stemming</b> (`crude chop 'studi'`) vs <b>Lemmatization</b> (`dictionary root 'better'-&gt;'good'`) + POS/NER. <b>GenAI/LLMs:</b> Transformers (`Self-Attention`) + `RAG` reduces hallucination. <b>Ethics:</b> Debiasing, XAI, Privacy &amp; Human Oversight!</li></ul>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "In A* Search (`f(n) = g(n) + h(n)`), condition guaranteeing optimal shortest path in Tree Search?",
                  "<b>A) Admissible `0 &lt;= h(n) &lt;= h*(n)`</b> &nbsp; B) `h(n) &gt; h*(n)` &nbsp; C) `g(n) = 0` &nbsp; D) `h(n) = inf`",
                  "A) Admissible heuristic never overestimates true remaining cost to goal!"),
                 ("MIMP", "Search / RAM", "Which search combines `O(b*d)` linear DFS RAM with BFS completeness &amp; optimality (unit step cost)?",
                  "<b>A) IDDFS (Iterative Deepening DFS)</b> &nbsp; B) BFS `O(b^d)` &nbsp; C) Unbounded DFS &nbsp; D) Hill Climbing",
                  "A) IDDFS repeatedly runs depth-limited DFS increasing depth bound cleanly."),
                 ("MIMP", "Games & ES", "Alpha-Beta cutoff rule AND Chaining direction inside Stanford's MYCIN medical Expert System?",
                  "<b>A) `alpha &gt;= beta` &amp; Backward Chaining</b> &nbsp; B) `alpha &lt; beta` &amp; Forward &nbsp; C) DFS &amp; KNN &nbsp; D) None",
                  "A) Pruning cuts identical subtree choices; MYCIN queries backward from goal diagnosis!"),
                 ("MIMP", "ML Metrics", "Given `TP = 40, FP = 10, FN = 10, TN = 40`: compute `Precision` and `F1-Score`?",
                  "<b>A) `P = 0.80, F1 = 0.80`</b> &nbsp; B) `0.50, 0.40` &nbsp; C) `1.00, 0.50` &nbsp; D) `0.40, 0.80`",
                  "A) `P = 40/50 = 0.8`, `R = 40/50 = 0.8`, Harmonic Mean `F1 = 2*0.8*0.8/1.6 = 0.80`!"),
                 ("IMP", "ANN / XOR", "Why does a Single-Layer Perceptron fail on `XOR`, whereas an MLP solves it cleanly?",
                  "<b>A) XOR is not linearly separable; hidden non-linear layer bends decision boundary</b> &nbsp; B) Too few weights &nbsp; C) Only Step fails &nbsp; D) Needs K-Means",
                  "A) Minsky &amp; Papert (1969) limitation overcome via hidden non-linear activations + Backprop."),
                 ("IMP", "NLP / Logic", "Lemmatization of `'better'` AND inference rule concluding `~P` from `P -&gt; Q` and `~Q`?",
                  "<b>A) `'good'` &amp; Modus Tollens</b> &nbsp; B) `'bet'` &amp; Ponens &nbsp; C) `'best'` &amp; K-Means &nbsp; D) `'bad'`",
                  "A) Dictionary lemma lookup returns `'good'`; contrapositive deduction = Modus Tollens."),
             ]),
             sub="Stemming vs Lemmatization, RAG, Responsible AI & Verified AI PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "15.Artificial_Intelligence", "AI_Cheat.pdf"),
        "subject": "Artificial Intelligence (AI)",
        "priority_label": "TIER 3 • SEARCH, LOGIC & ML PYQ",
        "title": "Artificial Intelligence (AI) — Complete Quick Revision Cheat Book",
        "subtitle": "Agents/PEAS, BFS/DFS/IDDFS/A*, Minimax/Alpha-Beta, FOL/Chaining/MYCIN, ML Confusion Matrix, ANN/CNN & NLP",
        "sections": [
            ("1. AI Pioneers, Turing & Agents (PEAS)", "1. Agents & PEAS", "MIMP", p1),
            ("2. Blind Search, Complexities & A* Algorithm", "2. Search & A*", "MIMP", p2),
            ("3. Minimax, Alpha-Beta Pruning & CSP", "3. Games & CSP", "MIMP", p3),
            ("4. FOL Logic, Resolution, KR & MYCIN", "4. Logic & KR", "MIMP", p4),
            ("5. ML Metrics (F1), Perceptron XOR & DL", "5. ML & Neural", "MIMP", p5),
            ("6. NLP, GenAI, Ethics & Top AI PYQs", "6. NLP & PYQs", "PYQ", p6),
        ],
    }


def spec_ecom() -> dict:
    # 5 full A4 pages for 16.E_Commerce/ECom_Cheat.pdf
    p1 = (
        card("1.1 E-Commerce Foundations, Business Models & Revenue Strategies (M01–M02)", "MIMP",
             f"<div class='def-box'><b>E-Commerce vs E-Business (`PYQ`!):</b> E-Commerce = buying/selling online (`external money txns`); <b>E-Business</b> = ALL digital internal &amp; partner workflows (`ERP, SCM, HR, CRM + E-Commerce`). Key traits: Ubiquity, Global Reach, Universal Standards (`TCP/IP`), Richness, Interactivity, Information Density &amp; Personalization (`ONDC` in India!).</div>"
             f"<div class='svg-box'>{ecom_svgs.svg_ecom_models_matrix()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Models Ranked:</b> <b>B2B (~80% revenue! `IndiaMART, Udaan`)</b> · B2C (`Flipkart, Amazon`) · <b>C2C (`OLX, eBay`)</b> · C2B (`Upwork`) · D2C (`boAt, Lenskart`) · B2G/G2B (`GeM`) · G2C (`IRCTC, DigiLocker, UMANG`) · B2E (Intranet).</li>"
             f"<li><b>Mercantile Phases &amp; Revenue:</b> Pre-Purchase -&gt; Consummation -&gt; Post-Purchase | Marketplace (`0 inventory, 100% FDI`) vs Inventory-Led, Subscription, Freemium, Affiliate, Dropshipping.</li>"
             f"</ul>",
             sub="E-Bus > E-Com, B2B 80% Volume, C2C OLX, D2C, Mercantile & FDI Models")
    )

    p2 = (
        card("2.1 Framework, I-Way, 3-Tier Architecture, Protocols & EDI (M03–M04)", "MIMP",
             f"<div class='svg-box'>{ecom_svgs.svg_framework_and_3tier()}</div>"
             f"<div class='svg-box'>{ecom_svgs.svg_edi_and_protocols()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Kalakota-Whinston 4 Layers &amp; Governance:</b> I-Way (`NSFNET`) + Multimedia + Messaging (`HTTP/EDI`) + Business Services (`SSL/SET`), governed by <b>ISOC, IETF (RFCs), ICANN (DNS/IPs)</b>. Ports: HTTP `80`, HTTPS `443`, FTP `20/21`, SMTP `25/587`, DNS `53`.</li>"
             f"<li><b>EDI (`PYQ`):</b> Zero manual re-keying ERP-to-ERP via <b>ANSI X12</b> (US) &amp; <b>UN/EDIFACT</b> (Global) over <b>VAN / AS2 (HTTPS)</b> + <b>JSON</b> REST APIs + <b>Corporate Digital Library</b>.</li>"
             f"</ul>",
             sub="Kalakota Framework, 3-Tier Architecture, ANSI X12/UN-EDIFACT & VAN/AS2")
    )

    p3 = (
        card("3.1 Electronic Payment Systems & Payment Gateway Flow (M05)", "MIMP",
             f"<div class='svg-box'>{ecom_svgs.svg_payment_gateway_flow()}</div>"
             f"<table><tr><th>Payment Rail / Card</th><th>Hours &amp; Settlement</th><th>RBI / NPCI Limit &amp; Signature Exam Fact</th><th>Priority</th></tr>"
             f"<tr><td><b>UPI (`NPCI`)</b></td><td>Instant Real-Time (`24x7`)</td><td>Rs `1 Lakh` (`5L` tax/IPO); VPA alias &amp; QR; <b>UPI Lite</b> offline PIN-less</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>IMPS (`NPCI`)</b></td><td>Instant Real-Time (`24x7`)</td><td>Up to <b>Rs `5 Lakh`</b> per tx via Acct+IFSC or MMID</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>NEFT vs RTGS (`RBI`)</b></td><td>NEFT: 48 batches/day · RTGS: Gross</td><td>NEFT: <b>No Min</b> · <b>RTGS: Minimum Rs `2 Lakh`!</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Smart Card &amp; e-Cash</b></td><td>EMV Chip offline / Cryptographic</td><td><b>Chaum's Blind Signature</b> hides buyer identity! Auth -&gt; Capture -&gt; Settle (`T+1`)</td><td>{pcluster()}</td></tr></table>",
             sub="UPI/IMPS/NEFT/RTGS Limits, Issuing vs Acquiring Bank, Chaum e-Cash & COD")
    )

    p4 = (
        card("4.1 Security (`SSL vs SET Dual Sig`, PKI, DMZ) & Marketing/SCM/CRM (M06–M08)", "MIMP",
             f"<div class='svg-box'>{ecom_svgs.svg_ssl_vs_set_security()}</div>"
             f"<div class='fml-box'>Security &amp; Funnel Math: `Symm Keys = N(N-1)/2` (`AES`) vs `Asym = 2N` (`RSA`) | `Conv% = (Orders/Visits)*100` | `Abandon% = 1 - Paid/Carts` | `AOV = Rev/Orders`</div>"
             f"<ul class='pts'>"
             f"<li><b>SSL/TLS vs SET (`PYQ`):</b> TLS encrypts link (`merchant reads card!`); <b>SET Dual Digital Signature</b> (`H(H(PI)||H(OI))`) hides Card from Merchant AND Order from Bank! <b>DMZ</b> sits between Packet Filter &amp; Internal Stateful/Proxy Firewall (`PCI-DSS` forbids storing CVV!).</li>"
             f"<li><b>SCM, CRM &amp; Marketing:</b> EDI kills <b>Bullwhip Effect</b>; Reverse Logistics handles returns; <b>SEO (free organic)</b> vs <b>SEM (paid PPC)</b>; Affiliate (`CPA`); Cart abandonment fixes (`Guest Checkout`, zero hidden fees).</li>"
             f"</ul>",
             sub="Symm vs Asym Key Math, SET Dual Signature, DMZ, Bullwhip & SEO vs SEM")
    )

    p5 = (
        card("5.1 Indian E-Commerce Laws, M-Commerce (`BOPIS`) & Top Exam PYQs (M09–M11)", "PYQ",
             f"<table><tr><th>Indian Act / Trend</th><th>Core Sections / Concepts</th><th>Key Compliance / Tech Rule</th></tr>"
             f"<tr><td><b>IT Act, 2000 (2008)</b></td><td>`Sec 4/5` (E-Rec/Sig), <b>`10A` (E-Contracts)</b>, `66C/D`, `79` Safe Harbour</td><td>Clickwrap (`I Agree`) &gt; Browsewrap &gt; Shrinkwrap; Cybersquatting</td></tr>"
             f"<tr><td><b>CPA Rules 2020 &amp; DPDP 2023</b></td><td>Country of Origin, <b>48h ack / 1-mo resolve</b>, No Dark Patterns</td><td>DPDP: Explicit Data Principal consent; <b>CGST Sec 52 `0.5%` TCS</b></td></tr>"
             f"<tr><td><b>M-Commerce &amp; Trends</b></td><td>LBS Geofencing, Biometric UPI, Social/Voice, Blockchain</td><td><b>BOPIS</b> = Buy Online Pick-up In Store (`True Omnichannel`)</td></tr></table>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Protocol using Dual Digital Signatures so Merchant CANNOT see Card No. and Bank CANNOT see Order items?",
                  "<b>A) SET (Secure Electronic Transaction)</b> &nbsp; B) SSL/TLS &nbsp; C) HTTP &nbsp; D) FTP",
                  "A) SET protects both sides mutually using `H(H(PI) || H(OI))`!"),
                 ("MIMP", "BPSC TRE PYQ", "Classify `IndiaMART`, `Amazon`, `OLX`, and `boAt` cleanly:",
                  "<b>A) B2B (~80% vol), B2C, C2C, D2C</b> &nbsp; B) C2C, B2B, B2C &nbsp; C) G2C all &nbsp; D) B2E",
                  "A) B2B wholesale supply contracts account for ~80% of all E-Commerce value."),
                 ("MIMP", "STET / EDI", "Standard North American vs Global UN syntaxes for paperless B2B Electronic Data Interchange (`EDI`):",
                  "<b>A) ANSI X12 &amp; UN/EDIFACT</b> &nbsp; B) HTTP &amp; FTP &nbsp; C) HTML &amp; CSS &nbsp; D) SMTP &amp; DNS",
                  "A) Runs over VAN or secure AS2 (`HTTPS`) directly between corporate ERPs."),
                 ("MIMP", "RBI / Keys", "Minimum RTGS transaction value, Maximum IMPS cap, and pairwise Symmetric keys for `N = 10` entities:",
                  "<b>A) Rs 2 Lakh, Rs 5 Lakh, 45 keys</b> &nbsp; B) Rs 100, 1L, 20 &nbsp; C) Rs 5L, 2L, 100 &nbsp; D) Zero limits",
                  "A) Symmetric pairwise keys = `N*(N-1)/2 = 10*9/2 = 45` (`Asymmetric PKI = 20`)."),
                 ("MIMP", "Indian Laws", "IT Act 2000 section validating E-Contracts &amp; maximum grievance ack hours under CPA E-Commerce Rules 2020:",
                  "<b>A) Sec 10A &amp; 48 hours (1-month resolve)</b> &nbsp; B) Sec 66C &amp; 60 days &nbsp; C) Sec 4 &amp; 1 yr &nbsp; D) Sec 80",
                  "A) Sec 10A prevents rejecting electronic contracts; Rules 2020 enforce transparent grievance redressal."),
                 ("IMP", "Funnel KPI", "20,000 site visits generate 4,000 carts and 1,000 paid orders (Rs 15L total). Find Conversion % &amp; AOV:",
                  "<b>A) 5.0% Conversion &amp; Rs 1,500 AOV</b> &nbsp; B) 20% &amp; Rs 375 &nbsp; C) 2.5% &amp; Rs 750 &nbsp; D) 75% &amp; Rs 150",
                  "A) `1000/20000 = 5%`; `15,00,000 / 1000 = Rs 1,500` (`Cart Abandonment = 75%`)!"),
             ]),
             sub="IT Act 2000, CPA Rules 2020, DPDP 2023, GST TCS, BOPIS & Top E-Com PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "16.E_Commerce", "ECom_Cheat.pdf"),
        "subject": "Fundamentals of E-Commerce",
        "priority_label": "TIER 3 • TRE & STET UNIT 14",
        "title": "Fundamentals of E-Commerce — Complete Quick Revision Cheat Book",
        "subtitle": "Models (B2B/B2C/C2C/D2C), Framework/3-Tier, EDI (X12/EDIFACT), UPI/RTGS, SSL vs SET, Laws & KPIs",
        "sections": [
            ("1. E-Com vs E-Bus, Models & Revenue", "1. Models & Rev", "MIMP", p1),
            ("2. Framework, 3-Tier, Protocols & EDI", "2. Arch & EDI", "MIMP", p2),
            ("3. Payment Rails (UPI/RTGS) & Gateways", "3. Payments", "MIMP", p3),
            ("4. Security (SET/DMZ) & Marketing Funnel", "4. Security/Ops", "MIMP", p4),
            ("5. Indian Laws, M-Commerce & Top PYQs", "5. Laws & PYQs", "PYQ", p5),
        ],
    }


def spec_multimedia() -> dict:
    # 5 full A4 pages for 17.Multimedia/Multimedia_Cheat.pdf
    p1 = (
        card("1.1 Multimedia Elements, Hardware, Optical Storage & Typography (M01–M03)", "MIMP",
             f"<div class='svg-box'>{mm_svgs.svg_mm_elements_and_linearity()}</div>"
             f"<table><tr><th>Hardware / Typography</th><th>Exact Specification / Rule</th><th>Exam Comparison Fact</th><th>Priority</th></tr>"
             f"<tr><td><b>Optical Storage (`PYQ`)</b></td><td><b>CD</b> `700MB (780nm)` · <b>DVD</b> `4.7/8.5GB (650nm)` · <b>BD</b> `25GB (405nm)`</td><td>Shorter wavelength laser focuses finer pits = higher GB!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Sound Card &amp; Open Tools</b></td><td><b>ADC</b> (Mic-&gt;PC) + <b>DAC</b> (PC-&gt;Speaker); Graphics Tablet</td><td><b>GIMP</b> (Raster), <b>Inkscape</b> (Vector), <b>Audacity</b>, <b>Blender</b> (3D)</td><td>{pb('MIMP')}</td></tr>"
             f"<tr><td><b>Text &amp; Typography</b></td><td>7-bit ASCII=`128` · Unicode `&gt;149k`; `TTF/OTF/WOFF2`</td><td><b>Kerning</b> (pair `AV`) vs <b>Tracking</b> (word) vs <b>Leading</b> (line gap); Serif=Print</td><td>{pcluster()}</td></tr></table>",
             sub="5 Elements, Linear vs Hypermedia, Optical Lasers, Open Tools & Typography")
    )

    p2 = (
        card("2.1 Raster vs Vector Graphics, Color Models (`RGB/CMYK/HSV`) & Formats (M04)", "MIMP",
             f"<div class='svg-box'>{mm_svgs.svg_raster_vector_and_colors()}</div>"
             f"<div class='fml-box'>Image Formulas: &nbsp; Colors = `2^b` (`1-bit=2, 8-bit=256, 24-bit=16.77M`) &nbsp;|&nbsp; Raw Bytes = `(W * H * bpp) / 8` &nbsp;|&nbsp; `DPI = Pixels / Inches` (`&gt;=300` Print!)</div>"
             f"<table><tr><th>Format</th><th>Compression &amp; Class</th><th>Transparency &amp; Ideal Use Case</th></tr>"
             f"<tr><td><b>JPEG / PNG</b></td><td>JPEG: <b>Lossy DCT</b> · PNG: <b>Lossless DEFLATE</b></td><td>JPEG = photos (no alpha); <b>PNG = UI logos/text + Alpha!</b></td></tr>"
             f"<tr><td><b>GIF / BMP / TIFF</b></td><td>GIF (`LZW 256-col anim`) · BMP (Raw) · TIFF (Archival)</td><td>BMP huge uncompressed; TIFF lossless multi-page print scans</td></tr>"
             f"<tr><td><b>SVG (`Vector`)</b></td><td><b>W3C XML Math Paths</b></td><td><b>Infinite razor-sharp scaling!</b> Tiny web icons/diagrams</td></tr></table>",
             sub="2^b Colors, File Size Bytes, RGB Additive vs CMYK Subtractive & SVG")
    )

    p3 = (
        card("3.1 Digital Audio (`Nyquist 44.1 kHz`), Audio Formats & MIDI vs MP3 (M05)", "MIMP",
             f"<div class='svg-box'>{mm_svgs.svg_audio_sampling_and_midi()}</div>"
             f"<div class='fml-box'>Nyquist Rule (`PYQ`!): `f_s &gt;= 2 * f_max` (`&lt; 2*f_max` causes Aliasing!) &nbsp;|&nbsp; CD Audio Size = `(44,100 * 16 * 2 * sec) / 8` = `1411.2 kbps` (`~10.1 MiB/min`)</div>"
             f"<ul class='pts'>"
             f"<li><b>Sound Waves &amp; ADC:</b> Frequency (`Hz`) = Pitch; Amplitude (`dB`) = Loudness. ADC runs <b>Sampling (Time) -&gt; Quantization (Bit Depth) -&gt; Encoding</b>.</li>"
             f"<li><b>Formats:</b> <b>WAV</b> (Raw PCM) · <b>FLAC</b> (Lossless ~50% shrink) · <b>MP3/AAC/OGG</b> (Lossy psychoacoustic masking ~10:1) · <b>MIDI (`.mid` = note commands ONLY, ~KB size, ZERO human speech!)</b>.</li>"
             f"</ul>",
             sub="Sampling vs Quantization, Aliasing, Bitrate Math & MIDI Voice Trap")
    )

    p4 = (
        card("4.1 Digital Video (`PAL/NTSC/SECAM`, MPEG GOP) & Animation (`Morph/IK`) (M06–M07)", "MIMP",
             f"<div class='svg-box'>{mm_svgs.svg_video_standards_and_mpeg()}</div>"
             f"<div class='svg-box'>{mm_svgs.svg_animation_kinematics_morph()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Video Scanning &amp; Codecs:</b> Progressive (`1080p`) draws sequential full frames vs Interlaced (`1080i` odd/even fields). <b>India = PAL (`25 fps, 625 lines`, 50Hz mains)</b>; USA = NTSC (`30 fps, 525L`). MPEG `I` (standalone anchor) &gt; `P` (prev) &gt; `B` (bi-dir max compress). Containers: `MP4/MKV/MOV/AVI/WMV`; Codecs: `H.265/HEVC` saves ~50% over `H.264`.</li>"
             f"<li><b>Animation:</b> <b>Tweening</b> fills poses between Keyframes; <b>Morphing</b> warps Object A smoothly into B (`+ Audio Morphing!`); <b>FK</b> (angles-&gt;hand) vs <b>IK</b> (hand target-&gt;solves shoulder/elbow); MoCap; Persistence of Vision (`~24 fps`).</li>"
             f"</ul>",
             sub="PAL 25fps vs NTSC 30fps, MPEG I/P/B, H.265 & Morphing vs Tweening vs IK")
    )

    p5 = (
        card("5.1 Compression (`RLE/Huffman`), Authoring, Project Stages & Top PYQs (M08–M11)", "PYQ",
             f"<div class='svg-box'>{mm_svgs.svg_compression_and_authoring()}</div>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Standard Audio CD sampling rate per Nyquist (`2 * 20 kHz` human hearing + filter guard)?",
                  "<b>A) 44.1 kHz (`1411.2 kbps` stereo)</b> &nbsp; B) 8 kHz &nbsp; C) 22 kHz &nbsp; D) 10 kHz",
                  "A) Below `2 * f_max` introduces Aliasing distortion!"),
                 ("MIMP", "BPSC TRE PYQ", "True statement comparing MIDI (`.mid`) and PNG vs JPEG image formats:",
                  "<b>A) MIDI stores instrument note commands (zero vocals!); PNG is Lossless+Alpha, JPEG is Lossy DCT</b> &nbsp; B) MIDI holds raw vocals &nbsp; C) JPEG is lossless &nbsp; D) PNG is Vector",
                  "A) SVG is Vector; PNG/JPEG are Raster; MIDI cannot record spoken lectures."),
                 ("MIMP", "STET / Video", "Analog broadcast TV standard used across India (`fps &amp; lines`) and printer ink color model:",
                  "<b>A) PAL (`25 fps, 625 lines`) &amp; CMYK (`K=Black`)</b> &nbsp; B) NTSC 30fps &amp; RGB &nbsp; C) SECAM 525 &amp; HSV &nbsp; D) 60fps",
                  "A) PAL matches India's 50Hz AC supply; monitors emit RGB while printers absorb CMYK ink."),
                 ("MIMP", "File Size Math", "Uncompressed bytes of a `1920 x 1080` 24-bit RGB image AND RLE compression ratio of `AAAAAAABBB` (`10 -&gt; 4`)?",
                  "<b>A) `6,220,800 B` (`~5.93 MiB`) &amp; `2.5:1`</b> &nbsp; B) `2 MB` &amp; `5:1` &nbsp; C) `24 MB` &amp; `1:2` &nbsp; D) `1 MB`",
                  "A) `1920*1080*3 = 6,220,800 B`; `7A3B` shrinks 10 chars -&gt; 4 chars (`10/4 = 2.5:1`)."),
                 ("IMP", "Animation / Author", "Smoothly warping Shape A into Shape B vs Icon/Event authoring &amp; Alpha/Beta testing:",
                  "<b>A) Morphing; Authorware flowchart; Alpha=Internal QA, Beta=External Users</b> &nbsp; B) Tweening all &nbsp; C) Inverse Kinematics &nbsp; D) Beta precedes Design",
                  "A) Always Storyboard during Design prior to production and Alpha/Beta testing!"),
                 ("IMP", "AR vs VR", "Which technology overlays digital 3D graphics atop a real smartphone camera feed vs full headset immersion?",
                  "<b>A) Augmented Reality (AR) vs Virtual Reality (VR)</b> &nbsp; B) VR vs AR &nbsp; C) HTML5 vs Flash &nbsp; D) RLE",
                  "A) AR augments real environments; VR creates entirely virtual worlds."),
             ]),
             sub="RLE/Huffman Ratio Math, 4 Authoring Metaphors, Lifecycle & Top PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "17.Multimedia", "Multimedia_Cheat.pdf"),
        "subject": "Multimedia Systems",
        "priority_label": "TIER 3 • TRE & STET UNIT 15",
        "title": "Multimedia Systems — Complete Quick Revision Cheat Book",
        "subtitle": "5 Elements, Optical CD/DVD/BD, Typography, Raster/Vector (RGB/CMYK), Nyquist/MIDI, PAL/NTSC/MPEG, Morphing & Stages",
        "sections": [
            ("1. Elements, Hardware, CD/DVD & Text", "1. HW & Text", "MIMP", p1),
            ("2. Raster vs Vector, RGB/CMYK & Formats", "2. Graphics", "MIMP", p2),
            ("3. Audio Nyquist 44.1kHz, WAV/MP3 & MIDI", "3. Audio/MIDI", "MIMP", p3),
            ("4. PAL/NTSC/MPEG & Animation Morph/IK", "4. Video/Anim", "MIMP", p4),
            ("5. RLE/Huffman, Authoring & Top PYQs", "5. Comp & PYQs", "PYQ", p5),
        ],
    }


def main() -> None:
    from cheat_enrichments import ENRICH_SPECS
    pairs = [
        ("web", spec_web()),
        ("iot", spec_iot()),
        ("ai", spec_ai()),
        ("ecom", spec_ecom()),
        ("multimedia", spec_multimedia()),
    ]
    specs = []
    for k, sp in pairs:
        s = sp["sections"]
        sp["sections"] = s[:-1] + ENRICH_SPECS[k] + [s[-1]]
        specs.append(sp)
    results = render_cheat_batch(specs, max_workers=3)
    for r in results:
        print("TIER3 CHEAT:", r)


if __name__ == "__main__":
    main()
