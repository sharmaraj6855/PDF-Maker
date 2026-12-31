"""Clean 3D-styled Cambria SVG vector diagrams for NCERT Class 11 & Class 12 CS Notes & MCQs."""
from __future__ import annotations


def svg_11_computer_block() -> str:
    return (
        "<svg viewBox='0 0 640 165' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<defs>"
        "<linearGradient id='gNavy' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#1E3A8A'/><stop offset='100%' stop-color='#0F294A'/></linearGradient>"
        "<linearGradient id='gBlue' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#E0F2FE'/><stop offset='100%' stop-color='#BAE6FD'/></linearGradient>"
        "<linearGradient id='gTeal' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#CCFBF1'/><stop offset='100%' stop-color='#99F6E4'/></linearGradient>"
        "<linearGradient id='gAmb' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#FEF3C7'/><stop offset='100%' stop-color='#FDE68A'/></linearGradient>"
        "</defs>"
        "<rect x='2' y='2' width='636' height='161' rx='8' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='18' text-anchor='middle' font-size='10.5' font-weight='700' fill='#0F294A'>Fig 1.1: Block Diagram of a Computer System (Von Neumann Architecture)</text>"
        # Input Unit
        "<rect x='18' y='48' width='105' height='46' rx='6' fill='url(#gBlue)' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='70.5' y='67' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Input Unit</text>"
        "<text x='70.5' y='82' text-anchor='middle' font-size='7.8' fill='#334155'>Keyboard, Mouse, Mic</text>"
        # CPU Outer Box
        "<rect x='165' y='30' width='310' height='80' rx='8' fill='#EFF6FF' stroke='#1E3A8A' stroke-width='1.8'/>"
        "<text x='320' y='44' text-anchor='middle' font-size='9.5' font-weight='700' fill='#1E3A8A'>Central Processing Unit (CPU)</text>"
        # Control Unit, ALU, Registers
        "<rect x='178' y='52' width='86' height='48' rx='5' fill='url(#gAmb)' stroke='#D97706' stroke-width='1.3'/>"
        "<text x='221' y='71' text-anchor='middle' font-size='8.8' font-weight='700' fill='#92400E'>Control Unit</text>"
        "<text x='221' y='84' text-anchor='middle' font-size='7.5' fill='#78350F'>CU (Signals)</text>"
        "<rect x='276' y='52' width='88' height='48' rx='5' fill='url(#gTeal)' stroke='#0D7377' stroke-width='1.3'/>"
        "<text x='320' y='71' text-anchor='middle' font-size='8.8' font-weight='700' fill='#0F766E'>ALU</text>"
        "<text x='320' y='84' text-anchor='middle' font-size='7.5' fill='#115E59'>Math &amp; Logic</text>"
        "<rect x='376' y='52' width='86' height='48' rx='5' fill='url(#gBlue)' stroke='#0369A1' stroke-width='1.3'/>"
        "<text x='419' y='71' text-anchor='middle' font-size='8.8' font-weight='700' fill='#0369A1'>Registers</text>"
        "<text x='419' y='84' text-anchor='middle' font-size='7.5' fill='#075985'>Fastest CPU Mem</text>"
        # Output Unit
        "<rect x='517' y='48' width='105' height='46' rx='6' fill='url(#gTeal)' stroke='#059669' stroke-width='1.5'/>"
        "<text x='569.5' y='67' text-anchor='middle' font-size='9.5' font-weight='700' fill='#065F46'>Output Unit</text>"
        "<text x='569.5' y='82' text-anchor='middle' font-size='7.8' fill='#334155'>Monitor, Printer</text>"
        # Primary & Secondary Memory
        "<rect x='185' y='122' width='125' height='32' rx='5' fill='url(#gNavy)'/>"
        "<text x='247.5' y='136' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFFFFF'>Primary Memory</text>"
        "<text x='247.5' y='148' text-anchor='middle' font-size='7.3' fill='#BAE6FD'>RAM (Volatile) &amp; ROM</text>"
        "<rect x='345' y='122' width='130' height='32' rx='5' fill='#334155'/>"
        "<text x='410' y='136' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFFFFF'>Secondary Memory</text>"
        "<text x='410' y='148' text-anchor='middle' font-size='7.3' fill='#E2E8F0'>SSD, HDD, Pen Drive</text>"
        # Arrows
        "<line x1='123' y1='71' x2='163' y2='71' stroke='#0369A1' stroke-width='1.8'/><polygon points='165,71 158,67 158,75' fill='#0369A1'/>"
        "<line x1='475' y1='71' x2='515' y2='71' stroke='#059669' stroke-width='1.8'/><polygon points='517,71 510,67 510,75' fill='#059669'/>"
        "<line x1='247.5' y1='110' x2='247.5' y2='122' stroke='#1E3A8A' stroke-width='1.6'/>"
        "<line x1='310' y1='138' x2='345' y2='138' stroke='#475569' stroke-width='1.5' stroke-dasharray='3,2'/>"
        "<text x='320' y='119' text-anchor='middle' font-size='7.3' font-weight='700' fill='#0369A1'>System Bus (Data + Address + Control)</text>"
        "</svg>"
    )


