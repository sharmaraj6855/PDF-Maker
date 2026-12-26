"""
Clean Cambria Vector SVG Diagrams for Society, Law and Ethics (BPSC TRE 4.0).
NOTE: Zero backticks anywhere inside SVG XML strings!
"""


def svg_it_act_framework() -> str:
    return """<svg viewBox="0 0 740 158" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <linearGradient id="itNavy" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#0F294A"/><stop offset="100%" stop-color="#0369A1"/></linearGradient>
    <linearGradient id="itTeal" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F0FDFA"/><stop offset="100%" stop-color="#CCFBF1"/></linearGradient>
    <linearGradient id="itRose" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFF1F2"/><stop offset="100%" stop-color="#FFE4E6"/></linearGradient>
    <linearGradient id="itAmber" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFFBEB"/><stop offset="100%" stop-color="#FEF3C7"/></linearGradient>
  </defs>
  <rect x="4" y="4" width="732" height="150" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <rect x="18" y="12" width="704" height="26" rx="6" fill="url(#itNavy)"/>
  <text x="370" y="29" text-anchor="middle" fill="#FFFFFF" font-size="11.5" font-weight="700">Information Technology Act, 2000 (Amended 2008) — Architecture &amp; Key Cyber Sections</text>

  <rect x="18" y="46" width="222" height="100" rx="7" fill="url(#itTeal)" stroke="#0D7377" stroke-width="1.2"/>
  <text x="129" y="61" text-anchor="middle" fill="#0F294A" font-size="10.2" font-weight="700">E-Governance &amp; E-Auth (Civil)</text>
  <text x="129" y="76" text-anchor="middle" fill="#0D7377" font-size="9.0" font-weight="700">Sec 3: Digital Signature (PKI + Hash)</text>
  <text x="129" y="90" text-anchor="middle" fill="#0D7377" font-size="9.0" font-weight="700">Sec 3A: Electronic Sign (Aadhaar eSign)</text>
  <text x="129" y="104" text-anchor="middle" fill="#0369A1" font-size="9.0" font-weight="700">Sec 10A: Validity of E-Contracts</text>
  <text x="129" y="118" text-anchor="middle" fill="#15803D" font-size="9.0" font-weight="700">Sec 43: Civil Damages (Unauth Access)</text>
  <text x="129" y="135" text-anchor="middle" fill="#475569" font-size="8.2">Exclusions: Will, POA, Property Sale</text>

  <rect x="252" y="46" width="252" height="100" rx="7" fill="url(#itRose)" stroke="#DC2626" stroke-width="1.2"/>
  <text x="378" y="61" text-anchor="middle" fill="#991B1B" font-size="10.2" font-weight="700">Criminal Cyber Offences (Chapter XI)</text>
  <text x="378" y="76" text-anchor="middle" fill="#7F1D1D" font-size="9.0" font-weight="700">Sec 65: Source Tampering | Sec 66: Hacking</text>
  <text x="378" y="90" text-anchor="middle" fill="#C41414" font-size="9.1" font-weight="700">Sec 66C: Identity Theft | Sec 66D: Phishing/Personation</text>
  <text x="378" y="104" text-anchor="middle" fill="#991B1B" font-size="9.0" font-weight="700">Sec 66E: Privacy Violation | Sec 66F: Cyber Terror (Life)</text>
  <text x="378" y="118" text-anchor="middle" fill="#991B1B" font-size="9.0" font-weight="700">Sec 67 / 67B: Obscene / CSAM Electronic Material</text>
  <text x="378" y="135" text-anchor="middle" fill="#B91C1C" font-size="8.2" font-weight="700">Sec 66A: STRUCK DOWN (Shreya Singhal, SC 2015)</text>

  <rect x="516" y="46" width="206" height="100" rx="7" fill="url(#itAmber)" stroke="#D97706" stroke-width="1.2"/>
  <text x="619" y="61" text-anchor="middle" fill="#92400E" font-size="10.2" font-weight="700">Regulators &amp; Intermediaries</text>
  <text x="619" y="77" text-anchor="middle" fill="#1E293B" font-size="9.0" font-weight="700">Sec 70B: CERT-In National Agency</text>
  <text x="619" y="91" text-anchor="middle" fill="#475569" font-size="8.5">(6-Hr Mandatory Breach Reporting)</text>
  <text x="619" y="107" text-anchor="middle" fill="#1E293B" font-size="9.0" font-weight="700">Sec 79: Safe Harbour Exemption</text>
  <text x="619" y="121" text-anchor="middle" fill="#475569" font-size="8.4">(Requires IT Rules 2021 Due Diligence)</text>
  <text x="619" y="136" text-anchor="middle" fill="#B45309" font-size="8.4" font-weight="700">Sec 72/72A: Breach of Confidentiality</text>
</svg>"""


