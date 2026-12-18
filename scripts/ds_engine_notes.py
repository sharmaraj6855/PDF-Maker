"""Shared cool colorful A4 Study Notes PDF engine for SECE2221 Data Structures Modules 1-9."""
import html
import os
import subprocess
import pymupdf as fitz

CHROME_CANDIDATES = [
    r"C:\Users\HP\.cache\puppeteer\chrome-headless-shell\win64-156.0.8078.47\chrome-headless-shell-win64\chrome-headless-shell.exe",
    r"C:\Users\HP\.cache\puppeteer\chrome\win64-156.0.8078.47\chrome-win64\chrome.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def _find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Headless Chromium / Edge binary not found.")


def _uri(path: str) -> str:
    return "file:///" + os.path.abspath(path).replace("\\", "/").lstrip("/")


def build_ds_notes_pdf(spec: dict, out_pdf: str, temp_dir: str):
    """
    Render a rich, colorful A4 portrait Study Notes PDF booklet from a structured spec dict:
    spec = {
      'mod_num': 'Module 1', 'title': '...', 'subtitle': '...', 'weightage': '4 Hrs | 10%',
      'sections': [
        {
          'title': '...', 'badge': '...',
          'bullets': [...], 'analogy': '...',
          'table': {'headers': [...], 'rows': [[...]]},   # optional
          'code': {'title': '...', 'body': '...', 'output': '...'},  # optional
          'diagram': 'path/to/img.png',  # optional
        }
      ],
      'quiz': [('Q...', 'Ans...')]
    }
    """
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(temp_dir, exist_ok=True)
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo = _uri(os.path.join(root, "soelogo.png"))
    wm_path = os.path.join(root, "watermark.png")
    wm_uri = _uri(wm_path)

    toc_html = "".join(
        f'<a href="#sec{i+1}" class="toc-item"><span class="toc-n">{i+1}</span> {html.escape(s["title"])}</a>'
        for i, s in enumerate(spec["sections"])
    ) + '<a href="#quiz" class="toc-item"><span class="toc-n">Q</span> Quick Revision &amp; Viva Questions</a>'

    sec_blocks = []
    for i, s in enumerate(spec["sections"], 1):
        b_items = "".join(f"<li>{item}</li>" for item in s.get("bullets", []))
        analogy_html = (
            f'<div class="analogy"><strong>Real-Life Example:</strong> {s["analogy"]}</div>'
            if s.get("analogy") else ""
        )
        formula_html = (
            f'<div class="formula-box"><strong>Key Formula / Rule:</strong> {s["formula"]}</div>'
            if s.get("formula") else ""
        )
        tip_html = (
            f'<div class="tip-box"><strong>Exam &amp; Interview Tip:</strong> {s["tip"]}</div>'
            if s.get("tip") else ""
        )
        tbl_html = ""
        if s.get("table"):
            t = s["table"]
            ths = "".join(f"<th>{html.escape(str(h))}</th>" for h in t["headers"])
            trs = "".join(
                "<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in row) + "</tr>"
                for row in t["rows"]
            )
            tbl_html = f'<table class="tbl"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'
        diag_html = (
            f'<div class="diag-box"><img src="{_uri(s["diagram"])}" alt="Diagram"/></div>'
            if s.get("diagram") and os.path.exists(s["diagram"]) else ""
        )
        code_html = ""
        if s.get("code"):
            cd = s["code"]
            out_block = f'<div class="code-out"><strong>Verified Output:</strong> {html.escape(cd["output"])}</div>' if cd.get("output") else ""
            code_html = f'''
            <div class="code-card">
              <div class="code-hdr">{html.escape(cd["title"])}</div>
              <pre>{html.escape(cd["body"])}</pre>
              {out_block}
            </div>'''

        sec_blocks.append(f'''
        <section id="sec{i}" class="sec-card">
          <div class="sec-hdr">
            <span class="sec-badge">{html.escape(s.get("badge", f"Topic {i}"))}</span>
            <h2>{i}. {html.escape(s["title"])}</h2>
          </div>
          {f'<ul class="bul">{b_items}</ul>' if b_items else ''}
          {formula_html}
          {analogy_html}
          {tip_html}
          {diag_html}
          {tbl_html}
          {code_html}
        </section>''')

    quiz_items = "".join(
        f'<div class="q-item"><div class="q-q">Q{qi}. {html.escape(q)}</div><div class="q-a"><strong>Ans:</strong> {html.escape(a)}</div></div>'
        for qi, (q, a) in enumerate(spec.get("quiz", []), 1)
    )

    doc_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>{html.escape(spec["mod_num"])} - {html.escape(spec["title"])}</title>
