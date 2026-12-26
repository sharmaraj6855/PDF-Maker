"""
Module Builders (Modules 01 to 13) for BPSC TRE 4.0 IoT & Emerging Engineering Trends.
Strictly engineered to fit 1 full crisp A4 page per module without overflowing into sparse pages.
Covers 100% of Modules 1-13 in the syllabus JSON + Bihar STET Unit-12 & BPSC TRE verified topics.
"""
from __future__ import annotations

import os
from iot_notes_engine import (
    TEMP_DIR,
    pbadge as pb,
    pcluster,
    syn_badge as sb,
)
from iot_svgs import (
    svg_blockchain_chain,
    svg_cloud_models_and_5vs,
    svg_iot_5layer_arch,
    svg_zigbee_protocol_stack,
)


def build_iot_module_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # ── MODULE 01: Intro to Emerging Engineering Trends (1 Page) ───────────────
    m01_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.1 Emerging Engineering Technologies, Evolution &amp; CS Role</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Emerging Engineering Technologies:</b> Rapidly evolving innovations (IoT, AI/ML, Cloud, Big Data, Blockchain, AR/VR/XR, Robotics) reshaping computing, automation, healthcare, banking, and governance. <b>Computer Science Role:</b> Provides embedded software, distributed protocols, cyber-defense, scalable cloud backends, and intelligent ML algorithms turning raw machines into adaptive systems.</div>
  <table>
    <tr><th>Industrial Era</th><th>Core Driving Technology</th><th>Key Production Characteristic</th><th>Priority</th></tr>
    <tr><td><b>Industry 1.0 (1780s)</b></td><td>Steam engine &amp; water mechanization</td><td>Replaced manual hand-craft looms</td><td>{pcluster()}</td></tr>
    <tr><td><b>Industry 2.0 (1870s)</b></td><td>Electricity &amp; assembly-line belts</td><td>Mass production (Henry Ford style)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Industry 3.0 (1969+)</b></td><td>Electronics, PLCs &amp; standalone robotics</td><td>Automated repetitive factory tasks</td><td>{pcluster()}</td></tr>
    <tr><td><b>Industry 4.0 (Present)</b></td><td><b>CPS, IIoT, Cloud, Big Data, AI, Digital Twin</b></td><td>Connected autonomous Smart Factories!</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.2 Digital Transformation, Connected Smart Systems &amp; Future Trends</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Digital Transformation &amp; Industry Impact:</b> Fundamentally re-engineers operations (predictive maintenance vs reactive repair, UPI digital finance, telemedicine, smart supply chains) while requiring cybersecurity resilience and workforce upskilling.</li>
    <li><b>Smart Connected Systems:</b> Combine sensing hardware + seamless connectivity + cloud/edge analytics (`Digital Twins`, autonomous logistics, smart energy) -> future trends advance <b>Edge AI / TinyML, 6G, Quantum-safe crypto &amp; Green Sustainability</b>.</li>
  </ul>