def svg_dpdp_2023_flow() -> str:
    return """<svg viewBox="0 0 740 150" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="dpArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="142" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="21" text-anchor="middle" fill="#0F294A" font-size="11.2" font-weight="700">Digital Personal Data Protection (DPDP) Act, 2023 — Roles, Consent Flow &amp; Penalty Ceilings</text>

  <rect x="18" y="34" width="165" height="98" rx="7" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.4"/>
  <text x="100" y="51" text-anchor="middle" fill="#1E3A8A" font-size="10.2" font-weight="700">Data Principal</text>
  <text x="100" y="65" text-anchor="middle" fill="#334155" font-size="8.6">(Individual Citizen)</text>
  <text x="100" y="81" text-anchor="middle" fill="#0369A1" font-size="8.5" font-weight="700">Rights: Access, Correct,</text>
  <text x="100" y="93" text-anchor="middle" fill="#0369A1" font-size="8.5" font-weight="700">Erase, Grievance, Nominate</text>
  <text x="100" y="109" text-anchor="middle" fill="#DC2626" font-size="8.3" font-weight="700">Child &lt;18: Parent Consent</text>
  <text x="100" y="122" text-anchor="middle" fill="#475569" font-size="8.1">False Complaint Fine: Rs.10k</text>

  <line x1="185" y1="68" x2="232" y2="68" stroke="#0369A1" stroke-width="1.8" marker-end="url(#dpArr)"/>
  <text x="208" y="61" text-anchor="middle" fill="#059669" font-size="7.8" font-weight="700">Free</text>
  <text x="208" y="81" text-anchor="middle" fill="#059669" font-size="7.8" font-weight="700">Consent</text>

  <rect x="236" y="34" width="225" height="98" rx="7" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.4"/>
  <text x="348" y="51" text-anchor="middle" fill="#0F294A" font-size="10.2" font-weight="700">Data Fiduciary (Collector)</text>
  <text x="348" y="66" text-anchor="middle" fill="#0D7377" font-size="8.6" font-weight="700">Determines Purpose &amp; Means</text>
  <text x="348" y="81" text-anchor="middle" fill="#1E293B" font-size="8.5">Reasonable Security Safeguards</text>
  <text x="348" y="94" text-anchor="middle" fill="#1E293B" font-size="8.5">Breach Notify: DPBI + User</text>
  <text x="348" y="108" text-anchor="middle" fill="#6D28D9" font-size="8.5" font-weight="700">Significant DF: DPO + DPIA + Audit</text>
  <text x="348" y="122" text-anchor="middle" fill="#475569" font-size="8.1">Data Processor: Acts on DF order</text>

  <line x1="463" y1="68" x2="508" y2="68" stroke="#0369A1" stroke-width="1.8" marker-end="url(#dpArr)"/>
  <text x="485" y="61" text-anchor="middle" fill="#DC2626" font-size="7.8" font-weight="700">Breach</text>
  <text x="485" y="81" text-anchor="middle" fill="#DC2626" font-size="7.8" font-weight="700">Inquiry</text>

  <rect x="512" y="34" width="210" height="98" rx="7" fill="#FFF1F2" stroke="#C41414" stroke-width="1.4"/>
  <text x="617" y="51" text-anchor="middle" fill="#991B1B" font-size="10.2" font-weight="700">DPBI &amp; Penalty Schedule</text>
  <text x="617" y="66" text-anchor="middle" fill="#C41414" font-size="8.8" font-weight="700">No Security Safeguard: Up to Rs.250 Cr</text>
  <text x="617" y="80" text-anchor="middle" fill="#991B1B" font-size="8.6" font-weight="700">No Breach Notification: Up to Rs.200 Cr</text>
  <text x="617" y="94" text-anchor="middle" fill="#991B1B" font-size="8.6" font-weight="700">Child Tracking Violation: Up to Rs.200 Cr</text>
  <text x="617" y="108" text-anchor="middle" fill="#B45309" font-size="8.5" font-weight="700">SDF Obligation Breach: Up to Rs.150 Cr</text>
  <text x="617" y="122" text-anchor="middle" fill="#334155" font-size="8.1">Appeal Tribunal: TDSAT (60 Days)</text>
</svg>"""


