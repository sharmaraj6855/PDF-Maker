"""Clean 3D-styled Cambria SVG diagrams for SCERT Bihar Class 11 & 12 CS Notes & MCQs."""
from __future__ import annotations


def svg_scert11_cpp_exec() -> str:
    return (
        "<svg viewBox='0 0 640 94' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='90' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='16' text-anchor='middle' font-size='9.3' font-weight='700' fill='#0F294A'>SCERT XI Unit 3: C++ Compilation &amp; Execution Pipeline</text>"
        "<rect x='16' y='30' width='98' height='42' rx='5' fill='#E0F2FE' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='65' y='48' text-anchor='middle' font-size='8.4' font-weight='700' fill='#0F294A'>Source Code</text>"
        "<text x='65' y='62' text-anchor='middle' font-size='7.4' fill='#334155'>prog.cpp</text>"
        "<line x1='114' y1='51' x2='132' y2='51' stroke='#0F294A' stroke-width='1.6'/><polygon points='135,51 128,47 128,55' fill='#0F294A'/>"
        "<rect x='136' y='30' width='104' height='42' rx='5' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>"
        "<text x='188' y='48' text-anchor='middle' font-size='8.4' font-weight='700' fill='#92400E'>Preprocessor</text>"
        "<text x='188' y='62' text-anchor='middle' font-size='7.4' fill='#78350F'>#include / #define</text>"
        "<line x1='240' y1='51' x2='258' y2='51' stroke='#0F294A' stroke-width='1.6'/><polygon points='261,51 254,47 254,55' fill='#0F294A'/>"
        "<rect x='262' y='30' width='106' height='42' rx='5' fill='#CCFBF1' stroke='#0D7377' stroke-width='1.5'/>"
        "<text x='315' y='48' text-anchor='middle' font-size='8.4' font-weight='700' fill='#0F766E'>C++ Compiler</text>"
        "<text x='315' y='62' text-anchor='middle' font-size='7.4' fill='#115E59'>Checks Syntax -> .obj</text>"
        "<line x1='368' y1='51' x2='386' y2='51' stroke='#0F294A' stroke-width='1.6'/><polygon points='389,51 382,47 382,55' fill='#0F294A'/>"
        "<rect x='390' y='30' width='104' height='42' rx='5' fill='#F3E8FF' stroke='#7C3AED' stroke-width='1.5'/>"
        "<text x='442' y='48' text-anchor='middle' font-size='8.4' font-weight='700' fill='#5B21B6'>Linker</text>"
        "<text x='442' y='62' text-anchor='middle' font-size='7.4' fill='#4C1D95'>+ iostream Lib -> .exe</text>"
        "<line x1='494' y1='51' x2='512' y2='51' stroke='#059669' stroke-width='1.6'/><polygon points='515,51 508,47 508,55' fill='#059669'/>"
        "<rect x='516' y='30' width='108' height='42' rx='5' fill='#059669'/>"
        "<text x='570' y='48' text-anchor='middle' font-size='8.4' font-weight='700' fill='#FFFFFF'>Loader &amp; Run</text>"
        "<text x='570' y='62' text-anchor='middle' font-size='7.4' fill='#ECFDF5'>CPU executes RAM</text>"
        "</svg>"
    )


def svg_scert11_loops() -> str:
    return (
        "<svg viewBox='0 0 640 94' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='90' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='160' y='16' text-anchor='middle' font-size='9.0' font-weight='700' fill='#0369A1'>Entry-Controlled: for / while (Check First)</text>"
        "<text x='480' y='16' text-anchor='middle' font-size='9.0' font-weight='700' fill='#D97706'>Exit-Controlled: do-while (Runs At Least ONCE)</text>"
        "<rect x='24' y='32' width='102' height='36' rx='6' fill='#E0F2FE' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='75' y='53' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0F294A'>Test Condition?</text>"
        "<line x1='126' y1='50' x2='176' y2='50' stroke='#059669' stroke-width='1.6'/><polygon points='178,50 171,46 171,54' fill='#059669'/>"
        "<text x='151' y='44' text-anchor='middle' font-size='7.2' font-weight='700' fill='#059669'>True</text>"
        "<rect x='178' y='32' width='106' height='36' rx='6' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>"
        "<text x='231' y='53' text-anchor='middle' font-size='8.2' font-weight='700' fill='#065F46'>Loop Body (0+)</text>"
        "<line x1='320' y1='12' x2='320' y2='82' stroke='#CBD5E1' stroke-dasharray='4,2'/>"
        "<rect x='352' y='32' width='112' height='36' rx='6' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>"
        "<text x='408' y='53' text-anchor='middle' font-size='8.2' font-weight='700' fill='#92400E'>Loop Body (1+)</text>"
        "<line x1='464' y1='50' x2='502' y2='50' stroke='#0F294A' stroke-width='1.6'/><polygon points='504,50 497,46 497,54' fill='#0F294A'/>"
        "<rect x='504' y='32' width='116' height='36' rx='6' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.5'/>"
        "<text x='562' y='53' text-anchor='middle' font-size='8.2' font-weight='700' fill='#991B1B'>while(cond); at End</text>"
        "</svg>"
    )


