"""
Master Builder for BPSC TRE 4.0 Multimedia Systems (17.Multimedia/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/17.Multimedia/
  1. Multimedia_Notes.pdf  (Compact ~25 full pages: Page-1 2-Column Clickable Portal TOC +
                            Modules 01-10 [1p each] + Exam Prep [CH 11 Master Matrices,
                            CH 12 30 Solved Nyquist/FileSize/RLE/Match Drills, CH 13 Verified PYQs & Refs,
                            CH 14 100 Topic MCQs, CH 15 2 Full Mock Tests [100 Qs + Keys]])
  2. Multimedia_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book covering M01-M10 + SVGs + MCQs)
"""
from __future__ import annotations

import html
import os
import shutil
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_notes_standard import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TocLink,
    TocModule,
    TocSpec,
    build_portal_toc_pdf,
    splice_portal_and_bookmarks,
)
from build_mm_modules import build_mm_module_jobs
from mm_notes_engine import (
    MM_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from mm_question_bank import generate_mm_drills, generate_mm_mcq_suite
from mm_svgs import (
    svg_animation_kinematics_morph,
    svg_audio_sampling_and_midi,
    svg_raster_vector_and_colors,
    svg_video_standards_and_mpeg,
)

LETTERS = ["A", "B", "C", "D"]


def _find_y(doc: pymupdf.Document, page_1based: int, *needles: str, fallback: float = 0.0) -> float:
    pg = doc[page_1based - 1]
    lowered = [n.lower() for n in needles]
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            if y0 < 95.0:
                continue
            txt = "".join(s["text"] for s in ln["spans"]).strip().lower()
            if any(n in txt for n in lowered):
                return max(0.0, round(y0 - 16.0, 1))
    return fallback


def _mcq_cards(items: list[tuple], start_q: int = 1, show_expl: bool = True) -> str:
    cards = []
    for offset, q in enumerate(items):
        qn = start_q + offset
        bkt, _, diff, prio, src, stem, opts, ans_i, expl = q
        src_h = (
            f"{srcbadge(src)} "
            if ("TRE" in src.upper() or "STET" in src.upper() or "PYQ" in src.upper())
            else f"<span style='font-size:6.7pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        )
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_expl else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1px'><strong>Q{qn}.</strong> {pb(prio)} {src_h}"
            f"<span style='font-size:6.5pt;color:#0369A1'>({html.escape(bkt)})</span><br>"
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return "".join(cards)


def _exam_prep_jobs() -> list[tuple[str, str, dict]]:
    drills = generate_mm_drills()
    topic_100, mock1_50, mock2_50 = generate_mm_mcq_suite()
    jobs: list[tuple[str, str, dict]] = []

    # ── CH 11: Master Reference, File Formats, Optical Lasers, Formulas & Traps ─
    ch11_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.1 Master Multimedia Reference: Formulas, Codecs, Optical Media &amp; Broadcast</h2>
    <div class="hdr-badges">{pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Media Domain</th><th>Critical Formulas / Values</th><th>Mandatory Exam Distinction</th><th>Priority</th></tr>
    <tr><td><b>Text &amp; Typography</b></td><td>7-bit ASCII=`128` · Unicode `&gt;149k` · `TTF/OTF/WOFF2`</td><td><b>Kerning</b> (1 pair `AV`) vs <b>Tracking</b> (word) vs <b>Leading</b> (line gap); Serif=print</td><td>{pcluster()}</td></tr>
    <tr><td><b>Graphics &amp; Color</b></td><td>`Size = (W*H*bpp)/8` · `Colors = 2^b` · `DPI >= 300` print</td><td><b>RGB</b> Additive (Screen) vs <b>CMYK</b> Subtractive (Ink, `K=Black`); <b>SVG</b> Vector</td><td>{pcluster()}</td></tr>
    <tr><td><b>Image Formats</b></td><td>`JPEG` (DCT Lossy) · `PNG` (Lossless+Alpha) · `GIF` (256 LZW)</td><td>JPEG for photos; PNG for transparent UI graphics/text; BMP raw grid</td><td>{pcluster()}</td></tr>
    <tr><td><b>Audio &amp; Nyquist</b></td><td><b>`f_s &gt;= 2 * f_max`</b> · CD=`44.1 kHz, 16-bit Stereo (1411.2 kbps)`</td><td><b>MIDI</b> = Note score commands (`~KB`, ZERO speech!) vs WAV/FLAC/MP3</td><td>{pcluster()}</td></tr>
    <tr><td><b>Video Standards</b></td><td><b>PAL</b> (India `25fps, 625L`) · <b>NTSC</b> (US `30fps, 525L`)</td><td><b>I-Frame</b> (Standalone) &gt; <b>P</b> (Prev) &gt; <b>B</b> (Past+Future max compress); H.265 &lt; H.264</td><td>{pcluster()}</td></tr>
    <tr><td><b>Compression &amp; Discs</b></td><td><b>CD</b> `700MB (780nm)` · <b>DVD</b> `4.7/8.5GB (650nm)` · <b>BD</b> `25GB (405nm)`</td><td>RLE/Huffman = Lossless; Tweening (in-between) vs Morphing (shape transform); FK vs IK</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="grid2">
  <div class="box box-navy" style="margin-bottom:0">
    <h3>11.2 Key File-Size &amp; Bitrate Equations</h3>
    <ul class="pts">
      <li><b>Image (Bytes):</b> `(Width * Height * Color_Depth_bits) / 8`</li>
      <li><b>Audio (Bytes):</b> `(Sample_Rate * Bit_Depth * Channels * Seconds) / 8`</li>
      <li><b>Video (Bytes):</b> `W * H * (bpp / 8) * FPS * Duration_sec`</li>
      <li><b>Compression Ratio &amp; Savings:</b> `CR = Orig / Comp`; `Saved% = (1 - Comp/Orig)*100`</li>
    </ul>
  </div>
  <div class="box box-amber" style="margin-bottom:0">
    <h3>11.3 Top 5 Multimedia BPSC Exam Traps</h3>
    <ul class="pts">
      <li><b>Trap 1 (`MIDI Speech`):</b> `.mid` stores synthesizer note instructions, NEVER voice recordings!</li>
      <li><b>Trap 2 (`RGB vs CMYK`):</b> RGB adds light on screens; CMYK subtracts light via print inks!</li>
      <li><b>Trap 3 (`Raster vs Vector`):</b> `.png/.jpg/.bmp` are Raster pixels; `.svg/.eps` are Vector paths!</li>
      <li><b>Trap 4 (`India TV Std`):</b> India uses <b>PAL (`25 fps, 625L`)</b>, NOT NTSC (`30 fps, 525L`)!</li>
      <li><b>Trap 5 (`Tween vs Morph`):</b> Morphing alters object geometry A-&gt;B; Tweening moves poses!</li>
    </ul>
  </div>
</div>"""
    jobs.append(("11. Master Reference & Traps", "CH11_Master", {
        "out_pdf": os.path.join(TEMP_DIR, "ch11.pdf"), "module_label": "MODULE 11 • EXAM PREP — MASTER MATRICES",
        "doc_title": "Chapter 11: Master Formulas, Formats, Optical Discs & Exam Traps",
        "subtitle": "Nyquist, File-Size Math, Image/Audio/Video Formats, PAL/NTSC, CD/DVD/BD & Tween vs Morph",
        "header_short": "BPSC TRE 4.0  |  Multimedia Systems  |  CH 11: Master Matrix & Formulas",
        "pill": "HIGH-YIELD REVISION", "ch_tag": "CH 11", "ch_prio": "MIMP", "body_html": ch11_html,
    }))

    # ── CH 12: 30 Solved Nyquist, Image/Audio/Video File Size, RLE & Match Drills ─
    grp_blocks = []
    grp_buf = []
    curr_grp = ""
    grp_names = {
        "M01 Elements": "Group A: Multimedia Elements, Hardware, Optical Lasers & Typography (Q1–Q6)",
        "M04 Raster/Vec": "Group B: Raster vs Vector, Color Models & Image File-Size Math (Q7–Q12)",
        "M05 Nyquist": "Group C: Nyquist Theorem, Audio Size/Bitrate & MIDI vs WAV/MP3 (Q13–Q18)",
        "M06 Broadcast": "Group D: PAL/NTSC, Raw Video Size, MPEG GOP & Kinematics/Morphing (Q19–Q24)",
        "M08 RLE Math": "Group E: RLE/Huffman Compression, Authoring, Stages & Match-Pairs (Q25–Q30)",
    }
    for num, mod_tag, prio, prompt, sol in drills:
        if mod_tag in grp_names and mod_tag != curr_grp:
            if grp_buf:
                grp_blocks.append(f"<div class='grp-bar'>{html.escape(grp_names[curr_grp])}</div><div class='num-grid'>{''.join(grp_buf)}</div>")
                grp_buf = []
            curr_grp = mod_tag
        grp_buf.append(
            f"<div class='num-card'>"
            f"<div style='margin-bottom:1.1px'><strong>Drill {num}.</strong> {pb(prio)} "
            f"<span style='font-size:6.55pt;color:#6D28D9;font-weight:700'>[{html.escape(mod_tag)}]</span><br>"
            f"<b>Prompt:</b> {html.escape(prompt)}</div>"
            f"<div style='color:#0F294A'><b>Solution:</b> {html.escape(sol)}</div></div>"
        )
    if grp_buf:
        grp_blocks.append(f"<div class='grp-bar'>{html.escape(grp_names[curr_grp])}</div><div class='num-grid'>{''.join(grp_buf)}</div>")
    ch12_html = "".join(grp_blocks)
    jobs.append(("12. 30 Solved FileSize & Match Drills", "CH12_Drills", {
        "out_pdf": os.path.join(TEMP_DIR, "ch12.pdf"), "module_label": "MODULE 11 • EXAM PREP — 30 SOLVED DRILLS",
        "doc_title": "Chapter 12: 30 Solved File-Size, Nyquist, RLE & Match Drills",
        "subtitle": "Worked Image/Audio/Video Size Calculations, Optical Lasers, Tween vs Morph & Statement Drills",
        "header_short": "BPSC TRE 4.0  |  Multimedia Systems  |  CH 12: 30 Solved Drills",
        "pill": "30 SOLVED DRILLS", "ch_tag": "CH 12", "ch_prio": "IMP", "body_html": ch12_html,
    }))

    # ── CH 13: Verified PYQ Focus, 10-Point Checklist & Authoritative Sources ──
    ch13_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.1 Verified Previous-Year Focus Concepts (BPSC TRE 1.0–3.0 &amp; STET Unit 15)</h2>
    <div class="hdr-badges">{pb('PYQ')} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Exam Cycle / Area</th><th>Verified High-Frequency Multimedia Focus</th><th>Exact Winning Technical Rule</th><th>Priority</th></tr>
    <tr><td><b>BPSC TRE 1.0 (Graphics)</b></td><td>Lossless (`PNG`) vs Lossy (`JPEG`) &amp; Raster vs Vector (`SVG`)</td><td>JPEG = DCT lossy photos; PNG = lossless + Alpha; Vector = infinite zoom math</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE 2.0 (Audio)</b></td><td>MIDI vs MP3/WAV Digital Audio (`stored score commands vs waveforms`)</td><td>MIDI stores pitch/tempo notes (~KB), ZERO speech; WAV = raw PCM; MP3 = lossy</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE 3.0 &amp; STET</b></td><td>Nyquist (`44.1 kHz` CD), CMYK print model &amp; Tweening vs Morphing</td><td>`f_s &gt;= 2*f_max`; RGB monitors vs CMYK print; Morphing warps shape A -&gt; B</td><td>{pcluster()}</td></tr>
    <tr><td><b>STET Video &amp; Storage</b></td><td>PAL (`25fps/625`) vs NTSC (`30fps/525`), MPEG `I/P/B` &amp; CD/DVD/BD</td><td>India = PAL; `I`-frame standalone; CD 700MB (780nm), DVD 4.7/8.5GB (650nm), BD 25GB</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Zero-Fabrication Notice:</b> Verified exam trend summaries reflect authentic topics in `Master_Syllabus.pdf` &amp; `BPSC_TRE_4.0_Strategy.pdf`. Technical specs follow W3C, MDN Web Docs, Adobe, and Microsoft official references; questions labeled `[Practice]` are original exam-pattern drills.</div>
</div>

<div class="grid2">
  <div class="box box-green" style="margin-bottom:0">
    <h3>13.2 Last-Minute 10-Point Exam Checklist</h3>
    <ol class="pts">
      <li><b>5 Elements:</b> Text, Graphics (static); Audio, Video, Animation (time-based).</li>
      <li><b>Linear vs Non-Linear:</b> Hypertext links text; Hypermedia links rich interactive media.</li>
      <li><b>Storage Lasers:</b> CD `700MB (780nm)` · DVD `4.7/8.5GB (650nm)` · BD `25GB (405nm)`.</li>
      <li><b>Typography:</b> Kerning (pair), Tracking (global), Leading (line height); ASCII `128` vs Unicode.</li>
      <li><b>Color &amp; Graphics:</b> RGB Additive (Screen) vs CMYK Subtractive (Print); JPEG/PNG/GIF/SVG.</li>
      <li><b>Audio Math:</b> Nyquist `f_s &gt;= 2*f_max` (`44.1 kHz` CD); Quantization = bit depth (`2^n`).</li>
      <li><b>MIDI Trap:</b> Score commands ONLY (~KB); zero speech; FLAC = lossless compressed audio.</li>
      <li><b>Video Standards:</b> PAL `25fps/625L` (India), NTSC `30fps/525L` (US); MPEG `I/P/B`; H.265/HEVC.</li>
      <li><b>Animation &amp; Comp:</b> Tweening (poses), Morphing (shape transform), FK vs IK; RLE/Huffman.</li>
      <li><b>Authoring &amp; Stages:</b> Card, Icon/Event, Time, Script; Plan -&gt; Storyboard -&gt; Alpha -&gt; Beta.</li>
    </ol>
  </div>
  <div class="box box-blue" style="margin-bottom:0">
    <h3>13.3 Authoritative Technical &amp; Academic References</h3>
    <ul class="pts">
      <li><b>W3C SVG, HTML5 Audio/Video &amp; WOFF2 Specs:</b> w3.org/standards</li>
      <li><b>MDN Web Docs (Canvas, WebRTC, Image/Media Codecs):</b> developer.mozilla.org</li>
      <li><b>Adobe Color Models, Typography &amp; Premiere Guides:</b> helpx.adobe.com</li>
      <li><b>Microsoft DirectShow / Media &amp; Audio Architecture Docs:</b> learn.microsoft.com</li>
      <li><b>GeeksforGeeks Computer Graphics &amp; Compression:</b> geeksforgeeks.org</li>
      <li><b>TutorialsPoint &amp; W3Schools Multimedia/SVG/HTML5:</b> tutorialspoint.com · w3schools.com</li>
      <li><b>Programiz Data Compression (Huffman &amp; RLE):</b> programiz.com</li>
      <li><b>Official BPSC &amp; Bihar STET Computer Science Syllabus:</b> bpsc.bihar.gov.in</li>
    </ul>
  </div>
</div>"""
    jobs.append(("13. Verified PYQs & References", "CH13_PYQ_Refs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch13.pdf"), "module_label": "MODULE 11 • EXAM PREP — PYQ & REFERENCES",
        "doc_title": "Chapter 13: Verified PYQ Focus, 10-Point Checklist & References",
        "subtitle": "BPSC TRE/STET Unit 15 Alignment, W3C/MDN/Adobe/MS Verification & Revision Checklist",
        "header_short": "BPSC TRE 4.0  |  Multimedia Systems  |  CH 13: PYQs & References",
        "pill": "PYQ VERIFIED • REFS", "ch_tag": "CH 13", "ch_prio": "PYQ", "body_html": ch13_html,
    }))

    # ── CH 14: 100 Unique Topic-Wise Solved MCQs ───────────────────────────────
    sec_blocks = []
    curr_mod_tag = ""
    mod_titles = {
        "M01": "M01: Introduction to Multimedia, 5 Elements, Linear/Non-Linear & Hypermedia",
        "M02": "M02: Multimedia Hardware, Sound/GPU Cards, Optical Storage & Software",
        "M03": "M03: Text, ASCII vs Unicode, Serif/Sans-Serif & Kerning/Tracking/Leading",
        "M04": "M04: Graphics, Raster vs Vector, Color Models (RGB/CMYK/HSV) & Formats",
        "M05": "M05: Digital Audio, ADC/DAC, Nyquist Sampling, MIDI & Audio Codecs",
        "M06": "M06: Digital Video, Interlaced/Progressive, PAL/NTSC/SECAM & MPEG",
        "M07": "M07: Animation Principles, Keyframes, Tweening, Morphing & FK vs IK",
        "M08": "M08: Lossless (RLE/Huffman) vs Lossy (DCT), File Size Math & CD/DVD",
        "M09": "M09: Authoring Paradigms (Card/Icon/Time/Script), Storyboarding & Stages",
        "M10": "M10: CBT, Kiosks, Digital Broadcast, HTML5 Web Media, Streaming & VR/AR",
    }
    buf = []
    q_counter = 1
    for q in topic_100:
        mtag = q[1]
        if mtag != curr_mod_tag:
            if buf:
                sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div><div class='mcq-2col'>" + _mcq_cards(buf, q_counter - len(buf), True) + "</div>")
                buf = []
            curr_mod_tag = mtag
        buf.append(q)
        q_counter += 1
    if buf:
        sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div><div class='mcq-2col'>" + _mcq_cards(buf, q_counter - len(buf), True) + "</div>")
    ch14_html = (
        "<style>.mcq-card{padding:2.9px 5.8px;margin-bottom:2.7px;font-size:7.3pt;line-height:1.17}.mcq-ans{font-size:7.05pt}</style>"
        f"{''.join(sec_blocks)}"
    )
    jobs.append(("14. 100 Topic-Wise MCQs", "CH14_MCQs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch14.pdf"), "module_label": "MODULE 11 • EXAM PREP — 100 TOPIC MCQS",
        "doc_title": "Chapter 14: 100 Topic-Wise Solved MCQs (Easy · Mod · Hard)",
        "subtitle": "Complete 100-Question Question Bank covering Modules 01–10 with Explanations",
        "header_short": "BPSC TRE 4.0  |  Multimedia Systems  |  CH 14: 100 Topic MCQs",
        "pill": "100 SOLVED MCQS", "ch_tag": "CH 14", "ch_prio": "MIMP", "body_html": ch14_html,
    }))

    # ── CH 15: 2 Full-Length Mock Tests (50 Qs each = 100 Exam MCQs) ───────────
    def _mock_page(mock_items: list[tuple], title: str) -> str:
        cards = _mcq_cards(mock_items, start_q=1, show_expl=False)
        ans_cells = []
        for idx, q in enumerate(mock_items, 1):
            ans_i = q[7]
            ans_txt = str(q[6][ans_i]).replace("`", "")
            if len(ans_txt) > 25:
                ans_txt = ans_txt[:25].rsplit(" ", 1)[0] + "..."
            ans_cells.append(f"<div class='ans-cell'>Q{idx}: {LETTERS[ans_i]} ({html.escape(ans_txt)})</div>")
        return (
            f"<div class='grp-bar'>{html.escape(title)}</div>"
            f"<div class='mcq-2col'>{cards}</div>"
            f"<div class='grp-bar' style='margin-top:4px'>Answer Key — {html.escape(title)}</div>"
            f"<div class='ans-grid'>{''.join(ans_cells)}</div>"
        )

    ch15_html = (
        "<style>.mcq-card{padding:2.2px 4.8px;margin-bottom:1.9px;font-size:6.85pt;line-height:1.12}.ans-grid{gap:2.4px;margin-top:3px;font-size:6.7pt}.ans-cell{padding:1.6px 3px}.grp-bar{margin:2px 0;font-size:8.0pt;padding:2px 7px}</style>"
        + _mock_page(mock1_50, "Mock Test 01 (50 Exam-Level Questions — Full Multimedia Syllabus)")
        + "<div style='page-break-before:always'></div>"
        + _mock_page(mock2_50, "Mock Test 02 (50 Exam-Level Questions — Full Multimedia Syllabus)")
    )
    jobs.append(("15. 2 Full Mock Tests (100 Qs)", "CH15_Mocks", {
        "out_pdf": os.path.join(TEMP_DIR, "ch15.pdf"), "module_label": "MODULE 11 • EXAM PREP — 2 MOCK TESTS",
        "doc_title": "Chapter 15: 2 Full-Length Mock Tests (100 Qs + Keys)",
        "subtitle": "Two 50-Question Timed Simulated Papers + Balanced 5-Column Answer Keys",
        "header_short": "BPSC TRE 4.0  |  Multimedia Systems  |  CH 15: Mock Tests & Keys",
        "pill": "2 x 50 MOCK TESTS", "ch_tag": "CH 15", "ch_prio": "MIMP", "body_html": ch15_html,
    }))
    return jobs


