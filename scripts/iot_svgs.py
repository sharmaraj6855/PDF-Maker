"""
Clean Cambria Vector SVG Diagrams for IoT & Engineering Trends (BPSC TRE 4.0).
NOTE: Zero backticks anywhere inside SVG XML strings!
"""


def svg_iot_5layer_arch() -> str:
    return """<svg viewBox="0 0 740 142" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="134" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="20" text-anchor="middle" fill="#0F294A" font-size="11.0" font-weight="700">3-Layer vs. 5-Layer IoT Architecture &amp; Middleware Functions</text>

  <rect x="16" y="30" width="136" height="96" rx="6" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="84" y="46" text-anchor="middle" fill="#1E3A8A" font-size="9.2" font-weight="700">1. Perception Layer</text>
  <text x="84" y="61" text-anchor="middle" fill="#334155" font-size="8.0">(Physical / Sensing)</text>
  <text x="84" y="77" text-anchor="middle" fill="#0369A1" font-size="8.0">Sensors, Actuators, RFID</text>
  <text x="84" y="91" text-anchor="middle" fill="#475569" font-size="7.8">Captures temp, GPS, motion</text>
  <text x="84" y="114" text-anchor="middle" fill="#15803D" font-size="7.8" font-weight="700">In 3-Layer: Perception</text>

  <rect x="160" y="30" width="136" height="96" rx="6" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="228" y="46" text-anchor="middle" fill="#0F294A" font-size="9.2" font-weight="700">2. Network Layer</text>
  <text x="228" y="61" text-anchor="middle" fill="#334155" font-size="8.0">(Transport / Gateway)</text>
  <text x="228" y="77" text-anchor="middle" fill="#0D7377" font-size="8.0">Wi-Fi, Zigbee, 5G, BLE, 6LoWPAN</text>
  <text x="228" y="91" text-anchor="middle" fill="#475569" font-size="7.8">Routes sensor packets safely</text>
  <text x="228" y="114" text-anchor="middle" fill="#15803D" font-size="7.8" font-weight="700">In 3-Layer: Network</text>

  <rect x="304" y="30" width="146" height="96" rx="6" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="377" y="46" text-anchor="middle" fill="#4C1D95" font-size="9.2" font-weight="700">3. Processing / Middleware</text>
  <text x="377" y="61" text-anchor="middle" fill="#334155" font-size="8.0">(Storage &amp; Interoperability)</text>
  <text x="377" y="77" text-anchor="middle" fill="#6D28D9" font-size="8.0">Device/Service/Data Mgmt</text>
  <text x="377" y="91" text-anchor="middle" fill="#475569" font-size="7.8">Cloud DB, MQTT Broker, Big Data</text>
  <text x="377" y="114" text-anchor="middle" fill="#B45309" font-size="7.8" font-weight="700">Bridges Hardware &amp; Apps!</text>

  <rect x="458" y="30" width="132" height="96" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.2"/>
  <text x="524" y="46" text-anchor="middle" fill="#92400E" font-size="9.2" font-weight="700">4. Application Layer</text>
  <text x="524" y="61" text-anchor="middle" fill="#334155" font-size="8.0">(Smart Verticals)</text>
  <text x="524" y="77" text-anchor="middle" fill="#B45309" font-size="8.0">Smart Home, City, Grid</text>
  <text x="524" y="91" text-anchor="middle" fill="#475569" font-size="7.8">Health, Agri, EV Dashboards</text>
  <text x="524" y="114" text-anchor="middle" fill="#15803D" font-size="7.8" font-weight="700">In 3-Layer: Application</text>

  <rect x="598" y="30" width="126" height="96" rx="6" fill="#DCFCE7" stroke="#15803D" stroke-width="1.2"/>
  <text x="661" y="46" text-anchor="middle" fill="#14532D" font-size="9.2" font-weight="700">5. Business Layer</text>
  <text x="661" y="61" text-anchor="middle" fill="#334155" font-size="8.0">(KPI, ROI &amp; Policy)</text>
  <text x="661" y="77" text-anchor="middle" fill="#15803D" font-size="8.0">BI Models, Privacy Rules</text>
  <text x="661" y="91" text-anchor="middle" fill="#475569" font-size="7.8">Monetization &amp; Governance</text>
  <text x="661" y="114" text-anchor="middle" fill="#0F294A" font-size="7.8" font-weight="700">Top Strategic Layer</text>
</svg>"""