</div>"""
    jobs.append(("01. Emerging Engineering Trends", "M01_Trends", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"), "module_label": "MODULE 01 • EMERGING ENGINEERING TRENDS",
        "doc_title": "Module 01: Evolution of Emerging Technologies & Industry 4.0",
        "subtitle": "Industry 1.0–4.0 Evolution, CS Role, Digital Transformation, Smart Connected Systems & Future Trends",
        "pill": "FOUNDATION • INDUSTRY 4.0", "ch_tag": "CH 01", "ch_prio": "MIMP", "body_html": m01_html,
    }))

    # ── MODULE 02: Internet of Things (IoT) Fundamentals (1 Page) ──────────────
    m02_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.1 IoT Definition, Sensors vs Actuators, Four Pillars &amp; DNA of IoT (DCM)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Internet of Things (IoT — Kevin Ashton, 1999):</b> Global network of uniquely identifiable physical objects embedded with sensors, actuators, microcontrollers (ESP32/Arduino), and connectivity exchanging data autonomously over IPv4/<b>IPv6</b>. <b>Sensor</b> reads physical environment (Temp/GPS -&gt; signal); <b>Actuator</b> converts signals into physical motion (Valve/Servo/Relay).</div>
  <table>
    <tr><th>Four Pillars of IoT (STET MIMP!)</th><th>Metaphor</th><th>Core Function in IoT</th><th>DNA of IoT (DCM Framework)</th></tr>
    <tr><td><b>M2M (Machine-to-Machine)</b></td><td>Internet of Devices</td><td>Direct autonomous wired/cellular device telemetry</td><td rowspan="2"><b>D — Device:</b> Things that sense &amp; talk (Sensors/Actuators/ID)</td></tr>
    <tr><td><b>RFID (Radio Frequency ID)</b></td><td>Internet of Objects</td><td>Tagging &amp; contactless tracking (e.g., FASTag!)</td></tr>
    <tr><td><b>WSN (Wireless Sensor Net)</b></td><td>Internet of Transducers</td><td>Low-power spatial nodes sensing temp/light/soil</td><td rowspan="2"><b>C — Connect:</b> Pervasive Nets<br><b>M — Manage:</b> Analytics &amp; Business Value</td></tr>
    <tr><td><b>SCADA (Control &amp; Acquisition)</b></td><td>Internet of Controllers</td><td>Supervising industrial valves, grids &amp; RTUs</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.2 Web 3.0 View of IoT, Toolkit Approach, Ubiquitous Apps &amp; Pros/Limits</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Web 3.0 View of IoT:</b> Views physical objects beyond dumb wires as intelligent, semantic, and decentralized web participants capable of sharing structured state and autonomous workflows (e.g., blockchain/smart contracts).</li>
    <li><b>Toolkit Approach (End-User Participation):</b> Modular hardware (Arduino, Raspberry Pi, ESP8266) + visual cloud SDKs empower students &amp; citizens to prototype localized smart systems rapidly without low-level silicon design.</li>
    <li><b>Pros vs Limitations:</b> <span style="color:#15803D;font-weight:700">(+)</span> 24x7 automation, energy efficiency, proactive health/safety; <span style="color:#C41414;font-weight:700">(-)</span> battery life, fragmented standards, privacy leaks &amp; patch gaps.</li>
  </ul>
</div>"""
    jobs.append(("02. IoT Fundamentals & DNA", "M02_IoTFund", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"), "module_label": "MODULE 02 • IoT FUNDAMENTALS & PILLARS",
        "doc_title": "Module 02: IoT Fundamentals, Four Pillars, DNA & Web 3.0 View",
        "subtitle": "Sensors vs Actuators, M2M/RFID/WSN/SCADA Pillars, DCM Framework, Toolkit & Ubiquitous IoT",
        "pill": "STET UNIT-12 CORE", "ch_tag": "CH 02", "ch_prio": "MIMP", "body_html": m02_html,
    }))

    # ── MODULE 03: IoT Architecture & Middleware (1 Page) ──────────────────────
    m03_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.1 Three-Layer vs Five-Layer IoT Architectures &amp; Device Communication</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_iot_5layer_arch()}</div>
  <ul class="pts">
    <li><b>Layer Evolution:</b> Basic <b>3-Layer</b> (`Perception -&gt; Network -&gt; Application`) vs rich enterprise <b>5-Layer</b> (`Perception -&gt; Network -&gt; Processing/Middleware -&gt; Application -&gt; Business`). Device-to-Device, Device-to-Cloud, and Gateway models route edge data up safely.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.2 Role &amp; Functions of IoT Middleware, Interoperability &amp; Info Security</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Three Core IoT Middleware Functions</h3>
      <ul class="pts">
        <li><b>Device Management:</b> Zero-touch registration, battery monitoring, sleep scheduling, remote <b>OTA</b> firmware patching.</li>
        <li><b>Service &amp; Communication Management:</b> Bridges incompatible transport protocols (Zigbee/BLE/Modbus -&gt; MQTT/HTTP REST).</li>
        <li><b>Data Management:</b> Filtering, aggregation, storage pipelines &amp; rule alerts.</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Interoperability &amp; IoT Security Layers</h3>
      <ul class="pts">
        <li><b>Syntactic vs Semantic Interoperability:</b> Syntactic shares packet JSON/XML syntax; Semantic guarantees shared domain units/meaning (`°C vs °F`).</li>
        <li><b>IoT Security Threats &amp; Fixes:</b> Perception physical tampering/spoofing -&gt; secure boot; Network MITM -&gt; TLS/DTLS + mTLS; Cloud API -&gt; RBAC + MFA.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("03. IoT Architecture & Middleware", "M03_Arch", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"), "module_label": "MODULE 03 • IoT ARCHITECTURE & MIDDLEWARE",
        "doc_title": "Module 03: 3-Layer & 5-Layer IoT Architecture & Middleware",
        "subtitle": "Perception to Business Layers, Device/Service/Data Middleware, Interoperability & IoT Security",
        "pill": "CORE ARCHITECTURE", "ch_tag": "CH 03", "ch_prio": "MIMP", "body_html": m03_html,
    }))

    # ── MODULE 04: IoT Communication Protocols & Standardization (1 Page) ──────
    m04_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.1 IEEE 802.15.4 &amp; Zigbee Stack (PHY, MAC, NWK, APS, ZDO)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_zigbee_protocol_stack()}</div>
  <ul class="pts">
    <li><b>Standardization &amp; Unified Data Efforts:</b> IEEE, IETF (6LoWPAN/CoAP/RPL), OASIS (MQTT), and Connectivity Standards Alliance curb vendor lock-in. Challenges include fragmented legacy hardware, power vs encryption overhead, and regional spectrum bands.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.2 IoT, M2M, WSN, Building &amp; Industrial Protocols Comparison Matrix</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Protocol / Tech</th><th>OSI Scope / Transport</th><th>Data Rate / Pattern / Security</th><th>Primary Real-World Application</th><th>Priority</th></tr>
    <tr><td><b>Zigbee / IEEE 802.15.4</b></td><td>802.15.4 PHY+MAC (`CSMA/CA`); Zigbee NWK+APL (`APS`/`ZDO`)</td><td>`250 kbps` @ 2.4GHz (`16 ch`); 40/20 kbps sub-GHz; <b>AES-128</b>; Star/Tree/Mesh</td><td>Smart home sensors, street light mesh</td><td>{pcluster()}</td></tr>
    <tr><td><b>MQTT (OASIS)</b></td><td>Application over <b>TCP</b> (Ports `1883`/`8883` TLS)</td><td><b>Publish/Subscribe Broker</b>; QoS 0, 1, 2</td><td>Cloud IoT telemetry &amp; mobile push</td><td>{pcluster()}</td></tr>
    <tr><td><b>CoAP (IETF)</b></td><td>Application over <b>UDP</b> (Port `5683` DTLS)</td><td><b>REST Req/Resp</b> (4-byte header); DTLS security</td><td>Constrained battery sensor nodes</td><td>{pcluster()}</td></tr>
    <tr><td><b>BACnet / KNX</b></td><td>Building Automation (IP / Twisted Pair / RF)</td><td>Standardized object profiles for buildings</td><td>Commercial HVAC, lighting, lifts, fire</td><td>{pcluster()}</td></tr>
    <tr><td><b>Modbus / SCADA / RFID</b></td><td>Modbus (Serial RS-485/TCP) · SCADA (RTU/PLC) · RFID (RF tags)</td><td>Modbus Master-Slave; Passive vs Active RFID</td><td>Factory PLCs, power grids, FASTag tolls</td><td>{pcluster()}</td></tr>
  </table>