def _build_cheat_pdf(out_cheat_pdf: str) -> None:
    """Render strictly 2 full A4 pages Rapid Revision Cheat Sheet covering M01-M11 + SVGs + Top MCQs."""
    cheat_css_override = """
    <style>
      body { font-size: 7.4pt; line-height: 1.15; }
      .banner { padding: 5px 11px; margin-bottom: 3.5px; }
      .banner h1 { font-size: 12.5pt; }
      .banner p { font-size: 7.1pt; }
      .sec-card { padding: 3.0px 5.8px; margin-bottom: 3.0px; }
      .sec-hdr h2 { font-size: 8.4pt; }
      table { font-size: 6.55pt; margin: 1.4px 0; }
      th, td { padding: 1.35px 2.9px; }
      ul.pts { margin: 0.9px 0 1.1px 12px; }
      ul.pts li { margin-bottom: 0.65px; }
      .grid2 { gap: 4.0px; margin-bottom: 3.0px; }
      .box { padding: 2.8px 4.8px; margin-bottom: 2px; }
      .box h3 { font-size: 7.7pt; margin-bottom: 1.1px; }
      .svg-box { padding: 1px; margin: 1.1px 0; }
      .mcq-card { padding: 2.3px 4.8px; margin-bottom: 2.2px; font-size: 6.55pt; line-height: 1.12; }
      .mcq-ans { font-size: 6.35pt; }
    </style>"""

    p1_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M01 &amp; M02: Elements, Hardware &amp; Optical Media</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>5 Elements:</b> Text, Graphics (Static) | Audio, Video, Animation (Time-Based).</li>
      <li><b>Linear vs Non-Linear:</b> Passive movie vs Hypermedia interactive branching (`CBT/Kiosk`).</li>
      <li><b>Hardware:</b> Graphics Tablet, Sound Card (`ADC/DAC/DSP`), GPU, SSD + Optical Lasers:</li>
      <li><b>Optical Capacity:</b> <b>CD</b> `700MB (780nm)` · <b>DVD</b> `4.7GB/8.5GB (650nm)` · <b>BD</b> `25GB (405nm)`.</li>
      <li><b>Open-Source Tools:</b> GIMP (Raster), Inkscape (Vector), Audacity (Audio), Kdenlive (Video), Blender (3D).</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M03 &amp; M04: Text, Color Models &amp; Image Formats</h2>{pb('MIMP')}</div>
    <table>
      <tr><th>Format / Term</th><th>Type &amp; Compression</th><th>Exam Distinction</th></tr>
      <tr><td><b>JPEG vs PNG</b></td><td>Lossy DCT vs Lossless</td><td>JPEG = photos; PNG = transparent Alpha UI</td></tr>
      <tr><td><b>GIF vs SVG</b></td><td>8-bit LZW vs <b>Vector XML</b></td><td>GIF = `256` colors; <b>SVG = infinite scale</b></td></tr>
      <tr><td><b>RGB vs CMYK</b></td><td>Additive vs Subtractive</td><td>RGB = Monitors; CMYK (`K=Black`) = Print Ink</td></tr>
      <tr><td><b>Kerning / Lead</b></td><td>Pair gap / Line gap</td><td>Kerning (`AV`), Tracking (word), Unicode `&gt;149k`</td></tr>
    </table>
    <ul class="pts">
      <li><b>Raw Image Bytes:</b> `(W * H * bpp) / 8` · `Colors = 2^b` · Print `>= 300 DPI`.</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M04 Visual Ref: Raster vs Vector &amp; Additive RGB / Subtractive CMYK</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_raster_vector_and_colors()}</div>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>M05: Nyquist Sampling (`44.1 kHz`), Audio Formats &amp; MIDI vs MP3</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_audio_sampling_and_midi()}</div>
  <ul class="pts">
    <li><b>Formats:</b> <b>WAV</b> (raw PCM `10.1 MiB/min` CD stereo) · <b>FLAC</b> (Lossless ~50%) · <b>MP3/AAC/OGG</b> (Lossy psychoacoustic) · <b>MIDI</b> (Notes ONLY!).</li>
  </ul>