def svg_11_flowchart_symbols() -> str:
    return (
        "<svg viewBox='0 0 640 92' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='88' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='16' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>NCERT Ch 4: Standard Flowchart Symbols (Must Memorize Shapes)</text>"
        # Start/Stop
        "<rect x='18' y='28' width='86' height='30' rx='15' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>"
        "<text x='61' y='46' text-anchor='middle' font-size='8.2' font-weight='700' fill='#065F46'>Start / Stop</text>"
        "<text x='61' y='74' text-anchor='middle' font-size='7.5' fill='#334155'>Terminator (Oval)</text>"
        # Input/Output
        "<polygon points='136,28 222,28 210,58 124,58' fill='#E0F2FE' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='173' y='46' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0F294A'>Input / Print</text>"
        "<text x='173' y='74' text-anchor='middle' font-size='7.5' fill='#334155'>Parallelogram</text>"
        # Process
        "<rect x='250' y='28' width='90' height='30' rx='3' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>"
        "<text x='295' y='46' text-anchor='middle' font-size='8.2' font-weight='700' fill='#92400E'>x = a + b</text>"
        "<text x='295' y='74' text-anchor='middle' font-size='7.5' fill='#334155'>Process (Rect)</text>"
        # Decision
        "<polygon points='415,24 468,43 415,62 362,43' fill='#F3E8FF' stroke='#7C3AED' stroke-width='1.5'/>"
        "<text x='415' y='46' text-anchor='middle' font-size='8.0' font-weight='700' fill='#5B21B6'>a &gt; b?</text>"
        "<text x='415' y='74' text-anchor='middle' font-size='7.5' fill='#334155'>Decision (Diamond)</text>"
        # Flowline & Connector
        "<line x1='500' y1='43' x2='552' y2='43' stroke='#0F294A' stroke-width='1.8'/><polygon points='556,43 548,39 548,47' fill='#0F294A'/>"
        "<text x='528' y='74' text-anchor='middle' font-size='7.5' fill='#334155'>Flowline</text>"
        "<circle cx='595' cy='43' r='13' fill='#F1F5F9' stroke='#0F294A' stroke-width='1.5'/>"
        "<text x='595' y='46' text-anchor='middle' font-size='8.0' font-weight='700' fill='#0F294A'>A</text>"
        "<text x='595' y='74' text-anchor='middle' font-size='7.5' fill='#334155'>Connector</text>"
        "</svg>"
    )


def svg_11_logic_gates() -> str:
    return (
        "<svg viewBox='0 0 640 86' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='82' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='15' text-anchor='middle' font-size='9.3' font-weight='700' fill='#0F294A'>Boolean Logic Gates (BSEB Unit-I Standard Symbols &amp; Expressions)</text>"
        # AND
        "<path d='M36 28 L52 28 A14 14 0 0 1 52 56 L36 56 Z' fill='#E0F2FE' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='52' y='72' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0369A1'>AND (A·B)</text>"
        # OR
        "<path d='M132 28 Q144 42 132 56 Q156 56 170 42 Q156 28 132 28 Z' fill='#CCFBF1' stroke='#0D7377' stroke-width='1.5'/>"
        "<text x='150' y='72' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0D7377'>OR (A+B)</text>"
        # NOT
        "<polygon points='234,28 262,42 234,56' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>"
        "<circle cx='266' cy='42' r='3.5' fill='#FFF' stroke='#D97706' stroke-width='1.5'/>"
        "<text x='250' y='72' text-anchor='middle' font-size='7.6' font-weight='700' fill='#92400E'>NOT (A')</text>"
        # NAND
        "<path d='M330 28 L346 28 A14 14 0 0 1 346 56 L330 56 Z' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>"
        "<circle cx='364' cy='42' r='3.5' fill='#FFF' stroke='#059669' stroke-width='1.5'/>"
        "<text x='348' y='72' text-anchor='middle' font-size='7.6' font-weight='700' fill='#065F46'>NAND (Universal)</text>"
        # NOR
        "<path d='M442 28 Q454 42 442 56 Q466 56 480 42 Q466 28 442 28 Z' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>"
        "<circle cx='484' cy='42' r='3.5' fill='#FFF' stroke='#059669' stroke-width='1.5'/>"
        "<text x='464' y='72' text-anchor='middle' font-size='7.6' font-weight='700' fill='#065F46'>NOR (Universal)</text>"
        # XOR
        "<path d='M542 28 Q554 42 542 56' fill='none' stroke='#7C3AED' stroke-width='1.5'/>"
        "<path d='M548 28 Q560 42 548 56 Q572 56 586 42 Q572 28 548 28 Z' fill='#F3E8FF' stroke='#7C3AED' stroke-width='1.5'/>"
        "<text x='564' y='72' text-anchor='middle' font-size='7.6' font-weight='700' fill='#5B21B6'>XOR (A⊕B)</text>"
        "</svg>"
    )


