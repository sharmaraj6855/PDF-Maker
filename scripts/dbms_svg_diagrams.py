"""
Generate 20 crisp Cambria-font SVG diagrams & flowcharts rendered via Chrome headless
for SECE2280 Database Management System (Modules 1-8 & Practicals 1-10).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch

def get_dbms_svg_specs() -> list[tuple[str, int, int, str]]:
    svgs = []

    # 1. File System vs DBMS
    svgs.append(("dbms_m1_files_vs_dbms", 1080, 360, """
  <rect x="20" y="14" width="500" height="332" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="270" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">Traditional File System (Isolated Data Silos)</text>
  <rect x="55" y="72" width="175" height="58" rx="8" fill="#ffffff" stroke="#c41414"/><text x="142" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Exam App (.txt)</text>
  <rect x="295" y="72" width="195" height="58" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="392" y="106" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Fees File (Duplicate Address!)</text>
  <rect x="55" y="156" width="175" height="58" rx="8" fill="#ffffff" stroke="#c41414"/><text x="142" y="190" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Library App (.csv)</text>
  <rect x="295" y="156" width="195" height="58" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="392" y="190" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Hostel File (Old Address!)</text>
  <line x1="230" y1="101" x2="293" y2="101" stroke="#c41414" stroke-width="2" marker-end="url(#arrR)"/>
  <line x1="230" y1="185" x2="293" y2="185" stroke="#c41414" stroke-width="2" marker-end="url(#arrR)"/>
  <rect x="55" y="238" width="435" height="88" rx="8" fill="#ffffff" stroke="#c41414"/>
  <text x="272" y="268" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Critical Problems:</text>
  <text x="272" y="294" text-anchor="middle" font-size="14" fill="#1e293b">Data Redundancy • Update Inconsistency • Zero Concurrency Control</text>
  <text x="272" y="314" text-anchor="middle" font-size="14" fill="#1e293b">No Crash Recovery • Weak Role Security</text>

  <rect x="550" y="14" width="510" height="332" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="805" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Centralized DBMS Engine (Single Source of Truth)</text>
  <rect x="580" y="72" width="130" height="44" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="645" y="99" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Admission App</text>
  <rect x="740" y="72" width="130" height="44" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="805" y="99" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Library App</text>
  <rect x="900" y="72" width="130" height="44" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="965" y="99" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Accounts App</text>
  <line x1="645" y1="116" x2="760" y2="152" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
  <line x1="805" y1="116" x2="805" y2="152" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
  <line x1="965" y1="116" x2="850" y2="152" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
  <rect x="655" y="154" width="300" height="56" rx="10" fill="#0f294a"/>
  <text x="805" y="182" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">DBMS Query &amp; Transaction Layer</text>
  <text x="805" y="202" text-anchor="middle" font-size="13" fill="#fde68a">ACID • Locks • Constraints • Views • Recovery</text>
  <line x1="805" y1="210" x2="805" y2="240" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <rect x="615" y="244" width="380" height="80" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="805" y="276" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Shared Unified University Database</text>
  <text x="805" y="302" text-anchor="middle" font-size="14" fill="#0f294a">1 Student Record → Updated Once, Seen Consistently by All!</text>
"""))

    # 2. 3-Schema Architecture + Data Independence + System Architecture
    svgs.append(("dbms_m1_3schema_arch", 1080, 360, """
  <rect x="20" y="14" width="525" height="332" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="282" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Three-Schema Architecture &amp; Data Independence</text>
  <rect x="55" y="64" width="140" height="44" rx="8" fill="#0369a1"/><text x="125" y="91" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">View 1 (Student)</text>
  <rect x="212" y="64" width="140" height="44" rx="8" fill="#0369a1"/><text x="282" y="91" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">View 2 (Faculty)</text>
  <rect x="370" y="64" width="145" height="44" rx="8" fill="#0369a1"/><text x="442" y="91" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">View 3 (Admin)</text>
  <line x1="282" y1="108" x2="282" y2="146" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <text x="395" y="132" font-size="13" font-weight="bold" fill="#15803d">Logical Independence ↑</text>

  <rect x="75" y="150" width="415" height="58" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="282" y="177" text-anchor="middle" font-size="16" font-weight="bold" fill="#0d7377">Conceptual / Logical Schema</text>
  <text x="282" y="198" text-anchor="middle" font-size="13" fill="#0f294a">WHAT tables, columns, relationships &amp; constraints exist</text>
  <line x1="282" y1="208" x2="282" y2="246" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <text x="400" y="232" font-size="13" font-weight="bold" fill="#c41414">Physical Independence ↑</text>

  <rect x="75" y="250" width="415" height="66" rx="10" fill="#0f294a"/>
  <text x="282" y="278" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">Internal / Physical Schema</text>
  <text x="282" y="301" text-anchor="middle" font-size="13" fill="#ffffff">HOW bytes, B+ Tree indexes &amp; blocks sit on SSD/HDD</text>

  <rect x="565" y="14" width="495" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="812" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">DBMS Internal Engine Architecture</text>
  <rect x="605" y="64" width="415" height="44" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="812" y="91" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Users: Naive • App Programmers • Analysts • DBA</text>
  <line x1="812" y1="108" x2="812" y2="132" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="605" y="136" width="415" height="64" rx="8" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
  <text x="812" y="162" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Query Processor Components</text>
  <text x="812" y="186" text-anchor="middle" font-size="14" fill="#0f294a">DDL Interpreter • DML Compiler • Query Optimizer</text>
  <line x1="812" y1="200" x2="812" y2="224" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="605" y="228" width="415" height="64" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
  <text x="812" y="254" text-anchor="middle" font-size="16" font-weight="bold" fill="#b45309">Storage &amp; Transaction Manager</text>
  <text x="812" y="278" text-anchor="middle" font-size="14" fill="#0f294a">Buffer Manager • File Manager • Lock &amp; Log Recovery</text>
  <text x="812" y="324" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Disk Storage: Data Files + Data Dictionary + Indices</text>
"""))

    # 3. ER Notation Symbols
    svgs.append(("dbms_m2_er_symbols", 1080, 360, """
  <rect x="20" y="14" width="1040" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Complete Chen E-R Notation Legend (Must Know for Exams!)</text>
  <g font-size="14" font-weight="bold" text-anchor="middle">
    <rect x="48" y="68" width="225" height="118" rx="10" fill="#fff" stroke="#0369a1"/>
    <rect x="92" y="84" width="136" height="42" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.5"/><text x="160" y="110" fill="#0f294a">STUDENT</text>
    <text x="160" y="152" fill="#0369a1">Strong Entity Set</text><text x="160" y="172" font-weight="normal" font-size="13" fill="#475569">(Independent Key)</text>

    <rect x="292" y="68" width="235" height="118" rx="10" fill="#fff" stroke="#c41414"/>
    <rect x="336" y="82" width="146" height="46" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
    <rect x="342" y="88" width="134" height="34" fill="none" stroke="#c41414" stroke-width="1.5"/>
    <text x="409" y="110" fill="#c41414">PAYMENT</text>
    <text x="409" y="152" fill="#c41414">Weak Entity Set</text><text x="409" y="172" font-weight="normal" font-size="13" fill="#475569">(Double Box + Owner FK)</text>

    <rect x="546" y="68" width="240" height="118" rx="10" fill="#fff" stroke="#0d7377"/>
    <polygon points="666,78 736,108 666,138 596,108" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
    <text x="666" y="113" fill="#0d7377">ENROLLS</text>
    <text x="666" y="158" fill="#0d7377">Relationship Set</text><text x="666" y="176" font-weight="normal" font-size="13" fill="#475569">(Double Diamond = Identifying)</text>

    <rect x="805" y="68" width="235" height="118" rx="10" fill="#fff" stroke="#15803d"/>
    <ellipse cx="922" cy="105" rx="68" ry="24" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
    <text x="922" y="110" text-decoration="underline" fill="#0f294a">Roll_No</text>
    <text x="922" y="152" fill="#15803d">Key Attribute (Underlined)</text><text x="922" y="172" font-weight="normal" font-size="13" fill="#475569">(Dashed Underline = Discriminator)</text>

    <rect x="48" y="204" width="315" height="122" rx="10" fill="#fff" stroke="#6d28d9"/>
    <ellipse cx="145" cy="242" rx="58" ry="22" fill="#ede9fe" stroke="#6d28d9" stroke-width="2"/>
    <ellipse cx="145" cy="242" rx="52" ry="17" fill="none" stroke="#6d28d9" stroke-width="1.5"/>
    <text x="145" y="247" fill="#6d28d9">PhoneNo</text>
    <ellipse cx="282" cy="242" rx="56" ry="22" fill="#fef3c7" stroke="#b45309" stroke-width="2" stroke-dasharray="5,4"/>
    <text x="282" y="247" fill="#b45309">Age</text>
    <text x="205" y="294" fill="#6d28d9">Double Oval = Multivalued  |  Dashed = Derived</text>
    <text x="205" y="314" font-weight="normal" font-size="13" fill="#475569">Composite splits into sub-ovals (First, Last)</text>

    <rect x="382" y="204" width="320" height="122" rx="10" fill="#fff" stroke="#0f294a"/>
    <text x="542" y="238" fill="#0f294a">Participation Lines:</text>
    <line x1="418" y1="264" x2="520" y2="264" stroke="#0369a1" stroke-width="2.5"/><text x="595" y="269" fill="#0369a1">Single Line = Partial (Optional)</text>
    <line x1="418" y1="294" x2="520" y2="294" stroke="#c41414" stroke-width="2"/><line x1="418" y1="300" x2="520" y2="300" stroke="#c41414" stroke-width="2"/>
    <text x="595" y="302" fill="#c41414">Double Line = Total (Mandatory!)</text>

    <rect x="720" y="204" width="320" height="122" rx="10" fill="#0f294a"/>
    <text x="880" y="236" font-size="15" fill="#fde68a">Mapping Cardinalities:</text>
    <text x="880" y="266" font-size="15" fill="#5eead4">1 : 1  (Person ↔ Passport)</text>
    <text x="880" y="290" font-size="15" fill="#7dd3fc">1 : N  (Dept → Students)</text>
    <text x="880" y="314" font-size="15" fill="#ffffff">M : N  (Students ↔ Courses)</text>
  </g>