</div>"""
    jobs.append(("04. IoT Protocols & Zigbee Stack", "M04_Protocols", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"), "module_label": "MODULE 04 • COMMUNICATION PROTOCOLS",
        "doc_title": "Module 04: IEEE 802.15.4, Zigbee, MQTT, CoAP & Industrial",
        "subtitle": "WSN, M2M, SCADA, RFID, BACnet, Modbus, KNX, Protocol Security & Standardization Challenges",
        "pill": "HIGHEST WEIGHTAGE • PROTOCOLS", "ch_tag": "CH 04", "ch_prio": "MIMP", "body_html": m04_html,
    }))

    # ── MODULE 05: Web of Things & Cloud of Things (1 Page) ────────────────────
    m05_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.1 IoT vs Web of Things (WoT), Two Pillars of Web &amp; Multitier WoT Architecture</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Web of Things (WoT):</b> While <b>IoT</b> solves network-layer connectivity between physical devices, <b>WoT</b> elevates those things onto the Application layer using standard Web technologies — specifically the <b>Two Pillars of the Web: HTML (representation) + HTTP/REST/JSON (protocol)</b> so any device is accessible via standard URLs without custom vendor apps!</div>
  <table>
    <tr><th>Feature</th><th>Internet of Things (IoT)</th><th>Web of Things (WoT)</th></tr>
    <tr><td><b>OSI Focus &amp; Protocols</b></td><td>Lower/Network layers (`802.15.4`, Zigbee, BLE, CoAP, 6LoWPAN)</td><td>Application Web layer (`HTTP/HTTPS`, REST, WebSockets, JSON-LD)</td></tr>
    <tr><td><b>Integration &amp; Mashups</b></td><td>Often silos needing device-specific SDK/gateways</td><td>Easy WoT Portal Mashups &amp; Business Intelligence (`BI`) dashboards!</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.2 Unified Multitier WoT Middleware, Cloud of Things (CoT), SOA &amp; Mobile Cloud</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Unified Multitier WoT &amp; Platform Middleware:</b> Connects Device Tier (`RFID/Zigbee`) -&gt; <b>Smart Gateway / WoT Middleware</b> (protocol translation, discovery, security) -&gt; Cloud WoT Portal Tier (visualization, BI rules, REST mashups).</li>
    <li><b>Cloud of Things (CoT) &amp; SOA:</b> Merges IoT sensing with Cloud elasticity + <b>Service-Oriented Architecture (SOA)</b> middleware (AWS IoT Core, Azure IoT Hub, Google Cloud IoT) governed by open Cloud Standards (NIST, OGF, DMTF).</li>
    <li><b>Mobile Cloud Computing (MCC):</b> Offloads heavy computer-vision/ML tasks &amp; large data storage from smartphones and wearable hubs to cloud servers to preserve battery and extend compute.</li>
  </ul>
</div>"""
    jobs.append(("05. Web & Cloud of Things", "M05_WoT_Cloud", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"), "module_label": "MODULE 05 • WEB & CLOUD OF THINGS",
        "doc_title": "Module 05: Web of Things (WoT), Two Pillars & Cloud of Things",
        "subtitle": "IoT vs WoT, Unified Multitier WoT Architecture, WoT Portals/BI, SOA, Cloud Middleware & MCC",
        "pill": "STET SYLLABUS • IoT vs WoT", "ch_tag": "CH 05", "ch_prio": "MIMP", "body_html": m05_html,
    }))

    # ── MODULE 06: IIoT & Industry 4.0 (1 Page) ────────────────────────────────
    m06_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.1 Industrial IoT (IIoT) vs Traditional IoT &amp; Industrie 4.0 Features</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Dimension</th><th>Traditional / Consumer IoT</th><th>Industrial IoT (IIoT / Industrie 4.0)</th><th>Priority</th></tr>
    <tr><td><b>Focus &amp; Stakes</b></td><td>Home comfort, wearables, smart appliances</td><td>Smart factories, grids, oil/gas, rail (<b>mission-critical OT safety</b>)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Latency &amp; Reliability</b></td><td>Best-effort Wi-Fi/BLE; seconds tolerable</td><td><b>Deterministic sub-second</b> control; rugged heat/EMI tolerance</td><td>{pcluster()}</td></tr>
    <tr><td><b>Core Tech &amp; Data</b></td><td>Light cloud logs, mobile app triggers</td><td>M2M PLCs/SCADA, Digital Twins, industrial predictive analytics</td><td>{pcluster()}</td></tr>
  </table>
  <ul class="pts">
    <li><b>Industrie 4.0 Pillars:</b> Interoperability, Information Transparency (Digital Twins), Technical Assistance (Robots/AR), and Decentralized Autonomous Decisions across smart manufacturing. Challenges: legacy OT patching, high capex &amp; downtime sensitivity.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.2 IIoT Security, Dependability &amp; ARMET Runtime Monitoring Approach</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>4 IIoT Protection &amp; Dependability Layers</h3>
      <ul class="pts">
        <li><b>System Security:</b> Hardened RTOS/PLCs, secure boot, hardware TPM keys.</li>
        <li><b>Network Security:</b> OT/IT segmentation (Purdue DMZ), encrypted industrial VPN.</li>
        <li><b>Generic App &amp; Process Safety:</b> Protects cyber-physical logic so rogue packets never exceed safe thermal/pressure limits (<b>Privacy + Dependability</b>).</li>
      </ul>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>ARMET Reliable-and-Secure-by-Design Approach</h3>
      <ul class="pts">
        <li><b>1. Deductive Synthesis:</b> Builds IIoT apps mathematically from formal safety &amp; security specs (security-by-design, not late patches).</li>
        <li><b>2. Middleware Runtime Monitoring:</b> Continuously compares live plant execution traces against formal model without halting deterministic PLCs.</li>
        <li><b>3. FDI Resilience:</b> Detects zero-day <b>False Data Injection (FDI)</b> spoofing!</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("06. IIoT, Industry 4.0 & ARMET", "M06_IIoT", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"), "module_label": "MODULE 06 • IIoT & INDUSTRY 4.0 SECURITY",
        "doc_title": "Module 06: Industrial IoT (IIoT), Smart Manufacturing & ARMET",
        "subtitle": "IoT vs IIoT, M2M Analytics, 4 Security Layers, Runtime Monitoring & ARMET FDI Resilience",
        "pill": "STET UNIT-12 • ARMET SECURITY", "ch_tag": "CH 06", "ch_prio": "MIMP", "body_html": m06_html,
    }))

    # ── MODULE 07: Resource Mgmt & Collaborative Production (1 Page) ───────────
    m07_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.1 Autonomy, Agility, Resource Allocation, Clustering &amp; Software Agents</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Autonomy &amp; Collaborative Agility:</b> IoT turns rigid sequential factory belts into agile self-reconfiguring production cells capable of shifting schedules instantly when supply orders or machine states change.</li>
    <li><b>Resource Management &amp; Allocation:</b> Optimizes constrained node battery, RF spectrum channels, edge CPU, and factory machine slots dynamically using priority-aware IoT schedulers.</li>
    <li><b>Clustering in IoT / WSN Networks:</b> Groups nearby sensors under a rotating <b>Cluster Head</b> (e.g., LEACH concept) to compress duplicate neighbor readings locally before long-haul upload, cutting energy drain drastically.</li>
    <li><b>Time Synchronization &amp; Software Agents:</b> Precision clocks (NTP/PTP) synchronize multi-sensor fault correlation; autonomous <b>Software Agents</b> negotiate machine allocation collaboratively without single central bottlenecks.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.2 Smart Grid, EV Charging Coordination &amp; IoT Energy Optimization</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-green" style="margin-bottom:0">
      <h3>Smart Grid &amp; Bidirectional Metering (AMI)</h3>
      <ul class="pts">
        <li>Adds real-time two-way digital telemetry alongside power flow.</li>
        <li>Self-healing feeder switches isolate line faults in milliseconds.</li>
        <li>Balances intermittent rooftop solar/wind against peak factory loads cleanly.</li>
      </ul>
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>EV Charging Systems &amp; Industrial Energy Mgmt</h3>
      <ul class="pts">
        <li><b>Smart EV Charging (OCPP):</b> Schedules fast charging during off-peak tariffs/high solar windows to stop local transformer overloads.</li>
        <li><b>Energy Optimization:</b> Automated HVAC chillers, occupancy lighting &amp; idle-machine sleep cut plant kWh waste up to 20–30%.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("07. IoT Resources & Smart Grid", "M07_Resource", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"), "module_label": "MODULE 07 • RESOURCE MGMT & ENERGY",
        "doc_title": "Module 07: Resource Mgmt, Clustering, Software Agents & Smart Grid",
        "subtitle": "Autonomy & Agility, Allocation, WSN Clustering, Sync, Smart Grid & EV Charging Systems",
        "pill": "SYSTEM OPTIMIZATION", "ch_tag": "CH 07", "ch_prio": "IMP", "body_html": m07_html,
    }))

    # ── MODULE 08: IoT Applications & Smart Technologies (1 Page) ──────────────
    m08_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.1 Sector-Wise Smart Applications &amp; Indian Public Deployments</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Smart Sector</th><th>Typical Sensors / Actuators Used</th><th>Indian Real-Life Context &amp; Benefit</th><th>Priority</th></tr>
    <tr><td><b>Smart Home</b></td><td>Motion (PIR), smart plugs, gas/smoke, smart locks</td><td>Remote appliance control, elder safety, energy savings</td><td>{pcluster()}</td></tr>
    <tr><td><b>Smart Cities</b></td><td>ANPR CCTV, LDR street lights, ultrasonic waste bins</td><td><b>100 Smart Cities ICCCs</b>, adaptive traffic, flood alerts</td><td>{pcluster()}</td></tr>
    <tr><td><b>Smart Agriculture</b></td><td>Soil moisture/pH, weather stations, drip valves</td><td>Precision irrigation conserving water &amp; boosting yield</td><td>{pcluster()}</td></tr>
    <tr><td><b>Smart Healthcare</b></td><td>Wearables (ECG, SpO2, BP), cold-chain temp loggers</td><td>Remote e-ICU telemetry &amp; 2–8°C vaccine cold-chain integrity</td><td>{pcluster()}</td></tr>
    <tr><td><b>Transport &amp; Logistics</b></td><td>UHF RFID tags, GPS trackers, V2V/V2I radars</td><td><b>NHAI FASTag tolling</b>, fleet route optimization, V2X safety</td><td>{pcluster()}</td></tr>
    <tr><td><b>Disaster, Env &amp; Edu</b></td><td>Seismic/tilt nodes, ultrasonic flood gauges, PM2.5, smartboards</td><td>Early cyclone/flood SMS warnings, AQI tracking &amp; smart labs</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.2 Security/Surveillance, Wearables, Advantages &amp; Limitations</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Security &amp; Industrial Monitoring:</b> Automated perimeter intrusion analytics, predictive boiler/turbine monitoring, and connected wearable panic buttons accelerate emergency response.</li>
    <li><b>Balanced Exam Assessment:</b> <b>Pros</b> = automation, sustainability, real-time insights, cost savings; <b>Limits</b> = electronic waste growth, continuous connectivity dependency, cyberattack surface (botnets), and sensor privacy risks!</li>
  </ul>