def svg_ipr_and_foss() -> str:
    return """<svg viewBox="0 0 740 156" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="148" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="21" text-anchor="middle" fill="#0F294A" font-size="11.2" font-weight="700">Intellectual Property Rights (India) &amp; Software / Creative Commons Licensing Spectrum</text>

  <rect x="16" y="31" width="346" height="112" rx="7" fill="#FFFFFF" stroke="#0F294A" stroke-width="1.3"/>
  <rect x="16" y="31" width="346" height="22" rx="5" fill="#0F294A"/>
  <text x="189" y="46" text-anchor="middle" fill="#FFFFFF" font-size="9.8" font-weight="700">4 Core IPR Pillars &amp; Statutory Terms (India)</text>
  <rect x="26" y="59" width="158" height="36" rx="5" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="105" y="73" text-anchor="middle" fill="#1E3A8A" font-size="9.2" font-weight="700">Copyright (Act 1957)</text>
  <text x="105" y="87" text-anchor="middle" fill="#334155" font-size="8.2">Code, Books, Art | Life + 60 Yrs</text>

  <rect x="194" y="59" width="158" height="36" rx="5" fill="#F0FDF4" stroke="#15803D"/>
  <text x="273" y="73" text-anchor="middle" fill="#14532D" font-size="9.2" font-weight="700">Patent (Act 1970)</text>
  <text x="273" y="87" text-anchor="middle" fill="#334155" font-size="8.2">Novel Invention | 20 Yrs Non-Renew</text>

  <rect x="26" y="100" width="158" height="36" rx="5" fill="#FFFBEB" stroke="#D97706"/>
  <text x="105" y="114" text-anchor="middle" fill="#92400E" font-size="9.2" font-weight="700">Trademark (Act 1999)</text>
  <text x="105" y="128" text-anchor="middle" fill="#334155" font-size="8.2">Logos/Brands | 10 Yrs (Forever Renew)</text>

  <rect x="194" y="100" width="158" height="36" rx="5" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="273" y="114" text-anchor="middle" fill="#4C1D95" font-size="9.2" font-weight="700">Design &amp; Trade Secret</text>
  <text x="273" y="128" text-anchor="middle" fill="#334155" font-size="8.2">Design: 10+5 Yrs | Secret: Indefinite</text>

  <rect x="374" y="31" width="350" height="112" rx="7" fill="#FFFFFF" stroke="#0D7377" stroke-width="1.3"/>
  <rect x="374" y="31" width="350" height="22" rx="5" fill="#0D7377"/>
  <text x="549" y="46" text-anchor="middle" fill="#FFFFFF" font-size="9.8" font-weight="700">Software Licensing Spectrum (Closed vs Open)</text>

  <rect x="384" y="60" width="102" height="44" rx="5" fill="#FFF1F2" stroke="#DC2626"/>
  <text x="435" y="75" text-anchor="middle" fill="#991B1B" font-size="9.0" font-weight="700">Proprietary</text>
  <text x="435" y="88" text-anchor="middle" fill="#475569" font-size="7.9">Closed Source</text>
  <text x="435" y="99" text-anchor="middle" fill="#475569" font-size="7.9">Windows / EULA</text>

  <rect x="494" y="60" width="108" height="44" rx="5" fill="#FEF3C7" stroke="#D97706"/>
  <text x="548" y="75" text-anchor="middle" fill="#92400E" font-size="9.0" font-weight="700">GNU GPL (Copyleft)</text>
  <text x="548" y="88" text-anchor="middle" fill="#1E293B" font-size="7.9">Derivatives MUST</text>
  <text x="548" y="99" text-anchor="middle" fill="#C41414" font-size="7.9" font-weight="700">Stay Open (GPL)!</text>

  <rect x="610" y="60" width="104" height="44" rx="5" fill="#DCFCE7" stroke="#059669"/>
  <text x="662" y="75" text-anchor="middle" fill="#065F46" font-size="9.0" font-weight="700">MIT / BSD / Apache</text>
  <text x="662" y="88" text-anchor="middle" fill="#1E293B" font-size="7.9">Permissive FOSS</text>
  <text x="662" y="99" text-anchor="middle" fill="#059669" font-size="7.9" font-weight="700">Allows Closed Fork</text>

  <rect x="384" y="110" width="330" height="26" rx="5" fill="#EFF6FF" stroke="#0369A1"/>
  <text x="549" y="126" text-anchor="middle" fill="#0F294A" font-size="7.55" font-weight="700">Creative Commons (CC): BY (Credit) | SA (Share-Alike) | NC (Non-Comm) | ND (No-Deriv)</text>
</svg>"""


