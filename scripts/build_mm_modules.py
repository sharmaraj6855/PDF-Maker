"""
Module Builders (Modules 01 to 10) for BPSC TRE 4.0 Multimedia Systems.
Strictly engineered to fit 1 full crisp A4 page per module without overflowing into sparse pages.
Covers 100% of Modules 1-10 in the syllabus JSON + BPSC TRE / STET Unit 15 verified topics.
"""
from __future__ import annotations

import os
from mm_notes_engine import (
    TEMP_DIR,
    pbadge as pb,
    pcluster,
    syn_badge as sb,
)
from mm_svgs import (
    svg_animation_kinematics_morph,
    svg_audio_sampling_and_midi,
    svg_compression_and_authoring,
    svg_mm_elements_and_linearity,
    svg_raster_vector_and_colors,
    svg_video_standards_and_mpeg,
)


def build_mm_module_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # ── MODULE 01: Introduction to Multimedia (1 Page) ───────────────────────
    m01_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.1 Multimedia Definition, History, 5 Elements &amp; Linear vs Non-Linear</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Multimedia ("Multi" + "Medium"):</b> Computer-controlled integration of <b>Text, Graphics, Audio, Video &amp; Animation</b> so digital info is represented, stored, transmitted &amp; processed seamlessly. Evolved from <b>1960s Hypertext (`Ted Nelson`)</b> -&gt; <b>1980s MPC / CD-ROM sound cards</b> -&gt; <b>HTML5 Web, OTT Streaming &amp; XR today</b>.</div>
  <div class="svg-box">{svg_mm_elements_and_linearity()}</div>
  <table>
    <tr><th>Classification Axis</th><th>Linear Multimedia</th><th>Non-Linear (Interactive) Multimedia</th><th>Priority</th></tr>
    <tr><td><b>Control &amp; Flow</b></td><td>Passive sequential progression (Start -&gt; End)</td><td><b>Active user branching</b> via buttons, menus &amp; hyperlinks</td><td>{pcluster()}</td></tr>
    <tr><td><b>Examples</b></td><td>Cinema movies, TV broadcasts, recorded lectures</td><td>E-learning (`CBT`), Websites, Video Games, ATM Kiosks</td><td>{pcluster()}</td></tr>
    <tr><td><b>Hypertext vs Hypermedia</b></td><td><b>Hypertext:</b> Non-linear links across TEXT nodes only</td><td><b>Hypermedia:</b> Non-linear links across Text + Audio + Video + Images</td><td>{pb('MIMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.2 Characteristics, Real-Life Applications &amp; Pros/Limitations</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Everyday Uses (Education, Business, Entertainment)</h3>
      <ul class="pts">
        <li><b>Education:</b> Smart classrooms, 3D science simulations, MOOCs (`SWAYAM`) boost visual retention.</li>
        <li><b>Business &amp; Communication:</b> Interactive product demos, video conferencing (`Zoom/Teams`), digital ads.</li>
        <li><b>Entertainment &amp; Public Info:</b> CGI cinema, 60fps gaming, railway/airport touch kiosks.</li>
      </ul>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Advantages vs Limitations</h3>
      <ul class="pts">
        <li><b>Advantages:</b> Engaging multisensory clarity, self-paced learning, reusable digital assets, global web reach.</li>
        <li><b>Limitations:</b> Heavy file sizes (GBs of video), high network bandwidth demand, GPU/RAM hardware cost &amp; production skill complexity.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("01. Intro to Multimedia", "M01_Intro", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"), "module_label": "MODULE 01 • INTRO TO MULTIMEDIA",
        "doc_title": "Module 01: Elements, Linear vs Non-Linear & Hypermedia",
        "subtitle": "5 Elements (Static vs Time-Based), Hypertext vs Hypermedia, Characteristics & Everyday Roles",
        "pill": "FOUNDATIONS • SYL", "ch_tag": "CH 01", "ch_prio": "MIMP", "body_html": m01_html,
    }))

    # ── MODULE 02: Multimedia Hardware & Software (1 Page) ───────────────────
    m02_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.1 Multimedia Hardware Ecosystem: Input, Processing, Storage &amp; Output</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Hardware Stage</th><th>Key Devices &amp; Specs</th><th>Role in Multimedia Production / Playback</th></tr>
    <tr><td><b>Input Capture</b></td><td>Keyboard, Mouse, Flatbed <b>Scanner</b>, DSLR Camera, Mic, Webcam, <b>Graphics Tablet (Stylus)</b>, Capture Card</td><td>Digitizes paper art (OCR/bitmap), pressure-sensitive sketching, analog voice &amp; HDMI video feeds</td></tr>
    <tr><td><b>Processing Units</b></td><td>Multi-core <b>CPU</b> + Parallel <b>GPU</b> (Graphics Card) + <b>Sound Card</b> (`ADC/DAC/DSP`)</td><td>CPU runs OS sync; GPU renders 3D polygons/shaders; Sound Card samples audio &amp; drives speakers</td></tr>
    <tr><td><b>Storage Media</b></td><td>NVMe <b>SSD</b> / HDD + Optical: <b>CD-ROM</b> (`700 MB`, `780nm`) · <b>DVD</b> (`4.7/8.5 GB`, `650nm`) · <b>Blu-Ray</b> (`25 GB`, `405nm`)</td><td>SSD streams lag-free 4K timelines; Optical discs distribute durable read-only/rewritable masters</td></tr>
    <tr><td><b>Output &amp; Network</b></td><td>IPS/OLED <b>Monitor</b>, Projector (`RGB`), Speakers/Headphones, Laser/Inkjet Printer (`CMYK`), Wi-Fi/NIC</td><td>Displays softcopy (`RGB`), hardcopy (`CMYK`), spatial sound &amp; real-time WebRTC streaming</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.2 Multimedia Software Categories (Open-Source vs Proprietary)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Software Category</th><th>Core Purpose</th><th>Open-Source (Free) Examples</th><th>Proprietary Industry Examples</th></tr>
    <tr><td><b>Graphics (Raster &amp; Vector)</b></td><td>Photo retouching, pixel art &amp; scalable Bezier logos</td><td><b>GIMP</b> (Raster), <b>Inkscape</b> (Vector)</td><td>Adobe Photoshop, Illustrator, CorelDRAW</td></tr>
    <tr><td><b>Audio Editing &amp; DAW</b></td><td>Noise removal, multitrack mixing, pitch &amp; EQ</td><td><b>Audacity</b>, LMMS</td><td>Adobe Audition, FL Studio, Logic Pro</td></tr>
    <tr><td><b>Video Editing (NLE)</b></td><td>Timeline cuts, transitions, grading &amp; rendering</td><td><b>Kdenlive</b>, Shotcut, OBS Studio</td><td>Adobe Premiere Pro, DaVinci Resolve, FCP</td></tr>
    <tr><td><b>2D/3D Animation</b></td><td>Rigging, tweening, morphing, lighting &amp; physics</td><td><b>Blender</b> (3D), Synfig (2D)</td><td>Autodesk Maya, 3ds Max, Adobe Animate</td></tr>
    <tr><td><b>Authoring &amp; Playback</b></td><td>Combine assets + interactive quizzes; Decode codecs</td><td><b>VLC</b> (Playback), H5P, Twine</td><td>Adobe Captivate, Director, Win Media Player</td></tr>
  </table>
  <div class="tip-box"><b>Hardware Exam Rule:</b> Shorter laser wavelength reads denser disc tracks: <b>CD (`780nm` -&gt; `700 MB`) &lt; DVD (`650nm` -&gt; `4.7 GB` SL / `8.5 GB` DL) &lt; Blu-Ray (`405nm` -&gt; `25 GB`)</b>!</div>
