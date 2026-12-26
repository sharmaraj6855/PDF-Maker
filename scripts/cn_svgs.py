"""All 28 Required Computer Networks Visual SVG Diagrams (Pure Cambria, 14 Dual-Panel Builders + Individual Helpers)."""
from __future__ import annotations

F = "font-family='Cambria, Georgia, serif'"


def svg_data_comm_and_topologies() -> str:
    """1. Data Communication Model & 2. Network Topologies (Bus, Star, Ring, Mesh)."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 175' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='168' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>1. Five Components of Data Communication</text>
  <rect x='14' y='26' width='308' height='140' rx='6' fill='#F8FAFC' stroke='#CBD5E1'/>
  <rect x='26' y='40' width='284' height='22' rx='4' fill='#FEF3C7' stroke='#D97706'/>
  <text x='168' y='55' text-anchor='middle' font-size='9' font-weight='bold' fill='#92400E'>Protocol Rules (Syntax, Semantics, Timing)</text>
  <rect x='28' y='88' width='62' height='36' rx='5' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.5'/>
  <text x='59' y='110' text-anchor='middle' font-size='9.5' font-weight='bold'>Sender</text>
  <rect x='246' y='88' width='62' height='36' rx='5' fill='#DCFCE7' stroke='#15803D' stroke-width='1.5'/>
  <text x='277' y='110' text-anchor='middle' font-size='9.5' font-weight='bold'>Receiver</text>
  <line x1='90' y1='106' x2='244' y2='106' stroke='#0F294A' stroke-width='2'/>
  <polygon points='244,106 237,102 237,110' fill='#0F294A'/>
  <rect x='122' y='80' width='90' height='19' rx='3' fill='#FFF' stroke='#0D7377'/>
  <text x='167' y='93' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#0B6E73'>Message (Data)</text>
  <text x='167' y='121' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#475569'>Transmission Medium (Wire / Air)</text>
  <text x='168' y='152' text-anchor='middle' font-size='8.2' fill='#1E293B'>Modes: Simplex (1-way) | Half-Duplex (turn) | Full-Duplex (both)</text>

  <line x1='334' y1='12' x2='334' y2='168' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='522' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>2. Core Physical Network Topologies</text>
  <!-- Star -->
  <rect x='346' y='26' width='172' height='66' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='432' y='39' text-anchor='middle' font-size='9' font-weight='bold' fill='#1E3A8A'>Star (Switch Hub)</text>
  <circle cx='432' cy='66' r='8' fill='#1D4ED8'/><circle cx='392' cy='50' r='5' fill='#FFF' stroke='#1D4ED8'/><circle cx='472' cy='50' r='5' fill='#FFF' stroke='#1D4ED8'/>
  <circle cx='392' cy='82' r='5' fill='#FFF' stroke='#1D4ED8'/><circle cx='472' cy='82' r='5' fill='#FFF' stroke='#1D4ED8'/>
  <line x1='397' y1='52' x2='425' y2='63' stroke='#475569'/><line x1='467' y1='52' x2='439' y2='63' stroke='#475569'/>
  <line x1='397' y1='80' x2='425' y2='69' stroke='#475569'/><line x1='467' y1='80' x2='439' y2='69' stroke='#475569'/>
  <!-- Full Mesh -->
  <rect x='528' y='26' width='172' height='66' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='614' y='39' text-anchor='middle' font-size='9' font-weight='bold' fill='#065F46'>Full Mesh: N(N-1)/2 Links</text>
  <circle cx='590' cy='50' r='5' fill='#15803D'/><circle cx='638' cy='50' r='5' fill='#15803D'/>
  <circle cx='590' cy='82' r='5' fill='#15803D'/><circle cx='638' cy='82' r='5' fill='#15803D'/>
  <line x1='590' y1='50' x2='638' y2='50' stroke='#065F46'/><line x1='590' y1='82' x2='638' y2='82' stroke='#065F46'/>
  <line x1='590' y1='50' x2='590' y2='82' stroke='#065F46'/><line x1='638' y1='50' x2='638' y2='82' stroke='#065F46'/>
  <line x1='590' y1='50' x2='638' y2='82' stroke='#065F46'/><line x1='638' y1='50' x2='590' y2='82' stroke='#065F46'/>
  <!-- Bus & Ring -->
  <rect x='346' y='100' width='172' height='66' rx='5' fill='#FFFBEB' stroke='#D97706'/>
  <text x='432' y='113' text-anchor='middle' font-size='9' font-weight='bold' fill='#92400E'>Bus (Backbone + Terminators)</text>
  <line x1='362' y1='134' x2='502' y2='134' stroke='#B45309' stroke-width='3'/>
  <rect x='356' y='129' width='6' height='10' fill='#991B1B'/><rect x='502' y='129' width='6' height='10' fill='#991B1B'/>
  <line x1='390' y1='134' x2='390' y2='152' stroke='#475569'/><circle cx='390' cy='154' r='4.5' fill='#FFF' stroke='#92400E'/>
  <line x1='432' y1='134' x2='432' y2='152' stroke='#475569'/><circle cx='432' cy='154' r='4.5' fill='#FFF' stroke='#92400E'/>
  <line x1='474' y1='134' x2='474' y2='152' stroke='#475569'/><circle cx='474' cy='154' r='4.5' fill='#FFF' stroke='#92400E'/>

  <rect x='528' y='100' width='172' height='66' rx='5' fill='#FAF5FF' stroke='#7E22CE'/>
  <text x='614' y='113' text-anchor='middle' font-size='9' font-weight='bold' fill='#6B21A8'>Ring (Token Passing)</text>
  <circle cx='614' cy='140' r='18' fill='none' stroke='#7E22CE' stroke-width='2'/>
  <circle cx='614' cy='122' r='4.5' fill='#FFF' stroke='#7E22CE'/><circle cx='632' cy='140' r='4.5' fill='#FFF' stroke='#7E22CE'/>
  <circle cx='614' cy='158' r='4.5' fill='#FFF' stroke='#7E22CE'/><circle cx='596' cy='140' r='4.5' fill='#FFF' stroke='#7E22CE'/>
</svg></div>"""


