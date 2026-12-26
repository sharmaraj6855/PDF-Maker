"""
Builds all 12 BPSC TRE 4.0 Software Engineering Modules (Beginner to Advanced, strictly 1 full A4 page each):
Covers every syllabus & supplementary topic in the Software Engineering curriculum with:
  - Simple definitions & real-life analogies
  - Step-by-step worked numericals (FP, Cyclomatic V(G), Halstead, PERT/CPM, EVM, COCOMO, Reliability)
  - Crisp Cambria vector SVGs (SDLC/V-Model/Spiral, DFD/Cohesion-Coupling, UML, CFG/BVA, PERT-CPM/CMM, Scrum/DevOps)
  - Centered comparison tables with MIMP / IMP / PYQ badges
  - Pros/cons, mistakes, short tricks & chapter summaries
"""
from __future__ import annotations

import os
from se_notes_engine import (
    TEMP_DIR,
    cocomo_basic,
    evm_calc,
    fp_calc,
    halstead_calc,
    pbadge as pb,
    pcluster,
    pert_calc,
    reliability_calc,
    syn_badge,
)
from se_svgs import (
    svg_dfd_and_cohesion_coupling,
    svg_pert_cpm_and_cmm,
    svg_scrum_and_devops,
    svg_sdlc_waterfall_and_spiral,
    svg_testing_and_cfg,
    svg_uml_class_usecase,
)


