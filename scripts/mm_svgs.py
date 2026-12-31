"""
Clean Cambria Vector SVG Diagrams for Multimedia Systems (BPSC TRE 4.0).
NOTE: Zero backticks anywhere inside SVG XML strings!
"""


def svg_mm_elements_and_linearity() -> str:
    return """<svg viewBox="0 0 740 120" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="mmArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="112" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="188" y="19" text-anchor="middle" fill="#0F294A" font-size="10.0" font-weight="700">5 Core Multimedia Elements (Multi + Medium)</text>

  <rect x="16" y="27" width="66" height="44" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="49" y="43" text-anchor="middle" fill="#1E3A8A" font-size="8.6" font-weight="700">Text</text>
  <text x="49" y="55" text-anchor="middle" fill="#334155" font-size="7.0">ASCII/Unicode</text>
  <text x="49" y="65" text-anchor="middle" fill="#0369A1" font-size="6.9">Hypertext</text>

  <rect x="88" y="27" width="66" height="44" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="121" y="43" text-anchor="middle" fill="#065F46" font-size="8.6" font-weight="700">Graphics</text>
  <text x="121" y="55" text-anchor="middle" fill="#334155" font-size="7.0">Raster / Vector</text>
  <text x="121" y="65" text-anchor="middle" fill="#0D7377" font-size="6.9">RGB / CMYK</text>

  <rect x="160" y="27" width="66" height="44" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.2"/>
  <text x="193" y="43" text-anchor="middle" fill="#92400E" font-size="8.6" font-weight="700">Audio</text>
  <text x="193" y="55" text-anchor="middle" fill="#334155" font-size="7.0">WAV / MP3</text>
  <text x="193" y="65" text-anchor="middle" fill="#B45309" font-size="6.9">MIDI / Nyquist</text>

  <rect x="232" y="27" width="66" height="44" rx="5" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="265" y="43" text-anchor="middle" fill="#4C1D95" font-size="8.6" font-weight="700">Video</text>
  <text x="265" y="55" text-anchor="middle" fill="#334155" font-size="7.0">PAL / NTSC</text>
  <text x="265" y="65" text-anchor="middle" fill="#6D28D9" font-size="6.9">MPEG / MP4</text>

  <rect x="304" y="27" width="68" height="44" rx="5" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.2"/>
  <text x="338" y="43" text-anchor="middle" fill="#9F1239" font-size="8.6" font-weight="700">Animation</text>
  <text x="338" y="55" text-anchor="middle" fill="#334155" font-size="7.0">Tween / Morph</text>
  <text x="338" y="65" text-anchor="middle" fill="#C41414" font-size="6.9">2D / 3D / IK</text>

  <text x="193" y="88" text-anchor="middle" fill="#0F294A" font-size="7.8" font-weight="700">Time-Based (Continuous): Audio, Video, Animation</text>
  <text x="193" y="101" text-anchor="middle" fill="#475569" font-size="7.6">Static (Discrete): Text, Still Graphics / Photos</text>

  <rect x="386" y="15" width="338" height="92" rx="6" fill="#FFFFFF" stroke="#0F294A" stroke-width="1.2"/>
  <rect x="386" y="15" width="338" height="19" rx="4" fill="#0F294A"/>
  <text x="555" y="28" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">Linear vs Non-Linear (Interactive Hypermedia)</text>

  <text x="415" y="51" fill="#0F294A" font-size="8.0" font-weight="700">Linear:</text>
  <rect x="462" y="40" width="44" height="17" rx="3" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="484" y="52" text-anchor="middle" fill="#1E3A8A" font-size="7.3" font-weight="700">Start</text>
  <line x1="507" y1="48" x2="522" y2="48" stroke="#0369A1" stroke-width="1.4" marker-end="url(#mmArr)"/>
  <rect x="524" y="40" width="54" height="17" rx="3" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="551" y="52" text-anchor="middle" fill="#1E3A8A" font-size="7.3" font-weight="700">Middle</text>
  <line x1="579" y1="48" x2="594" y2="48" stroke="#0369A1" stroke-width="1.4" marker-end="url(#mmArr)"/>
  <rect x="596" y="40" width="44" height="17" rx="3" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="618" y="52" text-anchor="middle" fill="#1E3A8A" font-size="7.3" font-weight="700">End</text>
  <text x="680" y="52" text-anchor="middle" fill="#64748B" font-size="7.1">(Cinema TV)</text>

  <text x="415" y="81" fill="#059669" font-size="8.0" font-weight="700">Non-Linear:</text>
  <rect x="462" y="70" width="50" height="17" rx="3" fill="#F0FDF4" stroke="#059669"/>
  <text x="487" y="82" text-anchor="middle" fill="#065F46" font-size="7.3" font-weight="700">User Hub</text>
  <line x1="513" y1="74" x2="538" y2="66" stroke="#0369A1" stroke-width="1.3" marker-end="url(#mmArr)"/>
  <line x1="513" y1="82" x2="538" y2="90" stroke="#0369A1" stroke-width="1.3" marker-end="url(#mmArr)"/>
  <rect x="540" y="60" width="76" height="14" rx="3" fill="#FFFBEB" stroke="#D97706"/>
  <text x="578" y="70" text-anchor="middle" fill="#92400E" font-size="6.9" font-weight="700">Menu / Hyperlink</text>
  <rect x="540" y="83" width="76" height="14" rx="3" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="578" y="93" text-anchor="middle" fill="#4C1D95" font-size="6.9" font-weight="700">Quiz / Game / Kiosk</text>
  <text x="668" y="82" text-anchor="middle" fill="#059669" font-size="7.2" font-weight="700">(Interactive!)</text>
</svg>"""