def svg_osi_and_tcpip_encapsulation() -> str:
    """3. OSI 7-Layer, 4. TCP/IP Mapping & 5. Encapsulation/Decapsulation."""
    layers = [
        ("7. Application", "HTTP, DNS, SMTP, FTP", "Data", "#1D4ED8"),
        ("6. Presentation", "TLS/SSL, JPEG, ASCII", "Data", "#1D4ED8"),
        ("5. Session", "NetBIOS, RPC, Dialog", "Data", "#1D4ED8"),
        ("4. Transport", "TCP, UDP (Ports)", "Segment", "#0D7377"),
        ("3. Network", "IP, ICMP, ARP (Router)", "Packet", "#0F766E"),
        ("2. Data Link", "MAC, Ethernet (Switch)", "Frame", "#B45309"),
        ("1. Physical", "RJ45, Fiber, Hub", "Bits", "#991B1B"),
    ]
    rows = []
    for idx, (nm, prot, pdu, col) in enumerate(layers):
        y = 26 + idx * 20
        rows.append(
            f"<rect x='14' y='{y}' width='115' height='18' rx='3' fill='{col}'/>"
            f"<text x='71' y='{y+12}' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#FFF'>{nm}</text>"
            f"<rect x='132' y='{y}' width='118' height='18' rx='3' fill='#F8FAFC' stroke='#CBD5E1'/>"
            f"<text x='191' y='{y+12}' text-anchor='middle' font-size='7.8' fill='#1E293B'>{prot}</text>"
            f"<rect x='253' y='{y}' width='58' height='18' rx='3' fill='#FEF3C7' stroke='#D97706'/>"
            f"<text x='282' y='{y+12}' text-anchor='middle' font-size='8' font-weight='bold' fill='#92400E'>{pdu}</text>"
        )
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 176' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='162' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>3. OSI 7-Layer Architecture &amp; PDUs</text>
  {''.join(rows)}
  <!-- TCP/IP Mapping -->
  <rect x='322' y='26' width='105' height='58' rx='4' fill='#EFF6FF' stroke='#1D4ED8' stroke-width='1.5'/>
  <text x='374' y='52' text-anchor='middle' font-size='9' font-weight='bold' fill='#1E3A8A'>TCP/IP</text>
  <text x='374' y='64' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#1E3A8A'>Application (L5-7)</text>
  <rect x='322' y='86' width='105' height='18' rx='4' fill='#CCFBF1' stroke='#0D7377' stroke-width='1.5'/>
  <text x='374' y='98' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#0F766E'>Transport (L4)</text>
  <rect x='322' y='106' width='105' height='18' rx='4' fill='#D1FAE5' stroke='#15803D' stroke-width='1.5'/>
  <text x='374' y='118' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#065F46'>Internet (L3)</text>
  <rect x='322' y='126' width='105' height='38' rx='4' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.5'/>
  <text x='374' y='143' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#991B1B'>Network Access</text>
  <text x='374' y='155' text-anchor='middle' font-size='7.8' fill='#991B1B'>(Data Link + Phys)</text>
  <text x='374' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#0B6E73'>4. TCP/IP (4L)</text>

  <!-- 5. Encapsulation -->
  <line x1='436' y1='12' x2='436' y2='168' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='572' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#991B1B'>5. Encapsulation Flow (Down Stack)</text>
  <rect x='510' y='30' width='118' height='18' rx='3' fill='#DBEAFE' stroke='#1D4ED8'/><text x='569' y='43' text-anchor='middle' font-size='8.5' font-weight='bold'>App Data</text>
  <rect x='490' y='56' width='36' height='18' fill='#0D7377'/><text x='508' y='69' text-anchor='middle' font-size='7.5' fill='#FFF'>TCP H</text>
  <rect x='526' y='56' width='102' height='18' fill='#DBEAFE' stroke='#1D4ED8'/><text x='577' y='69' text-anchor='middle' font-size='8'>Data (Segment)</text>
  <rect x='472' y='82' width='32' height='18' fill='#15803D'/><text x='488' y='95' text-anchor='middle' font-size='7.5' fill='#FFF'>IP H</text>
  <rect x='504' y='82' width='124' height='18' fill='#CCFBF1' stroke='#0D7377'/><text x='566' y='95' text-anchor='middle' font-size='8'>TCP H + Data (Packet)</text>
  <rect x='446' y='108' width='32' height='18' fill='#B45309'/><text x='462' y='121' text-anchor='middle' font-size='7.5' fill='#FFF'>MAC</text>
  <rect x='478' y='108' width='168' height='18' fill='#FEF3C7' stroke='#B45309'/><text x='562' y='121' text-anchor='middle' font-size='7.8'>IP + TCP + Data (Frame)</text>
  <rect x='646' y='108' width='30' height='18' fill='#991B1B'/><text x='661' y='121' text-anchor='middle' font-size='7.5' fill='#FFF'>FCS</text>
  <rect x='458' y='136' width='212' height='22' rx='4' fill='#0F294A'/><text x='564' y='151' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>10110101... Bits on Wire (L1)</text>
</svg></div>"""


def svg_media_and_line_coding() -> str:
    """6. Guided/Unguided Transmission Media & 7. Digital Line Coding (Bits: 0 1 0 0 1 1)."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 175' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='155' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>6. Guided vs Unguided Transmission Media</text>
  <rect x='14' y='26' width='284' height='64' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='156' y='40' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#1E3A8A'>Guided (Wired): Tw.Pair | Coax | Optical Fiber</text>
  <text x='156' y='55' text-anchor='middle' font-size='8.2'>Twisted Pair (RJ45, Cat5e/6, cancels EMI)</text>
  <text x='156' y='69' text-anchor='middle' font-size='8.2'>Coaxial (BNC, Cable TV, outer shield)</text>
  <text x='156' y='83' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#0B6E73'>Optical Fiber: Total Internal Reflection (Highest Gbps, zero EMI!)</text>

  <rect x='14' y='98' width='284' height='68' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='156' y='112' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#065F46'>Unguided (Wireless): Radio | Microwave | IR</text>
  <text x='156' y='127' text-anchor='middle' font-size='8.2'>Radio (3kHz–1GHz): Omnidirectional, penetrates walls</text>
  <text x='156' y='141' text-anchor='middle' font-size='8.2'>Microwave (1–300GHz): Line-of-Sight, Satellites (GEO/LEO)</text>
  <text x='156' y='155' text-anchor='middle' font-size='8.2'>Infrared (300GHz–400THz): Short-range line-of-sight only</text>

  <line x1='310' y1='12' x2='310' y2='168' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='505' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>7. Line Coding Waveforms (Bits: 0 1 0 0 1)</text>
  <!-- Bit Grid 5 cols x 50px = 250px from x=405..655 -->
  <text x='320' y='44' font-size='8.5' font-weight='bold'>Bits:</text>
  <text x='430' y='44' text-anchor='middle' font-size='9.5' font-weight='bold'>0</text>
  <text x='480' y='44' text-anchor='middle' font-size='9.5' font-weight='bold'>1</text>
  <text x='530' y='44' text-anchor='middle' font-size='9.5' font-weight='bold'>0</text>
  <text x='580' y='44' text-anchor='middle' font-size='9.5' font-weight='bold'>0</text>
  <text x='630' y='44' text-anchor='middle' font-size='9.5' font-weight='bold'>1</text>
  <!-- NRZ-L (0=+V y=55, 1=-V y=73) -->
  <text x='320' y='67' font-size='8.5' font-weight='bold' fill='#1D4ED8'>NRZ-L</text>
  <polyline points='405,55 455,55 455,73 505,73 505,55 605,55 605,73 655,73' fill='none' stroke='#1D4ED8' stroke-width='2'/>
  <!-- NRZ-I (1 inverts, 0 stays; start +V) -->
  <text x='320' y='98' font-size='8.5' font-weight='bold' fill='#0D7377'>NRZ-I</text>
  <polyline points='405,86 455,86 455,104 605,104 605,86 655,86' fill='none' stroke='#0D7377' stroke-width='2'/>
  <!-- Manchester (0=H->L, 1=L->H mid-bit!) -->
  <text x='320' y='130' font-size='8.5' font-weight='bold' fill='#B45309'>Manchester</text>
  <polyline points='405,118 430,118 430,136 455,136 480,136 480,118 505,118 505,118 530,118 530,136 555,136 555,118 580,118 580,136 605,136 630,136 630,118 655,118' fill='none' stroke='#B45309' stroke-width='2'/>
  <!-- Bipolar AMI (0=zero mid y=157, 1 alternates +V/-V) -->
  <text x='320' y='160' font-size='8.5' font-weight='bold' fill='#7E22CE'>Bipolar AMI</text>
  <polyline points='405,157 455,157 455,148 505,148 505,157 605,157 605,166 655,166' fill='none' stroke='#7E22CE' stroke-width='2'/>
