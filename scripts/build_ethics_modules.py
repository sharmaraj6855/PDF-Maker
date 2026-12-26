"""
Module Builders (Modules 01 to 09) for BPSC TRE 4.0 Society, Law and Ethics.
Strictly engineered to fit 1 full rich A4 page per module without overflowing into sparse pages.
Covers 100% of the syllabus JSON topics + BPSC TRE / STET priority areas cleanly.
"""
from __future__ import annotations

import os
from ethics_notes_engine import (
    TEMP_DIR,
    pbadge as pb,
    pcluster,
    syn_badge as sb,
)
from ethics_svgs import (
    svg_dpdp_2023_flow,
    svg_egov_and_ethical_ai,
    svg_ipr_and_foss,
    svg_it_act_framework,
)


def build_ethics_module_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # ── MODULE 01: Society and Technology (1 Page) ─────────────────────────────
    m01_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.1 Society, IT Role, Digital Society &amp; Knowledge Society</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Society &amp; Technology Co-Evolution:</b> A <b>society</b> is an organized human community sharing norms, institutions, and communication. <b>Information Technology (IT)</b> turns industrial societies into a <b>Digital Society</b> (connected via cloud/mobile) and a <b>Knowledge Society</b> (economy driven by creating, analyzing, and sharing knowledge — e.g., e-learning, telemedicine, smart farming).</div>
  <ul class="pts">
    <li><b>Characteristics &amp; Cultural Shift:</b> Real-time global collaboration, remote work/education (MOOCs/SWAYAM), cashless economy (UPI), faster civic response; shifts social interaction toward hyper-connected digital communities while introducing screen fatigue and echo chambers.</li>
    <li><b>Positive vs. Negative Social Impacts:</b> <span style="color:#15803D;font-weight:700">(+)</span> Inclusive banking, rural tele-health, rapid disaster alerts, automation; <span style="color:#C41414;font-weight:700">(-)</span> Misinformation virality, social isolation, job-skill disruption, cyberbullying, and digital addiction.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.2 Digital Footprints (Active vs Passive) &amp; Netiquettes</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Active Digital Footprint (Intentional)</h3>
      <ul class="pts">
        <li>Created deliberately when you share data: social posts, tweets, emails, comments, uploaded photos, online exam forms.</li>
        <li><b>Exam Cue:</b> You clicked <i>"Submit / Post / Send"</i> knowingly.</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Passive Digital Footprint (Automatic)</h3>
      <ul class="pts">
        <li>Collected silently without explicit submission: web-server IP logs, browser cookies, GPS telemetry, ad watch-time logs.</li>
        <li><b>Rule ("Digital Tattoo"):</b> Footprints persist in backups/caches; verify privacy settings!</li>
      </ul>
    </div>
  </div>
  <div class="tip-box"><b>Netiquette (Network Etiquette):</b> Respect copyright &amp; credit; avoid <b>ALL CAPS</b> (means shouting); never spam or forward unverified rumours; respect user privacy; respond calmly without flaming/trolling.</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.3 Digital Divide, Digital Inclusion, Accessibility &amp; Social Networking</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <table>
    <tr><th>Dimension</th><th>Core Meaning / Barrier</th><th>Indian Inclusion Measure / Solution</th><th>Priority</th></tr>
    <tr><td><b>Digital Divide (Access)</b></td><td>Gap in smartphones, laptops, electricity, broadband (Urban vs Rural, Income)</td><td>BharatNet optical fiber, CSCs, PM-WANI public Wi-Fi</td><td>{pcluster()}</td></tr>
    <tr><td><b>Skill &amp; Language Divide</b></td><td>English-only UIs and lack of digital literacy among elderly/rural citizens</td><td>PMGDISHA digital literacy, BHASHINI regional AI voice</td><td>{pcluster()}</td></tr>
    <tr><td><b>Accessibility (PwD)</b></td><td>Sites unusable by visually/hearing/motor impaired learners</td><td>WCAG 2.1 alt-text, captions, Braille displays, screen readers</td><td>{pcluster()}</td></tr>
  </table>
  <div class="ex-box"><b>Social Networking Impact:</b> Platforms connect alumni, mobilize relief, and support micro-entrepreneurs, yet recommendation algorithms create <b>filter bubbles / echo chambers</b>. Verify credible primary sources before resharing!</div>