"""))

    # 4. Hospital E-R Diagram Example
    svgs.append(("dbms_m2_er_hospital", 1080, 360, """
  <rect x="20" y="14" width="1040" height="332" rx="12" fill="#ffffff" stroke="#0d7377" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Worked E-R Diagram: Hospital System (Strong + Weak Entity + Attributes)</text>
  <g font-size="14" font-weight="bold" text-anchor="middle">
    <!-- Attributes of Patient -->
    <line x1="150" y1="152" x2="95" y2="85" stroke="#0369a1" stroke-width="2"/><ellipse cx="88" cy="76" rx="46" ry="18" fill="#e0f2fe" stroke="#0369a1"/><text x="88" y="81" text-decoration="underline" fill="#0f294a">P_ID</text>
    <line x1="205" y1="152" x2="215" y2="85" stroke="#0369a1" stroke-width="2"/><ellipse cx="215" cy="76" rx="46" ry="18" fill="#fff" stroke="#0369a1"/><text x="215" y="81" fill="#0f294a">Name</text>
    <line x1="165" y1="196" x2="135" y2="256" stroke="#b45309" stroke-width="2"/><ellipse cx="128" cy="272" rx="48" ry="18" fill="#fef3c7" stroke="#b45309" stroke-dasharray="4,3"/><text x="128" y="277" fill="#b45309">Age</text>

    <!-- Patient Strong Entity -->
    <rect x="115" y="148" width="150" height="48" fill="#0f294a" rx="4"/><text x="190" y="178" font-size="16" fill="#fff">PATIENT</text>
    <text x="310" y="162" font-size="15" fill="#c41414">N</text>
    <line x1="265" y1="169" x2="365" y2="169" stroke="#c41414" stroke-width="2"/><line x1="265" y1="175" x2="365" y2="175" stroke="#c41414" stroke-width="2"/>

    <!-- Consults Relationship -->
    <polygon points="445,134 525,172 445,210 365,172" fill="#ccfbf1" stroke="#0d7377" stroke-width="2.5"/>
    <text x="445" y="177" fill="#0d7377">CONSULTS</text>
    <text x="565" y="162" font-size="15" fill="#0369a1">M</text>
    <line x1="525" y1="172" x2="615" y2="172" stroke="#0369a1" stroke-width="2.5"/>

    <!-- Doctor Strong Entity -->
    <rect x="615" y="148" width="150" height="48" fill="#0369a1" rx="4"/><text x="690" y="178" font-size="16" fill="#fff">DOCTOR</text>
    <line x1="655" y1="148" x2="625" y2="85" stroke="#0369a1" stroke-width="2"/><ellipse cx="620" cy="76" rx="46" ry="18" fill="#e0f2fe" stroke="#0369a1"/><text x="620" y="81" text-decoration="underline" fill="#0f294a">D_ID</text>
    <line x1="725" y1="148" x2="755" y2="85" stroke="#0369a1" stroke-width="2"/><ellipse cx="760" cy="76" rx="54" ry="18" fill="#fff" stroke="#0369a1"/><text x="760" y="81" fill="#0f294a">Specialty</text>

    <!-- Weak Entity BILL -->
    <line x1="215" y1="196" x2="350" y2="276" stroke="#c41414" stroke-width="2"/><text x="275" y="254" fill="#0f294a">1</text>
    <polygon points="415,244 480,276 415,308 350,276" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
    <polygon points="415,250 470,276 415,302 360,276" fill="none" stroke="#c41414" stroke-width="1.3"/>
    <text x="415" y="281" font-size="13" fill="#c41414">HAS_BILL</text>
    <line x1="480" y1="273" x2="575" y2="273" stroke="#c41414" stroke-width="2"/><line x1="480" y1="279" x2="575" y2="279" stroke="#c41414" stroke-width="2"/>
    <text x="530" y="264" fill="#c41414">N</text>
    <rect x="575" y="252" width="150" height="48" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
    <rect x="580" y="257" width="140" height="38" fill="none" stroke="#c41414" stroke-width="1.3"/>
    <text x="650" y="282" font-size="15" fill="#c41414">BILL</text>
    <line x1="725" y1="276" x2="800" y2="276" stroke="#c41414" stroke-width="2"/>
    <ellipse cx="865" cy="276" rx="56" ry="20" fill="#fff" stroke="#c41414"/><text x="865" y="280" fill="#c41414">Bill_No</text><line x1="840" y1="285" x2="890" y2="285" stroke="#c41414" stroke-width="1.6" stroke-dasharray="4,3"/>
  </g>
  <rect x="820" y="138" width="220" height="86" rx="10" fill="#dcfce7" stroke="#15803d"/>
  <text x="930" y="166" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Schema Result:</text>
  <text x="930" y="190" text-anchor="middle" font-size="13" fill="#0f294a">CONSULTS(P_ID, D_ID)</text>
  <text x="930" y="210" text-anchor="middle" font-size="13" fill="#c41414">BILL(P_ID, Bill_No, ...)</text>