</svg></div>"""


def svg_multiplexing_and_crc_hamming() -> str:
    """8. Multiplexing (FDM/TDM/WDM) & 9. CRC Mod-2 / 10. Hamming ECC (7,4)."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 170' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='150' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>8. Multiplexing: FDM, TDM &amp; WDM</text>
  <rect x='14' y='26' width='274' height='64' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='151' y='40' text-anchor='middle' font-size='9' font-weight='bold' fill='#1E3A8A'>FDM (Analog Freq Bands) vs WDM (Fiber Colors)</text>
  <rect x='26' y='48' width='74' height='16' fill='#DBEAFE' stroke='#1D4ED8'/><text x='63' y='59' text-anchor='middle' font-size='7.8'>Ch1 f1 / λ1</text>
  <rect x='110' y='48' width='74' height='16' fill='#DCFCE7' stroke='#15803D'/><text x='147' y='59' text-anchor='middle' font-size='7.8'>Ch2 f2 / λ2</text>
  <rect x='194' y='48' width='74' height='16' fill='#FEF3C7' stroke='#D97706'/><text x='231' y='59' text-anchor='middle' font-size='7.8'>Ch3 f3 / λ3</text>
  <text x='151' y='80' text-anchor='middle' font-size='7.8'>Separated by Guard Bands / Distinct Optical Wavelengths</text>

  <rect x='14' y='98' width='274' height='64' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='151' y='112' text-anchor='middle' font-size='9' font-weight='bold' fill='#065F46'>TDM (Digital Time Slots: Frame = [A|B|C])</text>
  <rect x='26' y='121' width='40' height='18' fill='#1D4ED8'/><text x='46' y='133' text-anchor='middle' font-size='8' fill='#FFF'>A1</text>
  <rect x='68' y='121' width='40' height='18' fill='#0D7377'/><text x='88' y='133' text-anchor='middle' font-size='8' fill='#FFF'>B1</text>
  <rect x='110' y='121' width='40' height='18' fill='#B45309'/><text x='130' y='133' text-anchor='middle' font-size='8' fill='#FFF'>C1</text>
  <rect x='154' y='121' width='40' height='18' fill='#1D4ED8'/><text x='174' y='133' text-anchor='middle' font-size='8' fill='#FFF'>A2</text>
  <rect x='196' y='121' width='40' height='18' fill='#0D7377'/><text x='216' y='133' text-anchor='middle' font-size='8' fill='#FFF'>B2</text>
  <rect x='238' y='121' width='40' height='18' fill='#B45309'/><text x='258' y='133' text-anchor='middle' font-size='8' fill='#FFF'>C2</text>
  <text x='151' y='154' text-anchor='middle' font-size='7.8'>Sync TDM fixes empty slots; Stat TDM skips idle slots!</text>

  <line x1='300' y1='12' x2='300' y2='164' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='502' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>9. CRC Mod-2 &amp; 10. Hamming (7,4) Bit Map</text>
  <rect x='314' y='26' width='382' height='64' rx='5' fill='#FFF1F2' stroke='#DC2626'/>
  <text x='505' y='41' text-anchor='middle' font-size='9' font-weight='bold' fill='#991B1B'>CRC Sender Append Rule (Polynomial Degree k)</text>
  <text x='505' y='56' text-anchor='middle' font-size='8.3'>1. Append k Zeros to Data M(x)  ->  2. Divide M(x)·2^k by Generator G(x) via XOR</text>
  <text x='505' y='70' text-anchor='middle' font-size='8.3' font-weight='bold'>3. Transmit T(x) = Data + k-bit Remainder  |  Receiver XOR Rem == 0 =&gt; NO ERROR!</text>
  <text x='505' y='83' text-anchor='middle' font-size='7.7' fill='#475569'>(100% detects single-bit, odd-weight &amp; burst errors &lt;= k bits!)</text>

  <rect x='314' y='98' width='382' height='64' rx='5' fill='#FAF5FF' stroke='#7E22CE'/>
  <text x='505' y='112' text-anchor='middle' font-size='9' font-weight='bold' fill='#6B21A8'>Hamming Code: 2^r &gt;= m + r + 1 (Parity at Powers of 2: 1, 2, 4, 8...)</text>
  <!-- 7 bit boxes -->
  <rect x='345' y='121' width='40' height='22' fill='#FEF08A' stroke='#DC2626'/><text x='365' y='136' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#991B1B'>1: P1</text>
  <rect x='389' y='121' width='40' height='22' fill='#FEF08A' stroke='#DC2626'/><text x='409' y='136' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#991B1B'>2: P2</text>
  <rect x='433' y='121' width='40' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='453' y='136' text-anchor='middle' font-size='8.5' font-weight='bold'>3: D3</text>
  <rect x='477' y='121' width='40' height='22' fill='#FEF08A' stroke='#DC2626'/><text x='497' y='136' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#991B1B'>4: P4</text>
  <rect x='521' y='121' width='40' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='541' y='136' text-anchor='middle' font-size='8.5' font-weight='bold'>5: D5</text>
  <rect x='565' y='121' width='40' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='585' y='136' text-anchor='middle' font-size='8.5' font-weight='bold'>6: D6</text>
  <rect x='609' y='121' width='40' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='629' y='136' text-anchor='middle' font-size='8.5' font-weight='bold'>7: D7</text>
  <text x='505' y='156' text-anchor='middle' font-size='7.8'>P1={1,3,5,7} · P2={2,3,6,7} · P4={4,5,6,7} · d_min = 3 (Detect 2, Correct 1)</text>