</div>"""
    jobs.append(("08. IoT Smart Applications", "M08_Apps", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"), "module_label": "MODULE 08 • SMART IoT APPLICATIONS",
        "doc_title": "Module 08: Smart Cities, Agriculture, Healthcare, Transport & India IoT",
        "subtitle": "Home, Grid, Environment, Disaster, Education, Wearables, FASTag/ICCC & Pros/Limitations",
        "pill": "APPLIED IoT • INDIA STACK", "ch_tag": "CH 08", "ch_prio": "MIMP", "body_html": m08_html,
    }))

    # ── MODULE 09: AI, Machine Learning, Deep Learning & NLP (1 Page) ──────────
    m09_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.1 AI vs ML vs Deep Learning &amp; Core Machine Learning Paradigms</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Hierarchy (`DL inside ML inside AI`):</b> <b>Artificial Intelligence (AI)</b> is the broad science of building machines mimicking human reasoning/perception. <b>Machine Learning (ML)</b> enables systems to learn patterns from data without explicit hard-coded rules. <b>Deep Learning (DL)</b> uses multi-layer <b>Artificial Neural Networks (ANNs)</b> (`Input -&gt; Many Hidden Layers -&gt; Output`) with non-linear activations (`ReLU`/`Sigmoid`) to learn raw images, speech &amp; text automatically.</div>
  <table>
    <tr><th>ML Paradigm</th><th>Training Data Type</th><th>Core Goal &amp; Classic Algorithms</th><th>Real-World Example</th><th>Priority</th></tr>
    <tr><td><b>Supervised Learning</b></td><td><b>Labeled</b> `(X, Y)` pairs</td><td><b>Classification</b> (discrete) &amp; <b>Regression</b> (numeric): SVM, Trees, Reg</td><td>Spam filter; House price Rs.</td><td>{pcluster()}</td></tr>
    <tr><td><b>Unsupervised Learning</b></td><td><b>Unlabeled</b> `X` only</td><td>Discover hidden structure: <b>Clustering (`k-Means`)</b>, PCA</td><td>Customer market segmentation</td><td>{pcluster()}</td></tr>
    <tr><td><b>Reinforcement Learning</b></td><td>Environment + Rewards</td><td>Agent learns optimal policy via trial-and-error rewards (`Q-Learning`)</td><td>Game bots, robot navigation</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.2 Natural Language Processing (NLP) &amp; AI + IoT (AIoT) Automation</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>NLP &amp; Applications:</b> Bridges human language and machines — tokenization, sentiment analysis, Named Entity Recognition (NER), machine translation (<b>BHASHINI</b>), chatbots, voice assistants, and document summarization.</li>
    <li><b>AIoT Convergence:</b> IoT provides the <i>senses &amp; data stream</i> while AI/TinyML supplies the <i>decision brain</i> -> smart traffic lights, predictive fault alerts, and intelligent energy automation. <b>Challenges:</b> data hunger, GPU energy cost, black-box explainability &amp; algorithmic bias.</li>
  </ul>
</div>"""
    jobs.append(("09. AI, ML, Deep Learning & NLP", "M09_AI_ML", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"), "module_label": "MODULE 09 • AI, ML, DL & NLP",
        "doc_title": "Module 09: Artificial Intelligence, Machine Learning, ANN, NLP & AIoT",
        "subtitle": "AI vs ML vs DL, Supervised/Unsupervised/RL Paradigms, NLP Tasks & Intelligent Automation",
        "pill": "HIGH YIELD • AI & ML CORE", "ch_tag": "CH 09", "ch_prio": "MIMP", "body_html": m09_html,
    }))

    # ── MODULE 10: Big Data & Data Analytics (1 Page) ──────────────────────────
    m10_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.1 Big Data Five Vs, Data Formats &amp; Batch vs Real-Time Architecture</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_cloud_models_and_5vs()}</div>
  <ul class="pts">
    <li><b>Structured vs Semi-Structured vs Unstructured:</b> <b>Structured</b> = strict relational SQL rows/columns; <b>Semi-Structured</b> = self-describing tags/keys (`JSON`, `XML`, `CSV`); <b>Unstructured</b> = raw CCTV video, images, audio (~80%+ of global data!).</li>
    <li><b>Big Data Processing Modes:</b> <b>Batch</b> (Hadoop HDFS + MapReduce / Spark batch for archived petabytes) vs <b>Real-Time Streaming</b> (`Apache Kafka + Spark Streaming / Flink` processing continuous high-velocity IoT telemetry in milliseconds).</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.2 Data Analytics Stages, Big Data in IoT &amp; Key Challenges</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>4 Analytics Maturity Levels:</b> Descriptive (<i>What happened?</i>) -&gt; Diagnostic (<i>Why?</i>) -&gt; Predictive (<i>What will happen?</i>) -&gt; Prescriptive (<i>Best automated action?</i>).</li>
    <li><b>Big Data + IoT &amp; Challenges:</b> Powers city traffic prediction, fraud detection, and smart meters while facing sensor noise (`Veracity`), siloed storage costs, and privacy re-identification risks.</li>
  </ul>