def svg_raster_vector_and_colors() -> str:
    return """<svg viewBox="0 0 740 122" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="114" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="176" y="19" text-anchor="middle" fill="#0F294A" font-size="9.8" font-weight="700">Raster Pixels vs Vector Math Paths</text>

  <rect x="16" y="27" width="146" height="82" rx="5" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.2"/>
  <text x="89" y="40" text-anchor="middle" fill="#9F1239" font-size="8.4" font-weight="700">Raster / Bitmap Grid</text>
  <rect x="46" y="46" width="16" height="14" fill="#1D4ED8" stroke="#FFFFFF"/>
  <rect x="62" y="46" width="16" height="14" fill="#3B82F6" stroke="#FFFFFF"/>
  <rect x="78" y="46" width="16" height="14" fill="#93C5FD" stroke="#FFFFFF"/>
  <rect x="94" y="46" width="16" height="14" fill="#1D4ED8" stroke="#FFFFFF"/>
  <rect x="46" y="60" width="16" height="14" fill="#60A5FA" stroke="#FFFFFF"/>
  <rect x="62" y="60" width="16" height="14" fill="#1E40AF" stroke="#FFFFFF"/>
  <rect x="78" y="60" width="16" height="14" fill="#1D4ED8" stroke="#FFFFFF"/>
  <rect x="94" y="60" width="16" height="14" fill="#93C5FD" stroke="#FFFFFF"/>
  <text x="89" y="88" text-anchor="middle" fill="#334155" font-size="7.3">Zoom = Jagged/Pixelated!</text>
  <text x="89" y="100" text-anchor="middle" fill="#C41414" font-size="7.2" font-weight="700">JPG, PNG, BMP, GIF, TIFF</text>

  <rect x="170" y="27" width="154" height="82" rx="5" fill="#F0FDF4" stroke="#15803D" stroke-width="1.2"/>
  <text x="247" y="40" text-anchor="middle" fill="#14532D" font-size="8.4" font-weight="700">Vector Math Curves</text>
  <path d="M194 72 Q226 42 252 68 T302 52" fill="none" stroke="#059669" stroke-width="2.4"/>
  <circle cx="194" cy="72" r="3" fill="#0F294A"/>
  <circle cx="252" cy="68" r="3" fill="#0F294A"/>
  <circle cx="302" cy="52" r="3" fill="#0F294A"/>
  <text x="247" y="88" text-anchor="middle" fill="#334155" font-size="7.3">Zoom = Infinite Crispness!</text>
  <text x="247" y="100" text-anchor="middle" fill="#059669" font-size="7.2" font-weight="700">SVG, EPS, AI, CAD Paths</text>

  <rect x="336" y="16" width="388" height="94" rx="6" fill="#FFFFFF" stroke="#0369A1" stroke-width="1.2"/>
  <rect x="336" y="16" width="388" height="19" rx="4" fill="#0F294A"/>
  <text x="530" y="29" text-anchor="middle" fill="#FFFFFF" font-size="8.9" font-weight="700">Color Models: RGB (Additive Screen) vs CMYK (Subtractive Print) vs HSV</text>

  <circle cx="408" cy="62" r="18" fill="#EF4444" fill-opacity="0.45" stroke="#DC2626"/>
  <circle cx="428" cy="62" r="18" fill="#22C55E" fill-opacity="0.45" stroke="#16A34A"/>
  <circle cx="418" cy="79" r="18" fill="#3B82F6" fill-opacity="0.45" stroke="#2563EB"/>
  <text x="418" y="67" text-anchor="middle" fill="#0F294A" font-size="6.8" font-weight="700">W</text>
  <text x="418" y="105" text-anchor="middle" fill="#0369A1" font-size="7.3" font-weight="700">RGB: Additive (R+G+B=White)</text>

  <circle cx="548" cy="62" r="18" fill="#06B6D4" fill-opacity="0.50" stroke="#0891B2"/>
  <circle cx="568" cy="62" r="18" fill="#EC4899" fill-opacity="0.45" stroke="#DB2777"/>
  <circle cx="558" cy="79" r="18" fill="#FACC15" fill-opacity="0.55" stroke="#CA8A04"/>
  <text x="558" y="67" text-anchor="middle" fill="#0F172A" font-size="6.8" font-weight="700">K</text>
  <text x="558" y="105" text-anchor="middle" fill="#9F1239" font-size="7.3" font-weight="700">CMYK: Subtractive (Print Ink)</text>

  <rect x="614" y="42" width="98" height="58" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="663" y="56" text-anchor="middle" fill="#4C1D95" font-size="8.0" font-weight="700">HSV / HSB</text>
  <text x="663" y="69" text-anchor="middle" fill="#334155" font-size="7.1">Hue (0-360 deg)</text>
  <text x="663" y="80" text-anchor="middle" fill="#334155" font-size="7.1">Saturation (Purity)</text>
  <text x="663" y="91" text-anchor="middle" fill="#334155" font-size="7.1">Value (Brightness)</text>
</svg>"""