</svg></div>"""


def svg_arq_and_ethernet() -> str:
    """11. Sliding Window, 12. Go-Back-N vs Selective Repeat & 13. Ethernet 802.3 Frame."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 172' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>11–12. Sliding Window: Go-Back-N vs Selective Repeat</text>
  <rect x='14' y='26' width='318' height='66' rx='5' fill='#FFFBEB' stroke='#D97706'/>
  <text x='173' y='40' text-anchor='middle' font-size='9' font-weight='bold' fill='#92400E'>Go-Back-N (GBN): Max Sender Win = 2^k - 1 | Recv Win = 1</text>
  <text x='173' y='55' text-anchor='middle' font-size='8.2'>F0 OK -> F1 LOST -> Receiver DISCARDS out-of-order F2, F3!</text>
  <text x='173' y='69' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#DC2626'>Sender times out &amp; retransmits F1, F2, F3 (wastes bandwidth!)</text>
  <text x='173' y='83' text-anchor='middle' font-size='7.7'>Cumulative ACK only · Simple receiver buffer of 1 slot</text>

  <rect x='14' y='98' width='318' height='66' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='173' y='112' text-anchor='middle' font-size='9' font-weight='bold' fill='#065F46'>Selective Repeat (SR): Sender = Recv Win = 2^(k-1)</text>
  <text x='173' y='127' text-anchor='middle' font-size='8.2'>F0 OK -> F1 LOST -> Receiver BUFFERS out-of-order F2, F3 + sends NAK1!</text>
  <text x='173' y='141' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#15803D'>Sender retransmits ONLY lost Frame F1! ([OK] High Efficiency)</text>
  <text x='173' y='155' text-anchor='middle' font-size='7.7'>Stop-Wait Efficiency = 1 / (1 + 2a)  |  Sliding = W / (1 + 2a)</text>

  <line x1='344' y1='12' x2='344' y2='164' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='524' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>13. IEEE 802.3 Ethernet Frame (Min 64 B – Max 1518 B)</text>
  <rect x='354' y='38' width='52' height='42' fill='#E2E8F0' stroke='#475569'/><text x='380' y='56' text-anchor='middle' font-size='7.8' font-weight='bold'>Preamb</text><text x='380' y='69' text-anchor='middle' font-size='7.5'>7B+1B</text>
  <rect x='406' y='38' width='58' height='42' fill='#DBEAFE' stroke='#1D4ED8'/><text x='435' y='56' text-anchor='middle' font-size='8' font-weight='bold'>Dst MAC</text><text x='435' y='69' text-anchor='middle' font-size='7.5'>6 B</text>
  <rect x='464' y='38' width='58' height='42' fill='#DBEAFE' stroke='#1D4ED8'/><text x='493' y='56' text-anchor='middle' font-size='8' font-weight='bold'>Src MAC</text><text x='493' y='69' text-anchor='middle' font-size='7.5'>6 B</text>
  <rect x='522' y='38' width='40' height='42' fill='#FEF3C7' stroke='#D97706'/><text x='542' y='56' text-anchor='middle' font-size='8' font-weight='bold'>Type</text><text x='542' y='69' text-anchor='middle' font-size='7.5'>2 B</text>
  <rect x='562' y='38' width='90' height='42' fill='#DCFCE7' stroke='#15803D'/><text x='607' y='56' text-anchor='middle' font-size='8.5' font-weight='bold'>Payload (Data)</text><text x='607' y='69' text-anchor='middle' font-size='7.5'>46 – 1500 B</text>
  <rect x='652' y='38' width='44' height='42' fill='#FEE2E2' stroke='#DC2626'/><text x='674' y='56' text-anchor='middle' font-size='8' font-weight='bold'>CRC</text><text x='674' y='69' text-anchor='middle' font-size='7.5'>4 B</text>
  <rect x='354' y='96' width='342' height='66' rx='5' fill='#F8FAFC' stroke='#0F294A'/>
  <text x='525' y='112' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#0F294A'>Key Ethernet Exam Numbers</text>
  <text x='525' y='128' text-anchor='middle' font-size='8.2'>MAC Address = 48 bits (6 Bytes Hex: AA:BB:CC:DD:EE:FF)</text>
  <text x='525' y='142' text-anchor='middle' font-size='8.2'>Header+Trailer = 6+6+2+4 = 18 B (excl. 8B Preamble) -&gt; Min Frame 46+18 = 64 B</text>
  <text x='525' y='156' text-anchor='middle' font-size='8.2' fill='#991B1B'>CSMA/CD Rule: T_trans &gt;= 2 · T_prop (so collisions detected before finish)</text>
</svg></div>"""


def svg_ipv4_ipv6_headers() -> str:
    """14. IPv4 (20B) vs IPv6 (40B) Header Comparison Diagram."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 175' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>14A. IPv4 Header (20–60 Bytes, 13 Fields)</text>
  <rect x='14' y='24' width='45' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='36' y='38' text-anchor='middle' font-size='7.8'>Ver(4)</text>
  <rect x='59' y='24' width='45' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='81' y='38' text-anchor='middle' font-size='7.8'>HLEN(4)</text>
  <rect x='104' y='24' width='70' height='22' fill='#EFF6FF' stroke='#1D4ED8'/><text x='139' y='38' text-anchor='middle' font-size='7.8'>TOS/DSCP(8)</text>
  <rect x='174' y='24' width='158' height='22' fill='#FEF3C7' stroke='#D97706'/><text x='253' y='38' text-anchor='middle' font-size='8' font-weight='bold'>Total Length (16b, max 65535B)</text>

  <rect x='14' y='46' width='158' height='22' fill='#ECFDF5' stroke='#15803D'/><text x='93' y='60' text-anchor='middle' font-size='8'>Identification (16b)</text>
  <rect x='172' y='46' width='52' height='22' fill='#FEE2E2' stroke='#DC2626'/><text x='198' y='60' text-anchor='middle' font-size='7.6' font-weight='bold'>Flags(3)</text>
  <rect x='224' y='46' width='108' height='22' fill='#FEE2E2' stroke='#DC2626'/><text x='278' y='60' text-anchor='middle' font-size='7.8' font-weight='bold'>Frag Offset (13b · 8B)</text>

  <rect x='14' y='68' width='76' height='22' fill='#EDE9FE' stroke='#7E22CE'/><text x='52' y='82' text-anchor='middle' font-size='8' font-weight='bold'>TTL (8b)</text>
  <rect x='90' y='68' width='82' height='22' fill='#EDE9FE' stroke='#7E22CE'/><text x='131' y='82' text-anchor='middle' font-size='8'>Protocol (8b)</text>
  <rect x='172' y='68' width='160' height='22' fill='#F1F5F9' stroke='#475569'/><text x='252' y='82' text-anchor='middle' font-size='8'>Header Checksum (16b)</text>

  <rect x='14' y='90' width='318' height='20' fill='#0F294A'/><text x='173' y='103' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Source IP Address (32 bits)</text>
  <rect x='14' y='110' width='318' height='20' fill='#0B6E73'/><text x='173' y='123' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Destination IP Address (32 bits)</text>
  <rect x='14' y='130' width='318' height='18' fill='#F8FAFC' stroke='#94A3B8' stroke-dasharray='3,2'/><text x='173' y='142' text-anchor='middle' font-size='7.8'>Options (0–40B) · HLEN counts 4-byte words (5..15)</text>
  <text x='173' y='162' text-anchor='middle' font-size='8' font-weight='bold' fill='#991B1B'>TTL prevents loops · Router recomputes checksum every hop</text>

  <line x1='346' y1='12' x2='346' y2='168' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#15803D'>14B. IPv6 Header (Fixed 40 Bytes, 8 Fields)</text>
  <rect x='360' y='24' width='55' height='22' fill='#DCFCE7' stroke='#15803D'/><text x='387' y='38' text-anchor='middle' font-size='7.8'>Ver(4)=6</text>
  <rect x='415' y='24' width='88' height='22' fill='#DCFCE7' stroke='#15803D'/><text x='459' y='38' text-anchor='middle' font-size='7.8'>Traffic Class (8b)</text>
  <rect x='503' y='24' width='193' height='22' fill='#DBEAFE' stroke='#1D4ED8'/><text x='599' y='38' text-anchor='middle' font-size='8'>Flow Label (20b)</text>

  <rect x='360' y='46' width='155' height='22' fill='#FEF3C7' stroke='#D97706'/><text x='437' y='60' text-anchor='middle' font-size='8'>Payload Length (16b)</text>
  <rect x='515' y='46' width='95' height='22' fill='#EDE9FE' stroke='#7E22CE'/><text x='562' y='60' text-anchor='middle' font-size='7.8'>Next Header (8b)</text>
  <rect x='610' y='46' width='86' height='22' fill='#FEE2E2' stroke='#DC2626'/><text x='653' y='60' text-anchor='middle' font-size='7.8'>Hop Limit (8b)</text>

  <rect x='360' y='68' width='336' height='28' fill='#065F46'/><text x='528' y='86' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#FFF'>Source IPv6 Address (128 bits = 8 Hex Groups)</text>
  <rect x='360' y='96' width='336' height='28' fill='#0D7377'/><text x='528' y='114' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#FFF'>Destination IPv6 Address (128 bits = 16 Bytes)</text>

  <rect x='360' y='128' width='336' height='36' rx='4' fill='#F8FAFC' stroke='#15803D'/>
  <text x='528' y='143' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#065F46'>IPv6 Removed Checksum &amp; Router Fragmentation for Faster Forwarding!</text>
  <text x='528' y='157' text-anchor='middle' font-size='7.8'>Transition: Dual Stack · Tunneling (6in4) · Header Translation (NAT64)</text>