</div>"""
    jobs.append(("02. Multimedia Hardware & Software", "M02_Hardware", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"), "module_label": "MODULE 02 • HARDWARE & SOFTWARE",
        "doc_title": "Module 02: Capture Devices, Sound/GPU Cards, CD/DVD & Software",
        "subtitle": "MPC Input/Output, ADC Sound Cards, SSD vs Optical Lasers (CD/DVD/BD) & Open-Source Tools",
        "pill": "HARDWARE • OPTICAL", "ch_tag": "CH 02", "ch_prio": "MIMP", "body_html": m02_html,
    }))

    # ── MODULE 03: Multimedia Text & Typography (1 Page) ─────────────────────
    m03_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.1 Text Types, ASCII vs Unicode &amp; Typography Anatomy</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Text Categories &amp; Character Encoding</h3>
      <ul class="pts">
        <li><b>Plain Text (`.txt`) vs Formatted (`.rtf/.docx`):</b> Plain has raw glyphs only; Rich Text saves bold, italic, fonts &amp; margins.</li>
        <li><b>Static vs Dynamic Text:</b> Static stays constant; Dynamic updates live (`quiz scores, stock tickers`).</li>
        <li><b>7-bit ASCII vs Unicode:</b> ASCII supports `128` (`2^7`) English chars; <b>Unicode (`UTF-8/UTF-16`)</b> encodes `&gt;149,000` scripts globally (Hindi Devanagari, Emoji, Math).</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Typeface, Font Styles &amp; File Formats</h3>
      <ul class="pts">
        <li><b>Typeface vs Font:</b> Typeface = design family (`Cambria`); Font = specific size/weight/style (`Cambria 12pt Bold`).</li>
        <li><b>Serif vs Sans-Serif:</b> <b>Serif</b> has edge feet guiding eye along printed lines (`Times/Cambria`); <b>Sans-Serif</b> (`Arial/Calibri`) stays crisp on screens.</li>
        <li><b>Font Formats:</b> Vector outline formats <b>TTF</b> (TrueType), <b>OTF</b> (OpenType), <b>WOFF/WOFF2</b> (W3C Web compressed) scale infinitely cleanly!</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.2 Kerning, Tracking, Leading, Anti-Aliasing &amp; Hypertext Features</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Typography Term</th><th>Exact Definition</th><th>Visual / UI Impact</th><th>Priority</th></tr>
    <tr><td><b>Kerning</b></td><td>Spacing adjustment between <b>one specific pair</b> (`AV`, `To`)</td><td>Removes awkward visual gaps in large headings</td><td>{pcluster()}</td></tr>
    <tr><td><b>Tracking</b></td><td>Uniform spacing applied across an entire word/paragraph</td><td>Controls overall text tightness / breathing room</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>Leading</b></td><td>Vertical distance baseline-to-baseline between lines</td><td>`1.2x–1.4x` font size prevents line collisions</td><td>{pb('MIMP')}</td></tr>
    <tr><td><b>Anti-Aliasing</b></td><td>Blends boundary pixel opacity with background color</td><td>Smooths jagged stair-step edges on display fonts</td><td>{pb('IMP')}</td></tr>
  </table>
  <div class="ex-box"><b>Hypertext &amp; Navigation:</b> Coined by Ted Nelson, <b>Hypertext</b> connects information nodes via clickable <b>Hyperlinks (`&lt;a href&gt;`)</b>, enabling tables of contents, popups, breadcrumbs &amp; interactive textbooks (unlike sequential printed pages).</div>
</div>"""
    jobs.append(("03. Text & Typography", "M03_Text", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"), "module_label": "MODULE 03 • TEXT & TYPOGRAPHY",
        "doc_title": "Module 03: ASCII vs Unicode, Serif/Sans-Serif & Kerning/Leading",
        "subtitle": "Plain vs Rich/Dynamic Text, TTF/OTF/WOFF2, Anti-Aliasing & Hypertext Navigation",
        "pill": "TYPOGRAPHY • TEXT", "ch_tag": "CH 03", "ch_prio": "MIMP", "body_html": m03_html,
    }))

    # ── MODULE 04: Multimedia Graphics & Color Models (1 Page) ───────────────
    m04_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.1 Raster vs Vector Graphics, Pixels, Color Depth &amp; Color Models</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_raster_vector_and_colors()}</div>
  <div class="fml-box">Image Formulas: &nbsp; Colors = `2^b` (1-bit=`2`, 8-bit=`256`, 24-bit=`16.77M`) &nbsp;|&nbsp; Raw Bytes = `(Width * Height * Color_Depth_bits) / 8` &nbsp;|&nbsp; `DPI = Pixels / Inches` (`&gt;= 300 DPI` for print!)</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.2 Digital Image Acquisition, Editing &amp; Image File Formats Comparison</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Format</th><th>Graphics Type &amp; Compression</th><th>Transparency / Colors / Best Use Case</th><th>Priority</th></tr>
    <tr><td><b>JPEG / JPG</b></td><td>Raster · <b>Lossy (`DCT + 4:2:0`)</b></td><td>No transparency; 24-bit; <b>Best for continuous DSLR photos</b> (~10:1 shrink)</td><td>{pcluster()}</td></tr>
    <tr><td><b>PNG</b></td><td>Raster · <b>Lossless (`DEFLATE`)</b></td><td><b>Full Alpha transparency</b>; 24/32-bit; Best for UI logos, charts &amp; screenshots</td><td>{pcluster()}</td></tr>
    <tr><td><b>GIF (`GIF89a`)</b></td><td>Raster · <b>Lossless (`LZW`)</b></td><td>Binary 1-bit transparency; <b>Max 256 colors (8-bit)</b>; Simple frame loops</td><td>{pcluster()}</td></tr>
    <tr><td><b>BMP / TIFF</b></td><td>Raster · Uncompressed / Lossless</td><td><b>BMP:</b> huge raw grid · <b>TIFF:</b> archival scanning, multi-page publishing</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>SVG</b></td><td><b>Vector (`W3C XML Paths`)</b></td><td><b>Infinite scale without pixelation!</b> Tiny size; Icons, maps &amp; charts</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Editing Basics:</b> Images enter via Scanning or Digital Cameras (`CMOS/CCD`), then undergo <b>Cropping</b> (cuts edges), <b>Resizing</b> (bilinear/bicubic scaling) &amp; Enhancement (brightness/contrast/sharpen). Screens use <b>RGB Additive</b>; Printers use <b>CMYK Subtractive</b>!</div>