def svg_audio_sampling_and_midi() -> str:
    return """<svg viewBox="0 0 740 120" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="auArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#059669"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="112" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="210" y="19" text-anchor="middle" fill="#0F294A" font-size="9.9" font-weight="700">ADC Audio Digitization &amp; Nyquist Theorem (f_s &gt;= 2 * f_max)</text>

  <rect x="16" y="29" width="128" height="44" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="80" y="42" text-anchor="middle" fill="#1E3A8A" font-size="8.0" font-weight="700">1. Analog Wave</text>
  <path d="M28 60 Q45 45 62 60 T96 60 T130 60" fill="none" stroke="#1D4ED8" stroke-width="1.8"/>

  <line x1="146" y1="51" x2="162" y2="51" stroke="#059669" stroke-width="1.5" marker-end="url(#auArr)"/>

  <rect x="164" y="29" width="128" height="44" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="228" y="42" text-anchor="middle" fill="#065F46" font-size="8.0" font-weight="700">2. Sampling (Time)</text>
  <line x1="184" y1="65" x2="184" y2="52" stroke="#059669" stroke-width="1.6"/>
  <line x1="202" y1="65" x2="202" y2="48" stroke="#059669" stroke-width="1.6"/>
  <line x1="220" y1="65" x2="220" y2="58" stroke="#059669" stroke-width="1.6"/>
  <line x1="238" y1="65" x2="238" y2="50" stroke="#059669" stroke-width="1.6"/>
  <line x1="256" y1="65" x2="256" y2="55" stroke="#059669" stroke-width="1.6"/>
  <text x="228" y="69" text-anchor="middle" fill="#C41414" font-size="7.1" font-weight="700">CD: 44.1 kHz (&gt;= 40 kHz)</text>

  <line x1="294" y1="51" x2="310" y2="51" stroke="#059669" stroke-width="1.5" marker-end="url(#auArr)"/>

  <rect x="312" y="29" width="132" height="44" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.2"/>
  <text x="378" y="43" text-anchor="middle" fill="#92400E" font-size="8.0" font-weight="700">3. Quantize &amp; Encode</text>
  <text x="378" y="56" text-anchor="middle" fill="#334155" font-size="7.2">16-bit = 65,536 levels</text>
  <text x="378" y="67" text-anchor="middle" fill="#B45309" font-size="7.1" font-weight="700">PCM Bitstream -&gt; WAV/MP3</text>

  <text x="230" y="90" text-anchor="middle" fill="#0F294A" font-size="7.6" font-weight="700">Formula: Size(Bytes) = (SampleRate * BitDepth * Channels * Seconds) / 8</text>
  <text x="230" y="102" text-anchor="middle" fill="#C41414" font-size="7.3" font-weight="700">Under-sampling (f_s &lt; 2*f_max) causes Aliasing distortion!</text>

  <rect x="458" y="16" width="266" height="92" rx="6" fill="#FFFFFF" stroke="#6D28D9" stroke-width="1.2"/>
  <rect x="458" y="16" width="266" height="19" rx="4" fill="#6D28D9"/>
  <text x="591" y="29" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">MIDI vs Digital Audio (PYQ Alert!)</text>
  <text x="591" y="47" text-anchor="middle" fill="#0F294A" font-size="7.8" font-weight="700">MIDI (.mid): Musical Instrument Digital Interface</text>
  <text x="591" y="60" text-anchor="middle" fill="#334155" font-size="7.2">Stores NOTE COMMANDS (Pitch, Velocity, Tempo)</text>
  <text x="591" y="72" text-anchor="middle" fill="#C41414" font-size="7.2" font-weight="700">NO actual sound waveform / NO human speech!</text>
  <text x="591" y="87" text-anchor="middle" fill="#059669" font-size="7.4" font-weight="700">Tiny (~KB) vs WAV/MP3 (~MB) recorded sound</text>
  <text x="591" y="99" text-anchor="middle" fill="#475569" font-size="7.0">DAC reverses digital samples back to analog speakers</text>
</svg>"""