def build_se_module_jobs() -> list[tuple[str, str, dict]]:
    os.makedirs(TEMP_DIR, exist_ok=True)
    jobs: list[tuple[str, str, dict]] = []

    r_coco = cocomo_basic(32, "Organic")
    r_fp = fp_calc(150, 40)
    r_hal = halstead_calc(10, 6, 40, 24)
    r_pert = pert_calc(2, 5, 14)
    r_rel = reliability_calc(980, 20)
    r_evm = evm_calc(40000, 32000, 40000)

    # =========================================================================
    # MODULE 01: INTRODUCTION TO SOFTWARE ENGINEERING
    # =========================================================================
    m1_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>1.1 Scope, Definition, Characteristics &amp; Software Crisis</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Definition (IEEE):</strong> <strong>Software Engineering (SE)</strong> is the systematic, disciplined, quantifiable engineering approach to the development, operation, and maintenance of reliable, cost-effective software. Scope in BPSC TRE 4.0 Part III: <strong>~4/80 Qs</strong> &amp; Bihar STET Unit 8: <strong>~5 Marks</strong>.</div>
      <div class='anl-box'><strong>Real-Life Example &amp; Characteristics:</strong> Unlike physical cars that wear out mechanically (Bathtub Failure Curve), software <em>is engineered, never manufactured</em> and does NOT wear out — yet unrefactored updates introduce <em>deterioration</em> bugs! Software is intangible, flexible, custom-built, and relies on Reusable Components (`APIs, SDKs, libraries`) across System, Application, Embedded, Web/Cloud &amp; AI apps.</div>
      <table>
        <tr><th>Comparison Aspect</th><th>Ad-Hoc / Traditional Programming</th><th>Systematic Software Engineering</th><th>Priority</th></tr>
        <tr><td><strong>Scale &amp; Team</strong></td><td>Single programmer, small short script</td><td>Multi-team enterprise systems (`SRS -> CI/CD`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Quality &amp; Cost</strong></td><td>Code-and-fix chaos ("Software Crisis": late, over-budget)</td><td>Documented SDLC, Testing, SCM &amp; SQA predictability</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>1.2 SE Core Principles, Software Myths &amp; Process SDLC</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <table>
        <tr><th>Myth Category</th><th>Common Industry Myth (Trap!)</th><th>Engineering Reality (Exam Key!)</th></tr>
        <tr><td><strong>Management Myth</strong></td><td>"Adding more programmers to a late project catches up fast."</td><td><strong>Brooks' Law:</strong> Adding people to a late project makes it <em>later</em> due to onboarding!</td></tr>
        <tr><td><strong>Customer Myth</strong></td><td>"Vague goals are fine now; software easily accommodates changes later."</td><td>Fixing a requirement defect after release costs <strong>50–100x</strong> more than at SRS!</td></tr>
        <tr><td><strong>Developer Myth</strong></td><td>"Once the code compiles and runs, our SE job is done."</td><td><strong>60–80%</strong> of total lifetime cost occurs <em>after</em> first delivery (Maintenance)!</td></tr>
      </table>
      <p style='font-size:8.0pt;margin:2.5px 0'><strong>Key Principles (Rigor, Separation of Concerns, Modularity, Abstraction, Anticipation of Change, Generality) &amp; SDLC Umbrella:</strong> A <em>Software Process</em> executes 5 generic framework phases (Communication -> Planning -> Modeling -> Construction -> Deployment) supported continuously by SCM, SQA, Risk Mgmt &amp; Reviews.</p>
      <div class='tip-box'><strong>Mistakes, Tricks &amp; Summary:</strong> Software never physically "wears out" from friction — curve spikes come ONLY from buggy side-effect changes! Memorize Brooks' Law &amp; the 60–80% maintenance cost rule.</div>
    </div>"""
    jobs.append(("01. Introduction to Software Engineering, Crisis, Myths & SDLC", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m01.pdf"),
        "module_label": "MODULE 01 · INTRODUCTION TO SE", "pill": "FOUNDATION · MIMP",
        "ch_tag": "CH 01", "ch_prio": "MIMP",
        "doc_title": "01. Introduction to Software Engineering & Process",
        "subtitle": "SE Objectives, Characteristics, Software Crisis, Myths, Core Principles, SDLC & vs Programming",
        "body_html": m1_html,
    }))

    # =========================================================================
    # MODULE 02: SDLC PROCESS MODELS
    # =========================================================================
    m2_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>2.1 Classical, V-Model, Evolutionary &amp; Risk-Driven Spiral Models</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>SDLC Phases:</strong> Requirements Analysis &rarr; System/Software Design (`HLD/LLD`) &rarr; Coding &rarr; Testing &rarr; Deployment &amp; Maintenance. Model choice depends on requirement clarity, project risk, team size, and deadline!</div>
      {svg_sdlc_waterfall_and_spiral()}
      <table style='font-size:7.35pt'>
        <tr><th>SDLC Model</th><th>Core Working Principle</th><th>Best Used When</th><th>Major Limitation</th><th>Priority</th></tr>
        <tr><td><strong>Waterfall</strong></td><td>Linear strict cascade; phase freeze</td><td>Stable, crystal-clear specs</td><td>Zero customer demo till end; rigid</td><td>{pcluster()}</td></tr>
        <tr><td><strong>V-Model</strong></td><td>Maps every dev phase to test phase</td><td>Safety-critical (avionics/medical)</td><td>Equally rigid to scope pivots</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Prototype</strong></td><td>Quick UI throwaway/evolv mockups</td><td>Unclear UI or user requirements</td><td>Quick code patched to production</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Incremental / Iterative</strong></td><td>Early working core slices + refinements</td><td>Fast ROI early core features</td><td>Needs clean modular architecture</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Spiral (Boehm)</strong> {pb('MIMP')}</td><td>Loops + <strong>Explicit Risk Analysis</strong></td><td>Large, risky, complex projects</td><td>Needs rare risk experts; costly</td><td>{pcluster()}</td></tr>
        <tr><td><strong>RAD / Agile</strong></td><td>60–90d timeboxes / 1–4 wk Sprints</td><td>Evolving web/enterprise apps</td><td>Hard for massive distributed teams</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Big Bang &amp; CBSE</strong></td><td>Zero formal plan / Reuse COTS components</td><td>Tiny student scripts / Standard ERP</td><td>High chaos / Component vendor lock</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Exam Short Tricks &amp; Summary:</strong> Ask yourself three BPSC keywords: <em>Unclear requirements?</em> &rarr; <strong>Prototype</strong> | <em>High Risk?</em> &rarr; <strong>Spiral</strong> | <em>Stable fixed scope?</em> &rarr; <strong>Waterfall/V-Model</strong> | <em>Fast frequent pivots?</em> &rarr; <strong>Agile</strong>!</div>
    </div>"""
    jobs.append(("02. Software Development Life Cycle (SDLC) Models & Comparisons", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m02.pdf"),
        "module_label": "MODULE 02 · SDLC PROCESS MODELS", "pill": "HIGH WEIGHTAGE · MIMP",
        "ch_tag": "CH 02", "ch_prio": "MIMP",
        "doc_title": "02. Software Development Life Cycle (SDLC) Models",
        "subtitle": "Waterfall, V-Model, Prototype, Incremental, Iterative, Spiral, RAD, Agile, Big Bang & CBSE",
        "body_html": m2_html,
    }))

    # =========================================================================
    # MODULE 03: SOFTWARE REQUIREMENTS ENGINEERING & SRS
    # =========================================================================
    m3_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>3.1 Requirements Engineering Pipeline &amp; Feasibility Studies</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Requirements Engineering (RE):</strong> Iterative 5-step process: (1) <strong>Elicitation</strong> (interviews, JAD workshops, surveys, observation), (2) <strong>Analysis &amp; Negotiation</strong> (resolve conflicts, model DFDs/use cases), (3) <strong>Specification (SRS)</strong>, (4) <strong>Validation</strong> (reviews, prototyping, consistency check), (5) <strong>Management</strong> (change control + RTM).</div>
      <div class='grid2'>
        <table style='font-size:7.4pt'>
          <tr><th>Requirement Type</th><th>Meaning &amp; Example (Exam Focus)</th><th>Priority</th></tr>
          <tr><td><strong>Functional (FR)</strong></td><td><em>What</em> system does ("Send OTP email on login")</td><td>{pcluster()}</td></tr>
          <tr><td><strong>Non-Functional (NFR)</strong></td><td><em>How well</em> ("&lt;1.5s latency, 99.9% uptime, TLS 1.3")</td><td>{pcluster()}</td></tr>
          <tr><td><strong>User vs System</strong></td><td>High-level plain customer prose vs Exact contract spec</td><td>{pcluster()}</td></tr>
        </table>
        <table style='font-size:7.4pt'>
          <tr><th>4 Feasibility Pillars</th><th>Core Question Answered Before Start</th></tr>
          <tr><td><strong>Technical</strong></td><td>Do required stack, APIs &amp; hardware exist?</td></tr>
          <tr><td><strong>Economic (CBA)</strong></td><td>Do ROI, NPV &amp; savings outweigh dev costs?</td></tr>
          <tr><td><strong>Operational</strong></td><td>Will end-users actually adopt &amp; operate it?</td></tr>
          <tr><td><strong>Schedule / Legal</strong></td><td>Can deadline &amp; GDPR/licensing rules be met?</td></tr>
        </table>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>3.2 IEEE 830 SRS Document, Good SRS Traits &amp; Traceability Matrix (RTM)</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='ex-box'><strong>IEEE 830 SRS Structure &amp; Quality Traits ("C-U-C-V-M-T"):</strong> Standard contract blueprint specifying external behavior (<em>WHAT</em>, NEVER code implementation!). Must be: <strong>Correct, Unambiguous</strong> (every sentence has strictly 1 meaning), <strong>Complete, Consistent</strong> (no two reqs contradict), <strong>Ranked for Importance/Stability, Verifiable</strong> (quantified metrics, NOT "user-friendly"!), <strong>Modifiable</strong> &amp; <strong>Traceable</strong>.</div>
      <p style='font-size:8.1pt;margin:2.5px 0'><strong>Requirements Traceability Matrix (RTM):</strong> Bidirectional lookup table (`Req ID <-> Design Module <-> Code File <-> Test Case ID`) proving 100% requirements coverage and catching scope creep before sign-off!</p>
      <div class='trap-box'><strong>Common Mistakes &amp; Summary:</strong> NFRs ("System must handle 10,000 concurrent users") are tested heavily in BPSC TRE MCQs alongside Functional requirements. A vague statement like "Fast screen loading" fails IEEE 830 <strong>Verifiability</strong> unless quantified ("&lt; 2.0 s")!</div>
    </div>"""
    jobs.append(("03. Requirements Engineering, Feasibility Studies & IEEE 830 SRS", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m03.pdf"),
        "module_label": "MODULE 03 · REQUIREMENTS & SRS", "pill": "IEEE 830 · FEASIBILITY",
        "ch_tag": "CH 03", "ch_prio": "MIMP",
        "doc_title": "03. Software Requirements Engineering & SRS",
        "subtitle": "FR vs NFR, Elicitation-to-Management, 4 Feasibility Studies, IEEE 830 SRS Standards & RTM",
        "body_html": m3_html,
    }))

    # =========================================================================
    # MODULE 04: SOFTWARE DESIGN (COHESION, COUPLING & DFD)
    # =========================================================================
    m4_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>4.1 Design Principles, HLD vs LLD, Cohesion &amp; Coupling</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>HLD vs LLD &amp; Modularity:</strong> <strong>High-Level Design (HLD)</strong> maps overall system architecture, modules, DB schemas &amp; APIs; <strong>Low-Level Design (LLD)</strong> specifies internal module logic, algorithms, classes &amp; pseudocode using <strong>Abstraction, Information Hiding</strong> (Parnas), <strong>Stepwise Refinement</strong> &amp; <strong>Functional Independence</strong>.</div>
      {svg_dfd_and_cohesion_coupling()}
      <div class='grid2'>
        <table style='font-size:7.2pt'>
          <tr><th>Cohesion (Best &rarr; Worst)</th><th>Intra-Module Element Binding</th></tr>
          <tr><td><strong>1. Functional (BEST)</strong></td><td>All statements contribute to ONE exact task</td></tr>
          <tr><td><strong>2. Sequential</strong></td><td>Output of part A feeds directly as input to B</td></tr>
          <tr><td><strong>3. Communicational</strong></td><td>Functions operate on shared data record/table</td></tr>
          <tr><td><strong>4. Procedural / 5. Temporal</strong></td><td>Control sequence order / Same startup window</td></tr>
          <tr><td><strong>6. Logical / 7. Coincidental</strong></td><td>Switch flag selector / Random unrelated dump</td></tr>
        </table>
        <table style='font-size:7.2pt'>
          <tr><th>Coupling (Best &rarr; Worst)</th><th>Inter-Module Dependency</th></tr>
          <tr><td><strong>1. Data Coupling (BEST)</strong></td><td>Passes ONLY required primitive args (`add(a,b)`)</td></tr>
          <tr><td><strong>2. Stamp Coupling</strong></td><td>Passes whole struct/object when partial used</td></tr>
          <tr><td><strong>3. Control Coupling</strong></td><td>Caller passes control flag dictating sub-logic</td></tr>
          <tr><td><strong>4. External / 5. Common</strong></td><td>Shared OS file/port / Shared <strong>Global</strong> vars!</td></tr>
          <tr><td><strong>6. Content Coupling (WORST)</strong></td><td>Mod A directly jumps into / mutates B's internals</td></tr>
        </table>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>4.2 Structured vs OOD, Structure Charts, DFDs, Data Dictionary &amp; Decision Tools</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <p style='font-size:8.0pt;margin:2px 0'><strong>Structured Design vs OOD:</strong> Structured design transforms DFD levels (`Level 0 Context` [1 bubble, NO Data Stores!] -> `Level 1` -> `Level 2`) into hierarchical <strong>Structure Charts</strong> (`Transaction/Transform analysis`), backed by a <strong>Data Dictionary</strong> (`=` composed of, `+` and, `[|]` choice, `{{}}` iteration), <strong>Decision Tables/Trees</strong>, and <strong>Pseudocode</strong>. OOD models cohesive domain objects/classes. <strong>Architectures:</strong> Layered, MVC, Client-Server, Pipe-Filter, Microservices.</p>
      <div class='tip-box'><strong>Golden Design Maxim (BPSC Repeated PYQ!):</strong> Aim for <strong>HIGH Cohesion (Functional best)</strong> and <strong>LOW Coupling (Data best)</strong>! Never draw Data Stores on a Level-0 Context DFD or Control Signals on standard DFDs!</div>
    </div>"""
    jobs.append(("04. Software Design: Cohesion, Coupling, DFD Levels & Structure Charts", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m04.pdf"),
        "module_label": "MODULE 04 · SOFTWARE DESIGN", "pill": "COHESION · COUPLING · DFD",
        "ch_tag": "CH 04", "ch_prio": "MIMP",
        "doc_title": "04. Software Design, Cohesion, Coupling & DFDs",
        "subtitle": "HLD/LLD, Functional Independence, 7 Cohesions, 6 Couplings, DFD 0/1/2, Data Dictionary & Architecture",
        "body_html": m4_html,
    }))

    # =========================================================================
    # MODULE 05: UML & OBJECT-ORIENTED MODELLING
    # =========================================================================
    m5_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>5.1 Object-Oriented Pillars &amp; UML 2.0 Structural vs Behavioral Diagrams</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>OO Pillars &amp; UML:</strong> <strong>Unified Modeling Language (UML)</strong> visualizes OO systems built on <strong>Abstraction</strong> (essential model), <strong>Encapsulation</strong> (data + methods bundled + hidden), <strong>Inheritance</strong> (reusable hierarchy), and <strong>Polymorphism</strong> (one interface, many forms).</div>
      {svg_uml_class_usecase()}
      <table>
        <tr><th>UML Diagram Category</th><th>Diagram Name</th><th>Exact Modeling Purpose &amp; Key Elements</th><th>Priority</th></tr>
        <tr><td rowspan='4'><strong>Structural<br>(Static View)</strong></td><td><strong>Class Diagram</strong></td><td>Classes (`Name | +Pub -Priv #Prot Attrs | Methods`), multiplicities `1..*`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Object Diagram</strong></td><td>Concrete runtime instance snapshot (`obj:Class = val`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Component Diagram</strong></td><td>Code modules, libraries, `.jar`/`.dll` provided/required interfaces</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Deployment Diagram</strong></td><td>Physical servers, Docker nodes &amp; communication links (`&lt;&lt;device&gt;&gt;`)</td><td>{pcluster()}</td></tr>
        <tr><td rowspan='5'><strong>Behavioral<br>(Dynamic View)</strong></td><td><strong>Use Case Diagram</strong></td><td>Actors + Oval Goals (`&lt;&lt;include&gt;&gt;` mandatory, `&lt;&lt;extend&gt;&gt;` optional)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Sequence Diagram</strong></td><td>Time-ordered vertical lifelines + synchronous/async arrows</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Communication Diag.</strong></td><td>Object structural links numbered chronologically (`1.1, 1.2`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Activity Diagram</strong></td><td>Workflow flowchart with forks/joins (`parallel`) &amp; swimlanes</td><td>{pcluster()}</td></tr>
        <tr><td><strong>State Machine Diag.</strong></td><td>Single object lifecycle transitions (`Event [Guard] / Action`)</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Exam Traps &amp; Summary:</strong> <strong>Aggregation (`◇`)</strong> = weak "Has-A" (`Department ◇— Professor`, prof exists if dept closes); <strong>Composition (`◆`)</strong> = strong ownership (`House ◆— Room`, rooms die with house!). `&lt;&lt;extend&gt;&gt;` arrow points from Extension BACK to Base!</div>
    </div>"""
    jobs.append(("05. UML 2.0 Diagrams, OO Modelling & Relationship Notations", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m05.pdf"),
        "module_label": "MODULE 05 · UML & OO MODELLING", "pill": "9 UML DIAGRAMS · MIMP",
        "ch_tag": "CH 05", "ch_prio": "MIMP",
        "doc_title": "05. UML & Object-Oriented System Modelling",
        "subtitle": "OO Pillars, All 9 Structural & Behavioral UML Diagrams, Aggregation vs Composition & Stereotypes",
        "body_html": m5_html,
    }))

    # =========================================================================
    # MODULE 06: SOFTWARE TESTING (VERIFICATION/VALIDATION & BVA/CFG)
    # =========================================================================
    m6_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>6.1 Verification vs Validation, Fault/Failure &amp; Testing Hierarchy</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Boehm's Golden Distinction {pb('PYQ')}:</strong> <strong>Verification (Static)</strong> = <em>"Are we building the product RIGHT?"</em> (reviews, inspections checking SRS conformance without executing code). <strong>Validation (Dynamic)</strong> = <em>"Are we building the RIGHT product?"</em> (executing software against user expectations!). <em>Chain:</em> Human <strong>Error</strong> &rarr; <strong>Fault/Defect</strong> in code &rarr; observable runtime <strong>Failure</strong>!</div>
      <table>
        <tr><th>Test Level / Type</th><th>Scope, Actors &amp; Tools (BPSC Focus!)</th><th>Priority</th></tr>
        <tr><td><strong>Unit &amp; Integration</strong></td><td>Individual functions (`White-Box`); Combining modules (`Top-Down uses <strong>Stubs</strong>; Bottom-Up uses <strong>Drivers</strong>; Sandwich`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>System &amp; Acceptance</strong></td><td>End-to-end vs NFRs; <strong>Alpha</strong> = users at <em>Dev site</em> | <strong>Beta</strong> = customers at <em>Live Client site</em>!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Regression / Smoke / Sanity</strong></td><td><strong>Regression</strong> re-verifies unchanged features after patches; <strong>Smoke</strong> = wide shallow build check; <strong>Sanity</strong> = narrow deep patch check</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>6.2 Black-Box, White-Box &amp; Grey-Box Techniques + Basis Path CFG</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      {svg_testing_and_cfg()}
      <div class='grid2'>
        <div class='box box-green'><h3>Black-Box (Functional · Spec-Driven)</h3>
          <p style='font-size:7.8pt'>No source code seen! Techniques: <strong>Equivalence Partitioning</strong> (`1` sample/class), <strong>Boundary Value Analysis</strong> (`4n+1` std, `6n+1` robust, `5^n` worst-case), <strong>Decision Table</strong> &amp; <strong>State Transition</strong> testing.</p>
        </div>
        <div class='box box-blue'><h3>White-Box (Glass-Box · Code-Driven)</h3>
          <p style='font-size:7.8pt'><strong>Grey-Box</strong> combines both! White-Box Subsumption (Weak &rarr; Strong): <strong>Statement Coverage &lt; Branch/Decision Coverage &lt; Condition Coverage &lt; Path Coverage (Strongest!)</strong> + <strong>Basis Path</strong> (`V(G)` paths).</p>
        </div>
      </div>
      <div class='tip-box'><strong>Testing Principles &amp; Trap:</strong> Exhaustive testing is impossible (`Dijkstra`: testing proves presence of bugs, never absence!). Memorize: <strong>Top-Down = Stubs</strong> | <strong>Bottom-Up = Drivers</strong> | <strong>Beta = Live Customer Site</strong>.</div>
    </div>"""
    jobs.append(("06. Software Testing: Verification/Validation, Levels, Black vs White-Box", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m06.pdf"),
        "module_label": "MODULE 06 · SOFTWARE TESTING", "pill": "HIGHEST TEST TOPIC · MIMP",
        "ch_tag": "CH 06", "ch_prio": "MIMP",
        "doc_title": "06. Software Testing Principles & Strategies",
        "subtitle": "Verification vs Validation, Stubs/Drivers, Alpha/Beta/Regression/Smoke, BVA, Equivalence & White-Box",
        "body_html": m6_html,
    }))

    # =========================================================================
    # MODULE 07: SOFTWARE METRICS, COMPLEXITY & RELIABILITY
    # =========================================================================
    m7_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>7.1 Product/Process/Project Metrics, LOC, Function Point &amp; Cyclomatic V(G)</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Measurement Categories:</strong> <strong>Product Metrics</strong> measure size/complexity/quality (`LOC, FP, V(G)`); <strong>Process Metrics</strong> evaluate defect removal efficacy across projects (`DRE`); <strong>Project Metrics</strong> track cost/schedule/productivity (`LOC/PM, CPI`).</div>
      <div class='grid2'>
        <div class='fml-box'>McCabe V(G) = E - N + 2P = Predicate Nodes + 1 = Regions<br>VAF = 0.65 + (0.01 x Sum(F_i)) [TDI in 0..70] | FP = UFP x VAF</div>
        <div class='ex-box'><strong>Worked FP Example:</strong> Given `UFP = {r_fp['ufp']}`, `TDI = {r_fp['tdi']}`:<br>
          `VAF = 0.65 + 0.01({r_fp['tdi']}) =` <strong>`{r_fp['vaf']}`</strong> &rarr; `FP = {r_fp['ufp']} x {r_fp['vaf']} =` <strong>`{r_fp['fp']} FP`</strong>! (5 FP params: `EI, EO, EQ, ILF, EIF`).
        </div>
      </div>
      <p style='font-size:8.0pt;margin:2px 0'><strong>LOC vs FP:</strong> `LOC` is simple yet language-dependent and known only late; <strong>Function Point (Albrecht)</strong> sizes software independently of programming language right from SRS!</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>7.2 Halstead Science, Maintainability, Defect Density &amp; Reliability (MTTF/MTBF)</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>Metric Family</th><th>Exact Exam Formula &amp; Worked Result</th><th>Priority</th></tr>
        <tr><td><strong>Halstead Metrics</strong></td><td>`n=n1+n2`, `N=N1+N2`, `V=N*log2(n)`, `D=(n1/2)*(N2/n2)`, `E=D*V`<br><em>Ex:</em> `({10},{6},{40},{24})` &rarr; `n={r_hal['n']}, N={r_hal['N']}, V={r_hal['V']}, D={r_hal['D']}, E={r_hal['E']}`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Quality / Maint.</strong></td><td><strong>Defect Density</strong> = `Defects / KLOC` · <strong>Productivity</strong> = `FP / Effort(PM)` · <strong>MI</strong> tracks Halstead `V`, `V(G)` &amp; `LOC`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Reliability &amp; Availability</strong></td><td><strong>`MTBF = MTTF + MTTR`</strong> · <strong>`Availability = (MTTF / MTBF) x 100%`</strong><br><em>Ex:</em> `MTTF={980}h, MTTR={20}h` &rarr; `MTBF={int(r_rel['mtbf'])}h`, Avail=<strong>`{r_rel['avail']}%`</strong>!</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Common Mistakes &amp; Summary:</strong> Lower `n1, n2` uses DISTINCT operators/operands, whereas uppercase `N1, N2` sums TOTAL occurrences! Maintain `V(G) <= 10` per module for clean testability (`E-N+2P` NEVER ignores multiple disconnected components `P`!).</div>
    </div>"""
    jobs.append(("07. Software Metrics: Cyclomatic V(G), Function Point, Halstead & Reliability", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m07.pdf"),
        "module_label": "MODULE 07 · METRICS & COMPLEXITY", "pill": "V(G) · FP · HALSTEAD · MTBF",
        "ch_tag": "CH 07", "ch_prio": "MIMP",
        "doc_title": "07. Software Metrics, Cyclomatic Complexity & Reliability",
        "subtitle": "LOC, Function Points, McCabe V(G), Halstead Science, Defect Density, MTTF/MTTR/MTBF & Availability",
        "body_html": m7_html,
    }))

    # =========================================================================
    # MODULE 08: SOFTWARE PROJECT MANAGEMENT (PERT/CPM & EVM)
    # =========================================================================
    m8_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>8.1 PM Planning, WBS, Gantt Charts, PERT &amp; CPM Critical Path</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>PM Scheduling Tools:</strong> Start with <strong>Scope &amp; Work Breakdown Structure (WBS)</strong> (hierarchical task tree), map timelines via <strong>Gantt Bars</strong> (simple visual, weak dependency tracking), then compute exact slack &amp; bottlenecks using <strong>CPM (Deterministic)</strong> or <strong>PERT (Probabilistic 3-point times)</strong>!</div>
      {svg_pert_cpm_and_cmm()}
      <div class='grid2'>
        <div class='fml-box'>PERT Expected Time Te = (O + 4M + P) / 6 | StdDev = (P - O) / 6<br>CPM Total Slack/Float = LS - ES = LF - EF | Free Float = ES_next - EF</div>
        <div class='ex-box'><strong>Worked PERT Example (`O=2, M=5, P=14`):</strong><br>
          `Te = (2 + 4*5 + 14)/6 = 36/6 =` <strong>`{r_pert['te']} days`</strong> | `SD = (14-2)/6 =` <strong>`{r_pert['sd']} d`</strong> (`Var = {r_pert['var']}`).<br>
          On Critical Path, shortening project requires <em>Crashing</em> ONLY `Slack = 0` tasks!
        </div>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>8.2 Risk Management (RMMM) &amp; Earned Value Management (EVM)</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='grid2'>
        <ul class='pts' style='font-size:7.95pt'>
          <li><strong>Risk Management Lifecycle:</strong> (1) <strong>Identification</strong> (Project, Technical, Business risks), (2) <strong>Risk Projection (`Exposure RE = P_prob x Loss_Impact`)</strong>, (3) <strong>RMMM Plan</strong> (Mitigation proactive avoidance, Monitoring indicators, Contingency recovery), (4) Resource leveling.</li>
          <li><strong>Gantt vs PERT/CPM Trap:</strong> <em>CPM</em> finds deterministic time-cost tradeoffs; <em>PERT</em> handles uncertain R&amp;D tasks using `(O+4M+P)/6`!</li>
        </ul>
        <div class='ex-box'><strong>Earned Value Management (EVM):</strong> Tracks <strong>Planned Value (`PV`)</strong>, <strong>Earned Value (`EV`)</strong> &amp; <strong>Actual Cost (`AC`)</strong>.<br>
          `CV = EV - AC` | `SV = EV - PV` | `CPI = EV / AC` | `SPI = EV / PV`.<br>
          <em>Worked (`PV=40K, EV=32K, AC=40K`):</em> `CV = {r_evm['cv']}`, `SV = {r_evm['sv']}`, `CPI = {r_evm['cpi']}`, `SPI = {r_evm['spi']}` (`&lt; 1` means <strong>Over Budget &amp; Behind Schedule!</strong>).
        </div>
      </div>
    </div>"""
    jobs.append(("08. Software Project Management: WBS, Gantt, PERT/CPM, Risk & EVM", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m08.pdf"),
        "module_label": "MODULE 08 · PROJECT MANAGEMENT", "pill": "PERT · CPM · RISK · EVM",
        "ch_tag": "CH 08", "ch_prio": "MIMP",
        "doc_title": "08. Software Project Management, Scheduling & EVM",
        "subtitle": "WBS, Gantt, PERT Expected Time, CPM Critical Path & Slack, Risk RMMM & Earned Value Management",
        "body_html": m8_html,
    }))

    # =========================================================================
    # MODULE 09: SOFTWARE COST ESTIMATION & COCOMO
    # =========================================================================
    m9_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>9.1 Estimation Techniques (Expert, Delphi, LOC/FP) &amp; Basic COCOMO</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Cost Estimation Methods:</strong> Empirical estimation combines historical metrics (`LOC / FP`) with algorithmic models, whereas heuristic estimation uses <strong>Expert Judgement</strong> &amp; <strong>Wideband Delphi Technique</strong> (anonymous iterative multi-round consensus eliminating dominant personalities!).</div>
      <table>
        <tr><th>COCOMO Project Mode</th><th>a_b</th><th>b_b</th><th>c_b</th><th>d_b</th><th>Team &amp; Environment Profile</th><th>Priority</th></tr>
        <tr><td><strong>Organic (2–50 KLOC)</strong></td><td>`2.4`</td><td>`1.05`</td><td>`2.5`</td><td>`0.38`</td><td>Small, experienced team, flexible familiar app</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Semi-Detached (50–300 KLOC)</strong></td><td>`3.0`</td><td>`1.12`</td><td>`2.5`</td><td>`0.35`</td><td>Mixed skills &amp; moderate constraints (Compilers/DBs)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Embedded (&gt;300 KLOC / Tight)</strong></td><td>`3.6`</td><td>`1.20`</td><td>`2.5`</td><td>`0.32`</td><td>Strict real-time hardware/defense constraints</td><td>{pcluster()}</td></tr>
      </table>
      <div class='fml-box'>Effort E = a_b x (KLOC)^(b_b) [Person-Months] | Dev Time D = c_b x (E)^(d_b) [Months] | Avg Staff = E / D</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>9.2 Intermediate/Detailed COCOMO, COCOMO II &amp; Worked Numericals</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='grid2'>
        <div class='ex-box'><strong>Worked Organic Numerical (`{r_coco['kloc']} KLOC`):</strong><br>
          `E = 2.4 x (32)^1.05 =` <strong>`{r_coco['effort']} PM`</strong>!<br>
          `D = 2.5 x ({r_coco['effort']})^0.38 =` <strong>`{r_coco['time']} Months`</strong>!<br>
          `Avg Staffing = {r_coco['effort']} / {r_coco['time']} =` <strong>`{r_coco['staff']} persons`</strong> (`Productivity = 32 / E = {round(32/r_coco['effort'],3)} KLOC/PM`).
        </div>
        <div>
          <ul class='pts' style='font-size:7.95pt'>
            <li><strong>Intermediate &amp; Detailed COCOMO:</strong> Intermediate adjusts nominal effort by multiplying 15 cost drivers into <strong>EAF</strong> (`E = E_nom x EAF` using `a_i = 3.2 / 3.0 / 2.8`). Detailed applies phase-sensitive multipliers (`Plan, Design, Code, Test`).</li>
            <li><strong>COCOMO II:</strong> Handles modern Agile/OOP reuse (`Application Composition` via Object Points, `Early Design`, `Post-Architecture`: `E = A x (Size)^B` where `B` uses 5 Scale Factors!).</li>
          </ul>
        </div>
      </div>
      <div class='tip-box'><strong>Notice Exam Pattern &amp; Trap:</strong> Across ALL 3 Basic COCOMO modes, `c_b` is always <strong>`2.5`</strong>, while `a_b` increases (`2.4 -> 3.0 -> 3.6`) and `b_b` increases (`1.05 -> 1.12 -> 1.20`), meaning embedded effort explodes non-linearly with size!</div>
    </div>"""
    jobs.append(("09. Software Cost Estimation, Delphi, Basic/Intermediate COCOMO & COCOMO II", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m09.pdf"),
        "module_label": "MODULE 09 · COST ESTIMATION & COCOMO", "pill": "COCOMO · DELPHI · STAFFING",
        "ch_tag": "CH 09", "ch_prio": "MIMP",
        "doc_title": "09. Software Cost Estimation & COCOMO Models",
        "subtitle": "Delphi Technique, LOC/FP Sizing, Basic/Intermediate/Detailed COCOMO & COCOMO II",
        "body_html": m9_html,
    }))

    # =========================================================================
    # MODULE 10: SOFTWARE QUALITY ASSURANCE, ISO & CMM/CMMI
    # =========================================================================
    m10_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>10.1 SQA vs QC, Reviews (Walkthrough / Inspection / FTR) &amp; Quality Models</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>SQA vs QC:</strong> <strong>Quality Assurance (SQA)</strong> is <em>process-oriented &amp; proactive</em> (audits, standards ensuring defects aren't created); <strong>Quality Control (QC)</strong> is <em>product-oriented &amp; reactive</em> (testing &amp; inspection finding bugs in finished artifacts).</div>
      <div class='grid2'>
        <table style='font-size:7.35pt'>
          <tr><th>Review / Audit</th><th>Key Mechanism &amp; Rigor</th></tr>
          <tr><td><strong>Walkthrough</strong></td><td>Informal author-led presentation &amp; Q&amp;A</td></tr>
          <tr><td><strong>Inspection (Fagan)</strong></td><td>Formal moderator-led peer check + checklist metrics</td></tr>
          <tr><td><strong>FTR &amp; Audits</strong></td><td>Formal Technical Review gate / Independent compliance check</td></tr>
        </table>
        <table style='font-size:7.35pt'>
          <tr><th>Quality Model / Std</th><th>Core Quality Attributes</th></tr>
          <tr><td><strong>McCall (1977)</strong></td><td>11 factors: <em>Operation, Revision, Transition</em></td></tr>
          <tr><td><strong>Boehm (1978)</strong></td><td>Hierarchical utility tree (As-is, Maintainability, Portability)</td></tr>
          <tr><td><strong>ISO/IEC 25010</strong></td><td>Replaces ISO 9126: <strong>8 characteristics</strong> (+Security, Compat.)</td></tr>
        </table>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>10.2 ISO 9001 vs SEI CMM / CMMI 5 Maturity Levels &amp; Maintainability</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>Level</th><th>SEI CMM Level Name {pb('PYQ')}</th><th>CMMI Staged Focus &amp; Key Process Area (KPA)</th><th>Priority</th></tr>
        <tr><td><strong>Level 1</strong></td><td><strong>Initial (Ad-Hoc)</strong></td><td>Chaotic, unpredictable success relies on individual heroics</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Level 2</strong></td><td><strong>Repeatable / Managed</strong></td><td>Basic project tracking (cost, schedule, requirements mgmt) repeated</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Level 3</strong></td><td><strong>Defined</strong></td><td>Organization-wide documented, standardized &amp; integrated processes</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Level 4</strong></td><td><strong>Quantitatively Managed</strong></td><td>Statistical process control &amp; quantitative quality metrics</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Level 5</strong></td><td><strong>Optimizing</strong></td><td>Continuous process improvement &amp; proactive defect prevention!</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>ISO 9001 vs CMM &amp; Summary:</strong> <strong>ISO 9001</strong> is binary (certified Pass/Fail for quality systems, mainly 9000-3/9001 for software), whereas <strong>CMM/CMMI</strong> gives 5 progressive maturity rungs (<em>Staged</em> = Levels 1–5; <em>Continuous</em> = Capability Levels 0–3 per area). Software Reliability = probability of failure-free execution over time!</div>
    </div>"""
    jobs.append(("10. Software Quality Assurance, Reviews, ISO & SEI CMM Levels 1–5", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m10.pdf"),
        "module_label": "MODULE 10 · QUALITY, ISO & CMM", "pill": "HIGH PYQ · CMM 1–5",
        "ch_tag": "CH 10", "ch_prio": "MIMP",
        "doc_title": "10. Software Quality Assurance, Models, ISO & CMM/CMMI",
        "subtitle": "SQA vs QC, Walkthrough/Inspection/FTR, McCall/Boehm/ISO 25010, ISO 9001 & SEI CMM 1–5",
        "body_html": m10_html,
    }))

    # =========================================================================
    # MODULE 11: SOFTWARE MAINTENANCE & CONFIGURATION MANAGEMENT (SCM)
    # =========================================================================
    m11_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>11.1 Four Maintenance Categories, Reengineering &amp; Software Evolution</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Software Maintenance (Post-Delivery):</strong> Consumes <strong>60–80%</strong> of total SDLC expenditure! Per Swanson &amp; IEEE 1219, maintenance breaks into 4 distinct types tested directly in BPSC TRE CS exams:</div>
      <table>
        <tr><th>Maintenance Type</th><th>Trigger &amp; Objective</th><th>Real-Life Example</th><th>Priority</th></tr>
        <tr><td><strong>Corrective (~20%)</strong></td><td>Fix residual bugs discovered post-release</td><td>Patching null-pointer crash in billing checkout</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Adaptive (~25%)</strong></td><td>Adapt to changed environment/OS/API/laws</td><td>Updating desktop app for Windows 11 / new GST tax slab</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Perfective (~50%)</strong></td><td>Add new user features &amp; boost performance</td><td>Adding dark mode + faster SQL index search</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Preventive (~5%)</strong></td><td>Refactor future failure risks in legacy code</td><td>Removing dead code &amp; reducing McCabe `V(G)`</td><td>{pcluster()}</td></tr>
      </table>
      <p style='font-size:8.0pt;margin:2.5px 0'><strong>Engineering Paths &amp; Lehman's Laws:</strong> <strong>Forward Eng</strong> (`SRS -> Design -> Code`), <strong>Reverse Eng</strong> (`Legacy Code -> Design/Docs` without changing behavior), <strong>Reengineering</strong> (`Reverse Eng + Restructure + Forward Eng` to revitalize Legacy Systems). Lehman proved E-type software grows complex over releases unless continuously refactored!</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>11.2 Software Configuration Management (SCM), Baselines &amp; Git Basics</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='grid2'>
        <ul class='pts' style='font-size:7.95pt'>
          <li><strong>4 SCM Pillars:</strong> (1) <strong>Configuration Identification</strong> (name `CI` versions), (2) <strong>Version &amp; Change Control</strong> (`CCB` Change Control Board approves ECOs), (3) <strong>Configuration Status Accounting &amp; Auditing</strong> (verify build matches specs), (4) <strong>Release Management</strong> (`Maj.Min.Patch` SemVer).</li>
          <li><strong>Baseline:</strong> Formally reviewed &amp; locked snapshot (e.g., frozen `v1.0` SRS/Build) modifiable ONLY via formal change control!</li>
        </ul>
        <div class='ex-box'><strong>Distributed VCS (Git Fundamentals):</strong> Tracks DAG commit history without central server dependency.<br>
          `git init / clone` &rarr; Working Tree &rarr; `git add` (Staging) &rarr; `git commit` (Local snapshot) &rarr; `git branch / merge` &rarr; `git push / pull`!
        </div>
      </div>
      <div class='tip-box'><strong>Exam Short Tricks:</strong> Reverse Engineering does NOT modify runtime behavior — ONLY <strong>Reengineering</strong> transforms &amp; modernizes the system! <strong>Perfective maintenance takes the LARGEST (~50%) share</strong>, not bug fixing!</div>
    </div>"""
    jobs.append(("11. Software Maintenance Types, Reengineering & Configuration Mgmt", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m11.pdf"),
        "module_label": "MODULE 11 · MAINTENANCE & SCM", "pill": "4 MAINT TYPES · GIT · SCM",
        "ch_tag": "CH 11", "ch_prio": "MIMP",
        "doc_title": "11. Software Maintenance, Evolution & Configuration Management",
        "subtitle": "Corrective/Adaptive/Perfective/Preventive Maintenance, Reverse & Reengineering, Baselines & Git",
        "body_html": m11_html,
    }))

    # =========================================================================
    # MODULE 12: AGILE, SCRUM, XP, KANBAN & DEVOPS CI/CD
    # =========================================================================
    m12_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>12.1 Agile Manifesto, Scrum Framework, User Stories, Kanban &amp; XP</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Agile Manifesto (2001 · 4 Values, 12 Principles):</strong> Values <em>Individuals &amp; interactions</em> over processes/tools · <em>Working software</em> over comprehensive docs · <em>Customer collaboration</em> over contract negotiation · <em>Responding to change</em> over following a plan.</div>
      {svg_scrum_and_devops()}
      <div class='grid2'>
        <ul class='pts' style='font-size:7.9pt'>
          <li><strong>Scrum Roles (3):</strong> <strong>Product Owner</strong> (ROI &amp; Product Backlog), <strong>Scrum Master</strong> (facilitator removing blockers), <strong>Dev Team</strong> (cross-functional builders). <strong>Artifacts (3):</strong> Product Backlog, Sprint Backlog, Increment (`DoD`).</li>
          <li><strong>Scrum Events (5):</strong> 1–4 wk Sprint, Sprint Planning, <strong>15-min Daily Scrum</strong>, Sprint Review (inspect product), Sprint Retrospective (improve process). <strong>User Story:</strong> <em>"As a [role], I want [goal], so that [value]"</em> (`INVEST`).</li>
        </ul>
        <ul class='pts' style='font-size:7.9pt'>
          <li><strong>Kanban:</strong> Continuous flow board (`To Do | Doing | Done`) strictly enforcing <strong>WIP Limits</strong> (`no fixed Sprints!`).</li>
          <li><strong>Extreme Programming (XP):</strong> Engineering excellence via <strong>TDD</strong> (Red-Green-Refactor test-first), <strong>Pair Programming</strong>, Continuous Refactoring, Short Releases &amp; Collective Ownership.</li>
          <li><strong>DevOps &amp; CI/CD:</strong> Unifies Dev + Ops via automated Git CI builds, automated tests, Docker/Kubernetes &amp; Continuous Deployment (CD)!</li>
        </ul>
      </div>
      <table>
        <tr><th>Parameter</th><th>Traditional Waterfall</th><th>Agile Scrum / DevOps CI/CD</th><th>Priority</th></tr>
        <tr><td><strong>Delivery &amp; Change</strong></td><td>Single monolithic end delivery; costly scope change</td><td>Frequent incremental releases; welcomes late pivots</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Testing &amp; Ops</strong></td><td>Siloed QA phase at end; manual ops handoff</td><td>Continuous automated TDD + CI/CD deployment pipeline</td><td>{pcluster()}</td></tr>
      </table>
    </div>"""
    jobs.append(("12. Agile Software Development, Scrum, Kanban, XP & DevOps CI/CD", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_m12.pdf"),
        "module_label": "MODULE 12 · AGILE & DEVOPS", "pill": "SCRUM · XP · CI/CD · MIMP",
        "ch_tag": "CH 12", "ch_prio": "MIMP",
        "doc_title": "12. Agile, Scrum, Extreme Programming & DevOps CI/CD",
        "subtitle": "Agile Manifesto, Scrum Roles/Events/Artifacts, Kanban, TDD, Pair Programming & CI/CD Pipelines",
        "body_html": m12_html,
    }))

    return jobs