</svg></div>"""


def svg_subnetting_and_fragmentation() -> str:
    """15. Subnetting Hierarchy Diagram & 16. IPv4 Fragmentation Diagram."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>15. IPv4 Subnetting &amp; CIDR Block Division</text>
  <rect x='14' y='26' width='318' height='24' rx='4' fill='#0F294A'/><text x='173' y='42' text-anchor='middle' font-size='9' font-weight='bold' fill='#FFF'>192.168.1.0 /24 (256 Addresses -> 254 Usable)</text>
  <line x1='90' y1='50' x2='90' y2='62' stroke='#475569'/><line x1='255' y1='50' x2='255' y2='62' stroke='#475569'/>
  <rect x='14' y='62' width='154' height='42' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='91' y='77' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#1E3A8A'>Subnet 1: .0/25 (Net .0)</text>
  <text x='91' y='90' text-anchor='middle' font-size='7.8'>Hosts: .1 to .126 | Bcast: .127</text>
  <text x='91' y='100' text-anchor='middle' font-size='7.5' font-weight='bold' fill='#15803D'>Mask: 255.255.255.128</text>
  <rect x='176' y='62' width='156' height='42' rx='4' fill='#ECFDF5' stroke='#15803D'/>
  <text x='254' y='77' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#065F46'>Subnet 2: .128/25 (Net .128)</text>
  <text x='254' y='90' text-anchor='middle' font-size='7.8'>Hosts: .129 to .254 | Bcast: .255</text>
  <text x='254' y='100' text-anchor='middle' font-size='7.5' font-weight='bold' fill='#065F46'>Usable = 2^(32-n) - 2 = 126 each</text>
  <text x='173' y='124' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#991B1B'>Longest Prefix Match Rule: Router always picks MOST specific (/28 beats /24)!</text>
  <text x='173' y='140' text-anchor='middle' font-size='8'>VLSM minimizes waste by assigning /26, /27, /30 blocks by exact host need.</text>

  <line x1='346' y1='12' x2='346' y2='146' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>16. IPv4 Fragmentation (3000B Payload / MTU 1500B)</text>
  <rect x='360' y='26' width='336' height='24' rx='4' fill='#FEF3C7' stroke='#D97706'/>
  <text x='528' y='42' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#92400E'>Input Packet: 20B IP Hdr + 3000B Data (Max Data/Frag = floor((1500-20)/8)*8 = 1480B)</text>
  <rect x='360' y='60' width='108' height='46' rx='4' fill='#FEE2E2' stroke='#DC2626'/>
  <text x='414' y='75' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#991B1B'>Frag 1 (1500B)</text>
  <text x='414' y='88' text-anchor='middle' font-size='7.8'>Data=1480B (0..1479)</text>
  <text x='414' y='100' text-anchor='middle' font-size='7.8' font-weight='bold'>MF=1 | Off = 0/8 = 0</text>
  <rect x='474' y='60' width='108' height='46' rx='4' fill='#FEE2E2' stroke='#DC2626'/>
  <text x='528' y='75' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#991B1B'>Frag 2 (1500B)</text>
  <text x='528' y='88' text-anchor='middle' font-size='7.8'>Data=1480B (1480..2959)</text>
  <text x='528' y='100' text-anchor='middle' font-size='7.8' font-weight='bold'>MF=1 | Off = 1480/8 = 185</text>
  <rect x='588' y='60' width='108' height='46' rx='4' fill='#ECFDF5' stroke='#15803D'/>
  <text x='642' y='75' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#065F46'>Frag 3 (60B)</text>
  <text x='642' y='88' text-anchor='middle' font-size='7.8'>Data=40B (2960..2999)</text>
  <text x='642' y='100' text-anchor='middle' font-size='7.8' font-weight='bold'>MF=0 | Off = 2960/8 = 370</text>
  <text x='528' y='125' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#0F294A'>Reassembly occurs ONLY at final Destination Host (DF=1 prevents fragmenting).</text>
  <text x='528' y='140' text-anchor='middle' font-size='7.8'>Rule: Fragment Data Bytes of all non-final fragments MUST be divisible by 8!</text>