def svg_zigbee_protocol_stack() -> str:
    return """<svg viewBox="0 0 740 144" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="136" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="20" text-anchor="middle" fill="#0F294A" font-size="11.0" font-weight="700">Zigbee Protocol Stack (Built on IEEE 802.15.4) &amp; Industrial / IoT Protocol Map</text>

  <rect x="20" y="28" width="338" height="24" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="189" y="43" text-anchor="middle" fill="#1E3A8A" font-size="8.5" font-weight="700">APL (Application): APS Support Sublayer + ZDO (Roles) + Endpoints 1-240</text>

  <rect x="20" y="55" width="338" height="23" rx="4" fill="#F0FDFA" stroke="#0D7377"/>
  <text x="189" y="70" text-anchor="middle" fill="#065F46" font-size="8.5" font-weight="700">NWK (Network Layer — Zigbee Alliance): Star / Tree / Mesh Routing + Sec</text>

  <rect x="20" y="81" width="338" height="22" rx="4" fill="#FFFBEB" stroke="#D97706"/>
  <text x="189" y="95" text-anchor="middle" fill="#92400E" font-size="8.5" font-weight="700">MAC (IEEE 802.15.4): CSMA/CA Channel Access, Beacons, ACK Frames</text>

  <rect x="20" y="106" width="338" height="24" rx="4" fill="#0F294A"/>
  <text x="189" y="122" text-anchor="middle" fill="#FCD34D" font-size="8.4" font-weight="700">PHY (IEEE 802.15.4): 2.4GHz (250kbps) | 915MHz (40kbps) | 868MHz (20kbps)</text>

  <rect x="372" y="28" width="350" height="102" rx="6" fill="#FFFFFF" stroke="#0369A1" stroke-width="1.2"/>
  <rect x="372" y="28" width="350" height="21" rx="4" fill="#0369A1"/>
  <text x="547" y="42" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">Key IoT, Building &amp; Telemetry Protocols</text>
  <text x="547" y="61" text-anchor="middle" fill="#0F294A" font-size="8.3" font-weight="700">MQTT (OASIS): Pub/Sub over TCP (Port 1883/8883), Lightweight Broker</text>
  <text x="547" y="76" text-anchor="middle" fill="#0D7377" font-size="8.3" font-weight="700">CoAP (IETF): REST Request/Response over UDP (Port 5683), DTLS Sec</text>
  <text x="547" y="91" text-anchor="middle" fill="#6D28D9" font-size="8.2" font-weight="700">BACnet (HVAC/Buildings) | Modbus (PLC Serial/TCP) | KNX (Home/Bldg)</text>
  <text x="547" y="106" text-anchor="middle" fill="#C41414" font-size="8.2" font-weight="700">RFID (Tag ID) | WSN (Sensors) | SCADA (RTU/PLC Control) | 6LoWPAN (IPv6)</text>
  <text x="547" y="121" text-anchor="middle" fill="#475569" font-size="7.9">Zigbee Roles: Coordinator (1 Root) | Router (Multi-hop) | End Device (Leaf)</text>
</svg>"""


def svg_cloud_models_and_5vs() -> str:
    return """<svg viewBox="0 0 740 140" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="132" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="195" y="19" text-anchor="middle" fill="#0F294A" font-size="10.4" font-weight="700">Cloud Service Models: User vs Provider Control</text>

  <rect x="18" y="26" width="110" height="102" rx="5" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="73" y="41" text-anchor="middle" fill="#1E3A8A" font-size="9.2" font-weight="700">IaaS</text>
  <text x="73" y="54" text-anchor="middle" fill="#059669" font-size="7.8" font-weight="700">You Manage:</text>
  <text x="73" y="67" text-anchor="middle" fill="#334155" font-size="7.8">OS, Runtime, App, Data</text>
  <text x="73" y="83" text-anchor="middle" fill="#0369A1" font-size="7.8" font-weight="700">Provider:</text>
  <text x="73" y="96" text-anchor="middle" fill="#475569" font-size="7.6">VM, Storage, Net, HW</text>
  <text x="73" y="116" text-anchor="middle" fill="#0F294A" font-size="7.6" font-weight="700">AWS EC2, Azure VM</text>

  <rect x="135" y="26" width="110" height="102" rx="5" fill="#F0FDFA" stroke="#0D7377"/>
  <text x="190" y="41" text-anchor="middle" fill="#065F46" font-size="9.2" font-weight="700">PaaS</text>
  <text x="190" y="54" text-anchor="middle" fill="#059669" font-size="7.8" font-weight="700">You Manage:</text>
  <text x="190" y="67" text-anchor="middle" fill="#334155" font-size="7.8">Code &amp; Data ONLY</text>
  <text x="190" y="83" text-anchor="middle" fill="#0369A1" font-size="7.8" font-weight="700">Provider:</text>
  <text x="190" y="96" text-anchor="middle" fill="#475569" font-size="7.6">OS, Runtime, Middleware</text>
  <text x="190" y="116" text-anchor="middle" fill="#0F294A" font-size="7.6" font-weight="700">GAE, Heroku, Render</text>

  <rect x="252" y="26" width="110" height="102" rx="5" fill="#FFFBEB" stroke="#D97706"/>
  <text x="307" y="41" text-anchor="middle" fill="#92400E" font-size="9.2" font-weight="700">SaaS</text>
  <text x="307" y="54" text-anchor="middle" fill="#059669" font-size="7.8" font-weight="700">You Use:</text>
  <text x="307" y="67" text-anchor="middle" fill="#334155" font-size="7.8">Ready Browser App</text>
  <text x="307" y="83" text-anchor="middle" fill="#0369A1" font-size="7.8" font-weight="700">Provider:</text>
  <text x="307" y="96" text-anchor="middle" fill="#475569" font-size="7.6">Full Stack End-to-End</text>
  <text x="307" y="116" text-anchor="middle" fill="#0F294A" font-size="7.6" font-weight="700">Gmail, M365, Docs</text>

  <rect x="376" y="14" width="346" height="114" rx="7" fill="#FFFFFF" stroke="#6D28D9" stroke-width="1.2"/>
  <rect x="376" y="14" width="346" height="22" rx="5" fill="#6D28D9"/>
  <text x="549" y="29" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">5 Vs of Big Data Analytics (MIMP Syllabus Core)</text>
  <text x="549" y="49" text-anchor="middle" fill="#0F294A" font-size="8.4" font-weight="700">1. Volume: Massive TB/PB scale from IoT/logs/media</text>
  <text x="549" y="65" text-anchor="middle" fill="#0369A1" font-size="8.4" font-weight="700">2. Velocity: High-speed real-time streams (Kafka/Spark)</text>
  <text x="549" y="81" text-anchor="middle" fill="#0D7377" font-size="8.4" font-weight="700">3. Variety: Structured (SQL), Semi (JSON/XML), Unstruct (Video)</text>
  <text x="549" y="97" text-anchor="middle" fill="#C41414" font-size="8.4" font-weight="700">4. Veracity: Data trustworthiness, noise &amp; sensor accuracy</text>
  <text x="549" y="113" text-anchor="middle" fill="#15803D" font-size="8.4" font-weight="700">5. Value: Actionable business/predictive insight extracted!</text>
</svg>"""