def svg_scert12_inheritance() -> str:
    return (
        "<svg viewBox='0 0 640 100' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='96' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='15' text-anchor='middle' font-size='9.3' font-weight='700' fill='#0F294A'>SCERT XII Ch 4: Five Types of Inheritance in C++</text>"
        # Single
        "<rect x='28' y='25' width='52' height='18' rx='4' fill='#0F294A'/><text x='54' y='37' text-anchor='middle' font-size='7.8' fill='#FFF'>A</text>"
        "<line x1='54' y1='43' x2='54' y2='56' stroke='#0369A1' stroke-width='1.5'/>"
        "<rect x='28' y='56' width='52' height='18' rx='4' fill='#0369A1'/><text x='54' y='68' text-anchor='middle' font-size='7.8' fill='#FFF'>B</text>"
        "<text x='54' y='89' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0F294A'>Single</text>"
        # Multilevel
        "<rect x='146' y='22' width='44' height='15' rx='3' fill='#0F294A'/><text x='168' y='32' text-anchor='middle' font-size='7.3' fill='#FFF'>A</text>"
        "<line x1='168' y1='37' x2='168' y2='45' stroke='#0D7377' stroke-width='1.3'/>"
        "<rect x='146' y='45' width='44' height='15' rx='3' fill='#0D7377'/><text x='168' y='55' text-anchor='middle' font-size='7.3' fill='#FFF'>B</text>"
        "<line x1='168' y1='60' x2='168' y2='67' stroke='#0D7377' stroke-width='1.3'/>"
        "<rect x='146' y='67' width='44' height='15' rx='3' fill='#059669'/><text x='168' y='77' text-anchor='middle' font-size='7.3' fill='#FFF'>C</text>"
        "<text x='168' y='92' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0D7377'>Multilevel</text>"
        # Multiple
        "<rect x='244' y='25' width='42' height='18' rx='4' fill='#0F294A'/><text x='265' y='37' text-anchor='middle' font-size='7.5' fill='#FFF'>A</text>"
        "<rect x='304' y='25' width='42' height='18' rx='4' fill='#0F294A'/><text x='325' y='37' text-anchor='middle' font-size='7.5' fill='#FFF'>B</text>"
        "<line x1='265' y1='43' x2='295' y2='56' stroke='#7C3AED' stroke-width='1.4'/>"
        "<line x1='325' y1='43' x2='295' y2='56' stroke='#7C3AED' stroke-width='1.4'/>"
        "<rect x='272' y='56' width='46' height='18' rx='4' fill='#7C3AED'/><text x='295' y='68' text-anchor='middle' font-size='7.5' fill='#FFF'>C</text>"
        "<text x='295' y='89' text-anchor='middle' font-size='7.5' font-weight='700' fill='#5B21B6'>Multiple</text>"
        # Hierarchical
        "<rect x='408' y='25' width='46' height='18' rx='4' fill='#0F294A'/><text x='431' y='37' text-anchor='middle' font-size='7.5' fill='#FFF'>A</text>"
        "<line x1='431' y1='43' x2='402' y2='56' stroke='#D97706' stroke-width='1.4'/>"
        "<line x1='431' y1='43' x2='460' y2='56' stroke='#D97706' stroke-width='1.4'/>"
        "<rect x='382' y='56' width='40' height='18' rx='4' fill='#D97706'/><text x='402' y='68' text-anchor='middle' font-size='7.5' fill='#FFF'>B</text>"
        "<rect x='440' y='56' width='40' height='18' rx='4' fill='#D97706'/><text x='460' y='68' text-anchor='middle' font-size='7.5' fill='#FFF'>C</text>"
        "<text x='431' y='89' text-anchor='middle' font-size='7.5' font-weight='700' fill='#92400E'>Hierarchical</text>"
        # Hybrid
        "<rect x='542' y='22' width='44' height='14' rx='3' fill='#0F294A'/><text x='564' y='32' text-anchor='middle' font-size='7.2' fill='#FFF'>A (Virt)</text>"
        "<line x1='564' y1='36' x2='536' y2='46' stroke='#DC2626' stroke-width='1.2'/>"
        "<line x1='564' y1='36' x2='592' y2='46' stroke='#DC2626' stroke-width='1.2'/>"
        "<rect x='518' y='46' width='36' height='14' rx='3' fill='#0369A1'/><text x='536' y='56' text-anchor='middle' font-size='7.2' fill='#FFF'>B</text>"
        "<rect x='574' y='46' width='36' height='14' rx='3' fill='#0369A1'/><text x='592' y='56' text-anchor='middle' font-size='7.2' fill='#FFF'>C</text>"
        "<line x1='536' y1='60' x2='564' y2='69' stroke='#DC2626' stroke-width='1.2'/>"
        "<line x1='592' y1='60' x2='564' y2='69' stroke='#DC2626' stroke-width='1.2'/>"
        "<rect x='544' y='69' width='40' height='14' rx='3' fill='#DC2626'/><text x='564' y='79' text-anchor='middle' font-size='7.2' fill='#FFF'>D</text>"
        "<text x='564' y='93' text-anchor='middle' font-size='7.4' font-weight='700' fill='#991B1B'>Hybrid/Diamond</text>"
        "</svg>"
    )