</svg></div>"""


def svg_routing_and_devices() -> str:
    """17. Distance Vector vs Link State Routing & 25. Network Devices + Collision/Broadcast Domains."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 156' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>17. Distance Vector (Bellman-Ford) vs Link State (Dijkstra)</text>
  <rect x='14' y='26' width='154' height='122' rx='5' fill='#FFF7ED' stroke='#EA580C'/>
  <text x='91' y='41' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#9A3412'>Distance Vector (RIP)</text>
  <text x='91' y='57' text-anchor='middle' font-size='8'>Shares ENTIRE routing table</text>
  <text x='91' y='70' text-anchor='middle' font-size='8'>with NEIGHBORS only</text>
  <text x='91' y='86' text-anchor='middle' font-size='8' font-weight='bold' fill='#DC2626'>Count-to-Infinity Trap!</text>
  <text x='91' y='100' text-anchor='middle' font-size='7.8'>Fix: Split Horizon / Hold-Down</text>
  <text x='91' y='115' text-anchor='middle' font-size='8'>Max Hops = 15 (16=Unreach)</text>
  <text x='91' y='132' text-anchor='middle' font-size='8' font-weight='bold'>UDP Port 520 · Periodic 30s</text>

  <rect x='176' y='26' width='156' height='122' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='254' y='41' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#065F46'>Link State (OSPF)</text>
  <text x='254' y='57' text-anchor='middle' font-size='8'>Floods Link-State Packets (LSA)</text>
  <text x='254' y='70' text-anchor='middle' font-size='8'>to ALL routers in Area!</text>
  <text x='254' y='86' text-anchor='middle' font-size='8' font-weight='bold' fill='#0B6E73'>Global Topology Map +</text>
  <text x='254' y='100' text-anchor='middle' font-size='8' font-weight='bold' fill='#0B6E73'>Dijkstra SPF O(E log V)</text>
  <text x='254' y='115' text-anchor='middle' font-size='8'>Fast convergence, Loop-free</text>
  <text x='254' y='132' text-anchor='middle' font-size='8' font-weight='bold'>IP Protocol 89 · Bandwidth Metric</text>

  <line x1='344' y1='12' x2='344' y2='150' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#1D4ED8'>25. Devices: Collision vs Broadcast Domains</text>
  <rect x='358' y='26' width='105' height='54' rx='4' fill='#FEE2E2' stroke='#DC2626'/>
  <text x='410' y='42' text-anchor='middle' font-size='9' font-weight='bold' fill='#991B1B'>Hub / Repeater (L1)</text>
  <text x='410' y='57' text-anchor='middle' font-size='7.8'>1 Collision Domain</text>
  <text x='410' y='70' text-anchor='middle' font-size='7.8'>1 Broadcast Domain</text>

  <rect x='473' y='26' width='108' height='54' rx='4' fill='#FEF3C7' stroke='#D97706'/>
  <text x='527' y='42' text-anchor='middle' font-size='9' font-weight='bold' fill='#92400E'>Switch / Bridge (L2)</text>
  <text x='527' y='57' text-anchor='middle' font-size='7.8' font-weight='bold'>Breaks Collision (1/port)</text>
  <text x='527' y='70' text-anchor='middle' font-size='7.8'>1 Shared Broadcast Domain</text>

  <rect x='591' y='26' width='105' height='54' rx='4' fill='#DCFCE7' stroke='#15803D'/>
  <text x='643' y='42' text-anchor='middle' font-size='9' font-weight='bold' fill='#065F46'>Router (L3)</text>
  <text x='643' y='57' text-anchor='middle' font-size='7.8' font-weight='bold'>1 Collision / port</text>
  <text x='643' y='70' text-anchor='middle' font-size='7.8' font-weight='bold'>Breaks Broadcast (1/port)!</text>

  <rect x='358' y='88' width='338' height='60' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='527' y='105' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#0F294A'>Exam Example: 1 Router connecting Two 8-Port Switches (All Ports Populated)</text>
  <text x='527' y='121' text-anchor='middle' font-size='8.4'>Broadcast Domains = 2 (one per Router interface / VLAN!)  |  Gateway operates at Layer 7 (All layers)</text>
  <text x='527' y='136' text-anchor='middle' font-size='8.4' font-weight='bold' fill='#15803D'>Collision Domains = 16 Switch Port Links (every Switch port separates CSMA/CD collisions!)</text>
</svg></div>"""


def svg_tcp_udp_and_handshakes() -> str:
    """18. TCP/UDP Headers, 19. TCP 3-Way Handshake & 20. 4-Way Termination."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 176' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='166' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>18. TCP (20B) vs UDP (8B) Headers</text>
  <rect x='14' y='24' width='150' height='20' fill='#DBEAFE' stroke='#1D4ED8'/><text x='89' y='37' text-anchor='middle' font-size='8'>Source Port (16b)</text>
  <rect x='164' y='24' width='154' height='20' fill='#DBEAFE' stroke='#1D4ED8'/><text x='241' y='37' text-anchor='middle' font-size='8'>Dest Port (16b)</text>
  <rect x='14' y='44' width='304' height='19' fill='#EFF6FF' stroke='#1D4ED8'/><text x='166' y='57' text-anchor='middle' font-size='8' font-weight='bold'>Sequence Number (32 bits)</text>
  <rect x='14' y='63' width='304' height='19' fill='#EFF6FF' stroke='#1D4ED8'/><text x='166' y='76' text-anchor='middle' font-size='8' font-weight='bold'>Acknowledgment Number (32 bits)</text>
  <rect x='14' y='82' width='80' height='20' fill='#FEF3C7' stroke='#D97706'/><text x='54' y='95' text-anchor='middle' font-size='7.5'>HLEN(4)+Res</text>
  <rect x='94' y='82' width='104' height='20' fill='#FEE2E2' stroke='#DC2626'/><text x='146' y='95' text-anchor='middle' font-size='7.2' font-weight='bold'>U A P R S F (6 Flags)</text>
  <rect x='198' y='82' width='120' height='20' fill='#DCFCE7' stroke='#15803D'/><text x='258' y='95' text-anchor='middle' font-size='7.8'>Window Size (16b)</text>
  <rect x='14' y='102' width='150' height='19' fill='#F1F5F9' stroke='#475569'/><text x='89' y='115' text-anchor='middle' font-size='7.8'>TCP Checksum (16b)</text>
  <rect x='164' y='102' width='154' height='19' fill='#F1F5F9' stroke='#475569'/><text x='241' y='115' text-anchor='middle' font-size='7.8'>Urgent Ptr (16b)</text>

  <rect x='14' y='130' width='304' height='36' rx='4' fill='#ECFDF5' stroke='#15803D'/>
  <text x='166' y='144' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#065F46'>UDP Header = ONLY 8 Bytes (4 Fields x 2 Bytes):</text>
  <text x='166' y='158' text-anchor='middle' font-size='8'>Src Port (16b) | Dst Port (16b) | UDP Length (16b) | Checksum (16b)</text>

  <line x1='330' y1='12' x2='330' y2='168' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='520' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>19. 3-Way Handshake &amp; 20. 4-Way FIN Close</text>
  <!-- Timeline Left: 3-Way -->
  <rect x='344' y='26' width='174' height='140' rx='5' fill='#F8FAFC' stroke='#0D7377'/>
  <text x='431' y='40' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#0F294A'>Connection Setup (3-Way)</text>
  <text x='368' y='55' text-anchor='middle' font-size='8' font-weight='bold'>Client</text><line x1='368' y1='60' x2='368' y2='156' stroke='#1D4ED8' stroke-width='2'/>
  <text x='494' y='55' text-anchor='middle' font-size='8' font-weight='bold'>Server</text><line x1='494' y1='60' x2='494' y2='156' stroke='#15803D' stroke-width='2'/>
  <line x1='368' y1='70' x2='492' y2='92' stroke='#0F294A' stroke-width='1.5'/><polygon points='492,92 484,87 485,94' fill='#0F294A'/>
  <text x='431' y='76' text-anchor='middle' font-size='7.6' font-weight='bold'>1. SYN (seq=x)</text>
  <line x1='494' y1='102' x2='370' y2='124' stroke='#15803D' stroke-width='1.5'/><polygon points='370,124 378,119 377,126' fill='#15803D'/>
  <text x='431' y='108' text-anchor='middle' font-size='7.6' font-weight='bold'>2. SYN+ACK(x+1, y)</text>
  <line x1='368' y1='132' x2='492' y2='152' stroke='#0D7377' stroke-width='1.5'/><polygon points='492,152 484,147 485,154' fill='#0D7377'/>
  <text x='431' y='138' text-anchor='middle' font-size='7.6' font-weight='bold'>3. ACK (ack=y+1)</text>

  <!-- Timeline Right: 4-Way -->
  <rect x='528' y='26' width='170' height='140' rx='5' fill='#FFF1F2' stroke='#DC2626'/>
  <text x='613' y='40' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#991B1B'>Termination (4-Way FIN)</text>
  <text x='552' y='55' text-anchor='middle' font-size='8' font-weight='bold'>Client</text><line x1='552' y1='60' x2='552' y2='156' stroke='#1D4ED8' stroke-width='2'/>
  <text x='674' y='55' text-anchor='middle' font-size='8' font-weight='bold'>Server</text><line x1='674' y1='60' x2='674' y2='156' stroke='#15803D' stroke-width='2'/>
  <line x1='552' y1='68' x2='672' y2='84' stroke='#DC2626' stroke-width='1.4'/><text x='613' y='71' text-anchor='middle' font-size='7.4' font-weight='bold'>1. FIN</text>
  <line x1='674' y1='88' x2='554' y2='104' stroke='#475569' stroke-width='1.4'/><text x='613' y='92' text-anchor='middle' font-size='7.4' font-weight='bold'>2. ACK (Half-Close)</text>
  <line x1='674' y1='110' x2='554' y2='126' stroke='#DC2626' stroke-width='1.4'/><text x='613' y='113' text-anchor='middle' font-size='7.4' font-weight='bold'>3. FIN</text>
  <line x1='552' y1='132' x2='672' y2='148' stroke='#15803D' stroke-width='1.4'/><text x='613' y='136' text-anchor='middle' font-size='7.4' font-weight='bold'>4. ACK (TIME_WAIT)</text>