"""))

    # 5. Extended E-R & Conversion to Tables
    svgs.append(("dbms_m2_eer_to_schema", 1080, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="265" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Extended E-R: Specialization &amp; Generalization (ISA)</text>
  <g text-anchor="middle" font-weight="bold" font-size="14">
    <rect x="180" y="64" width="170" height="44" fill="#0f294a" rx="6"/><text x="265" y="92" fill="#fff">PERSON (Superclass)</text>
    <line x1="265" y1="108" x2="265" y2="132" stroke="#0369a1" stroke-width="2.5"/>
    <polygon points="265,134 305,176 225,176" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="265" y="167" fill="#b45309">ISA</text>
    <line x1="245" y1="176" x2="140" y2="216" stroke="#0369a1" stroke-width="2.5"/>
    <line x1="285" y1="176" x2="390" y2="216" stroke="#0d7377" stroke-width="2.5"/>
    <rect x="55" y="218" width="165" height="44" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/><text x="137" y="246" fill="#0d7377">STUDENT (GPA)</text>
    <rect x="305" y="218" width="170" height="44" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="390" y="246" fill="#15803d">FACULTY (Salary)</text>
    <text x="265" y="295" fill="#c41414">Top-Down = Specialization  |  Bottom-Up = Generalization</text>
    <text x="265" y="318" font-weight="normal" font-size="13" fill="#334155">Constraints: Disjoint (d) vs Overlapping (o) • Total vs Partial</text>
  </g>

  <rect x="530" y="14" width="530" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="795" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">E-R Diagram → Relational Tables Rules</text>
  <g font-size="14">
    <rect x="550" y="62" width="490" height="46" rx="6" fill="#fff" stroke="#0369a1"/><text x="565" y="90" font-weight="bold" fill="#0369a1">1. Strong Entity → 1 Table</text><text x="775" y="90" fill="#1e293b">(Simple attributes + PK)</text>
    <rect x="550" y="116" width="490" height="46" rx="6" fill="#fff" stroke="#c41414"/><text x="565" y="144" font-weight="bold" fill="#c41414">2. Weak Entity → Table + Owner PK</text><text x="820" y="144" fill="#1e294a">(Composite PK = Owner+Disc)</text>
    <rect x="550" y="170" width="490" height="46" rx="6" fill="#fff" stroke="#15803d"/><text x="565" y="198" font-weight="bold" fill="#15803d">3. M:N Relationship → NEW Table</text><text x="815" y="198" fill="#1e293b">(PK = Both Entity PKs as FKs!)</text>
    <rect x="550" y="224" width="490" height="46" rx="6" fill="#fff" stroke="#0d7377"/><text x="565" y="252" font-weight="bold" fill="#0d7377">4. 1:N Relationship → NO New Table</text><text x="825" y="252" fill="#1e293b">(Put 1-side PK inside N-side!)</text>
    <rect x="550" y="278" width="490" height="46" rx="6" fill="#fef3c7" stroke="#b45309"/><text x="565" y="306" font-weight="bold" fill="#b45309">5. Multivalued Attr → Separate Table</text><text x="835" y="306" fill="#0f294a">(PK, Value pairs in 1NF)</text>
  </g>
"""))

    # 6. SQL Languages + Constraints
    svgs.append(("dbms_m3_sql_commands", 1080, 355, """
  <rect x="20" y="14" width="1040" height="172" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Five Sub-Languages of SQL (DDL, DML, DCL, TCL, DQL)</text>
  <g text-anchor="middle" font-weight="bold">
    <rect x="40" y="60" width="186" height="110" rx="8" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
    <text x="133" y="88" font-size="16" fill="#0369a1">DDL (Structure)</text>
    <text x="133" y="114" font-size="13" fill="#0f294a">CREATE • ALTER</text><text x="133" y="134" font-size="13" fill="#0f294a">DROP • TRUNCATE</text>
    <text x="133" y="156" font-size="12" fill="#c41414">Auto-Committed!</text>

    <rect x="242" y="60" width="186" height="110" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
    <text x="335" y="88" font-size="16" fill="#15803d">DML (Data Rows)</text>
    <text x="335" y="114" font-size="13" fill="#0f294a">INSERT • UPDATE</text><text x="335" y="134" font-size="13" fill="#0f294a">DELETE • MERGE</text>
    <text x="335" y="156" font-size="12" fill="#15803d">Can Rollback!</text>

    <rect x="444" y="60" width="186" height="110" rx="8" fill="#ccfbf1" stroke="#0d7377" stroke-width="1.8"/>
    <text x="537" y="88" font-size="16" fill="#0d7377">DQL (Query)</text>
    <text x="537" y="118" font-size="14" fill="#0f294a">SELECT ... FROM</text><text x="537" y="140" font-size="14" fill="#0f294a">WHERE ... ORDER BY</text>

    <rect x="646" y="60" width="186" height="110" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
    <text x="739" y="88" font-size="16" fill="#b45309">TCL (Txns)</text>
    <text x="739" y="114" font-size="13" fill="#0f294a">COMMIT • ROLLBACK</text><text x="739" y="134" font-size="13" fill="#0f294a">SAVEPOINT</text>
    <text x="739" y="156" font-size="12" fill="#b45309">ACID Control</text>

    <rect x="848" y="60" width="192" height="110" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="1.8"/>
    <text x="944" y="88" font-size="16" fill="#c41414">DCL (Access)</text>
    <text x="944" y="116" font-size="14" fill="#0f294a">GRANT</text><text x="944" y="138" font-size="14" fill="#0f294a">REVOKE</text>
    <text x="944" y="158" font-size="12" fill="#c41414">User Security</text>
  </g>

  <rect x="20" y="204" width="1040" height="136" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="540" y="232" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">SQL Table Integrity Gatekeepers (Defined Inside CREATE / ALTER TABLE)</text>
  <g text-anchor="middle" font-weight="bold" font-size="14">
    <rect x="42" y="248" width="188" height="74" rx="8" fill="#0f294a"/><text x="136" y="276" fill="#fde68a">PRIMARY KEY</text><text x="136" y="302" font-size="13" fill="#fff">UNIQUE + NOT NULL</text>
    <rect x="245" y="248" width="188" height="74" rx="8" fill="#0d7377"/><text x="339" y="276" fill="#fff">FOREIGN KEY</text><text x="339" y="302" font-size="13" fill="#ccfbf1">Referential Child→Parent</text>
    <rect x="448" y="248" width="188" height="74" rx="8" fill="#fff" stroke="#0369a1"/><text x="542" y="276" fill="#0369a1">UNIQUE KEY</text><text x="542" y="302" font-size="13" fill="#334155">No Dupes (Allows NULL)</text>
    <rect x="651" y="248" width="188" height="74" rx="8" fill="#fff" stroke="#c41414"/><text x="745" y="276" fill="#c41414">NOT NULL</text><text x="745" y="302" font-size="13" fill="#334155">Mandatory Value</text>
    <rect x="854" y="248" width="186" height="74" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="947" y="276" fill="#15803d">CHECK / DEFAULT</text><text x="947" y="302" font-size="13" fill="#0f294a">Domain Rule (0..100)</text>
  </g>
"""))

    # 7. FK Cascade
    svgs.append(("dbms_m3_fk_cascade", 1080, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="265" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Parent Table: Dept (Referenced Primary Key)</text>
  <rect x="55" y="72" width="420" height="40" rx="6" fill="#0f294a"/><text x="155" y="98" font-size="15" font-weight="bold" fill="#fde68a">dept_id (PK)</text><text x="345" y="98" font-size="15" font-weight="bold" fill="#fff">dname (UNIQUE)</text>
  <rect x="55" y="114" width="420" height="38" fill="#fff" stroke="#cbd5e1"/><text x="175" y="138" font-size="15" font-weight="bold" fill="#0369a1">1</text><text x="350" y="138" font-size="15" fill="#0f294a">Computer</text>
  <rect x="55" y="152" width="420" height="38" fill="#f8fafc" stroke="#cbd5e1"/><text x="175" y="176" font-size="15" font-weight="bold" fill="#0369a1">2</text><text x="350" y="176" font-size="15" fill="#0f294a">IT</text>
  <rect x="55" y="190" width="420" height="38" fill="#fee2e2" stroke="#c41414"/><text x="175" y="214" font-size="15" font-weight="bold" fill="#c41414">3</text><text x="350" y="214" font-size="15" fill="#c41414">AI-ML (Deleted!)</text>
  <text x="265" y="268" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">If Parent Row 3 is deleted, what happens to Child rows?</text>
  <text x="265" y="294" text-anchor="middle" font-size="14" fill="#1e293b">1. RESTRICT (default): Blocks delete if children exist!</text>
  <text x="265" y="318" text-anchor="middle" font-size="14" fill="#15803d" font-weight="bold">2. ON DELETE CASCADE / SET NULL: Auto-updates Child!</text>

  <line x1="475" y1="133" x2="590" y2="133" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/>
  <line x1="475" y1="209" x2="590" y2="209" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="810" y="44" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Child Table: Student (Foreign Key dept_id)</text>
  <rect x="590" y="72" width="440" height="40" rx="6" fill="#0d7377"/><text x="640" y="98" font-size="15" font-weight="bold" fill="#fff">roll</text><text x="760" y="98" font-size="15" font-weight="bold" fill="#fff">name</text><text x="900" y="98" font-size="15" font-weight="bold" fill="#fde68a">dept_id (FK)</text>
  <rect x="590" y="114" width="440" height="38" fill="#fff" stroke="#cbd5e1"/><text x="640" y="138" font-size="15" font-weight="bold">101</text><text x="760" y="138" font-size="15">Aarav</text><text x="920" y="138" font-size="15" font-weight="bold" fill="#0369a1">1</text>
  <rect x="590" y="152" width="440" height="38" fill="#f8fafc" stroke="#cbd5e1"/><text x="640" y="176" font-size="15" font-weight="bold">102</text><text x="760" y="176" font-size="15">Diya</text><text x="920" y="176" font-size="15" font-weight="bold" fill="#0369a1">1</text>
  <rect x="590" y="190" width="440" height="38" fill="#fee2e2" stroke="#c41414"/><text x="640" y="214" font-size="15" font-weight="bold" fill="#c41414">104</text><text x="760" y="214" font-size="15" fill="#c41414">Meera</text><text x="955" y="214" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">3 → Auto-Deleted</text>
  <rect x="590" y="246" width="440" height="76" rx="8" fill="#0f294a"/>
  <text x="810" y="276" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Reject Rule: INSERT (109, 'Raj', 95, 99)</text>
  <text x="810" y="302" text-anchor="middle" font-size="14" fill="#5eead4">Fails FK Constraint because dept_id=99 does not exist!</text>
"""))

    # 8. SQL Joins Venn Diagram
    svgs.append(("dbms_m4_joins_venn", 1080, 360, """
  <rect x="20" y="14" width="1040" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">SQL Join Family (Visual Venn Row-Matching Logic)</text>
  <g font-size="14" font-weight="bold" text-anchor="middle">
    <!-- Inner -->
    <rect x="44" y="64" width="235" height="258" rx="10" fill="#fff" stroke="#0369a1" stroke-width="1.8"/>
    <circle cx="132" cy="145" r="52" fill="#e2e8f0" stroke="#0f294a" stroke-width="2"/>
    <circle cx="190" cy="145" r="52" fill="#e2e8f0" fill-opacity="0.5" stroke="#0d7377" stroke-width="2"/>
    <ellipse cx="161" cy="145" rx="22" ry="42" fill="#0369a1"/>
    <text x="161" y="232" font-size="16" fill="#0369a1">INNER JOIN</text>
    <text x="161" y="258" font-weight="normal" font-size="13" fill="#334155">Only matching keys in</text>
    <text x="161" y="278" font-weight="normal" font-size="13" fill="#334155">BOTH tables A ∩ B</text>

    <!-- Left -->
    <rect x="296" y="64" width="235" height="258" rx="10" fill="#fff" stroke="#15803d" stroke-width="1.8"/>
    <circle cx="384" cy="145" r="52" fill="#bbf7d0" stroke="#15803d" stroke-width="2.5"/>
    <circle cx="442" cy="145" r="52" fill="none" stroke="#0f294a" stroke-width="2"/>
    <text x="413" y="232" font-size="16" fill="#15803d">LEFT OUTER JOIN</text>
    <text x="413" y="258" font-weight="normal" font-size="13" fill="#334155">ALL rows from Left A +</text>
    <text x="413" y="278" font-weight="normal" font-size="13" fill="#c41414">NULL when Right misses</text>

    <!-- Right -->
    <rect x="548" y="64" width="235" height="258" rx="10" fill="#fff" stroke="#0d7377" stroke-width="1.8"/>
    <circle cx="636" cy="145" r="52" fill="none" stroke="#0f294a" stroke-width="2"/>
    <circle cx="694" cy="145" r="52" fill="#99f6e4" fill-opacity="0.85" stroke="#0d7377" stroke-width="2.5"/>
    <text x="665" y="232" font-size="16" fill="#0d7377">RIGHT OUTER JOIN</text>
    <text x="665" y="258" font-weight="normal" font-size="13" fill="#334155">ALL rows from Right B +</text>
    <text x="665" y="278" font-weight="normal" font-size="13" fill="#c41414">NULL when Left misses</text>

    <!-- Full Outer & Cross -->
    <rect x="800" y="64" width="238" height="258" rx="10" fill="#fff" stroke="#b45309" stroke-width="1.8"/>
    <circle cx="890" cy="145" r="52" fill="#fde68a" fill-opacity="0.85" stroke="#b45309" stroke-width="2"/>
    <circle cx="948" cy="145" r="52" fill="#fde68a" fill-opacity="0.7" stroke="#b45309" stroke-width="2"/>
    <text x="919" y="232" font-size="16" fill="#b45309">FULL OUTER JOIN</text>
    <text x="919" y="258" font-weight="normal" font-size="13" fill="#334155">Union A ∪ B (NULL gaps)</text>
    <text x="919" y="282" font-size="13" fill="#0f294a">CROSS = M × N pairs</text>
    <text x="919" y="302" font-size="13" fill="#6d28d9">SELF = A joins A (Manager)</text>
  </g>
"""))

    # 9. SQL Execution Order & Query Processing Pipeline
    svgs.append(("dbms_m4_groupby_exec", 1080, 355, """
  <rect x="20" y="14" width="1040" height="162" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Actual SQL Logical Execution Order (Not Top-to-Bottom Writing Order!)</text>
  <g text-anchor="middle" font-weight="bold" font-size="14">
    <rect x="38" y="66" width="142" height="62" rx="8" fill="#0f294a"/><text x="109" y="94" fill="#5eead4">1. FROM/JOIN</text><text x="109" y="116" font-size="12" fill="#fff">Combine tables</text>
    <line x1="180" y1="97" x2="202" y2="97" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="205" y="66" width="142" height="62" rx="8" fill="#0369a1"/><text x="276" y="94" fill="#fff">2. WHERE</text><text x="276" y="116" font-size="12" fill="#e0f2fe">Filter raw rows</text>
    <line x1="347" y1="97" x2="369" y2="97" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="372" y="66" width="146" height="62" rx="8" fill="#0d7377"/><text x="445" y="94" fill="#fff">3. GROUP BY</text><text x="445" y="116" font-size="12" fill="#ccfbf1">Form buckets</text>
    <line x1="518" y1="97" x2="540" y2="97" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="543" y="66" width="146" height="62" rx="8" fill="#c41414"/><text x="616" y="94" fill="#fde68a">4. HAVING</text><text x="616" y="116" font-size="12" fill="#fff">Filter groups</text>
    <line x1="689" y1="97" x2="711" y2="97" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="714" y="66" width="146" height="62" rx="8" fill="#15803d"/><text x="787" y="94" fill="#fff">5. SELECT</text><text x="787" y="116" font-size="12" fill="#dcfce7">Project &amp; agg</text>
    <line x1="860" y1="97" x2="882" y2="97" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="885" y="66" width="152" height="62" rx="8" fill="#6d28d9"/><text x="961" y="94" fill="#fff">6. ORDER BY</text><text x="961" y="116" font-size="12" fill="#ede9fe">Sort output</text>
  </g>
  <text x="540" y="156" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Why aliases in SELECT fail inside WHERE: SELECT (#5) executes AFTER WHERE (#2)!</text>

  <rect x="20" y="196" width="1040" height="144" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="540" y="226" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">DBMS Query Processing Steps (Physical Engine Pipeline)</text>
  <g text-anchor="middle" font-weight="bold" font-size="15">
    <rect x="55" y="248" width="275" height="72" rx="8" fill="#fff" stroke="#0369a1" stroke-width="1.8"/>
    <text x="192" y="276" fill="#0369a1">1. Parsing &amp; Translation</text><text x="192" y="302" font-weight="normal" font-size="13" fill="#334155">Syntax + Data Dictionary → Rel. Algebra</text>
    <line x1="330" y1="284" x2="390" y2="284" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/>
    <rect x="395" y="248" width="290" height="72" rx="8" fill="#fff" stroke="#0d7377" stroke-width="1.8"/>
    <text x="540" y="276" fill="#0d7377">2. Query Optimizer (Cost Model)</text><text x="540" y="302" font-weight="normal" font-size="13" fill="#334155">Picks cheapest index &amp; join order plan</text>
    <line x1="685" y1="284" x2="745" y2="284" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
    <rect x="750" y="248" width="275" height="72" rx="8" fill="#fff" stroke="#15803d" stroke-width="1.8"/>
    <text x="887" y="276" fill="#15803d">3. Evaluation Engine</text><text x="887" y="302" font-weight="normal" font-size="13" fill="#334155">Executes plan over disk blocks → Rows</text>
  </g>
"""))

    # 10. TCL Timeline & SQL Views
    svgs.append(("dbms_m4_tcl_views", 1080, 355, """
  <rect x="20" y="14" width="590" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="315" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">TCL Timeline: COMMIT, SAVEPOINT &amp; ROLLBACK</text>
  <rect x="45" y="76" width="115" height="50" rx="8" fill="#0369a1"/><text x="102" y="106" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">BEGIN TXN</text>
  <line x1="160" y1="101" x2="188" y2="101" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="192" y="76" width="130" height="50" rx="8" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/><text x="257" y="106" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">Debit -1000</text>
  <line x1="322" y1="101" x2="350" y2="101" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="354" y="76" width="120" height="50" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="414" y="106" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">SAVEPOINT s1</text>
  <line x1="474" y1="101" x2="500" y2="101" stroke="#c41414" stroke-width="2" marker-end="url(#arrR)"/>
  <rect x="504" y="76" width="90" height="50" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="549" y="106" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Bad +9999</text>
  <path d="M 549 126 L 549 165 L 414 165 L 414 130" fill="none" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <text x="480" y="185" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">ROLLBACK TO s1 (Undoes ONLY +9999!)</text>
  <rect x="65" y="218" width="500" height="96" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
  <text x="315" y="250" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">COMMIT; → Makes changes permanent on disk!</text>
  <text x="315" y="278" text-anchor="middle" font-size="14" fill="#0f294a">Full ROLLBACK; undoes back to BEGIN TXN cleanly.</text>
  <text x="315" y="300" text-anchor="middle" font-size="13" fill="#c41414" font-weight="bold">DDL statements (CREATE/DROP) trigger implicit auto-COMMIT!</text>

  <rect x="630" y="14" width="430" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="845" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">SQL Virtual Views (Logical Window)</text>
  <rect x="665" y="68" width="360" height="72" rx="8" fill="#0f294a"/><text x="845" y="98" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Base Table: Employee</text><text x="845" y="122" text-anchor="middle" font-size="13" fill="#fff">emp_id | name | dept | salary | ssn (Sensitive!)</text>
  <line x1="845" y1="140" x2="845" y2="176" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arrB)"/>
  <rect x="665" y="180" width="360" height="68" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="845" y="208" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">VIEW PublicDir (Hides salary &amp; ssn!)</text><text x="845" y="232" text-anchor="middle" font-size="13" fill="#0f294a">Stores Query Definition — ZERO duplicate disk data!</text>
  <text x="845" y="282" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Benefits: Row/Column Security +</text>
  <text x="845" y="304" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Hides complex Multi-Table Joins</text>
"""))

    # 11. Relational Model Anatomy + Select/Project
    svgs.append(("dbms_m5_rel_model", 1080, 355, """
  <rect x="20" y="14" width="540" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="290" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">E.F. Codd's Relational Model Vocabulary</text>
  <text x="290" y="72" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Attributes / Columns → Degree = 3</text>
  <rect x="60" y="88" width="460" height="40" rx="6" fill="#0f294a"/><text x="140" y="114" font-size="15" font-weight="bold" fill="#fde68a">roll (PK)</text><text x="290" y="114" font-size="15" font-weight="bold" fill="#fff">name</text><text x="435" y="114" font-size="15" font-weight="bold" fill="#fff">marks (0..100)</text>
  <rect x="60" y="128" width="460" height="38" fill="#e0f2fe" stroke="#0369a1"/><text x="145" y="152" font-size="15" font-weight="bold">101</text><text x="290" y="152" font-size="15">Aarav</text><text x="440" y="152" font-size="15">88</text>
  <rect x="60" y="166" width="460" height="38" fill="#fff" stroke="#cbd5e1"/><text x="145" y="190" font-size="15" font-weight="bold">102</text><text x="290" y="190" font-size="15">Diya</text><text x="440" y="190" font-size="15">92</text>
  <rect x="60" y="204" width="460" height="38" fill="#f8fafc" stroke="#cbd5e1"/><text x="145" y="228" font-size="15" font-weight="bold">103</text><text x="290" y="228" font-size="15">Kabir</text><text x="440" y="228" font-size="15">76</text>
  <text x="290" y="274" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">Rows = Tuples → Cardinality = 3 (Table = Relation)</text>
  <text x="290" y="302" text-anchor="middle" font-size="14" fill="#c41414" font-weight="bold">Domain = Allowed atomic values • Every PK cell is NON-NULL!</text>

  <rect x="580" y="14" width="480" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="820" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Selection (σ Horizontal) vs Projection (π Vertical)</text>
  <rect x="608" y="68" width="424" height="108" rx="8" fill="#ffffff" stroke="#0369a1" stroke-width="1.8"/>
  <text x="820" y="96" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">σ (marks &gt; 85) (Student) — Filter Rows</text>
  <text x="820" y="124" text-anchor="middle" font-size="14" fill="#1e293b">Slices HORIZONTALLY → keeps rows {101, 102}</text>
  <text x="820" y="150" text-anchor="middle" font-size="14" fill="#15803d" font-weight="bold">Same columns, fewer rows!</text>

  <rect x="608" y="196" width="424" height="118" rx="8" fill="#ffffff" stroke="#c41414" stroke-width="1.8"/>
  <text x="820" y="224" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">π name, marks (Student) — Pick Columns</text>
  <text x="820" y="252" text-anchor="middle" font-size="14" fill="#1e293b">Slices VERTICALLY → drops 'roll' column</text>
  <text x="820" y="278" text-anchor="middle" font-size="14" fill="#c41414" font-weight="bold">Auto-removes duplicate rows (unlike SQL SELECT!)</text>
"""))

    # 12. Relational Algebra Set Ops & Joins & Division
    svgs.append(("dbms_m5_alg_ops", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Relational Algebra Operators: Set Ops, Joins (⋈) &amp; Division (÷)</text>
  <g font-size="14">
    <rect x="44" y="64" width="485" height="82" rx="8" fill="#e0f2fe" stroke="#0369a1"/>
    <text x="62" y="92" font-weight="bold" font-size="16" fill="#0369a1">Union (R ∪ S), Intersect (R ∩ S), Difference (R − S)</text>
    <text x="62" y="118" fill="#0f294a">Mandatory Rule: Must be UNION-COMPATIBLE (same degree &amp; domains!)</text>

    <rect x="44" y="158" width="485" height="82" rx="8" fill="#ccfbf1" stroke="#0d7377"/>
    <text x="62" y="186" font-weight="bold" font-size="16" fill="#0d7377">Cartesian Product (R × S) &amp; Rename (ρ)</text>
    <text x="62" y="212" fill="#0f294a">Combines every tuple pair: rows = |R|·|S|, cols = deg(R)+deg(S)</text>

    <rect x="44" y="252" width="485" height="70" rx="8" fill="#fef3c7" stroke="#b45309"/>
    <text x="62" y="280" font-weight="bold" font-size="16" fill="#b45309">Division (R ÷ S) — "For ALL" Queries!</text>
    <text x="62" y="304" fill="#0f294a">Find students enrolled in EVERY course in list S</text>

    <rect x="550" y="64" width="485" height="122" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
    <text x="568" y="94" font-weight="bold" font-size="16" fill="#15803d">Inner Joins: Natural (⋈) &amp; Theta (⋈_θ)</text>
    <text x="568" y="122" fill="#0f294a">• Theta Join: R ⋈_(condition) S  ==  σ_cond(R × S)</text>
    <text x="568" y="146" fill="#0f294a">• Equijoin uses '=' only; Natural Join (⋈) auto-matches</text>
    <text x="568" y="168" fill="#0f294a">  common column names and drops duplicate column copy!</text>

    <rect x="550" y="200" width="485" height="122" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="1.8"/>
    <text x="568" y="230" font-weight="bold" font-size="16" fill="#c41414">Outer Joins: Left (⟕), Right (⟖), Full (⟗)</text>
    <text x="568" y="258" fill="#0f294a">• Left Outer (⟕): Preserves ALL Left R tuples (pads NULL)</text>
    <text x="568" y="282" fill="#0f294a">• Right Outer (⟖): Preserves ALL Right S tuples (pads NULL)</text>
    <text x="568" y="306" fill="#0f294a">• Full Outer (⟗): Preserves unmatched tuples from BOTH sides!</text>
  </g>
"""))

    # 13. Anomalies
    svgs.append(("dbms_m6_anomalies", 1080, 355, """
  <rect x="20" y="14" width="1040" height="156" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">Bad Unnormalized Design: Student_Dept Table (Duplicate Dept Info Every Row!)</text>
  <rect x="50" y="60" width="980" height="36" rx="6" fill="#0f294a"/><text x="150" y="83" font-size="14" font-weight="bold" fill="#fde68a">roll</text><text x="330" y="83" font-size="14" font-weight="bold" fill="#fff">sname</text><text x="540" y="83" font-size="14" font-weight="bold" fill="#5eead4">dept_id</text><text x="760" y="83" font-size="14" font-weight="bold" fill="#7dd3fc">hod_name (Repeated!)</text>
  <rect x="50" y="98" width="980" height="30" fill="#fff" stroke="#cbd5e1"/><text x="150" y="118" font-size="14">101</text><text x="330" y="118" font-size="14">Aarav</text><text x="550" y="118" font-size="14">CS</text><text x="770" y="118" font-size="14" fill="#c41414" font-weight="bold">Dr. Mehta</text>
  <rect x="50" y="128" width="980" height="30" fill="#f8fafc" stroke="#cbd5e1"/><text x="150" y="148" font-size="14">102</text><text x="330" y="148" font-size="14">Diya</text><text x="550" y="148" font-size="14">CS</text><text x="770" y="148" font-size="14" fill="#c41414" font-weight="bold">Dr. Mehta (Same Fact Stored Twice!)</text>

  <g font-size="14">
    <rect x="20" y="190" width="332" height="150" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
    <text x="186" y="220" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">1. Insertion Anomaly</text>
    <text x="186" y="252" text-anchor="middle" fill="#0f294a">Cannot add a new department</text>
    <text x="186" y="274" text-anchor="middle" fill="#0f294a">("AI-ML, Dr. Rao") until at</text>
    <text x="186" y="296" text-anchor="middle" fill="#c41414" font-weight="bold">least 1 student enrolls in it!</text>

    <rect x="374" y="190" width="332" height="150" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
    <text x="540" y="220" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">2. Update Anomaly</text>
    <text x="540" y="252" text-anchor="middle" fill="#0f294a">If CS HOD changes, must update</text>
    <text x="540" y="274" text-anchor="middle" fill="#0f294a">ALL 500 CS rows! Missing 1</text>
    <text x="540" y="296" text-anchor="middle" fill="#c41414" font-weight="bold">creates corrupt contradictions!</text>

    <rect x="728" y="190" width="332" height="150" rx="12" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
    <text x="894" y="220" text-anchor="middle" font-size="17" font-weight="bold" fill="#c41414">3. Deletion Anomaly</text>
    <text x="894" y="252" text-anchor="middle" fill="#0f294a">If the only IT student leaves</text>
    <text x="894" y="274" text-anchor="middle" fill="#0f294a">and their row is deleted,</text>
    <text x="894" y="296" text-anchor="middle" fill="#c41414" font-weight="bold">IT HOD data vanishes forever!</text>
  </g>
"""))

    # 14. Normalization Ladder
    svgs.append(("dbms_m6_norm_ladder", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">The Normalization Staircase (1NF → 2NF → 3NF → BCNF → 4NF)</text>
  <g text-anchor="middle" font-weight="bold">
    <rect x="42" y="72" width="184" height="236" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
    <text x="134" y="106" font-size="18" fill="#0369a1">1NF</text><text x="134" y="136" font-size="14" fill="#0f294a">Atomic Values Only</text>
    <text x="134" y="176" font-weight="normal" font-size="13" fill="#334155">No multi-valued cells</text><text x="134" y="198" font-weight="normal" font-size="13" fill="#334155">like "Math, Physics"</text>
    <text x="134" y="248" font-size="13" fill="#15803d">Split into 1 value/cell</text>

    <line x1="226" y1="190" x2="246" y2="190" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="250" y="72" width="184" height="236" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
    <text x="342" y="106" font-size="18" fill="#0d7377">2NF</text><text x="342" y="136" font-size="14" fill="#0f294a">No Partial Dependency</text>
    <text x="342" y="176" font-weight="normal" font-size="13" fill="#334155">1NF + Non-prime depends</text><text x="342" y="198" font-weight="normal" font-size="13" fill="#334155">on WHOLE composite CK</text>
    <text x="342" y="248" font-size="13" fill="#c41414">Kills A → non-prime</text>

    <line x1="434" y1="190" x2="454" y2="190" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="458" y="72" width="184" height="236" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
    <text x="550" y="106" font-size="18" fill="#15803d">3NF</text><text x="550" y="136" font-size="14" fill="#0f294a">No Transitive FD</text>
    <text x="550" y="176" font-weight="normal" font-size="13" fill="#334155">For X→Y: X is Superkey</text><text x="550" y="198" font-weight="normal" font-size="13" fill="#334155">OR Y is Prime attribute</text>
    <text x="550" y="248" font-size="13" fill="#15803d">Always Lossless + Dep-Pres!</text>

    <line x1="642" y1="190" x2="662" y2="190" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="666" y="72" width="184" height="236" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
    <text x="758" y="106" font-size="18" fill="#b45309">BCNF</text><text x="758" y="136" font-size="14" fill="#0f294a">Every LHS = Superkey</text>
    <text x="758" y="176" font-weight="normal" font-size="13" fill="#334155">For every non-trivial</text><text x="758" y="198" font-weight="normal" font-size="13" fill="#334155">X→Y, X MUST be Superkey</text>
    <text x="758" y="248" font-size="13" fill="#c41414">May drop Dep Pres!</text>

    <line x1="850" y1="190" x2="870" y2="190" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
    <rect x="874" y="72" width="166" height="236" rx="10" fill="#ede9fe" stroke="#6d28d9" stroke-width="2"/>
    <text x="957" y="106" font-size="18" fill="#6d28d9">4NF</text><text x="957" y="136" font-size="14" fill="#0f294a">No Multi-Valued</text>
    <text x="957" y="176" font-weight="normal" font-size="13" fill="#334155">BCNF + Eliminates</text><text x="957" y="198" font-weight="normal" font-size="13" fill="#334155">X →→ Y independent pairs</text>
    <text x="957" y="248" font-size="13" fill="#6d28d9">Split Hobby &amp; Skill!</text>
  </g>
"""))

    # 15. Attribute Closure Flowchart + Lossless & Dep Pres
    svgs.append(("dbms_m6_fd_closure", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Attribute Closure (X⁺) Algorithm Flowchart</text>
  <rect x="115" y="64" width="320" height="44" rx="10" fill="#0f294a"/><text x="275" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">Initialize: result = X</text>
  <line x1="275" y1="108" x2="275" y2="132" stroke="#0f294a" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="75" y="136" width="400" height="58" rx="8" fill="#fff" stroke="#0369a1" stroke-width="1.8"/>
  <text x="275" y="160" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Scan every FD (A → B) in F:</text>
  <text x="275" y="182" text-anchor="middle" font-size="14" fill="#0f294a">If A ⊆ result, set result = result ∪ B</text>
  <line x1="275" y1="194" x2="275" y2="218" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <rect x="115" y="222" width="320" height="44" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/><text x="275" y="250" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Repeat until no new attribute is added</text>
  <text x="275" y="294" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Superkey Test: If X⁺ contains ALL attributes of R, X is a Superkey!</text>
  <text x="275" y="318" text-anchor="middle" font-size="13" fill="#334155">Minimal Superkey (no redundant subset) = Candidate Key</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="805" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Two Mandatory Decomposition Checks: R → R1, R2</text>
  <rect x="575" y="68" width="460" height="114" rx="8" fill="#fff" stroke="#15803d" stroke-width="1.8"/>
  <text x="805" y="96" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">1. Lossless-Join Condition (Zero Spurious Rows)</text>
  <text x="805" y="122" text-anchor="middle" font-size="14" fill="#0f294a">• R1 ∪ R2 = R  AND  R1 ∩ R2 ≠ ∅</text>
  <text x="805" y="146" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">• Common attrs (R1 ∩ R2) MUST be Superkey of R1 OR R2!</text>
  <text x="805" y="168" text-anchor="middle" font-size="13" fill="#334155">Joining R1 ⋈ R2 recreates exact original table R.</text>

  <rect x="575" y="198" width="460" height="116" rx="8" fill="#fff" stroke="#c41414" stroke-width="1.8"/>
  <text x="805" y="226" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">2. Dependency Preservation Condition</text>
  <text x="805" y="252" text-anchor="middle" font-size="14" fill="#0f294a">• (F1 ∪ F2)⁺ == F⁺</text>
  <text x="805" y="276" text-anchor="middle" font-size="14" fill="#0f294a">• Every FD can be checked inside ONE table (no expensive join!).</text>
  <text x="805" y="300" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">3NF always preserves BOTH; BCNF sometimes sacrifices #2!</text>
"""))

    # 16. ACID & Transaction State Diagram
    svgs.append(("dbms_m7_acid_states", 1080, 360, """
  <rect x="20" y="14" width="440" height="332" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="240" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Four ACID Pillars (Bank Transfer Guarantee)</text>
  <g font-size="14">
    <rect x="40" y="60" width="400" height="60" rx="8" fill="#fff" stroke="#c41414"/><text x="56" y="84" font-weight="bold" fill="#c41414">A — Atomicity:</text><text x="170" y="84" fill="#0f294a">"All or Nothing" (Recovery Log / Undo)</text><text x="56" y="106" font-size="13" fill="#475569">Never debit sender without crediting receiver!</text>
    <rect x="40" y="128" width="400" height="60" rx="8" fill="#fff" stroke="#15803d"/><text x="56" y="152" font-weight="bold" fill="#15803d">C — Consistency:</text><text x="176" y="152" font-size="13.2" fill="#0f294a">Valid → Valid (Sum A+B conserved)</text><text x="56" y="174" font-size="13" fill="#475569">All CHECK &amp; FK rules remain satisfied.</text>
    <rect x="40" y="196" width="400" height="60" rx="8" fill="#fff" stroke="#0369a1"/><text x="56" y="220" font-weight="bold" fill="#0369a1">I — Isolation:</text><text x="160" y="220" fill="#0f294a">Concurrent txns look serial (2PL / Locks)</text><text x="56" y="242" font-size="13" fill="#475569">Prevents Dirty Read &amp; Lost Update.</text>
    <rect x="40" y="264" width="400" height="62" rx="8" fill="#fff" stroke="#0d7377"/><text x="56" y="288" font-weight="bold" fill="#0d7377">D — Durability:</text><text x="172" y="288" fill="#0f294a">Once COMMITTED, survives power crash!</text><text x="56" y="310" font-size="13" fill="#475569">Written permanently to non-volatile disk redo logs.</text>
  </g>

  <rect x="480" y="14" width="580" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="770" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Transaction State Transition Diagram</text>
  <g text-anchor="middle" font-weight="bold" font-size="14">
    <ellipse cx="565" cy="145" rx="60" ry="28" fill="#0369a1"/><text x="565" y="150" fill="#fff">Active</text>
    <line x1="625" y1="145" x2="678" y2="145" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/>
    <ellipse cx="755" cy="145" rx="74" ry="30" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/><text x="755" y="142" fill="#0d7377">Partially</text><text x="755" y="158" fill="#0d7377">Committed</text>
    <line x1="829" y1="145" x2="885" y2="145" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
    <ellipse cx="965" cy="145" rx="74" ry="30" fill="#15803d"/><text x="965" y="150" fill="#fff">Committed</text>

    <line x1="565" y1="173" x2="645" y2="256" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
    <line x1="755" y1="175" x2="680" y2="256" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
    <ellipse cx="660" cy="284" rx="64" ry="28" fill="#fee2e2" stroke="#c41414" stroke-width="2"/><text x="660" y="289" fill="#c41414">Failed</text>
    <line x1="724" y1="284" x2="865" y2="284" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
    <text x="795" y="274" font-size="13" fill="#c41414">Rollback Undo</text>
    <ellipse cx="945" cy="284" rx="72" ry="28" fill="#c41414"/><text x="945" y="289" fill="#fff">Aborted</text>
  </g>
"""))

    # 17. Serializability Precedence Graph & Strict 2PL
    svgs.append(("dbms_m7_concurrency_2pl", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">Testing Conflict Serializability: Precedence Graph</text>
  <rect x="45" y="64" width="460" height="106" rx="8" fill="#ffffff" stroke="#0f294a"/>
  <text x="275" y="90" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Draw edge Ti → Tj for conflicting ops on same item Q:</text>
  <text x="275" y="118" text-anchor="middle" font-size="14" fill="#1e293b">Read(Q) in Ti before Write(Q) in Tj   OR   Write(Q) before Read/Write(Q)</text>
  <text x="275" y="146" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">(Note: Read–Read NEVER conflicts!)</text>

  <circle cx="155" cy="245" r="28" fill="#0f294a"/><text x="155" y="251" text-anchor="middle" font-size="17" font-weight="bold" fill="#fff">T1</text>
  <circle cx="385" cy="245" r="28" fill="#0369a1"/><text x="385" y="251" text-anchor="middle" font-size="17" font-weight="bold" fill="#fff">T2</text>
  <path d="M 183 232 Q 270 198 357 232" fill="none" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <path d="M 357 258 Q 270 292 183 258" fill="none" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <text x="270" y="314" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">CYCLE Found → NOT Conflict Serializable! (No Cycle = YES!)</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="805" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Two-Phase Locking (2PL) Protocol</text>
  <polyline points="605,230 805,88 995,230" fill="none" stroke="#0d7377" stroke-width="4"/>
  <line x1="805" y1="88" x2="805" y2="245" stroke="#c41414" stroke-width="2" stroke-dasharray="5,4"/>
  <circle cx="805" cy="88" r="7" fill="#c41414"/>
  <text x="805" y="74" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Lock Point</text>
  <text x="646" y="114" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">1. Growing Phase</text>
  <text x="646" y="134" text-anchor="middle" font-size="13" fill="#1e293b">Acquire S/X Locks Only</text>
  <text x="964" y="114" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">2. Shrinking Phase</text>
  <text x="964" y="134" text-anchor="middle" font-size="13" fill="#1e293b">Release Locks Only</text>
  <rect x="575" y="256" width="460" height="66" rx="8" fill="#0f294a"/>
  <text x="805" y="284" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Strict 2PL: Hold ALL Exclusive (X) locks until COMMIT!</text>
  <text x="805" y="308" text-anchor="middle" font-size="14" fill="#5eead4">Guarantees Serializability + Prevents Cascading Aborts (Can Deadlock)</text>
"""))

    # 18. Recovery & 2PC
    svgs.append(("dbms_m7_recovery_2pc", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Log-Based Crash Recovery (WAL + Checkpoints)</text>
  <rect x="45" y="64" width="460" height="76" rx="8" fill="#0f294a"/>
  <text x="275" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Write-Ahead Log: &lt;T1, start&gt;  &lt;T1, A, old:5000, new:4000&gt;</text>
  <text x="275" y="118" text-anchor="middle" font-size="14" fill="#5eead4">Log record MUST reach disk BEFORE actual database page changes!</text>
  <rect x="45" y="156" width="460" height="76" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
  <text x="275" y="186" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Committed Before Crash (&lt;T1, commit&gt; present):</text>
  <text x="275" y="212" text-anchor="middle" font-size="14" fill="#0f294a">REDO T1 → Write NEW value (4000) cleanly to disk!</text>
  <rect x="45" y="246" width="460" height="76" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="1.8"/>
  <text x="275" y="276" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Uncommitted at Crash (No commit record):</text>
  <text x="275" y="302" text-anchor="middle" font-size="14" fill="#0f294a">UNDO T2 → Restore OLD value (5000)! Checkpoints bound scan.</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="805" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">Two-Phase Commit (2PC) — Distributed Atomicity</text>
  <rect x="595" y="68" width="420" height="50" rx="8" fill="#0f294a"/><text x="805" y="99" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">Coordinator Node (Manages Commit)</text>
  <line x1="720" y1="118" x2="720" y2="178" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arrB)"/><text x="642" y="152" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">Phase 1: PREPARE?</text>
  <line x1="890" y1="178" x2="890" y2="118" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/><text x="968" y="152" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Vote READY / NO</text>
  <rect x="595" y="182" width="420" height="50" rx="8" fill="#ffffff" stroke="#0d7377" stroke-width="2"/><text x="805" y="213" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">Participant Sites (Branch A, Branch B)</text>
  <rect x="580" y="252" width="450" height="68" rx="8" fill="#ffffff" stroke="#b45309"/>
  <text x="805" y="280" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Phase 2: ALL Vote YES → Coordinator sends COMMIT!</text>
  <text x="805" y="304" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">ANY Vote NO → Global ABORT everywhere cleanly!</text>
"""))

    # 19. PL/SQL Block, Cursors & Triggers
    svgs.append(("dbms_m8_plsql_cursor", 1080, 355, """
  <rect x="20" y="14" width="320" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="180" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">PL/SQL 3-Part Block Anatomy</text>
  <rect x="42" y="62" width="276" height="68" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="180" y="88" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">DECLARE (Optional)</text><text x="180" y="112" text-anchor="middle" font-size="13" fill="#0f294a">Variables, %TYPE, Cursors</text>
  <rect x="42" y="140" width="276" height="84" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="180" y="168" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">BEGIN (Mandatory!)</text><text x="180" y="192" text-anchor="middle" font-size="13" fill="#0f294a">SQL Queries + IF/LOOP Logic</text><text x="180" y="212" text-anchor="middle" font-size="12" fill="#15803d">Procedural execution heart</text>
  <rect x="42" y="234" width="276" height="84" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="180" y="262" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">EXCEPTION ... END;</text><text x="180" y="286" text-anchor="middle" font-size="13" fill="#0f294a">ZERO_DIVIDE, NO_DATA_FOUND</text><text x="180" y="306" text-anchor="middle" font-size="12" fill="#c41414">&amp; Custom User Exceptions</text>

  <rect x="360" y="14" width="340" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="530" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">Explicit Cursor Cycle (Row-by-Row)</text>
  <g text-anchor="middle" font-weight="bold" font-size="14">
    <rect x="405" y="64" width="250" height="42" rx="8" fill="#0f294a"/><text x="530" y="90" fill="#fff">1. CURSOR c1 IS SELECT...</text>
    <line x1="530" y1="106" x2="530" y2="128" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="405" y="132" width="250" height="42" rx="8" fill="#fff" stroke="#0369a1"/><text x="530" y="158" fill="#0369a1">2. OPEN c1; (Allocates Context)</text>
    <line x1="530" y1="174" x2="530" y2="196" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="405" y="200" width="250" height="46" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="530" y="220" fill="#15803d">3. FETCH c1 INTO v_rec;</text><text x="530" y="238" font-size="12" fill="#c41414">EXIT WHEN c1%NOTFOUND;</text>
    <line x1="530" y1="246" x2="530" y2="268" stroke="#0d7377" stroke-width="2" marker-end="url(#arrT)"/>
    <rect x="405" y="272" width="250" height="42" rx="8" fill="#fff" stroke="#c41414"/><text x="530" y="298" fill="#c41414">4. CLOSE c1; (Frees RAM!)</text>
  </g>

  <rect x="720" y="14" width="340" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="890" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">Database Trigger Execution Flow</text>
  <rect x="755" y="68" width="270" height="48" rx="8" fill="#0369a1"/><text x="890" y="98" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">DML Event (INSERT / UPDATE)</text>
  <line x1="890" y1="116" x2="890" y2="146" stroke="#b45309" stroke-width="2" marker-end="url(#arr)"/>
  <rect x="755" y="150" width="270" height="58" rx="8" fill="#fff" stroke="#c41414" stroke-width="1.8"/><text x="890" y="175" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">BEFORE Trigger (Validate/Modify)</text><text x="890" y="196" text-anchor="middle" font-size="13" fill="#0f294a">Inspect :NEW &amp; :OLD values</text>
  <line x1="890" y1="208" x2="890" y2="238" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <rect x="755" y="242" width="270" height="72" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/><text x="890" y="270" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">AFTER Trigger (Audit Logging!)</text><text x="890" y="296" text-anchor="middle" font-size="13" fill="#0f294a">Row-Level (FOR EACH ROW)</text>
"""))

    # 20. Practical 1 Library E-R Diagram
    svgs.append(("dbms_p1_library_er", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#ffffff" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Practical 1 Complete E-R Diagram: University Library Management System</text>
  <g text-anchor="middle" font-weight="bold" font-size="14">
    <line x1="145" y1="160" x2="105" y2="85" stroke="#0369a1" stroke-width="2"/><ellipse cx="95" cy="76" rx="50" ry="18" fill="#e0f2fe" stroke="#0369a1"/><text x="95" y="81" text-decoration="underline" fill="#0f294a">Mem_ID</text>
    <line x1="195" y1="160" x2="220" y2="85" stroke="#0369a1" stroke-width="2"/><ellipse cx="220" cy="76" rx="46" ry="18" fill="#fff" stroke="#0369a1"/><text x="220" y="81" fill="#0f294a">Name</text>
    <rect x="105" y="158" width="150" height="48" fill="#0f294a" rx="4"/><text x="180" y="188" font-size="16" fill="#fff">MEMBER</text>

    <line x1="255" y1="182" x2="345" y2="182" stroke="#0369a1" stroke-width="2.5"/><text x="295" y="170" fill="#0369a1">M</text>
    <polygon points="425,146 505,182 425,218 345,182" fill="#ccfbf1" stroke="#0d7377" stroke-width="2.5"/><text x="425" y="187" fill="#0d7377">BORROWS</text>
    <line x1="425" y1="146" x2="425" y2="95" stroke="#0d7377" stroke-width="2"/><ellipse cx="425" cy="78" rx="58" ry="18" fill="#ccfbf1" stroke="#0d7377"/><text x="425" y="83" fill="#0d7377">Issue_Date</text>
    <line x1="505" y1="182" x2="595" y2="182" stroke="#0d7377" stroke-width="2.5"/><text x="545" y="170" fill="#c41414">N</text>

    <rect x="595" y="158" width="145" height="48" fill="#0369a1" rx="4"/><text x="667" y="188" font-size="16" fill="#fff">BOOK</text>
    <line x1="635" y1="158" x2="605" y2="95" stroke="#0369a1" stroke-width="2"/><ellipse cx="600" cy="78" rx="44" ry="18" fill="#e0f2fe" stroke="#0369a1"/><text x="600" y="83" text-decoration="underline" fill="#0f294a">ISBN</text>
    <line x1="700" y1="158" x2="730" y2="95" stroke="#0369a1" stroke-width="2"/><ellipse cx="735" cy="78" rx="46" ry="18" fill="#fff" stroke="#0369a1"/><text x="735" y="83" fill="#0f294a">Title</text>

    <line x1="740" y1="179" x2="820" y2="179" stroke="#15803d" stroke-width="2"/><line x1="740" y1="185" x2="820" y2="185" stroke="#15803d" stroke-width="2"/><text x="778" y="168" fill="#15803d">N</text>
    <polygon points="880,152 940,182 880,212 820,182" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="880" y="187" font-size="13" fill="#15803d">PUB_BY</text>
    <line x1="940" y1="182" x2="940" y2="256" stroke="#15803d" stroke-width="2.5"/><text x="956" y="226" fill="#15803d">1</text>
    <rect x="855" y="256" width="165" height="48" fill="#15803d" rx="4"/><text x="937" y="286" font-size="15" fill="#fff">PUBLISHER</text>

    <!-- Weak Entity FINE -->
    <line x1="180" y1="206" x2="280" y2="278" stroke="#c41414" stroke-width="2"/><text x="200" y="254" fill="#c41414">1</text>
    <polygon points="345,246 410,278 345,310 280,278" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
    <polygon points="345,252 400,278 345,304 290,278" fill="none" stroke="#c41414" stroke-width="1.3"/><text x="345" y="283" font-size="13" fill="#c41414">INCURS</text>
    <line x1="410" y1="275" x2="495" y2="275" stroke="#c41414" stroke-width="2"/><line x1="410" y1="281" x2="495" y2="281" stroke="#c41414" stroke-width="2"/><text x="455" y="264" fill="#c41414">N</text>
    <rect x="495" y="254" width="150" height="48" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
    <rect x="500" y="259" width="140" height="38" fill="none" stroke="#c41414" stroke-width="1.3"/><text x="570" y="284" fill="#c41414">FINE</text>
    <line x1="645" y1="278" x2="670" y2="278" stroke="#b45309" stroke-width="2"/><rect x="670" y="258" width="165" height="42" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="752" y="284" font-size="13" fill="#b45309">Amount (Disc: Fine_ID)</text>
  </g>
"""))

    return svgs


def get_dbms_cover_svgs() -> list[tuple[str, int, int, str]]:
    """Flat vector cover artwork matching Navy/Teal/Amber minimal style for remaining DBMS modules."""
    covers = []
    # 1. SQL Joins, Queries & Aggregate Engine Cover
    covers.append(("cover_dbms_sql", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Left & Right Relation Tables -->
  <rect x="44" y="92" width="176" height="240" rx="10" fill="#ffffff" stroke="#0f294a" stroke-width="3.5"/>
  <rect x="44" y="92" width="176" height="42" rx="10" fill="#0f294a"/>
  <rect x="44" y="122" width="176" height="12" fill="#0f294a"/>
  <rect x="64" y="152" width="38" height="22" rx="4" fill="#0d7377"/>
  <rect x="112" y="152" width="88" height="22" rx="4" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
  <rect x="64" y="190" width="38" height="22" rx="4" fill="#0d7377"/>
  <rect x="112" y="190" width="88" height="22" rx="4" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
  <rect x="64" y="228" width="38" height="22" rx="4" fill="#0d7377"/>
  <rect x="112" y="228" width="88" height="22" rx="4" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.8"/>
  <rect x="64" y="266" width="38" height="22" rx="4" fill="#0d7377"/>
  <rect x="112" y="266" width="88" height="22" rx="4" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>

  <!-- Central Join Venn Rings -->
  <circle cx="298" cy="212" r="56" fill="#0369a1" fill-opacity="0.16" stroke="#0369a1" stroke-width="3.5"/>
  <circle cx="342" cy="212" r="56" fill="#0d7377" fill-opacity="0.18" stroke="#0d7377" stroke-width="3.5"/>
  <path d="M320 160 A56 56 0 0 1 320 264 A56 56 0 0 1 320 160 Z" fill="#d97706" fill-opacity="0.82"/>
  <line x1="224" y1="212" x2="248" y2="212" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <line x1="392" y1="212" x2="416" y2="212" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>

  <!-- Right Result + Bar Chart Card -->
  <rect x="422" y="74" width="174" height="148" rx="10" fill="#ffffff" stroke="#0d7377" stroke-width="3.5"/>
  <rect x="422" y="74" width="174" height="36" rx="10" fill="#0d7377"/>
  <rect x="422" y="98" width="174" height="12" fill="#0d7377"/>
  <rect x="442" y="128" width="134" height="18" rx="4" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
  <rect x="442" y="158" width="134" height="18" rx="4" fill="#ccfbf1" stroke="#0d7377" stroke-width="1.8"/>
  <rect x="442" y="188" width="134" height="18" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>

  <!-- Aggregate Bar Panel -->
  <rect x="422" y="242" width="174" height="114" rx="10" fill="#f8fafc" stroke="#0f294a" stroke-width="3"/>
  <rect x="448" y="302" width="22" height="38" rx="3" fill="#0369a1"/>
  <rect x="482" y="274" width="22" height="66" rx="3" fill="#0d7377"/>
  <rect x="516" y="288" width="22" height="52" rx="3" fill="#d97706"/>
  <rect x="550" y="262" width="22" height="78" rx="3" fill="#0f294a"/>
"""))

    # 2. Normalization, Dependency & ACID Transactions Cover
    covers.append(("cover_dbms_norm_txn", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Left Decomposed Normalized Cards -->
  <rect x="44" y="64" width="206" height="106" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="3.2"/>
  <rect x="44" y="64" width="206" height="32" rx="10" fill="#0369a1"/>
  <rect x="44" y="86" width="206" height="10" fill="#0369a1"/>
  <rect x="64" y="114" width="52" height="16" rx="3" fill="#0d7377"/>
  <rect x="126" y="114" width="104" height="16" rx="3" fill="#ffffff" stroke="#0369a1" stroke-width="1.6"/>
  <rect x="64" y="140" width="166" height="14" rx="3" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>

  <rect x="44" y="196" width="206" height="90" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="3.2"/>
  <rect x="44" y="196" width="206" height="30" rx="10" fill="#0d7377"/>
  <rect x="44" y="216" width="206" height="10" fill="#0d7377"/>
  <rect x="64" y="242" width="52" height="16" rx="3" fill="#d97706"/>
  <rect x="126" y="242" width="104" height="16" rx="3" fill="#ffffff" stroke="#0d7377" stroke-width="1.6"/>

  <rect x="44" y="312" width="206" height="82" rx="10" fill="#f8fafc" stroke="#0f294a" stroke-width="3.2"/>
  <rect x="44" y="312" width="206" height="28" rx="10" fill="#0f294a"/>
  <rect x="44" y="330" width="206" height="10" fill="#0f294a"/>
  <rect x="64" y="354" width="166" height="18" rx="3" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>

  <!-- Decomposition Orthogonal Connectors -->
  <path d="M250 116 L296 116 L296 226 L342 226" fill="none" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>
  <path d="M250 242 L342 242" fill="none" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>
  <path d="M250 352 L296 352 L296 258 L342 258" fill="none" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>

  <!-- Right ACID Lock Shield & Transaction Commit Nodes -->
  <rect x="352" y="72" width="244" height="316" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="3.2"/>
  <path d="M474 104 L554 134 L554 214 C554 268 518 308 474 328 C430 308 394 268 394 214 L394 134 Z"
        fill="#0d7377" fill-opacity="0.16" stroke="#0d7377" stroke-width="3.5"/>
  <rect x="448" y="188" width="52" height="44" rx="7" fill="#0f294a"/>
  <path d="M458 188 L458 170 A16 16 0 0 1 490 170 L490 188" fill="none" stroke="#0f294a" stroke-width="5"/>
  <circle cx="474" cy="208" r="7" fill="#d97706"/>
  <!-- Commit dots -->
  <circle cx="404" cy="356" r="14" fill="#0369a1"/>
  <line x1="418" y1="356" x2="458" y2="356" stroke="#0f294a" stroke-width="3"/>
  <circle cx="474" cy="356" r="14" fill="#0d7377"/>
  <line x1="488" y1="356" x2="528" y2="356" stroke="#15803d" stroke-width="3"/>
  <circle cx="544" cy="356" r="14" fill="#15803d"/>
"""))

    # 3. PL/SQL Blocks, Cursors & Database Triggers Cover
    covers.append(("cover_dbms_plsql", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Procedural Code Window -->
  <rect x="44" y="68" width="280" height="312" rx="12" fill="#0f294a" stroke="#0f294a" stroke-width="3"/>
  <circle cx="72" cy="92" r="7" fill="#ef4444"/><circle cx="96" cy="92" r="7" fill="#f59e0b"/><circle cx="120" cy="92" r="7" fill="#10b981"/>
  <rect x="68" y="122" width="118" height="14" rx="4" fill="#5eead4"/>
  <rect x="88" y="152" width="196" height="14" rx="4" fill="#7dd3fc"/>
  <rect x="88" y="182" width="154" height="14" rx="4" fill="#e2e8f0"/>
  <rect x="68" y="214" width="96" height="14" rx="4" fill="#fbbf24"/>
  <rect x="88" y="244" width="188" height="14" rx="4" fill="#7dd3fc"/>
  <rect x="88" y="274" width="166" height="14" rx="4" fill="#6ee7b7"/>
  <rect x="68" y="306" width="136" height="14" rx="4" fill="#fda4af"/>
  <rect x="68" y="338" width="96" height="14" rx="4" fill="#5eead4"/>

  <!-- Cursor Loop Arrows -->
  <path d="M332 162 C372 126 392 126 420 156" fill="none" stroke="#0d7377" stroke-width="4" marker-end="url(#arrT)"/>
  <path d="M420 264 C392 296 372 296 332 260" fill="none" stroke="#d97706" stroke-width="4" marker-end="url(#arr)"/>

  <!-- Database Cylinder + Trigger Spark -->
  <ellipse cx="508" cy="142" rx="82" ry="26" fill="#0d7377"/>
  <path d="M426 142 L426 286 A82 26 0 0 0 590 286 L590 142 Z" fill="#0369a1" fill-opacity="0.22" stroke="#0f294a" stroke-width="3.2"/>
  <ellipse cx="508" cy="142" rx="82" ry="26" fill="#5eead4" stroke="#0d7377" stroke-width="3.2"/>
  <path d="M426 194 A82 26 0 0 0 590 194" fill="none" stroke="#0f294a" stroke-width="2.5"/>
  <path d="M426 244 A82 26 0 0 0 590 244" fill="none" stroke="#0f294a" stroke-width="2.5"/>

  <!-- Lightning Trigger Bolt Badge -->
  <circle cx="548" cy="322" r="46" fill="#fef3c7" stroke="#d97706" stroke-width="3.5"/>
  <polygon points="554,290 526,326 548,326 540,356 570,318 548,318" fill="#d97706"/>
"""))
    return covers


def build_all_dbms_svgs() -> dict[str, str]:
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    out_dir = os.path.join(root, "temp", "dbms_svgs")
    cover_dir = os.path.join(root, "temp", "covers")
    tmp_dir = os.path.join(root, "temp")
    render_svg_batch(get_dbms_cover_svgs(), cover_dir, tmp_dir)
    return render_svg_batch(get_dbms_svg_specs(), out_dir, tmp_dir)


if __name__ == "__main__":
    p = build_all_dbms_svgs()
    print(f"Rendered {len(p)} Cambria DBMS SVG PNGs cleanly -> {os.path.dirname(next(iter(p.values())))}")