def svg_video_standards_and_mpeg() -> str:
    return """<svg viewBox="0 0 740 120" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <rect x="4" y="4" width="732" height="112" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="172" y="19" text-anchor="middle" fill="#0F294A" font-size="9.8" font-weight="700">Interlaced (i) vs Progressive (p) Scan</text>

  <rect x="16" y="27" width="150" height="80" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="91" y="41" text-anchor="middle" fill="#1E3A8A" font-size="8.2" font-weight="700">Interlaced (1080i)</text>
  <line x1="36" y1="50" x2="146" y2="50" stroke="#1D4ED8" stroke-width="1.6"/>
  <line x1="36" y1="56" x2="146" y2="56" stroke="#DC2626" stroke-dasharray="4 2" stroke-width="1.5"/>
  <line x1="36" y1="62" x2="146" y2="62" stroke="#1D4ED8" stroke-width="1.6"/>
  <line x1="36" y1="68" x2="146" y2="68" stroke="#DC2626" stroke-dasharray="4 2" stroke-width="1.5"/>
  <text x="91" y="84" text-anchor="middle" fill="#334155" font-size="7.1">2 Half-Fields: Odd then Even</text>
  <text x="91" y="96" text-anchor="middle" fill="#475569" font-size="6.9">Lower BW, motion comb risk</text>

  <rect x="174" y="27" width="150" height="80" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="249" y="41" text-anchor="middle" fill="#065F46" font-size="8.2" font-weight="700">Progressive (1080p)</text>
  <line x1="194" y1="50" x2="304" y2="50" stroke="#059669" stroke-width="1.6"/>
  <line x1="194" y1="56" x2="304" y2="56" stroke="#059669" stroke-width="1.6"/>
  <line x1="194" y1="62" x2="304" y2="62" stroke="#059669" stroke-width="1.6"/>
  <line x1="194" y1="68" x2="304" y2="68" stroke="#059669" stroke-width="1.6"/>
  <text x="249" y="84" text-anchor="middle" fill="#334155" font-size="7.1">Full Frame sequentially 1..N</text>
  <text x="249" y="96" text-anchor="middle" fill="#059669" font-size="7.0" font-weight="700">Crisp sports, LCD &amp; Web Video</text>

  <rect x="336" y="16" width="388" height="94" rx="6" fill="#FFFFFF" stroke="#0F294A" stroke-width="1.2"/>
  <rect x="336" y="16" width="388" height="19" rx="4" fill="#0F294A"/>
  <text x="530" y="29" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">MPEG Inter-Frame GOP (I / P / B Frames) &amp; Broadcast Standards</text>

  <rect x="352" y="44" width="44" height="32" rx="4" fill="#0F294A"/>
  <text x="374" y="60" text-anchor="middle" fill="#FFFFFF" font-size="9.0" font-weight="700">I</text>
  <text x="374" y="71" text-anchor="middle" fill="#FCD34D" font-size="6.7">Intra (Full)</text>

  <rect x="408" y="48" width="40" height="28" rx="4" fill="#EFF6FF" stroke="#0369A1"/>
  <text x="428" y="62" text-anchor="middle" fill="#1E3A8A" font-size="8.6" font-weight="700">B</text>
  <text x="428" y="72" text-anchor="middle" fill="#475569" font-size="6.5">Bi-dir</text>

  <rect x="458" y="48" width="40" height="28" rx="4" fill="#EFF6FF" stroke="#0369A1"/>
  <text x="478" y="62" text-anchor="middle" fill="#1E3A8A" font-size="8.6" font-weight="700">B</text>
  <text x="478" y="72" text-anchor="middle" fill="#475569" font-size="6.5">Bi-dir</text>

  <rect x="508" y="45" width="42" height="31" rx="4" fill="#0D7377"/>
  <text x="529" y="61" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">P</text>
  <text x="529" y="71" text-anchor="middle" fill="#A7F3D0" font-size="6.6">Pred (Prev)</text>

  <rect x="564" y="43" width="148" height="34" rx="4" fill="#FFFBEB" stroke="#D97706"/>
  <text x="638" y="56" text-anchor="middle" fill="#92400E" font-size="7.6" font-weight="700">NTSC: 29.97/30 fps, 525L (US)</text>
  <text x="638" y="69" text-anchor="middle" fill="#C41414" font-size="7.6" font-weight="700">PAL: 25 fps, 625L (India/EU)</text>

  <text x="530" y="96" text-anchor="middle" fill="#334155" font-size="7.3" font-weight="700">Aspect Ratios: 4:3 (Legacy SD) | 16:9 (HD/FHD/4K) | H.265/HEVC saves ~50% bitrate over H.264</text>
</svg>"""