</svg></div>"""


def svg_congestion_and_buckets() -> str:
    """21. TCP Congestion Window (Slow Start + AIMD) & 22. Leaky Bucket vs Token Bucket."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 165' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>21. TCP Congestion Window: Slow Start + AIMD</text>
  <rect x='14' y='24' width='318' height='132' rx='5' fill='#F8FAFC' stroke='#CBD5E1'/>
  <line x1='45' y1='132' x2='315' y2='132' stroke='#475569' stroke-width='1.5'/>
  <line x1='45' y1='34' x2='45' y2='132' stroke='#475569' stroke-width='1.5'/>
  <line x1='45' y1='72' x2='315' y2='72' stroke='#DC2626' stroke-dasharray='4,3'/>
  <text x='180' y='68' text-anchor='middle' font-size='7.8' font-weight='bold' fill='#DC2626'>ssthresh Threshold Line</text>
  <!-- Exponential 1->2->4->8 (at x=55,85,115,140), linear up to 12 at x=220, timeout drop to 1 at 220, fast retransmit Reno halving at x=275 -->
  <polyline points='55,126 75,120 98,104 125,72' fill='none' stroke='#1D4ED8' stroke-width='2.3'/>
  <polyline points='125,72 205,40' fill='none' stroke='#15803D' stroke-width='2.3'/>
  <polyline points='205,40 205,126 245,72 285,54' fill='none' stroke='#DC2626' stroke-width='1.8'/>
  <text x='86' y='118' font-size='7.6' font-weight='bold' fill='#1D4ED8'>Slow Start (2^n)</text>
  <text x='166' y='46' font-size='7.6' font-weight='bold' fill='#15803D'>AIMD (+1/RTT)</text>
  <text x='246' y='118' font-size='7.5' font-weight='bold' fill='#DC2626'>Timeout: cwnd=1!</text>
  <text x='180' y='148' text-anchor='middle' font-size='7.8'>Tahoe: 3-dup ACK -&gt; cwnd=1 | Reno: 3-dup ACK -&gt; cwnd = ssthresh (Fast Recovery)</text>

  <line x1='344' y1='12' x2='344' y2='158' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>22. Traffic Shaping: Leaky Bucket vs Token Bucket</text>
  <rect x='358' y='26' width='162' height='130' rx='5' fill='#FFF7ED' stroke='#EA580C'/>
  <text x='439' y='41' text-anchor='middle' font-size='9' font-weight='bold' fill='#9A3412'>Leaky Bucket</text>
  <text x='439' y='57' text-anchor='middle' font-size='8'>Bursty In -> Rigid Constant Out</text>
  <polygon points='405,68 473,68 455,108 423,108' fill='#FDBA74' stroke='#C2410C' stroke-width='1.5'/>
  <text x='439' y='92' text-anchor='middle' font-size='8' font-weight='bold'>FIFO Queue</text>
  <line x1='439' y1='108' x2='439' y2='128' stroke='#0F294A' stroke-width='2'/>
  <text x='439' y='140' text-anchor='middle' font-size='7.8' font-weight='bold'>Fixed Rate r (No Bursts!)</text>
  <text x='439' y='151' text-anchor='middle' font-size='7.3'>Overflow packets dropped!</text>

  <rect x='530' y='26' width='166' height='130' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='613' y='41' text-anchor='middle' font-size='9' font-weight='bold' fill='#065F46'>Token Bucket</text>
  <text x='613' y='57' text-anchor='middle' font-size='8'>Tokens arrive at rate r (Cap B)</text>
  <rect x='575' y='68' width='76' height='40' rx='6' fill='#BBF7D0' stroke='#15803D' stroke-width='1.5'/>
  <text x='613' y='86' text-anchor='middle' font-size='8' font-weight='bold'>Saved Tokens</text>
  <text x='613' y='98' text-anchor='middle' font-size='7.5'>1 token = 1 Byte/Pkt</text>
  <text x='613' y='125' text-anchor='middle' font-size='7.8' font-weight='bold' fill='#065F46'>Allows Controlled Bursts!</text>
  <text x='613' y='141' text-anchor='middle' font-size='7.5'>Max Burst t = B / (S - r)</text>