</div>"""
    jobs.append(("10. Big Data & 5Vs Analytics", "M10_BigData", {
        "out_pdf": os.path.join(TEMP_DIR, "m10.pdf"), "module_label": "MODULE 10 • BIG DATA & ANALYTICS",
        "doc_title": "Module 10: Big Data 5 Vs, Architecture, Streaming & Analytics",
        "subtitle": "Volume/Velocity/Variety/Veracity/Value, Structured vs Unstructured, Batch vs Stream & IoT Big Data",
        "pill": "GUARANTEED PYQ • 5 Vs", "ch_tag": "CH 10", "ch_prio": "MIMP", "body_html": m10_html,
    }))

    # ── MODULE 11: Cloud Computing & Grid Computing (1 Page) ───────────────────
    m11_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.1 Cloud Features (NIST), Service Models (IaaS/PaaS/SaaS) &amp; Deployments</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>NIST 5 Essential Cloud Characteristics:</b> On-demand self-service · Broad network access · Multi-tenant <b>Resource Pooling</b> · <b>Rapid Elasticity</b> (scale up/down fast) · <b>Measured Service</b> (pay-per-use utility). <b>Deployment Models:</b> <b>Public</b> (shared AWS/Azure), <b>Private</b> (dedicated single org), <b>Hybrid</b> (private + public burst), <b>Community</b> (shared consortium hospitals/agencies).</div>
  <table>
    <tr><th>Cloud Service Model</th><th>What User Manages</th><th>What Provider Manages</th><th>Standard Examples</th><th>Priority</th></tr>
    <tr><td><b>IaaS (Infrastructure)</b></td><td>Guest OS, Runtime, Apps, Data</td><td>Physical Servers, Storage, Virtualization</td><td>AWS EC2, Azure VMs, GCE</td><td>{pcluster()}</td></tr>
    <tr><td><b>PaaS (Platform)</b></td><td>Application Code &amp; Data ONLY</td><td>Hardware, OS, Middleware, Runtime</td><td>Google App Engine, Heroku</td><td>{pcluster()}</td></tr>
    <tr><td><b>SaaS (Software)</b></td><td>User Settings &amp; Data Usage</td><td>Entire Stack End-to-End via Browser</td><td>Gmail, Google Docs, M365</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.2 Grid Computing Architecture, Grid vs Cloud, Storage &amp; Security</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Dimension</th><th>Grid Computing</th><th>Cloud Computing</th></tr>
    <tr><td><b>Core Goal &amp; Architecture</b></td><td>Unites distributed heterogeneous nodes as a collaborative HPC cluster solving <b>ONE huge scientific batch job</b></td><td>Multi-tenant virtualized infrastructure delivering elastic pay-per-use IT services on demand</td></tr>
    <tr><td><b>Management &amp; Examples</b></td><td>Decentralized federated governance (CERN LHC Grid, SETI@home)</td><td>Centralized provider orchestration (AWS, Azure, GCP) + Object Storage (S3) &amp; Shared Security Model</td></tr>
  </table>
</div>"""
    jobs.append(("11. Cloud & Grid Computing", "M11_Cloud", {
        "out_pdf": os.path.join(TEMP_DIR, "m11.pdf"), "module_label": "MODULE 11 • CLOUD & GRID COMPUTING",
        "doc_title": "Module 11: NIST Cloud Models (IaaS/PaaS/SaaS) & Grid Computing",
        "subtitle": "Public/Private/Hybrid/Community Deployments, Cloud Storage/Security & Grid vs Cloud",
        "pill": "HIGH WEIGHTAGE • CLOUD", "ch_tag": "CH 11", "ch_prio": "MIMP", "body_html": m11_html,
    }))

    # ── MODULE 12: Blockchain Technology (1 Page) ──────────────────────────────
    m12_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.1 Blockchain Fundamentals, Cryptographic Hash Chaining &amp; Consensus</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_blockchain_chain()}</div>
  <ul class="pts">
    <li><b>Distributed Ledger Technology (DLT):</b> Replicates an append-only ledger across P2P nodes with no single trusted middleman. Starting from <b>Block #0 (Genesis Block)</b>, every block stores transaction <b>Merkle Root</b>, Timestamp, Nonce, and `Prev Hash` (<b>SHA-256</b>), making historical tampering mathematically obvious.</li>
    <li><b>Public/Permissionless vs Private/Permissioned:</b> Open participation (Bitcoin/Ethereum) vs enterprise verified consortia (Hyperledger Fabric). <b>PoW</b> solves compute-heavy hash puzzles; <b>PoS</b> picks validators by staked collateral (&gt;99% energy drop).</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.2 Smart Contracts, Sector Applications, Security &amp; Limitations</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Smart Contracts &amp; Key Real Applications</h3>
      <ul class="pts">
        <li><b>Smart Contracts:</b> Self-executing deterministic code on-chain automating escrow, claims, or land titles automatically.</li>
        <li><b>Finance:</b> Cross-border settlement &amp; CBDC auditability (e-Rupee).</li>
        <li><b>Supply Chain &amp; Healthcare:</b> Vaccine cold-chain provenance &amp; tamper-proof electronic medical records.</li>
      </ul>
    </div>
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Blockchain Security &amp; Practical Limits</h3>
      <ul class="pts">
        <li><b>Asymmetric Wallets:</b> Private Key signs transactions secretly; Public Key verifies openly.</li>
        <li><b>Limitations:</b> Public PoW scalability/TPS bottlenecks, PoW power draw, irreversible lost keys, 51% attack risk on tiny chains, and smart-contract coding bugs.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("12. Blockchain Technology", "M12_Blockchain", {
        "out_pdf": os.path.join(TEMP_DIR, "m12.pdf"), "module_label": "MODULE 12 • BLOCKCHAIN & DLT",
        "doc_title": "Module 12: Blockchain Structure, Hashing, PoW/PoS & Smart Contracts",
        "subtitle": "Genesis Block, SHA-256 & Merkle Trees, Permissioned vs Public, Supply Chain & Limitations",
        "pill": "HIGH ACCURACY • DLT", "ch_tag": "CH 12", "ch_prio": "MIMP", "body_html": m12_html,
    }))

    # ── MODULE 13: Immersive Experience & Robotics (1 Page) ────────────────────
    m13_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.1 Immersive Technologies: VR, AR, MR &amp; Extended Reality (XR)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Immersive Tech</th><th>Visual Immersion &amp; World Mix</th><th>Hardware &amp; Classic Applications</th><th>Priority</th></tr>
    <tr><td><b>VR (Virtual Reality)</b></td><td><b>100% Virtual</b> isolated digital environment (real world blocked out)</td><td>Enclosed headsets; Flight/surgery simulators, VR gaming</td><td>{pcluster()}</td></tr>
    <tr><td><b>AR (Augmented Reality)</b></td><td>Real world visible + <b>2D/3D digital overlay</b> (limited interaction)</td><td>Smartphone cameras, HUD glasses; Pokemon Go, retail preview</td><td>{pcluster()}</td></tr>
    <tr><td><b>MR (Mixed Reality)</b></td><td>Virtual objects <b>spatially anchored</b> &amp; occluded by real furniture/hands</td><td>Microsoft HoloLens, Apple Vision; 3D CAD factory engine twin</td><td>{pcluster()}</td></tr>
    <tr><td><b>XR (Extended Reality)</b></td><td><b>Umbrella term</b> covering VR + AR + MR across virtuality continuum</td><td>Cross-platform industrial, medical &amp; edtech training</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.2 Robotics Fundamentals, Components, AI Integration &amp; Pros/Limits</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Core Components &amp; Robot Types</h3>
      <ul class="pts">
        <li><b>3 Pillars:</b> <b>Sensors</b> (LiDAR, IMU, stereo camera), <b>Controller</b> (kinematics + AI compute), <b>Actuators &amp; End-Effectors</b> (DC/servo motors, hydraulics, grippers).</li>
        <li><b>Types:</b> Industrial Articulated Arms (`6-DOF`), Collaborative <b>Cobots</b> (safe near humans), Autonomous Mobile Robots (<b>AMRs</b> with <b>SLAM</b>), Drones/Humanoids.</li>
      </ul>
    </div>
    <div class="box box-green" style="margin-bottom:0">
      <h3>Robotics + AI, Applications &amp; Trade-Offs</h3>
      <ul class="pts">
        <li><b>AI-Driven Robotics:</b> Computer vision picking, dynamic obstacle avoidance &amp; voice command execution.</li>
        <li><b>Pros:</b> 24x7 sub-mm precision in hazardous mines/welding/micro-surgery.</li>
        <li><b>Limits:</b> High setup capex, maintenance complexity, job-displacement reskilling need &amp; edge-case safety liability.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("13. Immersive Tech & Robotics", "M13_XR_Robotics", {
        "out_pdf": os.path.join(TEMP_DIR, "m13.pdf"), "module_label": "MODULE 13 • IMMERSIVE XR & ROBOTICS",
        "doc_title": "Module 13: AR vs VR vs MR (XR) & Intelligent Robotics Systems",
        "subtitle": "Reality-Virtuality Spectrum, Sensors/Controllers/Actuators, Cobots, AMRs/SLAM & AI Robotics",
        "pill": "MODERN TECH • XR & ROBOTICS", "ch_tag": "CH 13", "ch_prio": "MIMP", "body_html": m13_html,
    }))

    return jobs