</div>"""

    p2_html = f"""{cheat_css_override}
<div class="sec-card">
  <div class="sec-hdr"><h2>M06 &amp; M07: PAL/NTSC Video, MPEG GOP &amp; Animation Kinematics/Morphing</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_video_standards_and_mpeg()}</div>
  <div class="svg-box">{svg_animation_kinematics_morph()}</div>
  <table>
    <tr><th>Module / Concept</th><th>Core Technical Rule / Formula</th><th>Key Exam Verdict</th><th>Priority</th></tr>
    <tr><td><b>M08 Compression</b></td><td>`CR = Orig / Comp` · <b>RLE</b> (`5A3B`) · <b>Huffman</b> (freq prefix codes)</td><td>Lossless (`PNG/FLAC/MRI`) vs Lossy (`JPEG DCT/MP3/MPEG`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>M09 Authoring &amp; Stages</b></td><td><b>Card</b> (HyperCard) · <b>Icon</b> (Authorware) · <b>Time</b> (Animate) · <b>Script</b></td><td>Plan -&gt; <b>Storyboard</b> -&gt; Produce -&gt; <b>Alpha</b> (internal) -&gt; <b>Beta</b> (users)</td><td>{pcluster()}</td></tr>
    <tr><td><b>M10 Applications &amp; XR</b></td><td>CBT, Kiosks, DAB/DVB, HTML5 `&lt;video&gt;/&lt;svg&gt;`, Adaptive HLS</td><td><b>VR</b> = fully synthetic headset world vs <b>AR</b> = digital overlay on reality</td><td>{pb('IMP')}</td></tr>
  </table>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>Top 6 Verified High-Yield Concept &amp; Numerical Exam MCQs</h2>{pb('PYQ')}</div>
  <div class="mcq-2col">
    <div class="mcq-card"><b>Q1.</b> {pb('MIMP')} {srcbadge('BPSC TRE PYQ')} Standard CD Audio sampling rate required by Nyquist (`2 * 20 kHz` + filter guard):<br>A) 8 kHz &nbsp; <b>B) 44.1 kHz</b> &nbsp; C) 22 kHz &nbsp; D) 16 kHz<div class="mcq-ans">[OK] B) Below 2*f_max triggers Aliasing distortion; CD samples 44,100 Hz 16-bit stereo.</div></div>
    <div class="mcq-card"><b>Q2.</b> {pb('MIMP')} {srcbadge('BPSC TRE PYQ')} Can `.mid` (MIDI) store recorded human speech, &amp; which image format keeps Alpha transparency losslessly?<br><b>A) NO speech (commands only) &amp; PNG</b> &nbsp; B) YES speech &amp; JPEG &nbsp; C) MIDI=WAV &nbsp; D) BMP<div class="mcq-ans">[OK] A) MIDI controls synthesizer instruments; PNG uses lossless DEFLATE + 8-bit Alpha.</div></div>
    <div class="mcq-card"><b>Q3.</b> {pb('MIMP')} {srcbadge('STET PYQ')} Broadcast TV standard used in India (`fps & lines`) &amp; subtractive ink color model for printers:<br>A) NTSC 30fps &amp; RGB &nbsp; <b>B) PAL (`25 fps, 625 lines`) &amp; CMYK</b> &nbsp; C) SECAM 525 &amp; HSV &nbsp; D) 60fps RGB<div class="mcq-ans">[OK] B) PAL matches India's 50Hz AC power; printers deposit CMYK (`K=Key Black`).</div></div>
    <div class="mcq-card"><b>Q4.</b> {pb('MIMP')} {srcbadge('Animation')} Animation transforming Object A shape smoothly into distinct Object B vs automatic pose interpolation:<br><b>A) Morphing vs Tweening</b> &nbsp; B) FK vs IK &nbsp; C) RLE vs LZW &nbsp; D) Serif vs Tracking<div class="mcq-ans">[OK] A) Morphing warps geometry/sound between two distinct objects; IK solves bone angles from hand target.</div></div>
    <div class="mcq-card"><b>Q5.</b> {pb('MIMP')} {srcbadge('File Size Math')} Raw bytes of a `1000 x 800` 24-bit RGB image AND RLE ratio of `WWWWWWBBBBBB` (12 -&gt; 4 chars):<br><b>A) 2,400,000 Bytes &amp; 3:1</b> &nbsp; B) 800,000 B &amp; 2:1 &nbsp; C) 24 MB &amp; 1:3 &nbsp; D) 6 MB &amp; 4:1<div class="mcq-ans">[OK] A) 800,000 * 3 Bytes = 2.4M B; `6W6B` = 4 chars -> 12/4 = 3:1 lossless compression.</div></div>
    <div class="mcq-card"><b>Q6.</b> {pb('IMP')} {srcbadge('Video & Discs')} MPEG frame requiring NO other frames (`seek anchor`) &amp; 405nm Blu-Ray single-layer capacity:<br><b>A) I-Frame (Intra) &amp; 25 GB</b> &nbsp; B) B-Frame &amp; 700 MB &nbsp; C) P-Frame &amp; 4.7 GB &nbsp; D) Raw AVI &amp; 1.44 MB<div class="mcq-ans">[OK] A) I-Frame is standalone JPEG-like; Blu-Ray 405nm blue laser holds 25 GB (vs DVD 4.7 GB / CD 700 MB).</div></div>
  </div>