</svg></div>"""


def svg_dns_and_email() -> str:
    """23. DNS Resolution (Iterative vs Recursive) & 24. Email Architecture (SMTP, POP3, IMAP)."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 156' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>23. DNS Query Resolution (Port 53 UDP/TCP)</text>
  <rect x='14' y='26' width='60' height='26' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='44' y='42' text-anchor='middle' font-size='8' font-weight='bold'>Client</text>
  <rect x='115' y='26' width='76' height='26' rx='4' fill='#0F294A'/><text x='153' y='42' text-anchor='middle' font-size='8' font-weight='bold' fill='#FFF'>Local DNS</text>
  <rect x='236' y='24' width='90' height='20' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='281' y='37' text-anchor='middle' font-size='7.8' font-weight='bold'>Root (.) Server</text>
  <rect x='236' y='52' width='90' height='20' rx='3' fill='#DCFCE7' stroke='#15803D'/><text x='281' y='65' text-anchor='middle' font-size='7.8' font-weight='bold'>TLD (.org/.in)</text>
  <rect x='236' y='80' width='90' height='20' rx='3' fill='#EDE9FE' stroke='#7E22CE'/><text x='281' y='93' text-anchor='middle' font-size='7.8' font-weight='bold'>Authoritative</text>
  <line x1='74' y1='39' x2='115' y2='39' stroke='#1D4ED8' stroke-width='1.5'/><text x='94' y='34' text-anchor='middle' font-size='7'>Recursive</text>
  <line x1='191' y1='34' x2='236' y2='34' stroke='#D97706'/><line x1='191' y1='42' x2='236' y2='62' stroke='#15803D'/><line x1='191' y1='46' x2='236' y2='90' stroke='#7E22CE'/>
  <text x='172' y='118' text-anchor='middle' font-size='8' font-weight='bold' fill='#0B6E73'>Local DNS performs Iterative steps (Root -&gt; TLD -&gt; Auth)</text>
  <text x='172' y='133' text-anchor='middle' font-size='7.8'>Records: A(IPv4) | AAAA(IPv6) | MX(Mail) | CNAME(Alias) | PTR(Rev)</text>

  <line x1='344' y1='12' x2='344' y2='148' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>24. Email Architecture: Push (SMTP) vs Pull (POP3/IMAP)</text>
  <rect x='358' y='36' width='68' height='36' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='392' y='57' text-anchor='middle' font-size='8' font-weight='bold'>Sender UA</text>
  <rect x='452' y='36' width='74' height='36' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='489' y='52' text-anchor='middle' font-size='8' font-weight='bold'>Sender Mail</text><text x='489' y='64' text-anchor='middle' font-size='7.5'>Server</text>
  <rect x='552' y='36' width='74' height='36' rx='4' fill='#DCFCE7' stroke='#15803D'/><text x='589' y='52' text-anchor='middle' font-size='8' font-weight='bold'>Recv Mail</text><text x='589' y='64' text-anchor='middle' font-size='7.5'>Mailbox</text>
  <rect x='644' y='36' width='54' height='36' rx='4' fill='#EDE9FE' stroke='#7E22CE'/><text x='671' y='57' text-anchor='middle' font-size='8' font-weight='bold'>Recv UA</text>
  <line x1='426' y1='54' x2='452' y2='54' stroke='#D97706' stroke-width='1.5'/><text x='439' y='49' text-anchor='middle' font-size='7'>SMTP</text>
  <line x1='526' y1='54' x2='552' y2='54' stroke='#15803D' stroke-width='1.5'/><text x='539' y='49' text-anchor='middle' font-size='7'>SMTP:25</text>
  <line x1='626' y1='54' x2='644' y2='54' stroke='#7E22CE' stroke-width='1.5'/><text x='635' y='49' text-anchor='middle' font-size='6.8'>Pull</text>
  <rect x='358' y='88' width='340' height='58' rx='4' fill='#F8FAFC' stroke='#CBD5E1'/>
  <text x='528' y='103' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#0F294A'>SMTP = PUSH (Port 25/587)  |  POP3 = PULL (110, Downloads &amp; Deletes default)</text>
  <text x='528' y='118' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#065F46'>IMAP = PULL (143, Syncs folders on server across Phone + Laptop!)</text>
  <text x='528' y='133' text-anchor='middle' font-size='7.8'>MIME converts non-ASCII images/PDF attachments into ASCII text for SMTP!</text>
</svg></div>"""


def svg_wireless_security_sdn() -> str:
    """26. Wireless (BSS/Hidden Terminal), 27. Symmetric vs Asymmetric Crypto, 28. SDN Architecture."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 154' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='110' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#0F294A'>26. Hidden Terminal (CSMA/CA)</text>
  <rect x='12' y='24' width='196' height='120' rx='5' fill='#FFFBEB' stroke='#D97706'/>
  <circle cx='42' cy='62' r='11' fill='#DBEAFE' stroke='#1D4ED8'/><text x='42' y='65' text-anchor='middle' font-size='8.5' font-weight='bold'>A</text>
  <circle cx='110' cy='62' r='12' fill='#15803D'/><text x='110' y='65' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>AP</text>
  <circle cx='178' cy='62' r='11' fill='#FEE2E2' stroke='#DC2626'/><text x='178' y='65' text-anchor='middle' font-size='8.5' font-weight='bold'>C</text>
  <line x1='53' y1='62' x2='98' y2='62' stroke='#1D4ED8' stroke-width='1.5'/><line x1='167' y1='62' x2='122' y2='62' stroke='#DC2626' stroke-width='1.5'/>
  <text x='110' y='92' text-anchor='middle' font-size='7.8' font-weight='bold' fill='#991B1B'>A &amp; C cannot hear each other!</text>
  <text x='110' y='107' text-anchor='middle' font-size='7.8'>Collide at AP -&gt; Fixed by</text>
  <text x='110' y='121' text-anchor='middle' font-size='8' font-weight='bold' fill='#065F46'>RTS / CTS + NAV Timer (802.11)</text>

  <line x1='220' y1='12' x2='220' y2='146' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='345' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#7E22CE'>27. Symmetric vs Asymmetric Crypto</text>
  <rect x='232' y='24' width='226' height='56' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='345' y='38' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#1E3A8A'>Symmetric (AES/DES): 1 Shared Key</text>
  <text x='345' y='52' text-anchor='middle' font-size='7.8'>Fast bulk data · Needs secure key distribution</text>
  <text x='345' y='66' text-anchor='middle' font-size='7.5'>N users = N(N-1)/2 symmetric keys</text>
  <rect x='232' y='88' width='226' height='56' rx='5' fill='#FAF5FF' stroke='#7E22CE'/>
  <text x='345' y='102' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#6B21A8'>Asymmetric (RSA/ECC): Public + Private</text>
  <text x='345' y='116' text-anchor='middle' font-size='7.8'>Confidentiality: Encrypt w/ Receiver PUBLIC key</text>
  <text x='345' y='130' text-anchor='middle' font-size='7.8' font-weight='bold'>Signature: Sign w/ Sender PRIVATE key (2N keys total)</text>

  <line x1='470' y1='12' x2='470' y2='146' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='590' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#0B6E73'>28. SDN Architecture Planes</text>
  <rect x='484' y='26' width='212' height='28' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='590' y='44' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#1E3A8A'>Application Plane (Northbound API)</text>
  <rect x='484' y='62' width='212' height='34' rx='4' fill='#0B6E73'/>
  <text x='590' y='78' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Control Plane: Central SDN Controller</text>
  <text x='590' y='90' text-anchor='middle' font-size='7.4' fill='#CCFBF1'>Southbound OpenFlow API</text>
  <rect x='484' y='104' width='212' height='36' rx='4' fill='#0F294A'/>
  <text x='590' y='121' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Data Plane: Programmable Switches</text>
  <text x='590' y='133' text-anchor='middle' font-size='7.4' fill='#E2E8F0'>Match-Action Flow Tables only</text>
</svg></div>"""