def svg_blockchain_chain() -> str:
    return """<svg viewBox="0 0 740 132" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="bcArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="124" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="20" text-anchor="middle" fill="#0F294A" font-size="10.8" font-weight="700">Blockchain Distributed Ledger — Hash-Linked Immutable Blocks &amp; Consensus</text>

  <rect x="18" y="30" width="204" height="90" rx="6" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="120" y="45" text-anchor="middle" fill="#1E3A8A" font-size="9.4" font-weight="700">Block #0 (Genesis Block)</text>
  <text x="120" y="60" text-anchor="middle" fill="#475569" font-size="8.1">Prev Hash: 00000000...</text>
  <text x="120" y="74" text-anchor="middle" fill="#0369A1" font-size="8.1">Nonce | Timestamp | Txns</text>
  <text x="120" y="88" text-anchor="middle" fill="#059669" font-size="8.2" font-weight="700">Hash: 000a9f... (SHA-256)</text>
  <text x="120" y="108" text-anchor="middle" fill="#334155" font-size="7.7">Tampering invalidates all links!</text>

  <line x1="224" y1="74" x2="262" y2="74" stroke="#0369A1" stroke-width="1.8" marker-end="url(#bcArr)"/>

  <rect x="266" y="30" width="204" height="90" rx="6" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.3"/>
  <text x="368" y="45" text-anchor="middle" fill="#0F294A" font-size="9.4" font-weight="700">Block #1 (Linked Node)</text>
  <text x="368" y="60" text-anchor="middle" fill="#C41414" font-size="8.1" font-weight="700">Prev Hash: 000a9f... (Matches!)</text>
  <text x="368" y="74" text-anchor="middle" fill="#0369A1" font-size="8.1">Merkle Root | Smart Contract</text>
  <text x="368" y="88" text-anchor="middle" fill="#059669" font-size="8.2" font-weight="700">Hash: 0004bc... (SHA-256)</text>
  <text x="368" y="108" text-anchor="middle" fill="#334155" font-size="7.7">Replicated across P2P nodes</text>

  <line x1="472" y1="74" x2="508" y2="74" stroke="#0369A1" stroke-width="1.8" marker-end="url(#bcArr)"/>

  <rect x="512" y="30" width="210" height="90" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="617" y="45" text-anchor="middle" fill="#92400E" font-size="9.4" font-weight="700">Consensus &amp; Smart Contracts</text>
  <text x="617" y="61" text-anchor="middle" fill="#1E293B" font-size="8.1" font-weight="700">PoW: Mining puzzles (High energy)</text>
  <text x="617" y="75" text-anchor="middle" fill="#059669" font-size="8.1" font-weight="700">PoS: Staked validators (Low energy)</text>
  <text x="617" y="90" text-anchor="middle" fill="#6D28D9" font-size="8.1" font-weight="700">Smart Contract: Self-executing code</text>
  <text x="617" y="108" text-anchor="middle" fill="#475569" font-size="7.7">Public (Bitcoin) vs Permissioned (Fabric)</text>
</svg>"""