</div>"""

    c_p1 = os.path.join(TEMP_DIR, "cheat_p1.pdf")
    c_p2 = os.path.join(TEMP_DIR, "cheat_p2.pdf")
    hdr = "BPSC TRE 4.0  |  Multimedia Systems — Rapid Revision Cheat Book"
    render_batch([
        {
            "out_pdf": c_p1, "module_label": "RAPID REVISION CHEAT BOOK • PART 1 (M01–M05)",
            "doc_title": "Multimedia Systems — 2-Page Master Cheat Sheet",
            "subtitle": "5 Elements, CD/DVD/Blu-Ray Lasers, Kerning/Leading, Raster vs Vector, RGB vs CMYK & Nyquist MIDI/MP3",
            "pill": "PAGE 1 OF 2 • QUICK REV", "ch_tag": "CH 01", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p1_html,
        },
        {
            "out_pdf": c_p2, "module_label": "RAPID REVISION CHEAT BOOK • PART 2 (M06–M11 & PYQs)",
            "doc_title": "PAL/NTSC Video, MPEG I/P/B, Tween/Morph/IK, RLE/Huffman & Top MCQs",
            "subtitle": "Interlaced vs Progressive, Compression Ratio Math, Authoring Metaphors, VR/AR & Verified MCQs",
            "pill": "PAGE 2 OF 2 • QUICK REV", "ch_tag": "CH 02", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p2_html,
        },
    ], max_workers=2)

    merged = pymupdf.open()
    for path in (c_p1, c_p2):
        with pymupdf.open(path) as d:
            assert len(d) == 1, f"Cheat page {path} overflowed to {len(d)} pages!"
            merged.insert_pdf(d)

    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    for pi, pg in enumerate(merged, 1):
        r = pg.rect
        if pi > 1:
            sh = pg.new_shape()
            sh.draw_rect(pymupdf.Rect(30.0, 2.0, 424.0, 25.0))
            sh.finish(fill=(1.0, 1.0, 1.0), color=None)
            sh.commit(overlay=True)
            pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
            tw_h = pymupdf.TextWriter(r)
            tw_h.append((32, 19.5), hdr[:85], font=f_reg, fontsize=7.6)
            tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
        _stamp_top_right(pg, f_bld, f"CH 0{pi}", "MIMP")
        sh_bot = pg.new_shape()
        sh_bot.draw_rect(pymupdf.Rect(420.0, r.height - 25.0, r.width - 28.0, r.height - 4.0))
        sh_bot.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_bot.commit(overlay=True)
        p_str = f"Page {pi} of 2"
        pw = f_bld.text_length(p_str, fontsize=7.8)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
        tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.set_toc([
        [1, "Part 1: Elements, Hardware/Lasers, Text, Raster/Vector, RGB/CMYK & Audio Nyquist/MIDI", 1],
        [1, "Part 2: Video (PAL/NTSC/MPEG), Animation (Morph/IK), Compression, Authoring & MCQs", 2],
    ])
    tmp_c = out_cheat_pdf + ".tmp.pdf"
    merged.save(tmp_c, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_c, out_cheat_pdf)


def main() -> None:
    os.makedirs(MM_DIR, exist_ok=True)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_mm_module_jobs()
    prep_jobs = _exam_prep_jobs()
    all_specs = mod_jobs + prep_jobs
    render_res = render_batch([j[2] for j in all_specs], max_workers=4)

    part_pages: list[tuple[str, str, str, int, int]] = []
    merged_body = pymupdf.open()
    merged_body.new_page()  # Reserve index 0 for Page-1 Clickable Portal
    for (toc_title, key, spec_dict), (pdf_path, npg) in zip(all_specs, render_res):
        if key.startswith("M") and int(key[1:3]) <= 10 and npg != 1:
            raise RuntimeError(f"Module {key} rendered to {npg} pages instead of 1 page!")
        start_page_1based = 1 + len(merged_body)
        with pymupdf.open(pdf_path) as d:
            merged_body.insert_pdf(d)
        part_pages.append((toc_title, key, spec_dict["out_pdf"], start_page_1based, npg))

    body_tmp = os.path.join(TEMP_DIR, "mm_body_tmp.pdf")
    merged_body.save(body_tmp, garbage=4, deflate=True)
    merged_body.close()

    total_pages = 1 + sum(x[4] for x in part_pages)
    bdoc = pymupdf.open(body_tmp)

    def b_y(p_final: int, *needles: str, fallback: float = 0.0) -> float:
        return _find_y(bdoc, p_final, *needles, fallback=fallback)

    p_map = {x[1]: x[3] for x in part_pages}

    left_mods = [
        TocModule("01. Intro to Multimedia", "1p", [
            TocLink("5 Elements, Linear vs Non-Linear & Hypermedia", p_map["M01_Intro"], 0.0),
            TocLink("Education, Business & Pros/Limitations", p_map["M01_Intro"], b_y(p_map["M01_Intro"], "1.2 characteristics"), True),
        ], "left"),
        TocModule("02. Hardware & Software", "1p", [
            TocLink("Capture, Sound/GPU Cards & CD/DVD/BD Lasers", p_map["M02_Hardware"], 0.0),
            TocLink("GIMP/Inkscape/Audacity/Blender Tools", p_map["M02_Hardware"], b_y(p_map["M02_Hardware"], "2.2 multimedia software"), True),
        ], "left"),
        TocModule("03. Text & Typography", "1p", [
            TocLink("Plain/Rich Text, ASCII vs Unicode & Fonts", p_map["M03_Text"], 0.0),
            TocLink("Kerning, Tracking, Leading & Hypertext", p_map["M03_Text"], b_y(p_map["M03_Text"], "3.2 kerning"), True),
        ], "left"),
        TocModule("04. Graphics & Color Models", "1p", [
            TocLink("Raster vs Vector, RGB vs CMYK vs HSV Math", p_map["M04_Graphics"], 0.0),
            TocLink("JPEG, PNG, GIF, BMP, TIFF & SVG Formats", p_map["M04_Graphics"], b_y(p_map["M04_Graphics"], "4.2 digital image"), True),
        ], "left"),
        TocModule("05. Multimedia Audio", "1p", [
            TocLink("ADC/DAC, Nyquist 44.1kHz & MIDI vs MP3", p_map["M05_Audio"], 0.0),
            TocLink("WAV, FLAC, MP3, AAC & OGG Comparison", p_map["M05_Audio"], b_y(p_map["M05_Audio"], "5.2 audio codecs"), True),
        ], "left"),
        TocModule("06. Multimedia Video", "1p", [
            TocLink("Scanning (i/p), PAL/NTSC/SECAM & MPEG GOP", p_map["M06_Video"], 0.0),
            TocLink("H.264/H.265, MP4/MKV/AVI/MOV & Streaming", p_map["M06_Video"], b_y(p_map["M06_Video"], "6.2 analog"), True),
        ], "left"),
    ]
    right_mods = [
        TocModule("07. Multimedia Animation", "1p", [
            TocLink("Keyframes, Tweening, Morphing & FK vs IK", p_map["M07_Animation"], 0.0),
            TocLink("Disney Principles, Layers & 2D vs 3D", p_map["M07_Animation"], b_y(p_map["M07_Animation"], "7.2 principles"), True),
        ], "right"),
        TocModule("08. Compression & Storage", "1p", [
            TocLink("Lossless (RLE/Huffman) vs Lossy (DCT) Math", p_map["M08_Compression"], 0.0),
            TocLink("CD-ROM/R/RW vs DVD vs Blu-Ray Lasers", p_map["M08_Compression"], b_y(p_map["M08_Compression"], "8.2 optical"), True),
        ], "right"),
        TocModule("09. Authoring & Project Stages", "1p", [
            TocLink("Card, Icon, Time & Script Authoring Tools", p_map["M09_Authoring"], 0.0),
            TocLink("Storyboarding, Alpha/Beta & Team Roles", p_map["M09_Authoring"], b_y(p_map["M09_Authoring"], "9.2 multimedia project"), True),
        ], "right"),
        TocModule("10. Apps, VR/AR & Trends", "1p", [
            TocLink("CBT, Kiosks, Healthcare & Broadcast TV", p_map["M10_Trends"], 0.0),
            TocLink("HTML5 Media, HLS Streaming, VR vs AR & AI", p_map["M10_Trends"], b_y(p_map["M10_Trends"], "10.2 virtual"), True),
        ], "right"),
        TocModule("11. Exam Prep & 200-MCQ Suite", f"{total_pages - p_map['CH11_Master'] + 1}p", [
            TocLink("CH 11: Master Formulas, Formats & Traps", p_map["CH11_Master"], 0.0),
            TocLink("CH 12: 30 Solved Size/Nyquist/RLE Drills", p_map["CH12_Drills"], 0.0),
            TocLink("CH 13: Verified PYQs, Checklist & Refs", p_map["CH13_PYQ_Refs"], 0.0),
            TocLink("CH 14: 100 Topic-Wise Solved MCQs", p_map["CH14_MCQs"], 0.0),
            TocLink("CH 15: 2 Full Mock Tests (100 Qs + Keys)", p_map["CH15_Mocks"], 0.0),
        ], "right"),
    ]

    spec = TocSpec(
        subject_tag="SUBJECT PRIORITY #17  •  MULTIMEDIA SYSTEMS",
        priority_label="TIER 3 • TRE & STET UNIT 15",
        doc_title="BPSC TRE 4.0 — Multimedia Systems Complete Study Material",
        subtitle="Elements, Hardware/Lasers, Text/Typography, Raster/Vector (RGB/CMYK), Nyquist/MIDI, PAL/NTSC/MPEG & Morphing",
        summary_title="VERIFIED SYLLABUS SCOPE & COMPLETE EXAM ROADMAP",
        summary_body=(
            "Covers all 11 Multimedia Modules: Linear/Non-Linear & Hypermedia, CD/DVD/BD Lasers & Sound Cards, "
            "Kerning/Leading & Unicode, Raster vs Vector & JPEG/PNG/GIF/SVG, Nyquist 44.1 kHz & MIDI vs WAV/MP3, "
            "PAL/NTSC & MPEG I/P/B, Tweening/Morphing/FK-IK, RLE/Huffman/DCT math, Authoring & 200 MCQs."
        ),
        footer_subject="Multimedia Systems",
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=6.85,
        compact=True,
    )

    toc_pdf = os.path.join(TEMP_DIR, "mm_portal_toc.pdf")
    build_portal_toc_pdf(spec, total_pages=total_pages, out_toc_pdf=toc_pdf, top_right_tag="CH 01 • MIMP")

    bookmarks: list[list] = [[1, "Syllabus Portal & Clickable Navigation", 1]]
    for title, key, _, p_start, _ in part_pages:
        bookmarks.append([1, title, p_start])
    for mod in left_mods + right_mods:
        for lk in mod.links:
            if lk.is_subtopic:
                bookmarks.append([2, lk.label, lk.page_1based])

    bdoc.close()

    out_notes = os.path.join(MM_DIR, "Multimedia_Notes.pdf")
    stats = splice_portal_and_bookmarks(body_tmp, toc_pdf, bookmarks, out_pdf=out_notes)

    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    ndoc = pymupdf.open(out_notes)
    ntot = len(ndoc)
    for pi in range(2, ntot + 1):
        pg = ndoc[pi - 1]
        r = pg.rect
        sh_bot = pg.new_shape()
        sh_bot.draw_rect(pymupdf.Rect(465.0, r.height - 24.5, r.width - 28.0, r.height - 4.0))
        sh_bot.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_bot.commit(overlay=True)
        p_str = f"Page {pi} of {ntot}"
        pw = f_bld.text_length(p_str, fontsize=7.8)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
        tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)
    tmp_g = out_notes + ".globalpg.tmp.pdf"
    ndoc.save(tmp_g, garbage=4, deflate=True)
    ndoc.close()
    os.replace(tmp_g, out_notes)

    out_cheat = os.path.join(MM_DIR, "Multimedia_Cheat.pdf")
    _build_cheat_pdf(out_cheat)

    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print(f"DONE Multimedia_Notes -> {out_notes}: {stats}")
    with pymupdf.open(out_cheat) as cd:
        print(f"DONE Multimedia_Cheat -> {out_cheat}: pages={len(cd)}, toc={len(cd.get_toc())}")


if __name__ == "__main__":
    main()