def svg_animation_kinematics_morph() -> str:
    return """<svg viewBox="0 0 740 116" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="anArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#6D28D9"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="108" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>

  <rect x="16" y="14" width="224" height="88" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="128" y="29" text-anchor="middle" fill="#1E3A8A" font-size="8.6" font-weight="700">Keyframe &amp; Tweening (In-Betweening)</text>
  <circle cx="48" cy="57" r="13" fill="#0F294A"/>
  <text x="48" y="60" text-anchor="middle" fill="#FFFFFF" font-size="7.6" font-weight="700">K1</text>
  <circle cx="96" cy="57" r="9" fill="#93C5FD" stroke="#1D4ED8" stroke-dasharray="2 2"/>
  <circle cx="144" cy="57" r="9" fill="#93C5FD" stroke="#1D4ED8" stroke-dasharray="2 2"/>
  <circle cx="196" cy="57" r="13" fill="#0F294A"/>
  <text x="196" y="60" text-anchor="middle" fill="#FFFFFF" font-size="7.6" font-weight="700">K2</text>
  <text x="128" y="83" text-anchor="middle" fill="#334155" font-size="7.2">Artist draws K1 &amp; K2; Software interpolates middle</text>
  <text x="128" y="94" text-anchor="middle" fill="#0369A1" font-size="7.1" font-weight="700">Persistence of Vision (~24 fps smooth illusion)</text>

  <rect x="252" y="14" width="228" height="88" rx="5" fill="#F0FDFA" stroke="#0D7377" stroke-width="1.2"/>
  <text x="366" y="29" text-anchor="middle" fill="#065F46" font-size="8.6" font-weight="700">Morphing (Metamorphosis)</text>
  <circle cx="290" cy="57" r="14" fill="#0D7377"/>
  <text x="290" y="60" text-anchor="middle" fill="#FFFFFF" font-size="7.2" font-weight="700">Face A</text>
  <line x1="308" y1="57" x2="336" y2="57" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#anArr)"/>
  <rect x="342" y="43" width="32" height="28" rx="8" fill="#5EEAD4" stroke="#0D7377"/>
  <text x="358" y="60" text-anchor="middle" fill="#0F294A" font-size="6.9" font-weight="700">Warp</text>
  <line x1="378" y1="57" x2="406" y2="57" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#anArr)"/>
  <polygon points="434,42 452,71 416,71" fill="#C41414"/>
  <text x="434" y="65" text-anchor="middle" fill="#FFFFFF" font-size="7.0" font-weight="700">B</text>
  <text x="366" y="84" text-anchor="middle" fill="#334155" font-size="7.2">Smoothly transforms Object A geometry into B</text>
  <text x="366" y="95" text-anchor="middle" fill="#059669" font-size="7.1" font-weight="700">Also Audio Morphing: blends pitch/timbre!</text>

  <rect x="492" y="14" width="232" height="88" rx="5" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="608" y="29" text-anchor="middle" fill="#4C1D95" font-size="8.6" font-weight="700">Forward vs Inverse Kinematics (IK)</text>
  <line x1="518" y1="68" x2="554" y2="48" stroke="#0F294A" stroke-width="2.5"/>
  <line x1="554" y1="48" x2="588" y2="62" stroke="#0369A1" stroke-width="2.5"/>
  <circle cx="518" cy="68" r="4" fill="#DC2626"/>
  <circle cx="554" cy="48" r="4" fill="#DC2626"/>
  <circle cx="588" cy="62" r="4" fill="#059669"/>
  <text x="658" y="48" text-anchor="middle" fill="#0F294A" font-size="7.4" font-weight="700">FK: Joint angles -&gt; Hand</text>
  <text x="658" y="62" text-anchor="middle" fill="#6D28D9" font-size="7.4" font-weight="700">IK: Place Hand -&gt; Solves</text>
  <text x="658" y="74" text-anchor="middle" fill="#6D28D9" font-size="7.2">shoulder/elbow angles!</text>
  <text x="608" y="94" text-anchor="middle" fill="#475569" font-size="7.0">MoCap tracks real sensors for natural character rigs</text>
</svg>"""