def svg_egov_and_ethical_ai() -> str:
    return """<svg viewBox="0 0 740 148" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="140" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="370" y="21" text-anchor="middle" fill="#0F294A" font-size="11.2" font-weight="700">E-Governance Models (SMART Governance), Digital India &amp; RTI Act, 2005</text>

  <rect x="18" y="32" width="166" height="62" rx="6" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="101" y="47" text-anchor="middle" fill="#1E3A8A" font-size="9.8" font-weight="700">G2C (Govt to Citizen)</text>
  <text x="101" y="62" text-anchor="middle" fill="#334155" font-size="8.3">DigiLocker, UMANG, e-Hospital</text>
  <text x="101" y="75" text-anchor="middle" fill="#334155" font-size="8.3">Passport Seva, e-Seva, UPI</text>
  <text x="101" y="88" text-anchor="middle" fill="#0369A1" font-size="8.1" font-weight="700">24x7 Citizen Portal Delivery</text>

  <rect x="196" y="32" width="166" height="62" rx="6" fill="#F0FDF4" stroke="#15803D" stroke-width="1.3"/>
  <text x="279" y="47" text-anchor="middle" fill="#14532D" font-size="9.8" font-weight="700">G2B (Govt to Business)</text>
  <text x="279" y="62" text-anchor="middle" fill="#334155" font-size="8.3">GeM Procurement, MCA21</text>
  <text x="279" y="75" text-anchor="middle" fill="#334155" font-size="8.3">GSTN Portal, e-Tendering</text>
  <text x="279" y="88" text-anchor="middle" fill="#15803D" font-size="8.1" font-weight="700">Ease of Doing Business</text>

  <rect x="374" y="32" width="166" height="62" rx="6" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.3"/>
  <text x="457" y="47" text-anchor="middle" fill="#4C1D95" font-size="9.8" font-weight="700">G2G (Govt to Govt)</text>
  <text x="457" y="62" text-anchor="middle" fill="#334155" font-size="8.3">e-Office, PRAGATI, NICNET</text>
  <text x="457" y="75" text-anchor="middle" fill="#334155" font-size="8.3">CCTNS Police Inter-State</text>
  <text x="457" y="88" text-anchor="middle" fill="#6D28D9" font-size="8.1" font-weight="700">Paperless Inter-Dept Sync</text>

  <rect x="552" y="32" width="170" height="62" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="637" y="47" text-anchor="middle" fill="#92400E" font-size="9.8" font-weight="700">G2E (Govt to Employee)</text>
  <text x="637" y="62" text-anchor="middle" fill="#334155" font-size="8.3">iGOT Karmayogi, e-HRMS</text>
  <text x="637" y="75" text-anchor="middle" fill="#334155" font-size="8.3">PFMS / GPF / E-Pay Slip</text>
  <text x="637" y="88" text-anchor="middle" fill="#B45309" font-size="8.1" font-weight="700">Internal Staff Services</text>

  <rect x="18" y="102" width="704" height="34" rx="6" fill="#0F294A"/>
  <text x="370" y="117" text-anchor="middle" fill="#FCD34D" font-size="9.2" font-weight="700">RTI Act 2005 SLA: 30 Days Normal | 48 Hours Life &amp; Liberty | Aadhaar Act 2016: UIDAI Digital Identity</text>
  <text x="370" y="130" text-anchor="middle" fill="#E0F2FE" font-size="8.4">Digital India (9 Pillars) + JAM Trinity (Jan Dhan - Aadhaar - Mobile) + WCAG 2.1 Accessibility (POUR)</text>
</svg>"""