</div>"""
    jobs.append(("04. Graphics & Color Models", "M04_Graphics", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"), "module_label": "MODULE 04 • GRAPHICS & COLOR MODELS",
        "doc_title": "Module 04: Raster vs Vector, RGB vs CMYK, JPEG/PNG/GIF/SVG",
        "subtitle": "Pixels, Bit Depth Math, HSV, Cropping vs Resizing, Alpha Channels & Archival Formats",
        "pill": "RASTER/VECTOR • PYQ", "ch_tag": "CH 04", "ch_prio": "MIMP", "body_html": m04_html,
    }))

    # ── MODULE 05: Multimedia Audio (1 Page) ─────────────────────────────────
    m05_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.1 Acoustic Waves, ADC Digitization, Nyquist Theorem &amp; MIDI</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_audio_sampling_and_midi()}</div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Wave Physics &amp; Digital Audio Parameters</h3>
      <ul class="pts">
        <li><b>Frequency (`Hz` -&gt; Pitch) vs Amplitude (`dB` -&gt; Loudness):</b> Human ear hears `20 Hz – 20 kHz`.</li>
        <li><b>Nyquist Sampling Theorem:</b> Minimum sampling rate `f_s &gt;= 2 * f_max`; CD audio samples at <b>`44.1 kHz`</b> (`16-bit`, `2 channels` = `1411.2 kbps`).</li>
        <li><b>Bit Depth (`Quantization`):</b> Precision levels (`16-bit = 65,536` steps); prevents hissing noise &amp; mixing clipping (`&lt; 0 dBFS`).</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>MIDI vs Digital Audio (`PYQ` Favorite!)</h3>
      <ul class="pts">
        <li><b>MIDI (`.mid`):</b> Musical Instrument Digital Interface stores symbolic score commands (`Note On/Off, Pitch, Tempo`), NOT waveforms!</li>
        <li><b>Critical Fact:</b> MIDI cannot record spoken lecture/singing, yet produces files ~1000x smaller (`~30 KB`) than WAV (`~30 MB`)!</li>
        <li><b>Hardware Chain:</b> Microphone -&gt; Sound Card <b>ADC</b> -&gt; Editing/Mixing -&gt; <b>DAC</b> -&gt; Speakers.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.2 Audio Codecs &amp; Formats Comparison (WAV vs FLAC vs MP3 vs AAC vs OGG)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Format</th><th>Compression Type</th><th>Key Characteristics &amp; Primary Applications</th><th>Priority</th></tr>
    <tr><td><b>WAV / AIFF</b></td><td><b>Uncompressed PCM</b></td><td>Exact studio raw audio (~10 MB/min stereo CD); Mastering &amp; SFX editing</td><td>{pcluster()}</td></tr>
    <tr><td><b>FLAC</b></td><td><b>Lossless Compressed</b></td><td>Shrinks WAV ~40–50% with ZERO data loss; Hi-Fi archival music</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>MP3 (`MPEG-1 L3`)</b></td><td><b>Lossy (Psychoacoustic)</b></td><td>Drops quiet masked tones (~10:1 shrink); Universal music compatibility</td><td>{pcluster()}</td></tr>
    <tr><td><b>AAC / OGG Vorbis</b></td><td><b>Lossy (Modern)</b></td><td>AAC = cleaner than MP3 at `128 kbps` (YouTube/iOS); OGG = open royalty-free (Games)</td><td>{pb('IMP')}</td></tr>
  </table>
</div>"""
    jobs.append(("05. Multimedia Audio", "M05_Audio", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"), "module_label": "MODULE 05 • MULTIMEDIA AUDIO",
        "doc_title": "Module 05: Nyquist Sampling (44.1 kHz), MIDI vs MP3 & Audio Codecs",
        "subtitle": "ADC/DAC Pipeline, Bit Depth, Frequency/Amplitude, WAV/FLAC/AAC/OGG & File Size Math",
        "pill": "NYQUIST • MIDI PYQ", "ch_tag": "CH 05", "ch_prio": "MIMP", "body_html": m05_html,
    }))

    # ── MODULE 06: Multimedia Video (1 Page) ─────────────────────────────────
    m06_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.1 Video Scanning (i vs p), Broadcast Standards &amp; MPEG GOP</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_video_standards_and_mpeg()}</div>
  <table>
    <tr><th>Broadcast Standard</th><th>Regions Used</th><th>Frame Rate (FPS)</th><th>Scan Lines &amp; AC Mains</th><th>Priority</th></tr>
    <tr><td><b>PAL</b> (Phase Alt Line)</td><td><b>India, UK, Europe, Aus</b></td><td><b>`25 fps`</b> (50 fields)</td><td><b>`625 lines`</b> (matches `50 Hz` mains)</td><td>{pcluster()}</td></tr>
    <tr><td><b>NTSC</b></td><td>USA, Canada, Japan</td><td>`29.97 / 30 fps` (60 fields)</td><td>`525 lines` (matches `60 Hz` mains)</td><td>{pcluster()}</td></tr>
    <tr><td><b>SECAM</b></td><td>France, Russia, parts E. EU</td><td>`25 fps`</td><td>`625 lines` (FM color modulation)</td><td>{pb('IMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.2 Analog vs Digital Video, H.264/H.265 Codecs, Containers &amp; Streaming</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Production, Codecs (`H.264 / H.265`) &amp; Containers</h3>
      <ul class="pts">
        <li><b>Analog (`VHS`) vs Digital:</b> Analog degrades on every copy; Digital clones bit-identically with lossless editing/transitions.</li>
        <li><b>Codecs:</b> <b>H.264 (`AVC`)</b> standard HD; <b>H.265 (`HEVC`)</b> halves bitrate for 4K!</li>
        <li><b>Containers:</b> <b>MP4</b> (universal web/mobile), <b>MKV</b> (multi-track subs), <b>MOV</b> (Apple), <b>AVI</b> (legacy huge), <b>WMV</b> (Microsoft).</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Resolution, Aspect Ratio &amp; Streaming Buffer</h3>
      <ul class="pts">
        <li><b>Resolutions (`16:9`):</b> HD `1280x720`, Full HD `1920x1080`, 4K UHD `3840x2160` (legacy CRT = `4:3`).</li>
        <li><b>Video Workflow:</b> Capture -&gt; Non-Linear Edit (`cuts/transitions/SFX`) -&gt; Render/Export (`MPEG GOP I/P/B`).</li>
        <li><b>Streaming &amp; Buffering:</b> Adaptive Bitrate (`HLS/DASH`) buffers ahead in RAM to mask network speed drops.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("06. Multimedia Video", "M06_Video", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"), "module_label": "MODULE 06 • MULTIMEDIA VIDEO",
        "doc_title": "Module 06: PAL/NTSC/SECAM, Interlaced/Progressive & MPEG I/P/B",
        "subtitle": "FPS, Aspect Ratios, H.264 vs H.265, MP4/MKV/AVI/MOV/WMV Containers & Adaptive Streaming",
        "pill": "PAL/NTSC • MPEG", "ch_tag": "CH 06", "ch_prio": "MIMP", "body_html": m06_html,
    }))

    # ── MODULE 07: Multimedia Animation (1 Page) ─────────────────────────────
    m07_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.1 Keyframes, Tweening, Morphing &amp; Kinematics (FK vs IK)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_animation_kinematics_morph()}</div>
  <table>
    <tr><th>Animation Technique</th><th>Core Mechanism</th><th>Exam / Production Distinction</th><th>Priority</th></tr>
    <tr><td><b>Frame-by-Frame vs Keyframe Tweening</b></td><td>Hand-draw all `24/s` frames vs mark Keyframes (`K1, K2`) + auto-interpolate middle</td><td>Tweening (`in-betweening`) cuts labor on paths, opacity &amp; motion paths</td><td>{pcluster()}</td></tr>
    <tr><td><b>Morphing (`STET PYQ`)</b></td><td>Mesh warp + cross-dissolve turning <b>Shape A -&gt; distinct Shape B</b></td><td>Includes <b>Audio Morphing</b> (blending timbre/pitch cleanly across sounds!)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Kinematics: FK vs IK</b></td><td><b>FK:</b> Set root/elbow angles -&gt; hand pos · <b>IK:</b> Drag hand -&gt; solves elbow/shoulder</td><td>IK locks character feet/hands precisely onto ground/props</td><td>{pcluster()}</td></tr>
    <tr><td><b>2D vs 3D &amp; MoCap</b></td><td><b>2D:</b> X-Y layers/cel vectors · <b>3D:</b> X-Y-Z meshes, shaders, cameras; <b>MoCap</b> sensors</td><td>3D requires lighting &amp; GPU ray-trace rendering; MoCap drives lifelike rigs</td><td>{pb('IMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.2 Principles of Animation, Timeline Layers &amp; Trade-offs</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Core Principles (Disney 12):</b> <b>Squash &amp; Stretch</b> (elastic mass conservation), <b>Anticipation</b> (coil before jump), <b>Staging</b>, <b>Follow-Through</b>, <b>Slow-In/Slow-Out</b> (easing curves) &amp; <b>Timing</b> (~24 fps Persistence of Vision).</li>
    <li><b>Timeline, Layers &amp; Tools:</b> Blender (3D open-source), Autodesk Maya, Adobe Animate &amp; After Effects isolate backgrounds, rigged limbs &amp; audio on independent timeline tracks. <b>Pros:</b> explains invisible micro/macro processes clearly; <b>Limits:</b> heavy GPU render times &amp; artistic cost.</li>
  </ul>
</div>"""
    jobs.append(("07. Multimedia Animation", "M07_Animation", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"), "module_label": "MODULE 07 • MULTIMEDIA ANIMATION",
        "doc_title": "Module 07: Tweening, Morphing, Kinematics (FK/IK) & 2D vs 3D",
        "subtitle": "Persistence of Vision, Keyframes, Motion Paths, MoCap, Timeline Layers & Disney Principles",
        "pill": "MORPHING • IK/FK", "ch_tag": "CH 07", "ch_prio": "MIMP", "body_html": m07_html,
    }))

    # ── MODULE 08: Compression & Optical Storage (1 Page) ────────────────────
    m08_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.1 Compression Fundamentals, Lossless (RLE/Huffman) vs Lossy (DCT)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_compression_and_authoring()}</div>
  <div class="fml-box">Key Compression &amp; File Size Math: &nbsp; `CR = Orig / Comp` &nbsp;|&nbsp; `Space Saved % = ((Orig - Comp) / Orig) * 100` &nbsp;|&nbsp; `Audio Bytes = (Hz * Bits * Ch * Sec) / 8` &nbsp;|&nbsp; `Video Bytes = W * H * (bpp/8) * FPS * Sec`</div>
  <div class="grid2">
    <div class="box box-green" style="margin-bottom:0">
      <h3>Lossless Methods (`Exact Bit Recovery`)</h3>
      <ul class="pts">
        <li><b>Run-Length Encoding (RLE):</b> Collapses consecutive repeats (`AAAAABBB -&gt; 5A3B`); great for faxes/flat graphics, poor on noisy photos!</li>
        <li><b>Huffman Coding:</b> Shortest binary codes for frequent chars, longest for rare ones (`prefix-free tree`).</li>
        <li><b>Used In:</b> `PNG` (`DEFLATE`), `GIF` (`LZW`), `FLAC`, `ZIP`, Medical DICOM/Code.</li>
      </ul>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Lossy Redundancy (`10:1 – 50:1 Shrink`)</h3>
      <ul class="pts">
        <li><b>Spatial + Psycho-Visual (`JPEG`):</b> RGB -&gt; `YCbCr` chroma subsampling (`4:2:0`) + `8x8` DCT + Quantization drops imperceptible high frequencies.</li>
        <li><b>Temporal (`MPEG/H.264`):</b> `I / P / B` frames remove static background duplicates across frames.</li>
        <li><b>Auditory (`MP3/AAC`):</b> Psychoacoustic masking cuts inaudible sounds.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.2 Optical Storage Comparison (CD-ROM / CD-R / CD-RW vs DVD vs Blu-Ray)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Optical Disc</th><th>Variants (`ROM / R / RW`)</th><th>Capacity (SL / DL)</th><th>Laser Wavelength &amp; Bitrate Note</th></tr>
    <tr><td><b>Compact Disc (`CD`)</b></td><td>CD-ROM (Factory) · CD-R (WORM) · CD-RW (Rewritable)</td><td><b>`~700 MB`</b> (80 min audio)</td><td><b>`780nm` infrared/red</b> (`1x = 150 KB/s`)</td></tr>
    <tr><td><b>Digital Versatile Disc (`DVD`)</b></td><td>DVD-ROM · DVD-R · DVD-RW / +RW</td><td><b>`4.7 GB` (SL) / `8.5 GB` (DL)</b></td><td><b>`650nm` red laser</b> (tighter spiral pitch!)</td></tr>
    <tr><td><b>Blu-Ray Disc (`BD`)</b></td><td>BD-ROM · BD-R · BD-RE</td><td><b>`25 GB` (SL) / `50 GB` (DL)</b></td><td><b>`405nm` blue-violet</b> (HD/4K optical media)</td></tr>
  </table>
</div>"""
    jobs.append(("08. Compression & Storage", "M08_Compression", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"), "module_label": "MODULE 08 • COMPRESSION & STORAGE",
        "doc_title": "Module 08: Lossless (RLE/Huffman) vs Lossy (JPEG/MPEG) & CD vs DVD",
        "subtitle": "Redundancy Types, Compression Ratio Math, YCbCr DCT, Codecs vs Containers & 780/650/405nm Lasers",
        "pill": "RLE/HUFFMAN • CD/DVD", "ch_tag": "CH 08", "ch_prio": "MIMP", "body_html": m08_html,
    }))

    # ── MODULE 09: Authoring & Project Development (1 Page) ──────────────────
    m09_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.1 Multimedia Authoring vs Editing &amp; Four Authoring Metaphors</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Editing vs Authoring (`Key Distinction`):</b> <b>Editing tools</b> (`Photoshop, Audacity, Premiere`) craft single media assets individually; <b>Authoring tools</b> integrate text, sound, video &amp; animation into a unified interactive project with buttons, scoring &amp; branching navigation.</div>
  <table>
    <tr><th>Authoring Paradigm</th><th>Visual / Organizational Metaphor</th><th>Representative Tools</th><th>Best Fit Use Case</th></tr>
    <tr><td><b>Card / Page-Based</b></td><td>Linked stack of cards/pages (`hyperlinks`)</td><td>Apple HyperCard, ToolBook</td><td>Interactive reference books &amp; encyclopedias</td></tr>
    <tr><td><b>Icon / Event-Based</b></td><td>Drag-and-drop flowcharts &amp; decision loops</td><td>Adobe Authorware, IconAuthor</td><td><b>Non-coder CBTs, quizzes &amp; touch kiosks</b></td></tr>
    <tr><td><b>Time-Based</b></td><td>Horizontal chronological frames/tracks</td><td>Adobe Animate, Director</td><td>Synchronized intros, demos &amp; animated lessons</td></tr>
    <tr><td><b>Script / Object-Based</b></td><td>Pure programming scripts &amp; API logic</td><td>ActionScript, HTML5 + JS (`Lingo`)</td><td>Custom simulations, adaptive games &amp; web apps</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.2 Multimedia Project Lifecycle Stages, Costing &amp; Project Team Roles</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Complete Project Development Stages</h3>
      <ol class="pts">
        <li><b>Planning &amp; Costing:</b> Define goals, audience, hardware spec, budget &amp; schedule.</li>
        <li><b>Design &amp; Storyboarding:</b> Map UX layout, navigation &amp; frame-by-frame scripts.</li>
        <li><b>Content Collection &amp; Production:</b> Record voice, shoot video, build 2D/3D assets &amp; clear copyrights.</li>
        <li><b>Integration &amp; Testing:</b> Assemble inside Authoring IDE -&gt; <b>Alpha</b> (internal QA) -&gt; <b>Beta</b> (target users).</li>
        <li><b>Delivery &amp; Maintenance:</b> Gold Master web/LMS launch + periodic bug patches.</li>
      </ol>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Core Multimedia Team &amp; Management</h3>
      <ul class="pts">
        <li><b>Project Manager:</b> Owns budget, timeline, scope &amp; client sign-offs.</li>
        <li><b>Instructional / Interface Designer:</b> Organizes pedagogy &amp; intuitive navigation (`UI/UX`).</li>
        <li><b>Writers &amp; Media Specialists:</b> Scriptwriters, Photographers, Audio Engineers, Video Editors &amp; Animators.</li>
        <li><b>Multimedia Programmer:</b> Codes interactive logic, quizzes &amp; codec optimization (`challenges: copyright, format sync &amp; scope creep`).</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("09. Authoring & Project Stages", "M09_Authoring", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"), "module_label": "MODULE 09 • AUTHORING & PROJECT LIFECYCLE",
        "doc_title": "Module 09: 4 Authoring Paradigms, Storyboarding, Alpha/Beta & Team",
        "subtitle": "Card vs Icon vs Time vs Script Authoring, Costing, Lifecycle Stages & Team Responsibilities",
        "pill": "AUTHORING • LIFECYCLE", "ch_tag": "CH 09", "ch_prio": "MIMP", "body_html": m09_html,
    }))

    # ── MODULE 10: Applications & Emerging Trends (1 Page) ───────────────────
    m10_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.1 Multimedia Applications Across Sectors &amp; Digital Communication</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <table>
    <tr><th>Domain / Medium</th><th>Core Multimedia Technology Used</th><th>Real-World Impact / Examples</th></tr>
    <tr><td><b>Education (`CBT / E-Learning`)</b></td><td>Interactive animations, voiceovers, quizzes &amp; LMS tracking</td><td>SWAYAM, NPTEL, virtual science/flight simulators (`self-paced mastery`)</td></tr>
    <tr><td><b>Healthcare &amp; Science</b></td><td>3D volumetric CT/MRI rendering, endoscopic surgical sims</td><td>Lossless DICOM diagnosis, molecule modeling &amp; zero-risk surgeon drills</td></tr>
    <tr><td><b>Public Information Kiosks</b></td><td>Rugged touchscreen GUI + local database + bilingual TTS</td><td>Indian Railways enquiry terminals, Metro ticket/map booths, Bank ATMs</td></tr>
    <tr><td><b>Entertainment &amp; Advertising</b></td><td>CGI animation, Ray-traced 60fps games, rich video banners</td><td>VR theme rides, IPL real-time AR hawk-eye graphics &amp; OTT films</td></tr>
    <tr><td><b>Digital Communication &amp; Broadcast</b></td><td><b>DAB</b> radio, <b>DVB/IPTV</b> Interactive TV, <b>WebRTC</b> Video Conferencing</td><td>Noise-free HD streams, EPG guides, multi-party Zoom/Meet &amp; podcasts (`New Media`)</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.2 Web Multimedia (HTML5), Adaptive Streaming, VR, AR &amp; Future AI</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Virtual Reality (VR) vs Augmented Reality (AR)</h3>
      <ul class="pts">
        <li><b>Virtual Reality (VR):</b> Opaque headset (`Meta Quest`) completely replaces physical world with 360-deg 3D CGI + head-tracking sensors.</li>
        <li><b>Augmented Reality (AR):</b> Overlays digital 3D models/labels onto live camera real-world view (`UPI QR spatial guides, furniture/eyewear try-on`).</li>
        <li><b>Mixed Reality (`MR/XR`):</b> Real-time physical occlusion where virtual balls bounce off real room tables!</li>
      </ul>
    </div>
    <div class="box box-green" style="margin-bottom:0">
      <h3>Web Multimedia, Mobile &amp; Generative Future</h3>
      <ul class="pts">
        <li><b>W3C HTML5 Revolution:</b> Native `&lt;video&gt;`, `&lt;audio&gt;`, `&lt;canvas&gt;`, `&lt;svg&gt;` &amp; WebGL replaced legacy Flash plugins across mobile/desktop.</li>
        <li><b>Adaptive Streaming (`HLS/DASH`):</b> Adjusts bitrates `4K -&gt; 480p` mid-stream smoothly based on live 4G/5G speed.</li>
        <li><b>Future AI Trends:</b> Generative Text-to-Video/Audio dubbing, neural `4K` upscaling &amp; spatial spatialized 3D internet.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("10. Apps, VR/AR & Emerging Trends", "M10_Trends", {
        "out_pdf": os.path.join(TEMP_DIR, "m10.pdf"), "module_label": "MODULE 10 • APPLICATIONS & EMERGING TRENDS",
        "doc_title": "Module 10: CBT, Kiosks, Digital Broadcasting, Web/Streaming & VR/AR",
        "subtitle": "Healthcare DICOM, Video Conferencing, HTML5 Native Media, Adaptive Bitrate & AI Synthesis",
        "pill": "VR/AR • NEW MEDIA", "ch_tag": "CH 10", "ch_prio": "IMP", "body_html": m10_html,
    }))

    return jobs