</div>"""
    jobs.append(("01. Society & Technology", "M01_Society", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"), "module_label": "MODULE 01 • SOCIETY & TECHNOLOGY",
        "doc_title": "Module 01: Society, Technology, Digital Footprints & Divide",
        "subtitle": "Digital/Knowledge Society, Active vs Passive Footprints, Netiquette, Digital Divide & Inclusion",
        "pill": "FOUNDATION • TRE 1-2 Q", "ch_tag": "CH 01", "ch_prio": "MIMP", "body_html": m01_html,
    }))

    # ── MODULE 02: Cyber Ethics and Computer Ethics (1 Page) ───────────────────
    m02_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.1 Ethics, Computer Ethics, Cyber Ethics &amp; Professional IT Responsibility</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Computer &amp; Cyber Ethics:</b> Moral principles guiding computer professionals and netizens when laws lag behind new tech. Remember <b>Law = Legal minimum enforced by courts; Ethics = Moral duty ("Do what is right even when nobody watches")</b>.</div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Key Ten Commandments of Computer Ethics</h3>
      <ul class="pts">
        <li>Do not use a computer to harm other people or interfere with their work.</li>
        <li>Do not snoop in others' files or steal via computers.</li>
        <li>Do not copy proprietary software you have not paid for.</li>
        <li>Think about the <b>social consequences</b> of programs you design.</li>
      </ul>
    </div>
    <div class="box box-green" style="margin-bottom:0">
      <h3>Ethical Decision-Making Checklist</h3>
      <ul class="pts">
        <li><b>1. Identify Stakeholders:</b> Who gains and who might be harmed?</li>
        <li><b>2. Privacy &amp; Consent Test:</b> Is data gathered fairly &amp; transparently?</li>
        <li><b>3. Legal &amp; Policy Check:</b> Complies with IT Act, DPDP, copyright?</li>
        <li><b>4. Public Safety First:</b> Never hide critical defects for release speed.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.2 Intellectual Property Overview, Plagiarism &amp; Software Piracy</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Concept</th><th>Core Meaning</th><th>Category</th><th>Key Example / Exam Distinction</th><th>Priority</th></tr>
    <tr><td><b>Plagiarism</b></td><td>Presenting another's words, ideas, or code as yours without credit</td><td>Ethical Breach</td><td>Direct copy, Paraphrasing, Mosaic, Self-plagiarism</td><td>{pcluster()}</td></tr>
    <tr><td><b>Copyright Infringement</b></td><td>Unauthorized copying/sharing of copyrighted books, media, code</td><td>Legal Offence</td><td>Uploading paid PDF textbooks illegally to Telegram</td><td>{pcluster()}</td></tr>
    <tr><td><b>Software Piracy</b></td><td>Illegal duplication, cracking, or over-installing paid software</td><td>Legal Offence</td><td><b>Softlifting</b> (1 key on 40 PCs), <b>Hard-disk loading</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Patents &amp; Trademarks</b></td><td><b>Patent</b> protects novel inventions (20 yrs); <b>TM</b> protects brand logos</td><td>Legal IPR</td><td>Distinct from Copyright (expression/source code)</td><td>{pcluster()}</td></tr>
  </table>
  <div class="trap-box"><b>HIGH-YIELD EXAM TRAP:</b> Is Plagiarism identical to Copyright Infringement? <b>NO!</b> Using a 200-year-old public-domain poem without author credit is still <b>Plagiarism</b> (ethical fault) even though Copyright expired! Conversely, copying an entire cited paid e-book freely is <b>Copyright Infringement</b>!</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.3 Open-Source Software Ethics &amp; Responsible Technology Use</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Open-Source Ethics:</b> FOSS communities thrive on transparency, peer review, and trust. Responsible FOSS reuse requires <b>preserving original copyright notices, shipping LICENSE text, disclosing changes, and never claiming someone else's repo as original</b>.</li>
    <li><b>Responsible Digital Behaviour:</b> Fact-check before sharing news; verify URLs (`https://`) before banking; never share OTPs/passwords; respect cultural sensitivity and children's online safety; balance screen hours for mental &amp; physical health.</li>
  </ul>
  <div class="anl-box"><b>Classroom Analogy:</b> Borrowing a classmate's notes after asking and writing <i>"Thanks to Priya"</i> = ethical credit &amp; license compliance. Erasing Priya's name and putting yours = <b>Plagiarism</b>. Selling photocopies of a copyrighted guidebook outside = <b>Copyright Infringement</b>.</div>
</div>"""
    jobs.append(("02. Cyber & Computer Ethics", "M02_Ethics", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"), "module_label": "MODULE 02 • CYBER & COMPUTER ETHICS",
        "doc_title": "Module 02: Computer Ethics, Plagiarism, Piracy & FOSS Ethics",
        "subtitle": "IT Professional Responsibility, Decision Frameworks, Plagiarism vs Infringement & Software Piracy",
        "pill": "HIGH ACCURACY • ETHICS", "ch_tag": "CH 02", "ch_prio": "MIMP", "body_html": m02_html,
    }))

    # ── MODULE 03: Cyber Laws and IT Act, 2000 (1 Page) ────────────────────────
    m03_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.1 Information Technology Act, 2000 (Objectives, 2008 Amendment &amp; Authentication)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>IT Act, 2000 (Enacted 17 Oct 2000; Major Amendment 2008):</b> India's primary cyber legislation giving <b>legal recognition to electronic records, digital signatures, and e-commerce</b> while defining cyber offences and CERT-In oversight. <b>1st Schedule Exclusions:</b> Does NOT apply to Wills, Power of Attorney, Trust Deeds, Negotiable Instruments (except cheques), and Sale of Immovable Property.</div>
  <ul class="pts">
    <li><b>Sec 3 (Digital Signature):</b> Authenticates electronic records using <b>Asymmetric Cryptography (PKI) + Hash Function</b> verified via a Digital Signature Certificate (DSC) issued by licensed Certifying Authority (CCA).</li>
    <li><b>Sec 3A (Electronic Signature, 2008):</b> Technology-neutral electronic authentication listed in 2nd Schedule — powers <b>Aadhaar eSign</b>.</li>
    <li><b>Sec 10A (E-Contracts):</b> Contracts formed electronically (click-wrap, browse-wrap, shrink-wrap, email) are <b>legally enforceable</b>.</li>
  </ul>
  <div class="svg-box">{svg_it_act_framework()}</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.2 Key Cyber Offences, Penalties &amp; Intermediary Safe Harbour (Verify Exact Sections!)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>IT Act Section</th><th>Covered Offence / Statutory Provision</th><th>Maximum Penalty / Status</th><th>Priority</th></tr>
    <tr><td><b>Sec 43</b></td><td>Civil unauthorized access, data download, virus/contaminant, DoS damage</td><td>Civil Damages/Compensation (Adjudicating Officer)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 65</b></td><td>Tampering / concealing / altering legally required computer source code</td><td>Up to 3 yrs jail or Rs. 2 lakh fine or both</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66</b></td><td>Computer-related offence (commits Sec 43 act <b>dishonestly / fraudulently</b>)</td><td>Up to 3 yrs jail or Rs. 5 lakh fine or both</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66A</b></td><td>Sending offensive messages via communication service</td><td><b>STRUCK DOWN (Shreya Singhal v. UOI, SC 2015)</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66B</b></td><td>Dishonestly receiving stolen computer resource or communication device</td><td>Up to 3 yrs jail and/or Rs. 1 lakh fine</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66C</b></td><td><b>Identity Theft:</b> Fraudulent use of another's password, e-signature, unique ID</td><td>Up to 3 yrs jail and Rs. 1 lakh fine</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66D</b></td><td><b>Cheating by Personation</b> using computer/resource (Phishing, fake profile)</td><td>Up to 3 yrs jail and Rs. 1 lakh fine</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66E / 66F</b></td><td><b>66E:</b> Violation of Privacy (private image) | <b>66F:</b> Cyber Terrorism</td><td><b>66E:</b> 3 yrs/Rs.2L | <b>66F:</b> Imprisonment for <b>LIFE</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 67 / 67B</b></td><td><b>67:</b> Obscene electronic content | <b>67B:</b> Child Sexual Abuse Material (CSAM)</td><td><b>67:</b> 3y/5L (1st), 5y/10L (2nd) | <b>67B:</b> 5y / 7y strict</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 70B &amp; 79</b></td><td><b>70B:</b> CERT-In (National Agency) | <b>79:</b> Intermediary Safe Harbour + IT Rules 2021</td><td>79 exempts ISPs/platforms if passive + timely takedown</td><td>{pcluster()}</td></tr>
  </table>