def svg_12_exception_flow() -> str:
    return (
        "<svg viewBox='0 0 640 94' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='90' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='15' text-anchor='middle' font-size='9.3' font-weight='700' fill='#0F294A'>NCERT Class 12 Ch 1: Python try - except - else - finally Execution Flow</text>"
        "<rect x='20' y='34' width='115' height='36' rx='6' fill='#E0F2FE' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='77.5' y='50' text-anchor='middle' font-size='8.8' font-weight='700' fill='#0F294A'>try block</text>"
        "<text x='77.5' y='62' text-anchor='middle' font-size='7.3' fill='#334155'>Risky code runs</text>"
        # Error path
        "<rect x='205' y='22' width='135' height='28' rx='5' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.4'/>"
        "<text x='272.5' y='39' text-anchor='middle' font-size='8.2' font-weight='700' fill='#991B1B'>except (If Error)</text>"
        # Success path
        "<rect x='205' y='56' width='135' height='28' rx='5' fill='#DCFCE7' stroke='#059669' stroke-width='1.4'/>"
        "<text x='272.5' y='73' text-anchor='middle' font-size='8.2' font-weight='700' fill='#065F46'>else (If No Error)</text>"
        # Finally
        "<rect x='420' y='34' width='198' height='36' rx='6' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/>"
        "<text x='519' y='50' text-anchor='middle' font-size='8.8' font-weight='700' fill='#92400E'>finally block (ALWAYS Runs)</text>"
        "<text x='519' y='62' text-anchor='middle' font-size='7.3' fill='#78350F'>Close files, release DB/locks</text>"
        # Arrows
        "<polyline points='135,44 168,44 168,36 203,36' fill='none' stroke='#DC2626' stroke-width='1.5'/>"
        "<polyline points='135,60 168,60 168,70 203,70' fill='none' stroke='#059669' stroke-width='1.5'/>"
        "<polyline points='340,36 382,36 382,46 418,46' fill='none' stroke='#D97706' stroke-width='1.5'/>"
        "<polyline points='340,70 382,70 382,58 418,58' fill='none' stroke='#D97706' stroke-width='1.5'/>"
        "</svg>"
    )


def svg_12_stack_queue() -> str:
    return (
        "<svg viewBox='0 0 640 108' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='104' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='155' y='17' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Ch 3: STACK — LIFO (Last-In First-Out)</text>"
        "<text x='475' y='17' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0D7377'>Ch 4: QUEUE — FIFO (First-In First-Out)</text>"
        # Stack U-tube
        "<polyline points='110,28 110,96 200,96 200,28' fill='none' stroke='#0F294A' stroke-width='2'/>"
        "<rect x='116' y='74' width='78' height='18' rx='3' fill='#DBEAFE' stroke='#0369A1'/><text x='155' y='86' text-anchor='middle' font-size='8' font-weight='700' fill='#0F294A'>10 (Bottom)</text>"
        "<rect x='116' y='53' width='78' height='18' rx='3' fill='#BAE6FD' stroke='#0369A1'/><text x='155' y='65' text-anchor='middle' font-size='8' font-weight='700' fill='#0F294A'>20</text>"
        "<rect x='116' y='32' width='78' height='18' rx='3' fill='#059669'/><text x='155' y='44' text-anchor='middle' font-size='8' font-weight='700' fill='#FFFFFF'>30 (TOP)</text>"
        "<text x='60' y='44' text-anchor='middle' font-size='8' font-weight='700' fill='#059669'>PUSH →</text>"
        "<text x='246' y='44' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>← POP (TOP)</text>"
        # Divider
        "<line x1='310' y1='14' x2='310' y2='96' stroke='#CBD5E1' stroke-dasharray='4,2'/>"
        # Queue Horizontal pipe
        "<line x1='365' y1='42' x2='585' y2='42' stroke='#0D7377' stroke-width='2'/>"
        "<line x1='365' y1='72' x2='585' y2='72' stroke='#0D7377' stroke-width='2'/>"
        "<rect x='375' y='46' width='58' height='22' rx='3' fill='#059669'/><text x='404' y='60' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>10 (Front)</text>"
        "<rect x='442' y='46' width='58' height='22' rx='3' fill='#CCFBF1' stroke='#0D7377'/><text x='471' y='60' text-anchor='middle' font-size='8' font-weight='700' fill='#0F766E'>20</text>"
        "<rect x='509' y='46' width='66' height='22' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='542' y='60' text-anchor='middle' font-size='8' font-weight='700' fill='#92400E'>30 (Rear)</text>"
        "<text x='404' y='90' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>← DEQUEUE (Front)</text>"
        "<text x='542' y='90' text-anchor='middle' font-size='8' font-weight='700' fill='#059669'>ENQUEUE (Rear) →</text>"
        "</svg>"
    )


