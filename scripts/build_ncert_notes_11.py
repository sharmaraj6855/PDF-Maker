"""
Build: f:\\PDF Maker\\BPSC TRE 4.0\\NCERT\\NCERT_11th.pdf
Complete NCERT Class 11 Computer Science Notes (kecs101-kecs111, BSEB aligned).
Simple English, highlighted key terms (.kw), daily-life examples (.ex-box),
MIMP / IMP markings, SVG diagrams, clickable Page-1 TOC, Cambria typography,
and Rajkumar Sharma footer.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncert_pdf_engine import codeblk, kw, pb, render_notes_pdf
from ncert_svgs import (
    svg_11_computer_block,
    svg_11_flowchart_symbols,
    svg_11_logic_gates,
)


def build_class11_notes() -> None:
    chapters = [
        # ---------------- CH 01 ----------------
        {
            "cid": 1,
            "title": "Computer System",
            "ncert_code": "NCERT XI Ch 1 (kecs101)",
            "subtitle": "Block Diagram, CPU, Memory Units, Microprocessors, Software & Boolean Logic",
            "summary_topics": "IPO Cycle, ALU/CU, Primary/Cache/Secondary, Microprocessors, OS, Logic Gates",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "1.1 Basic Computer Organization & Components",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>A {kw('Computer System')} is an electronic machine made of hardware and software that takes raw {kw('data')} as input, processes it cleanly, and gives meaningful {kw('information')} as output ({kw('IPO Cycle')}: Input &rarr; Process &rarr; Output).</div>"
                        "<ul class='pts'>"
                        f"<li><b>Input Devices:</b> Convert human-readable data into binary signals understood by the computer (e.g., Keyboard, Mouse, Scanner, MICR, Touch Screen, Braille Keyboard).</li>"
                        f"<li><b>Output Devices:</b> Convert processed binary signals back into human-readable form (e.g., Monitor, Inkjet/Laser/3D Printer, Speaker, Braille Display).</li>"
                        f"<li><b>{kw('CPU (Central Processing Unit)')}:</b> Known as the brain of the computer. Inside one IC chip ({kw('Microprocessor')}), it has two main wings: {kw('ALU')} (performs arithmetic +, -, &times;, / and logic &lt;, &gt;, = comparisons) and {kw('CU (Control Unit)')} (directs instruction flow and timing signals).</li>"
                        f"<li><b>{kw('Registers')}:</b> Tiny, fastest ultra-high-speed memory locations built directly inside the CPU to hold active instructions and intermediate values.</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Think of a restaurant kitchen: the <b>Order Counter</b> is Input, the <b>Chef</b> is ALU doing cooking calculations, the <b>Head Manager</b> is Control Unit coordinating everyone, the small plate near the stove is <b>Register</b>, and the finished dish served to your table is <b>Output</b>.</div>"
                    ),
                    "svg": svg_11_computer_block(),
                },
                {
                    "name": "1.2 Evolution of Computers & Microprocessors",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Milestones:</b> {kw('Abacus')} (oldest mechanical aid) &rarr; {kw('Pascaline')} (Blaise Pascal, 1642) &rarr; {kw('Analytical Engine')} (Charles Babbage, 1834 — basis of modern stored-program computer) &rarr; {kw('EDVAC / ENIAC')} (1945, John von Neumann architecture).</li>"
                        f"<li><b>Transistor &amp; IC Era:</b> Vacuum Tubes (1st Gen) &rarr; Transistors (2nd Gen, 1947 Bell Labs) &rarr; {kw('ICs (Integrated Circuits)')} (3rd Gen) &rarr; {kw('VLSI / Microprocessors')} like Intel 4004 in 1971 (4th Gen) &rarr; {kw('SLSI / AI')} (5th Gen).</li>"
                        f"<li><b>Microprocessor Specs:</b> {kw('Word Size')} (max bits processed in one go, e.g., 64-bit), {kw('Clock Speed')} (cycles/sec in GHz), {kw('Core Count')} (Dual/Quad/Octa-core CPU units), and {kw('Memory Size')}.</li>"
                        f"<li><b>{kw('Microcontroller')}:</b> CPU + RAM + ROM + I/O packed on one chip for dedicated appliances (washing machine, microwave, drone).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "1.3 Computer Memory, Hierarchy & Storage Units",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>Memory stores data as binary digits ({kw('0 and 1')}). Every group of 4 bits is a {kw('Nibble')}, and 8 bits form 1 {kw('Byte')}.</div>"
                        "<table>"
                        "<tr><th>Unit</th><th>Exact Relation</th><th>Unit</th><th>Exact Relation</th><th>Key Exam Fact</th></tr>"
                        "<tr><td><b>Bit / Nibble</b></td><td>0 or 1 / 4 Bits</td><td><b>Kilobyte (KB)</b></td><td>1024 Bytes (2<sup>10</sup> B)</td><td>Smallest addressable = 1 Byte</td></tr>"
                        "<tr><td><b>Megabyte (MB)</b></td><td>1024 KB (2<sup>20</sup> B)</td><td><b>Gigabyte (GB)</b></td><td>1024 MB (2<sup>30</sup> B)</td><td>Standard RAM &amp; Phone capacity</td></tr>"
                        "<tr><td><b>Terabyte (TB)</b></td><td>1024 GB (2<sup>40</sup> B)</td><td><b>Petabyte (PB)</b></td><td>1024 TB (2<sup>50</sup> B)</td><td>Cloud &amp; Data Centers</td></tr>"
                        "<tr><td><b>Exabyte (EB)</b></td><td>1024 PB (2<sup>60</sup> B)</td><td><b>Zettabyte / Yottabyte</b></td><td>1024 EB / 1024 ZB</td><td>Global Internet data scale</td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Primary Memory')}:</b> {kw('RAM')} (volatile, fast read/write temporary workspace) &amp; {kw('ROM')} (non-volatile, permanently stores startup BIOS/bootloader).</li>"
                        f"<li><b>{kw('Cache Memory')}:</b> High-speed SRAM sitting between CPU and RAM holding frequently used instructions to slash CPU wait time.</li>"
                        f"<li><b>{kw('Secondary Storage')}:</b> Permanent, non-volatile, cheaper, high-capacity storage (HDD, SSD, Pen Drive, DVD, Memory Card).</li>"
                        f"<li><b>{kw('System Bus')}:</b> Three physical wire groups connecting CPU &amp; RAM: {kw('Data Bus')} (bidirectional data), {kw('Address Bus')} (unidirectional location pointer), {kw('Control Bus')} (timing signals).</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Your <b>pocket notebook</b> is Cache, your <b>study desk</b> (cleared each night) is RAM, and your locked <b>bookshelf</b> (kept for years) is the Hard Disk / SSD.</div>"
                    ),
                },
                {
                    "name": "1.4 Data Capturing, Storage, Retrieval & Software",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Data vs Information:</b> {kw('Data')} is raw unorganized facts (e.g., 85, 92, 78); {kw('Information')} is processed, meaningful output (e.g., Average = 85%). Data types: {kw('Structured')} (SQL tables), {kw('Unstructured')} (photos, tweets, PDFs), {kw('Semi-structured')} (JSON, XML, CSV).</li>"
                        f"<li><b>{kw('System Software')}:</b> Manages hardware directly: {kw('Operating System (OS)')} (Windows, Linux, Android — process, memory, file &amp; device manager), {kw('System Utilities')} (Antivirus, Disk Defragmenter), and {kw('Device Drivers')} (printer/mouse translators).</li>"
                        f"<li><b>{kw('Programming Tools')}:</b> {kw('Assembler')} (Assembly &rarr; Machine code), {kw('Compiler')} (translates entire HLL program at once to machine code, e.g., C/C++), {kw('Interpreter')} (translates and executes line-by-line, e.g., Python).</li>"
                        f"<li><b>{kw('Application Software')}:</b> {kw('General Purpose')} (LibreOffice Writer, Chrome, GIMP) vs {kw('Customised Software')} (school fee portal, hospital ERP) and {kw('FOSS vs Proprietary')} software.</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "1.5 BSEB Core Bridge: Boolean Logic, Gates & De Morgan's Laws",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>{kw('Boolean Logic')} (George Boole) deals with binary truth values ({kw('0 / False')} and {kw('1 / True')}) used by CPU circuits.</div>"
                        "<ul class='pts'>"
                        "<li><b>Basic Gates:</b> " + kw("AND (A·B)") + " = 1 only when all inputs are 1; " + kw("OR (A+B)") + " = 1 if any input is 1; " + kw("NOT (A')") + " inverts the input.</li>"
                        f"<li><b>{kw('Universal Gates (NAND & NOR)')}:</b> Any Boolean circuit (AND, OR, NOT) can be built using ONLY NAND gates or ONLY NOR gates!</li>"
                        f"<li><b>{kw('XOR (A⊕B)')}:</b> Outputs 1 when inputs are different (`A'B + AB'`). Essential for binary adders and parity checks.</li>"
                        "<li><b>" + kw("De Morgan's Laws") + ":</b> (1) <code>(A + B)' = A' · B'</code> (NOR = Bubbled AND) &nbsp;|&nbsp; (2) <code>(A · B)' = A' + B'</code> (NAND = Bubbled OR).</li>"
                        "</ul>"
                    ),
                    "svg": svg_11_logic_gates(),
                },
            ],
        },
        # ---------------- CH 02 ----------------
        {
            "cid": 2,
            "title": "Encoding Schemes and Number System",
            "ncert_code": "NCERT XI Ch 2 (kecs102)",
            "subtitle": "ASCII, ISCII, Unicode, Decimal/Binary/Octal/Hex Conversions & Fractions",
            "summary_topics": "ASCII/ISCII/Unicode (UTF-8/32), Base 2/8/10/16, Octal-Hex Shortcuts",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "2.1 Text Encoding Schemes: ASCII, ISCII & Unicode",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>Humans type letters like 'A' or 'क', but computers store only numbers. {kw('Encoding')} maps every keyboard character to a unique binary code.</div>"
                        "<table>"
                        "<tr><th>Scheme</th><th>Bits Used</th><th>Total Characters</th><th>Scope &amp; Key Exam Details</th></tr>"
                        "<tr><td><b>ASCII</b></td><td>7-bit (128 chars)</td><td>128 (0–127)</td><td>English letters/digits: <code>'0'=48</code>, <code>'A'=65</code>, <code>'a'=97</code>, <code>Space=32</code></td></tr>"
                        "<tr><td><b>ISCII</b></td><td>8-bit (1991, BIS)</td><td>256 (0–255)</td><td>Keeps 7-bit ASCII (0–127) + adds 128 Indian script symbols (Hindi, Tamil, etc.)</td></tr>"
                        "<tr><td><b>Unicode</b></td><td>8 / 16 / 32-bit</td><td>Over 1.4 Lakh+</td><td>Universal global standard: {kw('UTF-8')}, UTF-16, UTF-32 covers every language &amp; emoji</td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Think of secret roll numbers in a class register: instead of writing names aloud, everyone knows roll no. 65 means 'A' and roll no. 97 means 'a'.</div>"
                    ),
                },
                {
                    "name": "2.2 Four Positional Number Systems",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Decimal (Base 10)')}:</b> Digits `0–9` (daily human math).</li>"
                        f"<li><b>{kw('Binary (Base 2)')}:</b> Digits `0, 1` (CPU voltage OFF/ON states).</li>"
                        f"<li><b>{kw('Octal (Base 8)')}:</b> Digits `0–7` (each octal digit = exact <b>3 binary bits</b>).</li>"
                        f"<li><b>{kw('Hexadecimal (Base 16)')}:</b> Symbols `0–9` and `A(10), B(11), C(12), D(13), E(14), F(15)` (each hex digit = exact <b>4 binary bits</b>; used for MAC addresses, RAM addresses, RGB `#FF5733`).</li>"
                        "</ul>"
                        "<table>"
                        "<tr><th>Decimal</th><th>Binary (4-bit)</th><th>Octal</th><th>Hex</th><th>Decimal</th><th>Binary (4-bit)</th><th>Octal</th><th>Hex</th></tr>"
                        "<tr><td>0</td><td>0000</td><td>0</td><td>0</td><td>10</td><td>1010</td><td>12</td><td>A</td></tr>"
                        "<tr><td>5</td><td>0101</td><td>5</td><td>5</td><td>12</td><td>1100</td><td>14</td><td>C</td></tr>"
                        "<tr><td>7</td><td>0111</td><td>7</td><td>7</td><td>15</td><td>1111</td><td>17</td><td>F</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "2.3 Step-by-Step Conversions (Integers & Fractions)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Decimal &rarr; Base b (Integer):</b> Repeatedly divide integer by `b`, collect remainders <b>bottom-to-top</b>. Example: `(65)<sub>10</sub> = (1000001)<sub>2</sub> = (101)<sub>8</sub> = (41)<sub>16</sub>`.</li>"
                        f"<li><b>Decimal &rarr; Base b (Fraction):</b> Repeatedly multiply fractional part by `b`, collect integer carries <b>top-to-bottom</b>. Example: `(0.625)<sub>10</sub>`: 0.625&times;2=<b>1</b>.25, 0.25&times;2=<b>0</b>.5, 0.5&times;2=<b>1</b>.0 &rarr; `(0.101)<sub>2</sub>`.</li>"
                        f"<li><b>Base b &rarr; Decimal:</b> Multiply each digit by positional weight `b<sup>k</sup>` and sum: `(1011.1)<sub>2</sub> = 8 + 0 + 2 + 1 + 0.5 = (11.5)<sub>10</sub>`.</li>"
                        f"<li><b>{kw('Binary ↔ Octal / Hex Shortcut')}:</b> Group binary bits right-to-left in <b>3s for Octal</b> (pad left zeros) and in <b>4s for Hex</b>! Convert Octal &harr; Hex via Binary bridge.</li>"
                        "</ul>"
                        "<div class='tip-box'><b>MIMP Exam Shortcut:</b> To convert `(10101100)<sub>2</sub>` to Hex, split into 4-bit groups: `1010` (= 10 = <b>A</b>) and `1100` (= 12 = <b>C</b>) &rarr; `(AC)<sub>16</sub>`!</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 03 ----------------
        {
            "cid": 3,
            "title": "Emerging Trends",
            "ncert_code": "NCERT XI Ch 3 (kecs103)",
            "subtitle": "AI, ML, NLP, Immersive AR/VR, Robotics, Big Data, IoT, Cloud, Grid & Blockchain",
            "summary_topics": "AI/ML/NLP, VR vs AR, Robotics, Big Data 5Vs, IoT/WoT, Cloud IaaS/PaaS/SaaS, Blockchain",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "3.1 Artificial Intelligence (AI), Machine Learning & NLP",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Artificial Intelligence (AI)')}:</b> Simulates human intelligence in machines using a {kw('Knowledge Base')} (facts + rules) to reason, decide, and solve problems (Siri, Alexa, Google Maps traffic).</li>"
                        f"<li><b>{kw('Machine Learning (ML)')}:</b> A subsystem of AI where algorithms learn patterns automatically from training data without explicit rules for every case.</li>"
                        f"<li><b>{kw('Natural Language Processing (NLP)')}:</b> Enables computers to understand, translate, and speak human languages (Predictive typing, Spell check, Google Translate, Speech-to-Text).</li>"
                        f"<li><b>{kw('Immersive Experiences')}:</b> {kw('VR (Virtual Reality)')} puts you inside a 100% computer-generated 3D world using headsets; {kw('AR (Augmented Reality)')} overlays digital visuals onto the real physical camera view (e.g., Snapchat filters, Pok&eacute;mon Go, IKEA furniture preview).</li>"
                        f"<li><b>{kw('Robotics')}:</b> Programmable mechanical/sensor machines assisting humans in surgery, Mars rovers ({kw('Drone / Wheeled / Legged')}), and factory assembly.</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "3.2 Big Data Characteristics (The 5 Vs)",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>{kw('Big Data')} refers to massive, fast-moving datasets that traditional database software cannot store or process efficiently.</div>"
                        "<table>"
                        "<tr><th>5 V Characteristic</th><th>Simple Meaning</th><th>Daily-Life Example</th></tr>"
                        "<tr><td><b>1. Volume</b></td><td>Enormous size (Terabytes to Zettabytes)</td><td>Millions of Instagram reels &amp; UPI logs uploaded daily</td></tr>"
                        "<tr><td><b>2. Velocity</b></td><td>High speed of data creation &amp; streaming</td><td>Live cricket scorecards &amp; stock market ticks</td></tr>"
                        "<tr><td><b>3. Variety</b></td><td>Structured, Semi-structured &amp; Unstructured</td><td>Excel sheets + JSON + Photos + Voice notes</td></tr>"
                        "<tr><td><b>4. Veracity</b></td><td>Trustworthiness, noise &amp; accuracy of data</td><td>Filtering fake spam reviews vs verified buyers</td></tr>"
                        "<tr><td><b>5. Value</b></td><td>Hidden business insights &amp; usefulness</td><td>Predicting monsoon crop yield or movie hits</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "3.3 Internet of Things (IoT), WoT & Smart Cities",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('IoT (Internet of Things)')}:</b> Network of everyday physical devices having embedded microcontrollers, {kw('sensors')}, and internet connectivity communicating without manual human typing (Smart AC, Fitbit, Smart streetlights).</li>"
                        f"<li><b>{kw('Web of Things (WoT)')}:</b> Uses open Web standards (HTTP/JSON) so diverse IoT gadgets from different brands work through one unified web app instead of 10 separate apps.</li>"
                        f"<li><b>{kw('Sensors vs Actuators')}:</b> Sensors measure environment (temperature, motion); Actuators take physical action (turn ON fan motor, lock door).</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> A smart soil sensor in a Bihar farm detects dry soil and automatically sends a signal over the internet to start the solar water pump (actuator).</div>"
                    ),
                },
                {
                    "name": "3.4 Cloud Computing, Grid Computing & Blockchain",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Cloud Service Model</th><th>Full Form &amp; What User Gets</th><th>Exam Examples</th></tr>"
                        "<tr><td><b>IaaS</b></td><td><b>Infrastructure as a Service</b> (Virtual Servers, Storage, Network)</td><td>AWS EC2, Google Compute Engine</td></tr>"
                        "<tr><td><b>PaaS</b></td><td><b>Platform as a Service</b> (Ready OS + Runtime to deploy code)</td><td>Google App Engine, Heroku, Render</td></tr>"
                        "<tr><td><b>SaaS</b></td><td><b>Software as a Service</b> (Ready end-user apps in browser)</td><td>Gmail, Google Docs, MS Office 365</td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Grid Computing')}:</b> Links geographically dispersed computers into one temporary virtual supercomputer to solve huge scientific jobs (unlike Cloud, which is on-demand commercial utility).</li>"
                        f"<li><b>{kw('Blockchain')}:</b> A shared, decentralized, tamper-proof ledger of chained data {kw('blocks')} where every participant keeps a copy — altering one block invalidates the chain (used in land records, voting, cryptocurrencies).</li>"
                        "</ul>"
                    ),
                },
            ],
        },
        # ---------------- CH 04 ----------------
        {
            "cid": 4,
            "title": "Introduction to Problem Solving",
            "ncert_code": "NCERT XI Ch 4 (kecs104)",
            "subtitle": "4-Step Problem Solving, Algorithms, Flowcharts, Pseudocode & Dry Run",
            "summary_topics": "Analyze-Design-Code-Test, Flowchart Shapes, Pseudocode Keywords, Verification",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "4.1 Four Steps for Problem Solving & Decomposition",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>1. Analysing the Problem:</b> Clearly identify given inputs, desired outputs, constraints, and processing steps before touching code.</li>"
                        f"<li><b>2. Developing an {kw('Algorithm')}:</b> Write a finite, clear, unambiguous step-by-step plan in plain sequence before coding.</li>"
                        f"<li><b>3. Coding:</b> Convert the algorithm into syntax of a chosen programming language (e.g., Python).</li>"
                        f"<li><b>4. Testing and {kw('Debugging')}:</b> Run test inputs (valid, boundary, invalid) and fix syntax, runtime, and logical errors.</li>"
                        f"<li><b>{kw('Decomposition')}:</b> Breaking a large complex problem (like building a Railway Reservation System) into small independent modules (Login, Seat Search, Payment, Ticket PDF).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "4.2 Algorithms, Flowcharts & Pseudocode",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Characteristics of a Good Algorithm:</b> Must have {kw('Precision')} (exact steps), {kw('Uniqueness')} (deterministic next step), {kw('Finiteness')} (must stop after finite steps), Input, and Output.</li>"
                        f"<li><b>{kw('Flowchart')}:</b> Visual diagram using standardized shapes showing step-by-step control flow (Start/Stop = Rounded Rectangle/Oval, I/O = Parallelogram, Process = Rectangle, Decision = Diamond).</li>"
                        f"<li><b>{kw('Pseudocode')}:</b> Non-formal human-readable outline using keywords like <code>INPUT</code>, <code>PRINT</code>, <code>COMPUTE</code>, <code>IF-ELSE</code>, <code>WHILE</code> — zero strict compiler syntax needed!</li>"
                        f"<li><b>{kw('Dry Run / Tracing')}:</b> Manually walking through code or flowchart on paper using a trace table before running it on a computer to catch off-by-one bugs.</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Writing a recipe in your notebook is <b>Pseudocode</b>, a wall poster showing steps with arrows &amp; yes/no checks is a <b>Flowchart</b>, and actually cooking it in the kitchen is <b>Coding/Execution</b>.</div>"
                    ),
                    "svg": svg_11_flowchart_symbols(),
                },
            ],
        },
        # ---------------- CH 05 ----------------
        {
            "cid": 5,
            "title": "Getting Started with Python",
            "ncert_code": "NCERT XI Ch 5 (kecs105)",
            "subtitle": "Interactive vs Script Mode, Tokens, Mutable/Immutable Types, Operators & I/O",
            "summary_topics": "Tokens, id(), Mutable vs Immutable, Operators & Precedence, Type Conversion, Errors",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "5.1 Python Features, Execution Modes & Character Set",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li>Created by {kw('Guido van Rossum')} (1991). Python is high-level, {kw('interpreted')}, {kw('case-sensitive')}, dynamically typed, and open-source.</li>"
                        f"<li><b>Two Modes:</b> {kw('Interactive Mode')} (`>>>` prompt executes one line immediately; does not save program) vs {kw('Script Mode')} (save instructions in `.py` file and execute full program repeatedly).</li>"
                        f"<li><b>{kw('Indentation')}:</b> Python uses consistent leading spaces (usually 4 spaces) instead of `{{ }}` braces to define code blocks!</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "5.2 Python Tokens, Keywords, Identifiers & Variables",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>A {kw('Token')} is the smallest individual meaningful unit in a Python program: <b>Keywords</b>, <b>Identifiers</b>, <b>Literals</b>, <b>Operators</b>, and <b>Punctuators</b>.</div>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Keywords')}:</b> Reserved words with special meaning (`False`, `None`, `True`, `and`, `def`, `elif`, `for`, `import`, etc. — remember `True`, `False`, `None` start with UPPERCASE!).</li>"
                        f"<li><b>{kw('Identifier Rules')}:</b> Can contain `A–Z`, `a–z`, `0–9`, and underscore `_`; <b>cannot start with a digit</b>, cannot contain spaces/`$`/`@`, and cannot be a keyword.</li>"
                        f"<li><b>{kw('L-value vs R-value')}:</b> In `x = 10`, `x` is a variable label holding object reference (`id(x)` shows memory address).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "5.3 Data Types: Mutable vs Immutable (MIMP Distinction)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Category</th><th>Data Types</th><th>Changeable In-Place?</th><th>Key NCERT Exam Rule</th></tr>"
                        "<tr><td><b>Immutable</b></td><td><code>int</code>, <code>float</code>, <code>complex</code>, <code>bool</code>, <code>str</code>, <code>tuple</code></td><td><b>NO</b> (Cannot alter in-place)</td><td>Re-assigning creates a new object with new <code>id()</code></td></tr>"
                        "<tr><td><b>Mutable</b></td><td><code>list</code>, <code>dict</code>, <code>set</code></td><td><b>YES</b> (Modifiable in-place)</td><td>Changing item keeps the exact same <code>id()</code></td></tr>"
                        "<tr><td><b>Special</b></td><td><code>NoneType</code> (<code>None</code>)</td><td>Signifies absence of value</td><td>Different from <code>0</code>, <code>False</code>, or <code>\"\"</code></td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> A printed textbook page is <b>Immutable</b> (you must print a fresh edition to change text); a whiteboard is <b>Mutable</b> (you erase and update it in the same spot).</div>"
                    ),
                },
                {
                    "name": "5.4 Operators, Precedence, Type Conversion & Debugging",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Arithmetic:</b> `/` always returns `float` (`6/2 -> 3.0`), `//` is {kw('floor division')} (`7//2 -> 3`, `-7//2 -> -4`), `%` remainder, `**` exponent (<b>Right-to-Left</b> associativity: `2**3**2 = 2**9 = 512`).</li>"
                        f"<li><b>Identity vs Equality:</b> {kw('==')} compares <b>values</b>; {kw('is')} compares <b>memory address (`id()`)</b>.</li>"
                        f"<li><b>Operator Precedence (High &rarr; Low):</b> `()` &rarr; `**` &rarr; Unary `+,-,~` &rarr; `*, /, //, %` &rarr; `+,-` &rarr; Relational `<,>,==,!=` &rarr; `not` &rarr; `and` &rarr; `or`.</li>"
                        f"<li><b>{kw('Type Conversion')}:</b> {kw('Implicit')} (Coercion: `5 + 2.5 -> 7.5`) vs {kw('Explicit')} (Typecasting: `int(input())`, `float()`, `str()`). Remember `input()` ALWAYS returns a `str`!</li>"
                        f"<li><b>Three Errors:</b> {kw('Syntax Error')} (violates grammar), {kw('Logical Error')} (runs with wrong output), {kw('Runtime Error')} (crashes mid-run, e.g., divide by zero).</li>"
                        "</ul>"
                        + codeblk("print(7 // 2, -7 // 2, 2 ** 3 ** 2)\nx = int(input('Enter marks: ')) # explicit cast", "3 -4 512")
                    ),
                },
            ],
        },
        # ---------------- CH 06 ----------------
        {
            "cid": 6,
            "title": "Flow of Control",
            "ncert_code": "NCERT XI Ch 6 (kecs106)",
            "subtitle": "Sequence, Selection (if-elif-else), Iteration (for/while), range(), break & continue",
            "summary_topics": "if/elif/else, range(start,stop,step), for/while, loop else, break/continue, nested loops",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "6.1 Selection Statements (if, if-else, if-elif-else)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li>Python programs execute statements in three orders: {kw('Sequence')}, {kw('Selection')}, and {kw('Repetition (Iteration)')}.</li>"
                        f"<li><b>Indentation Block:</b> Statements indented equally after `:` belong to that block.</li>"
                        f"<li><b>{kw('if-elif-else')}:</b> Evaluates conditions top-to-bottom; as soon as one condition is `True`, its block runs and the rest are skipped. An unmatched `else` acts as the final fallback.</li>"
                        "</ul>"
                        + codeblk("marks = 82\nif marks >= 90:\n    print('A+')\nelif marks >= 75:\n    print('Distinction')\nelse:\n    print('Pass')", "Distinction")
                    ),
                },
                {
                    "name": "6.2 Iteration: for Loop, range() & while Loop",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('range(start, stop, step)')}:</b> Generates integers from `start` up to <b>`stop - 1`</b> (stop is always excluded!). Defaults: `start=0`, `step=1`. Example: `list(range(10, 2, -3)) -> [10, 7, 4]`.</li>"
                        f"<li><b>{kw('for loop')}:</b> Count-controlled loop iterating cleanly over sequences (`range`, string, list, tuple).</li>"
                        f"<li><b>{kw('while loop')}:</b> Condition-controlled entry-loop; repeats as long as test expression stays `True`. Always update the loop variable inside to prevent an {kw('Infinite Loop')}.</li>"
                        f"<li><b>{kw('Loop else clause')}:</b> Executes ONLY when the loop finishes naturally (NOT terminated by `break`)!</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "6.3 break, continue & Nested Loops",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Statement</th><th>Action Inside Loop</th><th>Impact on Loop <code>else</code></th><th>Daily-Life Example</th></tr>"
                        "<tr><td><code>break</code></td><td>Immediately exits the innermost enclosing loop</td><td><b>Skips</b> loop <code>else</code></td><td>Finding your lost key in box 2 and stopping search</td></tr>"
                        "<tr><td><code>continue</code></td><td>Skips remaining body of current pass; jumps to next iteration</td><td><b>Runs</b> loop <code>else</code> if loop completes</td><td>Skipping defective apples while packing basket</td></tr>"
                        "</table>"
                        + codeblk("for i in range(1, 6):\n    if i == 3:\n        continue\n    if i == 5:\n        break\n    print(i, end=' ')", "1 2 4")
                    ),
                },
            ],
        },
        # ---------------- CH 07 ----------------
        {
            "cid": 7,
            "title": "Functions",
            "ncert_code": "NCERT XI Ch 7 (kecs107)",
            "subtitle": "User-Defined Functions, Arguments, Return, Scope (LEGB) & Standard Modules",
            "summary_topics": "def, Positional/Default/Keyword Args, Local vs Global, math/random/statistics",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "7.1 Function Definition, Parameters & Return",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>A {kw('Function')} is a named, reusable block of code defined with <code>def</code> that promotes modularity and avoids repetition.</div>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Parameters vs Arguments')}:</b> Parameters appear in `def add(a, b):` (header); Arguments are actual values passed during call `add(5, 3)`.</li>"
                        f"<li><b>{kw('Default Arguments Rule')}:</b> Non-default parameters MUST always come BEFORE default parameters (`def f(a, b=5):` is valid; `def f(a=5, b):` raises `SyntaxError`!).</li>"
                        f"<li><b>Return Value:</b> A function without `return` automatically returns {kw('None')}. A function can return multiple comma-separated values as a `tuple`.</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "7.2 Scope of Variables: Local, Global & LEGB Rule",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Local Variable')}:</b> Declared inside a function; exists only while the function runs.</li>"
                        f"<li><b>{kw('Global Variable')}:</b> Declared outside all functions; readable anywhere. To <b>modify</b> a global variable inside a function, declare `global var_name` first — otherwise modifying creates a separate local variable or raises `UnboundLocalError`.</li>"
                        f"<li><b>Lookup Order ({kw('LEGB')}):</b> Local &rarr; Enclosing &rarr; Global &rarr; Built-in.</li>"
                        "</ul>"
                        + codeblk("x = 10\ndef change():\n    global x\n    x += 5\nchange()\nprint(x)", "15")
                    ),
                },
                {
                    "name": "7.3 Python Standard Library Modules (MIMP Table)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Module</th><th>Essential NCERT Functions</th><th>Key Return &amp; Trap Note</th></tr>"
                        "<tr><td><b><code>math</code></b></td><td><code>ceil(x)</code>, <code>floor(x)</code>, <code>fabs(x)</code>, <code>pow(x,y)</code>, <code>sqrt(x)</code>, <code>factorial(n)</code></td><td><code>ceil(-3.2) -> -3</code>, <code>floor(-3.2) -> -4</code>, <code>fabs/pow/sqrt</code> return <code>float</code>!</td></tr>"
                        "<tr><td><b><code>random</code></b></td><td><code>random()</code>, <code>randint(a,b)</code>, <code>randrange(a,b,step)</code></td><td><code>random()</code> in <code>[0.0, 1.0)</code>; <b><code>randint(a,b)</code> INCLUDES both a and b!</b>; <code>randrange(a,b)</code> excludes b</td></tr>"
                        "<tr><td><b><code>statistics</code></b></td><td><code>mean(L)</code>, <code>median(L)</code>, <code>mode(L)</code></td><td>Used directly in BPSC output trace questions</td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Importing `math` or `random` is like borrowing a scientific calculator or rolling a 6-sided ludo dice (`random.randint(1, 6)`) instead of building one from scratch.</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 08 ----------------
        {
            "cid": 8,
            "title": "Strings",
            "ncert_code": "NCERT XI Ch 8 (kecs108)",
            "subtitle": "Indexing, Slicing, Immutability & Complete Table 8.1 Built-in String Methods",
            "summary_topics": "Positive/Negative Indexing, Slicing s[a:b:c], Immutability, All 18+ String Methods",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "8.1 String Indexing, Immutability & Slicing",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Immutability')}:</b> Characters cannot be modified in place (`s[0] = 'X'` raises `TypeError`).</li>"
                        f"<li><b>Two-way Indexing:</b> Forward `0` to `n-1`; Backward `-1` (last char) down to `-n`.</li>"
                        f"<li><b>{kw('String Slicing')} `s[start : stop : step]`:</b> Extracts from `start` up to `stop - 1`. Reverse a string cleanly using {kw('s[::-1]')}. Slicing <b>never</b> raises `IndexError` even if indices exceed bounds!</li>"
                        f"<li><b>Operators:</b> `+` (concatenation), `*` (repetition), `in` / `not in` (membership).</li>"
                        "</ul>"
                        + codeblk("s = 'COMPUTER'\nprint(s[1:5], s[-3:], s[::-1])", "OMPU TER RETUPMOC")
                    ),
                },
                {
                    "name": "8.2 NCERT Built-in String Methods (Table 8.1)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Method</th><th>Behavior</th><th>Method</th><th>Behavior</th></tr>"
                        "<tr><td><code>len(s)</code></td><td>Total character count</td><td><code>title() / capitalize()</code></td><td>Every Word Caps / Only 1st char caps</td></tr>"
                        "<tr><td><code>lower() / upper()</code></td><td>Convert full case</td><td><code>count(sub, start, end)</code></td><td>Non-overlapping occurrences</td></tr>"
                        "<tr><td><code>find(sub)</code></td><td>First index or <b><code>-1</code></b></td><td><code>index(sub)</code></td><td>First index or raises <b><code>ValueError</code></b></td></tr>"
                        "<tr><td><code>startswith() / endswith()</code></td><td>Returns <code>True/False</code></td><td><code>isalnum() / isalpha() / isdigit()</code></td><td>Checks letters/digits (no spaces!)</td></tr>"
                        "<tr><td><code>islower() / isupper() / isspace()</code></td><td>Case/whitespace checks</td><td><code>lstrip() / rstrip() / strip()</code></td><td>Removes leading/trailing whitespace</td></tr>"
                        "<tr><td><code>replace(old, new)</code></td><td>Returns new modified copy</td><td><code>join(seq)</code></td><td>Joins sequence of strings (`'-'.join(['a','b'])`)</td></tr>"
                        "<tr><td><code>partition(sep)</code></td><td>Always 3-tuple `(before, sep, after)`</td><td><code>split(sep)</code></td><td>Returns <b>list</b> of substrings</td></tr>"
                        "</table>"
                    ),
                },
            ],
        },
        # ---------------- CH 09 ----------------
        {
            "cid": 9,
            "title": "Lists",
            "ncert_code": "NCERT XI Ch 9 (kecs109)",
            "subtitle": "Mutable Sequences, Aliasing vs Cloning, Nested Lists & Table 9.1 Methods",
            "summary_topics": "Mutability, append vs extend, pop vs remove vs del, copy vs alias, sort vs sorted",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "9.1 Lists Basics, Mutability & Aliasing vs Copying",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>A {kw('List')} is an ordered, {kw('mutable')} sequence enclosed in <code>[ ]</code> that can hold mixed data types (even nested lists).</div>"
                        "<ul class='pts'>"
                        f"<li><b>Aliasing (`B = A`):</b> Both `A` and `B` point to the <b>exact same list object</b>! Editing `B[0]` also alters `A[0]`.</li>"
                        f"<li><b>True Shallow Copy (`B = A.copy()` or `B = A[:]` or `list(A)`):</b> Creates an independent clone with a new `id()`.</li>"
                        "</ul>"
                        + codeblk("A = [10, 20]; B = A; C = A.copy()\nB.append(30)\nprint('A:', A, 'C:', C)", "A: [10, 20, 30] C: [10, 20]")
                    ),
                },
                {
                    "name": "9.2 NCERT Built-in List Methods (Table 9.1 — High PYQ Yield)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Method / Function</th><th>Behavior &amp; Return Value</th><th>Common Exam Trap</th></tr>"
                        "<tr><td><code>L.append(x)</code></td><td>Adds <code>x</code> as a <b>single element</b> at end; returns <code>None</code></td><td><code>[1].append([2,3]) -> [1, [2, 3]]</code></td></tr>"
                        "<tr><td><code>L.extend(iter)</code></td><td>Unpacks items from <code>iter</code> at end; returns <code>None</code></td><td><code>[1].extend([2,3]) -> [1, 2, 3]</code></td></tr>"
                        "<tr><td><code>L.insert(i, x)</code></td><td>Inserts <code>x</code> before index <code>i</code></td><td>Large index inserts at end cleanly</td></tr>"
                        "<tr><td><code>L.remove(val)</code></td><td>Deletes <b>first occurrence of value</b>; returns <code>None</code></td><td>Raises <code>ValueError</code> if missing</td></tr>"
                        "<tr><td><code>L.pop(i)</code></td><td>Deletes &amp; <b>returns element at index <code>i</code></b> (default last `-1`)</td><td>Raises <code>IndexError</code> on empty list</td></tr>"
                        "<tr><td><code>L.sort()</code> vs <code>sorted(L)</code></td><td><code>L.sort()</code> sorts <b>in-place</b> (returns <code>None</code>); <code>sorted(L)</code> returns <b>new sorted list</b></td><td><code>print(L.sort())</code> prints <code>None</code>!</td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> `append()` adds one sealed box onto a shelf; `extend()` opens the box and lines up each item individually on the shelf.</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 10 ----------------
        {
            "cid": 10,
            "title": "Tuples and Dictionaries",
            "ncert_code": "NCERT XI Ch 10 (kecs110)",
            "subtitle": "Immutable Tuples, Packing/Unpacking, Key-Value Dictionaries & Dictionary Methods",
            "summary_topics": "Single-Element Tuple Trap, Tuple Assignment, Dict Keys, get/items/update/pop",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "10.1 Tuples: Syntax Traps, Packing & Immutability",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Tuple')}:</b> Ordered, {kw('immutable')} sequence using `( )`. Look out for the famous single-element trap: <code>t1 = (5)</code> is an <b>int</b>, while <code>t2 = (5,)</code> (with trailing comma!) is a <b>tuple</b>.</li>"
                        f"<li><b>Packing &amp; Unpacking:</b> `t = 10, 20, 30` packs automatically; `a, b, c = t` unpacks cleanly; `a, b = b, a` swaps values without a temporary variable.</li>"
                        f"<li><b>Mutability nuance:</b> If a tuple holds a mutable list `t = (1, [2, 3])`, the inner list can still be changed via `t[1].append(4)`!</li>"
                        f"<li><b>Methods:</b> Only `count()` and `index()` exist on tuples (plus `len()`, `min()`, `max()`, `sum()`, `sorted()` which returns a <b>list</b>!).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "10.2 Dictionaries: Key-Value Mapping & Methods",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>A {kw('Dictionary')} (`{{key: value}}`) is a mutable, key-indexed mapping where <b>keys must be unique and immutable</b> (`int`, `str`, `tuple`), while values can be any type and can repeat.</div>"
                        "<table>"
                        "<tr><th>Method</th><th>Behavior</th><th>Key Exam Rule</th></tr>"
                        "<tr><td><code>d[k]</code> vs <code>d.get(k, alt)</code></td><td>Returns value for key <code>k</code></td><td><code>d[k]</code> raises <code>KeyError</code> if absent; <code>get()</code> returns <code>None</code> or <code>alt</code></td></tr>"
                        "<tr><td><code>d.keys() / values() / items()</code></td><td>View objects of keys, values, or <code>(k, v)</code> tuples</td><td><code>for k, v in d.items():</code></td></tr>"
                        "<tr><td><code>d.update(d2)</code></td><td>Merges/overwrites keys from <code>d2</code> into <code>d</code></td><td>Adds missing keys, updates existing</td></tr>"
                        "<tr><td><code>d.pop(k)</code> vs <code>del d[k]</code></td><td><code>pop(k)</code> returns removed value; <code>del</code> returns nothing</td><td><code>clear()</code> empties all entries (`{}`)</td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> A school <b>Phone Directory</b>: each student's unique Roll Number (immutable key) points directly to their marks or phone number (value).</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 11 ----------------
        {
            "cid": 11,
            "title": "Societal Impact",
            "ncert_code": "NCERT XI Ch 11 (kecs111)",
            "subtitle": "Digital Footprints, Netiquettes, IPR, FOSS, Cyber Crime, IT Act 2000 & E-Waste",
            "summary_topics": "Active/Passive Footprint, Copyright/Patent/Trademark, GPL/CC, Phishing, IT Act, E-Waste",
            "priority": "IMP",
            "topics": [
                {
                    "name": "11.1 Digital Footprints, Netiquettes & Data Protection",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Digital Footprint')}:</b> Data trail left behind online. {kw('Active')} (conscious posts, emails, form uploads) vs {kw('Passive')} (unnoticed cookies, IP logs, browsing history).</li>"
                        f"<li><b>Net Etiquettes:</b> Be ethical (no copyright theft/spam), respectful (respect privacy &amp; diversity), and responsible (never feed {kw('cyber trolls')}).</li>"
                        f"<li><b>Health &amp; Ergonomics:</b> Poor monitor posture causes eye strain, RSI (carpal tunnel), and sleep issues — keep monitor top at eye level and take breaks.</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "11.2 Intellectual Property Rights (IPR) & FOSS Licensing",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>IPR / License</th><th>Protects / Permits</th><th>Duration / Key Exam Fact</th></tr>"
                        "<tr><td><b>Copyright</b></td><td>Original literary, artistic, music, software source code</td><td>Automatic upon creation (author life + 60 yrs India)</td></tr>"
                        "<tr><td><b>Patent</b></td><td>New technical invention (must be novel, non-obvious, useful)</td><td>Granted for <b>20 years</b> from filing</td></tr>"
                        "<tr><td><b>Trademark</b></td><td>Brand logo, name, tagline, unique sound/symbol</td><td>Renewable indefinitely every 10 years</td></tr>"
                        "<tr><td><b>Plagiarism / Infringement</b></td><td>Presenting another's work as own / Unauthorized IP use</td><td>Copy + Paste without citation = Plagiarism</td></tr>"
                        "<tr><td><b>GPL / CC / Apache</b></td><td>FOSS Public Licenses allowing legal reuse/sharing</td><td><b>GPL</b> requires derivatives to also stay open-source!</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "11.3 Cyber Crime, Indian IT Act 2000 & E-Waste Management",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Cyber Crimes')}:</b> {kw('Hacking')} (Ethical White-Hat vs Malicious Black-Hat), {kw('Phishing')} (fake bank/email links stealing OTPs/passwords), {kw('Identity Theft')}, {kw('Cyber Bullying')}, {kw('Ransomware')} (locks files for ransom).</li>"
                        f"<li><b>{kw('Indian IT Act 2000')} (Amended 2008):</b> Gives legal recognition to digital signatures and e-contracts; establishes {kw('Cyber Appellate Tribunal')}; key sections: Sec 43 (damage), Sec 66C (identity theft), Sec 66D (cheating by personation).</li>"
                        f"<li><b>{kw('E-Waste Management')}:</b> Discarded electronics leak toxic Lead, Mercury, Cadmium, and Beryllium! Safe disposal follows <b>Reduce &rarr; Reuse &rarr; Recycle</b> via authorized recyclers (India E-Waste Rules).</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Receiving an SMS claiming 'Your KYC failed, click link to enter ATM PIN' is <b>Phishing</b>; dumping old lithium batteries in household trash leaks heavy metals into groundwater (<b>E-Waste hazard</b>).</div>"
                    ),
                },
            ],
        },
    ]

    spec = {
        "pdf_filename": "NCERT_11th.pdf",
        "class_label": "Class XI",
        "banner_top_left": "BPSC TRE 4.0 (PGT CS) & BSEB BIHAR BOARD  •  NCERT CLASS XI COMPLETE NOTES",
        "banner_pill": "11 OFFICIAL CHAPTERS (kecs101–kecs111) • MIMP & IMP MARKED",
        "title": "NCERT Class 11 Computer Science — Complete Chapter-Wise Notes",
        "subtitle": "Aligned with BSEB Curriculum • Simple Language, Highlighted Key Terms, Daily-Life Examples, Code & SVG Diagrams",
        "kpi1": "NCERT Class XI (kecs1)",
        "kpi4": "Foundation + Python Core",
        "header_label": "BPSC TRE 4.0  |  NCERT Class 11 Computer Science Notes (kecs101–kecs111)",
        "footer_label": "BPSC TRE 4.0 & BSEB Computer Science  |  NCERT Class 11th Notes  |  Rajkumar Sharma",
        "toc_root_title": "NCERT Class 11 Computer Science — Complete Notes",
        "chapters": chapters,
    }
    out_p, pages, toc_n = render_notes_pdf(spec)
    print(f"BUILT: {out_p} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    build_class11_notes()