</div>"""
    jobs.append(("03. Cyber Laws & IT Act", "M03_ITAct", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"), "module_label": "MODULE 03 • CYBER LAWS & IT ACT 2000",
        "doc_title": "Module 03: Indian IT Act 2000, Cyber Sections & Safe Harbour",
        "subtitle": "Digital/Electronic Signatures, E-Contracts, Sec 43–67B Matrix, Shreya Singhal (66A) & CERT-In",
        "pill": "MOST IMPORTANT • TRE PYQ", "ch_tag": "CH 03", "ch_prio": "MIMP", "body_html": m03_html,
    }))

    # ── MODULE 04: Privacy and Data Protection (1 Page) ────────────────────────
    m04_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.1 Privacy Right, Personal vs Sensitive Data (SPDI) &amp; Data Principles</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Right to Privacy in India:</b> In <i><b>Justice K.S. Puttaswamy (Retd.) v. Union of India (2017)</b></i>, a unanimous 9-judge Supreme Court bench held Privacy to be a <b>Fundamental Right under Article 21</b>. State intrusion must pass 3 tests: <b>Legality (law exists), Legitimate Aim, and Proportionality</b>.</div>
  <ul class="pts">
    <li><b>Personal Data vs. Sensitive Personal Data (SPDI, Sec 43A Rules 2011):</b> Personal data identifies an individual (name, phone, email). <b>SPDI</b> carries higher risk: passwords, bank/card credentials, health/medical records, biometrics, and sexual orientation.</li>
    <li><b>Core Data Protection Principles:</b> Lawfulness &amp; Free Consent · Purpose Limitation · <b>Data Minimization</b> (collect strictly needed fields) · Accuracy · <b>Storage Limitation</b> (delete after purpose ends) · Security Safeguards · Breach Notification (<b>CERT-In: report within 6 hours</b>).</li>
  </ul>
  <div class="svg-box">{svg_dpdp_2023_flow()}</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.2 Digital Personal Data Protection (DPDP) Act, 2023 &amp; Online Tracking</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>DPDP Role / Infraction</th><th>Statutory Meaning / Breach Condition (Schedule)</th><th>Rights / Max Penalty Ceiling</th><th>Priority</th></tr>
    <tr><td><b>Data Principal</b></td><td>Individual to whom data relates (Child = <b>&lt;18 yrs</b> -> parent/guardian)</td><td>Access, Correct, Erase, Grievance, Nominate (Duty Fine: <b>Rs. 10k</b>)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Data Fiduciary (DF)</b></td><td>Entity deciding purpose &amp; means; Significant DF (SDF) adds DPO + Audit</td><td>No Safeguards: <b>Rs. 250 Cr</b> | No Breach Notice: <b>Rs. 200 Cr</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Children's Data (Sec 9)</b></td><td>Must get verifiable parental consent; <b>NO tracking / targeted ads</b></td><td>Breach of Child Safeguards: Up to <b>Rs. 200 Crore</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>SDF Breach / Other</b></td><td>SDF audit/DPIA failure (Sec 10) or general non-compliance</td><td>SDF: <b>Rs. 150 Cr</b> | Other: <b>Rs. 50 Cr</b> (Appeal: <b>TDSAT</b>)</td><td>{pcluster()}</td></tr>
  </table>
  <div class="ex-box"><b>Cookies, Privacy Policies &amp; Consent Managers:</b> <b>First-party cookies</b> stay on the visited site (login cart); <b>Third-party cookies</b> track users cross-site for ads. Privacy policies must be clear &amp; itemized; under DPDP 2023 a registered <b>Consent Manager</b> gives citizens one-dashboard control to grant/withdraw consent!</div>
</div>"""
    jobs.append(("04. Privacy & Data Protection", "M04_Privacy", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"), "module_label": "MODULE 04 • PRIVACY & DATA PROTECTION",
        "doc_title": "Module 04: Right to Privacy, SPDI, DPDP Act 2023 & Cookies",
        "subtitle": "Puttaswamy (Art 21), Data Principal vs Fiduciary, Rs. 250 Cr Penalty Schedule, DPBI & Tracking",
        "pill": "HIGH WEIGHTAGE • MODERN LAW", "ch_tag": "CH 04", "ch_prio": "MIMP", "body_html": m04_html,
    }))

    # ── MODULE 05: Cybercrime and Information Security Ethics (1 Page) ─────────
    m05_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.1 Malware Taxonomy &amp; Major Cybercrime Types</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Malware / Attack</th><th>Exact Mechanism &amp; Exam Distinction</th><th>Primary Defense</th><th>Priority</th></tr>
    <tr><td><b>Computer Virus</b></td><td>Attaches to host file/macro; needs <b>human execution</b> to replicate</td><td>Updated Antivirus + avoid cracked files</td><td>{pcluster()}</td></tr>
    <tr><td><b>Computer Worm</b></td><td>Standalone malware that <b>self-replicates autonomously across networks</b></td><td>OS patching + Network Firewall</td><td>{pcluster()}</td></tr>
    <tr><td><b>Trojan Horse</b></td><td>Disguised as useful free app (opens backdoor); <b>does NOT self-replicate</b></td><td>Official app stores + verify hashes</td><td>{pcluster()}</td></tr>
    <tr><td><b>Ransomware</b></td><td>Encrypts victim disk/files and demands payment/crypto ransom for key</td><td>Offline immutable backups (3-2-1 rule)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Phishing / Vishing / Smishing</b></td><td>Spoofed Email/Site (<b>Phishing</b>), Voice call (<b>Vishing</b>), SMS (<b>Smishing</b>), CEO (<b>Whaling</b>)</td><td>Check URL domain + enable MFA/OTP guard</td><td>{pcluster()}</td></tr>
    <tr><td><b>Spyware / Keylogger</b></td><td>Covertly logs keystrokes/screen to steal banking PINs &amp; passwords</td><td>Anti-spyware + virtual banking keyboard</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Stalking, Bullying &amp; Fraud Reporting:</b> Repeated unwanted digital tracking/harassment is <b>Cyberstalking</b> (BNS 2023 Sec 78 / earlier IPC Sec 354D). For online financial/UPI fraud, call India's toll-free helpline <b>1930</b> immediately and file at <b>cybercrime.gov.in</b>!</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.2 Social Engineering, Hacker Hats &amp; Ethical Hacking</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid3">
    <div class="box box-green" style="margin-bottom:0">
      <h3>White Hat (Ethical)</h3>
      <p style="margin:0;font-size:8pt">Authorized security testers with written scope &amp; NDA; fix flaws proactively.</p>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Grey Hat (Unauthorized)</h3>
      <p style="margin:0;font-size:8pt">Finds flaws without prior permission; lacks malicious theft intent, yet risky.</p>
    </div>
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Black Hat (Cracker)</h3>
      <p style="margin:0;font-size:8pt">Breaks security illegally for theft, espionage, sabotage, or ransom.</p>
    </div>
  </div>
  <ul class="pts">
    <li><b>Social Engineering Psychological Tricks:</b> Manipulating humans rather than software — <b>Pretexting</b> (invented KYC/IT story), <b>Baiting</b> (dropped "Bonus" USB drive), <b>Tailgating</b> (following staff past badge door), <b>Quid Pro Quo</b> (fake tech-support gift), <b>Shoulder Surfing</b> (peeking ATM PIN).</li>
    <li><b>Responsible Disclosure &amp; Forensics:</b> Ethical researchers report zero-days confidentially to vendors (commonly <b>90-day disclosure window</b>) via Bug Bounty / CVE instead of selling exploits. In <b>Computer Forensics</b>, investigators create bit-stream clones and verify cryptographic <b>SHA-256 hashes</b> to preserve legal admissibility.</li>
  </ul>