<style>
  @page {{ size: A4 portrait; margin: 13mm 13mm 16mm 13mm; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: 'Cambria', Georgia, serif; color: #0f172a; font-size: 9.8pt; line-height: 1.46; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  .wm-bg {{ position: fixed; top: 32%; left: 20%; width: 60%; opacity: 0.06; z-index: -1; pointer-events: none; }}
  .hero {{ background: linear-gradient(135deg, #0f294a 0%, #0369a1 58%, #0d7377 100%); color: #fff; border-radius: 12px; padding: 14px 18px; margin-bottom: 11px; }}
  .hero-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }}
  .uni-pill {{ background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.35); padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 700; }}
  .wt-pill {{ background: #fde68a; color: #0f294a; padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 800; }}
  .hero h1 {{ margin: 0 0 3px; font-size: 17.5pt; line-height: 1.18; }}
  .hero p {{ margin: 0; font-size: 9.6pt; color: #e0f2fe; }}
  .meta-bar {{ display: flex; justify-content: space-between; align-items: center; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px 12px; margin-bottom: 10px; font-size: 8.8pt; }}
  .meta-bar img {{ height: 24px; }}
  .toc-box {{ background: #eff6ff; border: 1.2px solid #0284c7; border-radius: 10px; padding: 9px 13px; margin-bottom: 12px; }}
  .toc-title {{ font-weight: 800; color: #0f294a; font-size: 10.5pt; margin-bottom: 5px; }}
  .toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4px 14px; }}
  .toc-item {{ text-decoration: none; color: #0f294a; font-size: 9pt; display: flex; align-items: center; gap: 6px; }}
  .toc-n {{ background: #0f294a; color: #fff; font-weight: 700; font-size: 7.5pt; padding: 1px 6px; border-radius: 99px; }}
  .sec-card {{ background: #ffffff; border: 1.2px solid #cbd5e1; border-top: 3.5px solid #0d7377; border-radius: 10px; padding: 10px 13px; margin-bottom: 10px; }}
  .sec-hdr {{ display: flex; align-items: center; gap: 8px; margin-bottom: 5px; page-break-after: avoid; }}
  .sec-badge {{ background: #e0f2fe; color: #0369a1; border: 1px solid #7dd3fc; border-radius: 99px; padding: 1px 8px; font-size: 7.8pt; font-weight: 700; text-transform: uppercase; }}
  .sec-hdr h2 {{ margin: 0; font-size: 12pt; color: #0f294a; }}
  ul.bul {{ margin: 4px 0 6px 18px; padding: 0; }}
  ul.bul li {{ margin-bottom: 3.5px; }}
  .kw {{ color: #c41414; font-weight: 700; }}
  .kb {{ color: #0369a1; font-weight: 700; }}
  .kg {{ color: #15803d; font-weight: 700; }}
  .analogy {{ background: #fef3c7; border-left: 4px solid #b45309; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .formula-box {{ background: #eff6ff; border-left: 4px solid #0369a1; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .tip-box {{ background: #ecfdf5; border-left: 4px solid #15803d; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box {{ text-align: center; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box img {{ max-width: 100%; max-height: 225px; }}
  .tbl {{ width: 100%; border-collapse: collapse; margin: 6px 0; font-size: 8.8pt; page-break-inside: avoid; }}
  .tbl th {{ background: #0f294a; color: #fff; padding: 5px 7px; text-align: left; border: 1px solid #0f294a; }}
  .tbl td {{ padding: 4px 7px; border: 1px solid #cbd5e1; }}
  .tbl tr:nth-child(even) td {{ background: #f8fafc; }}
  .code-card {{ background: #0f1f38; color: #e2e8f0; border: 1.5px solid #0d9488; border-radius: 8px; margin: 6px 0; overflow: hidden; }}
  .code-hdr {{ background: #16325c; color: #7dd3fc; padding: 4px 10px; font-size: 8.4pt; font-weight: 700; border-bottom: 1px solid #38bdf8; }}
  .code-card pre {{ margin: 0; padding: 7px 10px; font-family: 'Cambria', monospace; font-size: 8.4pt; line-height: 1.35; white-space: pre-wrap; }}
  .code-out {{ background: #134e4a; color: #ccfbf1; padding: 4px 10px; font-size: 8.3pt; border-top: 1px solid #0d9488; }}
  .quiz-card {{ background: #f0fdf4; border: 1.3px solid #15803d; border-radius: 10px; padding: 10px 13px; page-break-inside: avoid; }}
  .quiz-card h2 {{ margin: 0 0 6px; color: #15803d; font-size: 12pt; }}
  .q-item {{ background: #ffffff; border: 1px solid #bbf7d0; border-radius: 6px; padding: 5px 9px; margin-bottom: 5px; font-size: 9pt; }}
  .q-q {{ font-weight: 700; color: #0f294a; }}
</style></head><body>
  <img src="{wm_uri}" class="wm-bg" alt=""/>
  <div class="hero">
    <div class="hero-top">
      <span class="uni-pill">P. P. SAVANI UNIVERSITY • SECE2221 DATA STRUCTURES</span>
      <span class="wt-pill">{html.escape(spec["mod_num"])} • {html.escape(spec["weightage"])}</span>
    </div>
    <h1>{html.escape(spec["title"])}</h1>
    <p>{html.escape(spec["subtitle"])}</p>
  </div>
  <div class="meta-bar">
    <span><strong>Prepared by:</strong> Mr. Rajkumar Sharma (RKS) &nbsp;|&nbsp; <strong>Sources:</strong> Course Notes, W3Schools &amp; GeeksforGeeks</span>
    <img src="{soelogo}" alt="PPSU SOE"/>
  </div>
  <div class="toc-box">
    <div class="toc-title">Table of Contents (Quick Navigation)</div>
    <div class="toc-grid">{toc_html}</div>
  </div>
  {''.join(sec_blocks)}
  <section id="quiz" class="quiz-card">
    <h2>Quick Revision &amp; Exam Viva Questions</h2>
    {quiz_items}
  </section>
</body></html>"""

    html_p = os.path.join(temp_dir, f"_notes_{spec['mod_num'].replace(' ', '_').lower()}.html")
    raw_pdf = os.path.join(temp_dir, f"_notes_{spec['mod_num'].replace(' ', '_').lower()}_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
         f"--print-to-pdf={raw_pdf}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    # Stamp clean footer on every A4 page with PyMuPDF
    doc = fitz.open(raw_pdf)
    tot = len(doc)
    for pi, page in enumerate(doc, 1):
        rect = page.rect
        page.draw_line((36, rect.height - 28), (rect.width - 36, rect.height - 28), color=(0.8, 0.84, 0.88), width=0.7)
        page.insert_text((36, rect.height - 15),
                         f"School of Engineering, P P Savani University  |  SECE2221 – Data Structures ({spec['mod_num']})  |  RKS",
                         fontsize=8.2, color=(0.28, 0.33, 0.41))
        page.insert_text((rect.width - 92, rect.height - 15), f"Page {pi} of {tot}", fontsize=8.2, color=(0.06, 0.16, 0.29))
    doc.save(out_pdf)
    doc.close()
    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)
    print(f"Saved Notes PDF ({tot} A4 pages) -> {out_pdf}")