def svg_12_topologies() -> str:
    return (
        "<svg viewBox='0 0 640 94' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='90' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='15' text-anchor='middle' font-size='9.3' font-weight='700' fill='#0F294A'>Ch 10: Network Topologies (Bus, Star, Ring, Mesh)</text>"
        # Bus
        "<line x1='24' y1='46' x2='130' y2='46' stroke='#0F294A' stroke-width='2.2'/>"
        "<line x1='44' y1='46' x2='44' y2='30' stroke='#0369A1' stroke-width='1.4'/><circle cx='44' cy='28' r='5' fill='#BAE6FD' stroke='#0369A1'/>"
        "<line x1='77' y1='46' x2='77' y2='62' stroke='#0369A1' stroke-width='1.4'/><circle cx='77' cy='64' r='5' fill='#BAE6FD' stroke='#0369A1'/>"
        "<line x1='110' y1='46' x2='110' y2='30' stroke='#0369A1' stroke-width='1.4'/><circle cx='110' cy='28' r='5' fill='#BAE6FD' stroke='#0369A1'/>"
        "<text x='77' y='82' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0F294A'>Bus (Backbone)</text>"
        # Star
        "<line x1='235' y1='46' x2='205' y2='28' stroke='#0D7377' stroke-width='1.3'/>"
        "<line x1='235' y1='46' x2='265' y2='28' stroke='#0D7377' stroke-width='1.3'/>"
        "<line x1='235' y1='46' x2='205' y2='64' stroke='#0D7377' stroke-width='1.3'/>"
        "<line x1='235' y1='46' x2='265' y2='64' stroke='#0D7377' stroke-width='1.3'/>"
        "<circle cx='235' cy='46' r='8' fill='#059669'/><text x='235' y='49' text-anchor='middle' font-size='6.5' fill='#FFF'>HUB</text>"
        "<circle cx='205' cy='28' r='5' fill='#CCFBF1' stroke='#0D7377'/><circle cx='265' cy='28' r='5' fill='#CCFBF1' stroke='#0D7377'/>"
        "<circle cx='205' cy='64' r='5' fill='#CCFBF1' stroke='#0D7377'/><circle cx='265' cy='64' r='5' fill='#CCFBF1' stroke='#0D7377'/>"
        "<text x='235' y='82' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0D7377'>Star (Central Switch)</text>"
        # Ring
        "<circle cx='395' cy='46' r='20' fill='none' stroke='#D97706' stroke-width='1.8'/>"
        "<circle cx='395' cy='26' r='5' fill='#FEF3C7' stroke='#D97706'/><circle cx='415' cy='46' r='5' fill='#FEF3C7' stroke='#D97706'/>"
        "<circle cx='395' cy='66' r='5' fill='#FEF3C7' stroke='#D97706'/><circle cx='375' cy='46' r='5' fill='#FEF3C7' stroke='#D97706'/>"
        "<text x='395' y='82' text-anchor='middle' font-size='7.8' font-weight='700' fill='#92400E'>Ring (Unidirectional)</text>"
        # Mesh
        "<line x1='520' y1='28' x2='590' y2='28' stroke='#7C3AED' stroke-width='1.2'/>"
        "<line x1='520' y1='64' x2='590' y2='64' stroke='#7C3AED' stroke-width='1.2'/>"
        "<line x1='520' y1='28' x2='520' y2='64' stroke='#7C3AED' stroke-width='1.2'/>"
        "<line x1='590' y1='28' x2='590' y2='64' stroke='#7C3AED' stroke-width='1.2'/>"
        "<line x1='520' y1='28' x2='590' y2='64' stroke='#7C3AED' stroke-width='1.2'/>"
        "<line x1='590' y1='28' x2='520' y2='64' stroke='#7C3AED' stroke-width='1.2'/>"
        "<circle cx='520' cy='28' r='5' fill='#F3E8FF' stroke='#7C3AED'/><circle cx='590' cy='28' r='5' fill='#F3E8FF' stroke='#7C3AED'/>"
        "<circle cx='520' cy='64' r='5' fill='#F3E8FF' stroke='#7C3AED'/><circle cx='590' cy='64' r='5' fill='#F3E8FF' stroke='#7C3AED'/>"
        "<text x='555' y='82' text-anchor='middle' font-size='7.8' font-weight='700' fill='#5B21B6'>Mesh (n(n-1)/2 cables)</text>"
        "</svg>"
    )