</div>"""
    jobs.append(("05. Cybercrime & Security Ethics", "M05_Cybercrime", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"), "module_label": "MODULE 05 • CYBERCRIME & INFOSEC ETHICS",
        "doc_title": "Module 05: Malware, Cybercrime, Social Engineering & Forensics",
        "subtitle": "Virus vs Worm vs Trojan vs Ransomware, Phishing/Vishing/Smishing, 1930 Helpline & Ethical Hacking",
        "pill": "HIGH YIELD • TRE & STET", "ch_tag": "CH 05", "ch_prio": "MIMP", "body_html": m05_html,
    }))

    # ── MODULE 06: Intellectual Property Rights & Licensing (1 Page) ───────────
    m06_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.1 Five Pillars of Intellectual Property Rights (Indian Statutes)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_ipr_and_foss()}</div>
  <table>
    <tr><th>IPR Type</th><th>Indian Statute</th><th>What It Protects</th><th>Validity Term</th><th>Independent Creation Rule</th></tr>
    <tr><td><b>Copyright</b></td><td>Copyright Act, 1957</td><td>Literary, books, music, films &amp; <b>Source Code</b></td><td><b>Author Life + 60 Yrs</b></td><td>Allowed if created independently (no copying)</td></tr>
    <tr><td><b>Patent</b></td><td>Patents Act, 1970</td><td>Novel, useful technical invention/process</td><td><b>20 Yrs</b> (non-renewable)</td><td>Blocked even if re-invented independently!</td></tr>
    <tr><td><b>Trademark</b></td><td>Trademarks Act, 1999</td><td>Brand names, logos, taglines (distinction)</td><td><b>10 Yrs</b> (forever renew)</td><td>Assessed on likelihood of consumer confusion</td></tr>
    <tr><td><b>Design &amp; Secret</b></td><td>Designs Act, 2000</td><td>Industrial aesthetic shape / NDA secret recipe</td><td>Design: <b>10+5 Yrs</b> | Secret: &infin;</td><td>Secret lost if reverse-engineered or leaked</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.2 Software Licensing (Proprietary, FOSS Copyleft vs Permissive, CC) &amp; Piracy</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Software Categories</h3>
      <ul class="pts">
        <li><b>Proprietary (EULA):</b> Paid license, closed source (Windows, Photoshop).</li>
        <li><b>Freeware vs. Shareware:</b> Freeware = zero cost closed binary (Adobe Reader); Shareware = trial expiring/limited until paid (WinRAR).</li>
        <li><b>FOSS (4 Freedoms):</b> Run, Study/Modify source, Share copies, Share improvements.</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>GPL (Copyleft) vs MIT / BSD / Apache 2.0</h3>
      <ul class="pts">
        <li><b>GNU GPL (Copyleft):</b> Derivative works distributed MUST keep <b>open source under GPL</b> (Linux, GCC).</li>
        <li><b>MIT / BSD / Apache 2.0 (Permissive):</b> Allow <b>closed commercial forks</b> with attribution notice (Apache adds patent grant!).</li>
        <li><b>Creative Commons (CC):</b> Media clauses <code>BY</code>, <code>SA</code>, <code>NC</code>, <code>ND</code> (<b>SA &amp; ND never combine!</b>).</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("06. IPR & Licensing", "M06_IPR", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"), "module_label": "MODULE 06 • IPR & OPEN-SOURCE LICENSING",
        "doc_title": "Module 06: Intellectual Property Rights, FOSS & Creative Commons",
        "subtitle": "Copyright/Patent/TM/Design/Secret Durations, GPL Copyleft vs MIT/Apache, Freeware/Shareware & CC",
        "pill": "GUARANTEED PYQ • IPR & FOSS", "ch_tag": "CH 06", "ch_prio": "MIMP", "body_html": m06_html,
    }))

    # ── MODULE 07: Professional, Workplace Ethics & Green Computing (1 Page) ───
    m07_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.1 IT Professional Conduct, Workplace Ethics &amp; Accessibility (PwD)</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>ACM/IEEE Conduct, Conflict &amp; Privacy</h3>
      <ul class="pts">
        <li><b>Public Welfare Priority:</b> Honesty, competence, transparency; never falsify QA or security test reports.</li>
        <li><b>Conflict of Interest:</b> Disclose family/financial ties in vendor selection or freelance side-projects competing with employer.</li>
        <li><b>Workplace Privacy &amp; Inclusion:</b> Monitoring requires prior clear notice &amp; proportionality. Enforce gender equality &amp; safe POSH-compliant digital workspaces.</li>
      </ul>
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>WCAG 2.1 Accessibility (POUR) &amp; Ergonomics</h3>
      <ul class="pts">
        <li><b>P - Perceivable:</b> Alt-text for images, captions, high contrast (4.5:1).</li>
        <li><b>O - Operable:</b> Full keyboard Tab navigation (no mouse trap).</li>
        <li><b>U - Understandable:</b> Simple language &amp; predictable forms.</li>
        <li><b>R - Robust:</b> Works across screen readers &amp; RPwD Act 2016 standards.</li>
        <li><b>Health:</b> Neutral wrist prevents <b>Carpal Tunnel (RSI)</b>; apply <b>20-20-20 rule</b> for eyes; monitor at eye level (50–70 cm).</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.2 Responsible AI Ethics, Algorithmic Bias &amp; Green Computing (E-Waste)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Responsible AI Pillars:</b> <b>Fairness</b> (mitigate skewed training data/algorithmic bias) · <b>Transparency &amp; Explainability (XAI)</b> (human-understandable loan/medical decisions) · <b>Accountability</b> (human governance over AI errors) · <b>Privacy &amp; Safety</b>.</div>
  <table>
    <tr><th>E-Waste Toxic Substance</th><th>Common Source Device</th><th>Severe Health / Environmental Hazard</th><th>Indian Rule / Green Fix</th></tr>
    <tr><td><b>Lead (Pb)</b></td><td>CRT glass monitors, PCB solder</td><td>Brain, kidney &amp; nervous system damage</td><td rowspan="3"><b>3R: Reduce &rarr; Reuse &rarr; Recycle</b>;<br><b>E-Waste Rules 2022 (EPR)</b>;<br>CPCB authorized dismantlers;<br><b>RoHS</b> &amp; <b>Energy Star</b></td></tr>
    <tr><td><b>Mercury (Hg)</b></td><td>Old LCD backlights, relays, switches</td><td>CNS/brain toxicity &amp; water bioaccumulation</td></tr>
    <tr><td><b>Cadmium (Cd) &amp; PVC</b></td><td>NiCd batteries, cables/plastic casings</td><td>Kidney/bone disease; open burning emits <b>Dioxins</b></td></tr>
  </table>
  <div class="anl-box"><b>Green Computing Practices:</b> Server virtualization, dark/sleep power states, cloud workload right-sizing, duplex printing, hardware refurbishment, and banning informal open-acid burning of circuit boards.</div>
</div>"""
    jobs.append(("07. Workplace & Green Ethics", "M07_Workplace", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"), "module_label": "MODULE 07 • WORKPLACE, ACCESSIBILITY & E-WASTE",
        "doc_title": "Module 07: Professional Ethics, WCAG, Responsible AI & E-Waste",
        "subtitle": "ACM/IEEE Codes, Conflict of Interest, WCAG POUR, Ergonomics, Lead/Hg/Cd Hazards & EPR",
        "pill": "HIGH YIELD • E-WASTE & ERGONOMICS", "ch_tag": "CH 07", "ch_prio": "IMP", "body_html": m07_html,
    }))

    # ── MODULE 08: E-Governance and Digital Rights (1 Page) ────────────────────
    m08_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.1 E-Governance Objectives, SMART Model &amp; Four Interaction Pillars</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>E-Governance (SMART Governance):</b> Applying ICT to make public administration <b>S</b>imple, <b>M</b>oral, <b>A</b>ccountable, <b>R</b>esponsive, and <b>T</b>ransparent — cutting corruption, queues, and paper delays across <b>G2C, G2B, G2G, and G2E</b> interactions.</div>
  <div class="svg-box">{svg_egov_and_ethical_ai()}</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.2 Digital India, Aadhaar, UPI, RTI Act 2005 &amp; Digital Rights</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Initiative / Act</th><th>Core Architecture / Legal Mandate</th><th>Key Exam Numbers &amp; Impact</th><th>Priority</th></tr>
    <tr><td><b>Digital India (2015)</b></td><td>3 Vision Areas, <b>9 Core Pillars</b> (Broadband, Mobile, CSC, e-Gov, e-Kranti...)</td><td>DigiLocker, UMANG, SWAYAM, BHASHINI</td><td>{pcluster()}</td></tr>
    <tr><td><b>Aadhaar Act, 2016</b></td><td>UIDAI 12-digit biometric/demographic ID + <b>16-digit Virtual ID (VID)</b></td><td>JAM Trinity (Jan Dhan-Aadhaar-Mobile) DBT</td><td>{pcluster()}</td></tr>
    <tr><td><b>Digital Payments (NPCI)</b></td><td><b>UPI</b>, BHIM, RuPay, IMPS, <b>AePS</b> (micro-ATM biometric inclusion)</td><td>Instant zero-fee retail P2P/P2M settlement</td><td>{pcluster()}</td></tr>
    <tr><td><b>RTI Act, 2005</b></td><td>Right to seek public authority records from PIO</td><td>Normal: <b>30 Days</b> | Life &amp; Liberty: <b>48 Hours</b></td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Digital Rights &amp; Expression:</b> Online speech enjoys constitutional protection under <b>Article 19(1)(a)</b> subject to reasonable restrictions under <b>Article 19(2)</b> (sovereignty, public order, defamation). In <i>Anuradha Bhasin (2020)</i>, SC ruled indefinite internet shutdowns invalid; bans must be temporary, published, and proportional.</div>