def svg_scert12_kmap_3var() -> str:
    return (
        "<svg viewBox='0 0 640 112' width='560' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='2' y='2' width='636' height='108' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='320' y='16' text-anchor='middle' font-size='9.3' font-weight='700' fill='#0F294A'>SCERT XII Ch 11: 3-Variable Karnaugh Map (Gray Code Order: 00, 01, 11, 10)</text>"
        # Table Grid Left
        "<text x='86' y='37' text-anchor='middle' font-size='8.0' font-weight='700' fill='#0F294A'>A \\ BC</text>"
        "<text x='145' y='37' text-anchor='middle' font-size='8.0' font-weight='700' fill='#0369A1'>00 (B'C')</text>"
        "<text x='205' y='37' text-anchor='middle' font-size='8.0' font-weight='700' fill='#0369A1'>01 (B'C)</text>"
        "<text x='265' y='37' text-anchor='middle' font-size='8.0' font-weight='700' fill='#DC2626'>11 (BC)</text>"
        "<text x='325' y='37' text-anchor='middle' font-size='8.0' font-weight='700' fill='#DC2626'>10 (BC')</text>"
        "<text x='86' y='60' text-anchor='middle' font-size='8.0' font-weight='700' fill='#0F294A'>0 (A')</text>"
        "<text x='86' y='88' text-anchor='middle' font-size='8.0' font-weight='700' fill='#0F294A'>1 (A)</text>"
        "<rect x='115' y='44' width='240' height='56' fill='#FFF' stroke='#0F294A' stroke-width='1.4'/>"
        "<line x1='175' y1='44' x2='175' y2='100' stroke='#CBD5E1'/><line x1='235' y1='44' x2='235' y2='100' stroke='#CBD5E1'/><line x1='295' y1='44' x2='295' y2='100' stroke='#CBD5E1'/>"
        "<line x1='115' y1='72' x2='355' y2='72' stroke='#CBD5E1'/>"
        # Quad Highlight on col 01 and 11 (C = 1)
        "<rect x='180' y='48' width='110' height='48' rx='6' fill='#DCFCE7' fill-opacity='0.65' stroke='#059669' stroke-width='1.8'/>"
        "<text x='145' y='62' text-anchor='middle' font-size='9' fill='#64748B'>m0=0</text><text x='205' y='62' text-anchor='middle' font-size='9.5' font-weight='700' fill='#065F46'>m1=1</text>"
        "<text x='265' y='62' text-anchor='middle' font-size='9.5' font-weight='700' fill='#065F46'>m3=1</text><text x='325' y='62' text-anchor='middle' font-size='9' fill='#64748B'>m2=0</text>"
        "<text x='145' y='90' text-anchor='middle' font-size='9' fill='#64748B'>m4=0</text><text x='205' y='90' text-anchor='middle' font-size='9.5' font-weight='700' fill='#065F46'>m5=1</text>"
        "<text x='265' y='90' text-anchor='middle' font-size='9.5' font-weight='700' fill='#065F46'>m7=1</text><text x='325' y='90' text-anchor='middle' font-size='9' fill='#64748B'>m6=0</text>"
        # Right Summary Rule Box
        "<rect x='382' y='34' width='238' height='68' rx='6' fill='#EFF6FF' stroke='#0369A1' stroke-width='1.3'/>"
        "<text x='501' y='51' text-anchor='middle' font-size='8.4' font-weight='700' fill='#0F294A'>Quad (m1,m3,m5,m7) Eliminates 2 Vars!</text>"
        "<text x='501' y='69' text-anchor='middle' font-size='8.0' fill='#334155'>Pair = drops 1 var | Quad = drops 2 vars</text>"
        "<text x='501' y='86' text-anchor='middle' font-size='8.4' font-weight='700' fill='#059669'>Octet = drops 3 vars | Always group 2^k!</text>"
        "</svg>"
    )