def svg_compression_and_authoring() -> str:
    return """<svg viewBox="0 0 740 112" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Cambria',Georgia,serif">
  <defs>
    <marker id="cpArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#0369A1"/>
    </marker>
  </defs>
  <rect x="4" y="4" width="732" height="104" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>

  <rect x="16" y="14" width="348" height="84" rx="6" fill="#FFFFFF" stroke="#0F294A" stroke-width="1.2"/>
  <rect x="16" y="14" width="348" height="19" rx="4" fill="#0F294A"/>
  <text x="190" y="27" text-anchor="middle" fill="#FFFFFF" font-size="8.7" font-weight="700">Compression Ratio = Uncompressed / Compressed</text>
  <rect x="26" y="39" width="158" height="51" rx="4" fill="#F0FDF4" stroke="#15803D"/>
  <text x="105" y="52" text-anchor="middle" fill="#14532D" font-size="8.0" font-weight="700">Lossless (Exact Rebuild)</text>
  <text x="105" y="64" text-anchor="middle" fill="#334155" font-size="7.1">RLE, Huffman, LZW</text>
  <text x="105" y="76" text-anchor="middle" fill="#059669" font-size="7.1" font-weight="700">PNG, GIF, FLAC, ZIP, Text</text>
  <rect x="194" y="39" width="160" height="51" rx="4" fill="#FFF1F2" stroke="#DC2626"/>
  <text x="274" y="52" text-anchor="middle" fill="#9F1239" font-size="8.0" font-weight="700">Lossy (High Ratio ~10-50x)</text>
  <text x="274" y="64" text-anchor="middle" fill="#334155" font-size="7.1">DCT Quantize / Psychoacoustic</text>
  <text x="274" y="76" text-anchor="middle" fill="#C41414" font-size="7.1" font-weight="700">JPEG, MP3, AAC, MPEG/H.264</text>

  <rect x="376" y="14" width="348" height="84" rx="6" fill="#FFFFFF" stroke="#0369A1" stroke-width="1.2"/>
  <rect x="376" y="14" width="348" height="19" rx="4" fill="#0369A1"/>
  <text x="550" y="27" text-anchor="middle" fill="#FFFFFF" font-size="8.7" font-weight="700">Multimedia Project Stages &amp; 4 Authoring Paradigms</text>

  <rect x="386" y="40" width="76" height="24" rx="3" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="424" y="55" text-anchor="middle" fill="#1E3A8A" font-size="7.1" font-weight="700">1. Plan/Scope</text>
  <line x1="463" y1="52" x2="473" y2="52" stroke="#0369A1" stroke-width="1.2" marker-end="url(#cpArr)"/>
  <rect x="475" y="40" width="80" height="24" rx="3" fill="#F0FDFA" stroke="#0D7377"/>
  <text x="515" y="55" text-anchor="middle" fill="#065F46" font-size="7.1" font-weight="700">2. Storyboard</text>
  <line x1="556" y1="52" x2="566" y2="52" stroke="#0369A1" stroke-width="1.2" marker-end="url(#cpArr)"/>
  <rect x="568" y="40" width="72" height="24" rx="3" fill="#FFFBEB" stroke="#D97706"/>
  <text x="604" y="55" text-anchor="middle" fill="#92400E" font-size="7.1" font-weight="700">3. Author/Int</text>
  <line x1="641" y1="52" x2="651" y2="52" stroke="#0369A1" stroke-width="1.2" marker-end="url(#cpArr)"/>
  <rect x="653" y="40" width="61" height="24" rx="3" fill="#F0FDF4" stroke="#15803D"/>
  <text x="683" y="55" text-anchor="middle" fill="#14532D" font-size="7.1" font-weight="700">4. Alpha/Beta</text>

  <text x="550" y="79" text-anchor="middle" fill="#0F294A" font-size="7.4" font-weight="700">Authoring Types: Card/Page | Icon/Event (Flowchart) | Time-Based (Timeline) | Script</text>
  <text x="550" y="90" text-anchor="middle" fill="#475569" font-size="7.0">Storage Lasers: CD 700MB (780nm) | DVD 4.7/8.5GB (650nm) | Blu-Ray 25GB (405nm)</text>
</svg>"""