</div>"""
    jobs.append(("08. E-Governance & Digital Rights", "M08_EGov", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"), "module_label": "MODULE 08 • E-GOVERNANCE & DIGITAL RIGHTS",
        "doc_title": "Module 08: E-Governance Models, Digital India, UPI & RTI 2005",
        "subtitle": "G2C/G2B/G2G/G2E Examples, 9 Digital India Pillars, Aadhaar VID, NPCI Payments & Art. 19 Rights",
        "pill": "INDIA DIGITAL STACK • TRE FOCUS", "ch_tag": "CH 08", "ch_prio": "MIMP", "body_html": m08_html,
    }))

    # ── MODULE 09: Emerging Ethical Issues (1 Page) ────────────────────────────
    m09_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.1 AI Ethics, Deepfakes, Social Media Accountability &amp; Mass Surveillance</h2>
    <div class="hdr-badges">{sb(False)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Ethics of AI &amp; Machine Learning:</b> Black-box neural models risk hidden <b>algorithmic bias</b> in hiring, bail, and credit scoring. Enforce fairness audits, diverse datasets, <b>Explainable AI (XAI)</b>, and clear human-in-the-loop accountability.</li>
    <li><b>Deepfakes &amp; Synthetic Media:</b> GAN/diffusion models create forged voices/videos leading to fraud (<b>Sec 66D</b>), non-consensual harm (<b>Sec 66E</b>), and election disinformation. Solution: digital watermarking (C2PA), detection tools, and <b>IT Rules 2021</b> rapid takedown duties.</li>
    <li><b>Social Media &amp; Surveillance Balance:</b> Curating feeds solely for outrage boosts polarization; secret biometric mass surveillance fails Puttaswamy <b>proportionality</b> unless backed by valid narrow law &amp; judicial/executive oversight.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.2 Big Data 5Vs, IoT, Autonomous Robotics, Green AI &amp; Digital Well-Being</h2>
    <div class="hdr-badges">{sb(False)} {pb('IMP')}</div>
  </div>
  <table>
    <tr><th>Emerging Domain</th><th>Key Technical / Ethical Concepts</th><th>Primary Risk</th><th>Ethical Mitigation</th></tr>
    <tr><td><b>Big Data Analytics</b></td><td><b>5 Vs: Volume, Velocity, Variety, Veracity, Value</b></td><td>Secondary unconsented use &amp; <b>Re-identification</b></td><td>DPDP consent, k-anonymity, minimization</td></tr>
    <tr><td><b>IoT &amp; Smart Homes</b></td><td>Always-on mics, wearables, smart meters</td><td>Default passwords (Mirai botnet), covert snooping</td><td>Mandatory firmware updates, Privacy-by-Design</td></tr>
    <tr><td><b>Autonomous Systems</b></td><td>Self-driving cars, drones, medical bots (<b>Trolley Dilemma</b>)</td><td>Unclear legal liability during unavoidable crashes</td><td>Strict safety certification, human override</td></tr>
    <tr><td><b>Tech Sustainability &amp; Well-Being</b></td><td>Hyperscale AI training wattage, cooling water, <b>Dark Patterns</b></td><td>Carbon footprint, e-waste, teen dopamine loops</td><td>Renewable data centres, CCPA dark-pattern ban, screen caps</td></tr>
  </table>
  <div class="trap-box"><b>CCPA Dark Patterns Guidelines (India, 2023):</b> Bans deceptive UX tricks such as <i>False Urgency</i> ("1 seat left!"), <i>Basket Sneaking</i> (pre-checked add-ons), <i>Confirmshaming</i>, and <i>Roach Motel</i> (easy signup, hidden cancel button).</div>
</div>"""
    jobs.append(("09. Emerging Ethical Issues", "M09_Emerging", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"), "module_label": "MODULE 09 • EMERGING TECH & AI ETHICS",
        "doc_title": "Module 09: Ethical Issues in AI, Deepfakes, Big Data, IoT & Green Tech",
        "subtitle": "Algorithmic Bias, XAI, Big Data 5Vs, IoT Security, Trolley Problem, Carbon & Dark Patterns",
        "pill": "SUPPLEMENTARY • MODERN CS", "ch_tag": "CH 09", "ch_prio": "IMP", "body_html": m09_html,
    }))

    return jobs
