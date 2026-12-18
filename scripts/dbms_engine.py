"""Shared Cambria-only PPTX & A4 Notes PDF engine for SECE2280 DBMS Lectures & Practicals."""
import html
import os
import re
import subprocess
import sys

import pymupdf as fitz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from build_sece4221_prac1 import (
    ACCENT_BLUE,
    LIGHT_BLUE_BG,
    NAVY,
    TEAL,
    WHITE,
    add_bullet_list,
    add_card,
    add_notes,
    add_text_box,
    decorate_content_slide,
    no_border,
    set_run,
)
from ds_engine_notes import _find_chrome, _uri
from ds_engine_pptx import DSDeck, make_runs

COURSE_LABEL_DBMS = "SECE2280 – Database Management System"

SQL_KEYWORDS = {
    "SELECT", "FROM", "WHERE", "INSERT", "INTO", "VALUES", "UPDATE", "SET", "DELETE",
    "CREATE", "ALTER", "DROP", "TRUNCATE", "RENAME", "TABLE", "VIEW", "INDEX", "SEQUENCE",
    "PRIMARY", "FOREIGN", "KEY", "REFERENCES", "UNIQUE", "NOT", "NULL", "CHECK", "DEFAULT",
    "CONSTRAINT", "CASCADE", "RESTRICT", "ON", "ADD", "MODIFY", "COLUMN", "JOIN", "INNER",
    "LEFT", "RIGHT", "FULL", "OUTER", "NATURAL", "CROSS", "USING", "GROUP", "BY", "HAVING",
    "ORDER", "ASC", "DESC", "AS", "DISTINCT", "ALL", "ANY", "SOME", "EXISTS", "IN", "BETWEEN",
    "LIKE", "IS", "AND", "OR", "UNION", "INTERSECT", "MINUS", "EXCEPT", "COMMIT", "ROLLBACK",
    "SAVEPOINT", "BEGIN", "TRANSACTION", "GRANT", "REVOKE", "TO", "PUBLIC", "DECLARE", "END",
    "EXCEPTION", "WHEN", "THEN", "ELSE", "ELSIF", "IF", "LOOP", "FOR", "WHILE", "EXIT",
    "CURSOR", "OPEN", "FETCH", "CLOSE", "INTO", "TYPE", "ROWTYPE", "PROCEDURE", "FUNCTION",
    "RETURN", "TRIGGER", "BEFORE", "AFTER", "EACH", "ROW", "REPLACE", "RAISE", "NO_DATA_FOUND",
    "ZERO_DIVIDE", "TOO_MANY_ROWS", "INT", "INTEGER", "VARCHAR", "VARCHAR2", "CHAR", "NUMBER",
    "DATE", "DECIMAL", "FLOAT", "BOOLEAN", "NUMERIC", "COUNT", "SUM", "AVG", "MIN", "MAX",
    "UPPER", "LOWER", "LENGTH", "SUBSTR", "ROUND", "MOD", "COALESCE", "NVL", "PRAGMA", "LIMIT",
}


def render_sql_syntax_code(tb, code_lines: list[str], code_size_pt: float = 12.0):
    """Syntax-highlight SQL and PL/SQL code lines strictly using Cambria."""
    SYN_PLAIN = RGBColor(226, 232, 240)
    SYN_KW = RGBColor(125, 211, 252)
    SYN_FUNC = RGBColor(196, 181, 253)
    SYN_STR = RGBColor(253, 230, 138)
    SYN_NUM = RGBColor(103, 232, 249)
    SYN_CMT = RGBColor(110, 231, 183)
    SYN_PUNCT = RGBColor(148, 163, 184)

    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)

    token_re = re.compile(
        r"(--.*$|/\*.*?\*/|'(?:''|[^'])*'|\"[^\"]*\"|\b[A-Za-z_][A-Za-z0-9_$#]*\b|\b\d+(?:\.\d+)?\b)"
    )

    def add_gap(p, chunk: str):
        for part in re.findall(r"\s+|\S+", chunk):
            set_run(p.add_run(), part, code_size_pt, color=SYN_PLAIN if part.isspace() else SYN_PUNCT)

    for idx, line in enumerate(code_lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        if not line.strip():
            p.space_after = Pt(1.0)
            set_run(p.add_run(), " ", 7.0, color=SYN_PLAIN)
            continue
        p.space_after = Pt(1.5)
        pos = 0
        for m in token_re.finditer(line):
            if m.start() > pos:
                add_gap(p, line[pos:m.start()])
            tok = m.group(0)
            if tok.startswith("--") or tok.startswith("/*"):
                set_run(p.add_run(), tok, code_size_pt, italic=True, color=SYN_CMT)
            elif tok.startswith(("'", '"')):
                set_run(p.add_run(), tok, code_size_pt, color=SYN_STR)
            elif tok[0].isdigit():
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=SYN_NUM)
            elif tok.upper() in SQL_KEYWORDS:
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=SYN_KW)
            elif m.end() < len(line) and line[m.end()] == "(":
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=SYN_FUNC)
            else:
                set_run(p.add_run(), tok, code_size_pt, color=SYN_PLAIN)
            pos = m.end()
        if pos < len(line):
            add_gap(p, line[pos:])


def add_sql_ide_panel(
    slide,
    code_title: str,
    code_lines: list[str],
    explain_title: str,
    explain_bullets: list,
    output_text: str,
    code_size_pt: float = 12.0,
    output_title: str = "Verified SQL Output",
):
    """Dark Navy-Teal IDE panel tailored cleanly for SQL / PL/SQL code + terminal output."""
    CODE_BG = RGBColor(15, 31, 56)
    CODE_HDR = RGBColor(22, 50, 92)
    CODE_ACCENT = RGBColor(56, 189, 248)
    TERM_HDR = RGBColor(19, 78, 74)
    TERM_BORDER = RGBColor(13, 148, 136)
    TERM_TITLE = RGBColor(153, 246, 228)
    TERM_TEXT = RGBColor(204, 251, 241)

    add_card(slide, 0.55, 1.38, 7.50, 5.42, fill=CODE_BG, border=TEAL, border_pt=1.5, radius=0.0)
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.50), Inches(0.38))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = CODE_HDR; no_border(hdr)
    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.75), Inches(7.50), Inches(0.025))
    div.fill.solid(); div.fill.fore_color.rgb = CODE_ACCENT; no_border(div)
    tab = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(0.10), Inches(0.38))
    tab.fill.solid(); tab.fill.fore_color.rgb = CODE_ACCENT; no_border(tab)

    add_text_box(
        slide, 0.75, 1.39, 7.18, 0.35,
        [(code_title, 14.5, True, RGBColor(186, 230, 253), 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )
    tb = slide.shapes.add_textbox(Inches(0.70), Inches(1.86), Inches(7.24), Inches(4.84))
    render_sql_syntax_code(tb, code_lines, code_size_pt=code_size_pt)

    add_card(slide, 8.21, 1.38, 4.57, 3.02, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(slide, 8.33, 1.46, 4.35, 0.40, [(explain_title, 18.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(slide, 8.35, 1.90, 4.31, 2.40, explain_bullets, size_pt=15.0, space_after=5)

    add_card(slide, 8.21, 4.56, 4.57, 2.24, fill=CODE_BG, border=TERM_BORDER, border_pt=1.5, radius=0.0)
    ohdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.21), Inches(4.56), Inches(4.57), Inches(0.38))
    ohdr.fill.solid(); ohdr.fill.fore_color.rgb = TERM_HDR; no_border(ohdr)
    add_text_box(
        slide, 8.33, 4.58, 4.35, 0.34,
        [(output_title, 15.0, True, TERM_TITLE, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )
    out_pt = 11.8 if (len(output_text.splitlines()) > 5 or len(output_text) > 150) else 13.0
    add_text_box(slide, 8.35, 4.98, 4.31, 1.76, [(output_text, out_pt, True, TERM_TEXT, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)


class DBMSDeck(DSDeck):
    """SECE2280 DBMS PPTX deck inheriting strict GEMINI.md formatting & interactivity."""

    def _new_slide(self, title: str | None = None, badge: str | None = None, tsize: float = 27.0, mark: str | None = None):
        sl = self.prs.slides.add_slide(self.blank)
        self.idx += 1
        if title is not None:
            ts = min(tsize, 25.0) if len(title) > 50 else (min(tsize, 26.2) if len(title) > 44 else tsize)
            decorate_content_slide(
                sl, title, badge or "DATABASE SYSTEMS", self.idx, self.total_slides,
                self.soelogo, self.watermark, title_size=ts,
                footer_tag=self.footer_tag, course_label=COURSE_LABEL_DBMS,
            )
        if mark:
            self.section_starts[mark] = sl
        return sl

    def _resolve_ds_cover_hero(self) -> str | None:
        cdir = os.path.join(self.root, "temp", "covers")
        bn = os.path.basename(self.out_pptx)
        tag = None
        if any(k in bn for k in ("MOD-01", "PRAC-02")):
            tag = "cover_dbms_arch.png"
        elif any(k in bn for k in ("MOD-02", "MOD-05", "PRAC-01")):
            tag = "cover_dbms_er_rel.png"
        elif any(k in bn for k in ("MOD-03", "MOD-04", "PRAC-03", "PRAC-04", "PRAC-05", "PRAC-06", "PRAC-07")):
            tag = "cover_dbms_sql.png"
        elif any(k in bn for k in ("MOD-06", "MOD-07", "PRAC-08")):
            tag = "cover_dbms_norm_txn.png"
        elif any(k in bn for k in ("MOD-08", "PRAC-09", "PRAC-10")):
            tag = "cover_dbms_plsql.png"
        if tag:
            p = os.path.join(cdir, tag)
            if os.path.exists(p):
                return p
        return None

    def add_sql(
        self, title: str, badge: str, code_title: str, code_lines: list[str],
        exp_title: str, exp_bullets: list, out_txt: str, code_pt: float = 12.0,
        out_title: str = "Verified SQL Output", notes: str = "", mark: str | None = None,
    ):
        sl = self._new_slide(title, badge, mark=mark)
        norm_eb = [b[0] if (isinstance(b, list) and len(b) == 1 and isinstance(b[0], list)) else b for b in exp_bullets]
        eb = [{"runs": make_runs(b, 15.0)} if isinstance(b, list) else b for b in norm_eb]
        add_sql_ide_panel(
            sl, code_title, code_lines, exp_title, eb, out_txt,
            code_size_pt=code_pt, output_title=out_title,
        )
        add_notes(sl, notes or f"Walk through each SQL statement in {title} and verify the output row by row.")

    def add_thank_you(self, label: str, sub: str, notes: str = ""):
        sl = self._new_slide("Thank You", label)
        add_card(sl, 1.40, 1.78, 10.53, 2.95, fill=NAVY, border=TEAL, border_pt=1.8)
        add_text_box(sl, 1.70, 2.00, 9.93, 2.50, [
            (f"{label}  •  SECE2280", 16.0, True, RGBColor(94, 234, 212), 8),
            ("Thank You!", 44.0, True, WHITE, 10),
            (sub, 18.0, True, RGBColor(253, 230, 138), 8),
            ("Presented by: Mr. Rajkumar Sharma", 16.5, True, RGBColor(203, 213, 225), 0),
        ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

        c_toc = add_card(sl, 3.05, 5.45, 3.40, 0.62, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
        add_text_box(sl, 3.05, 5.45, 3.40, 0.62, [("↺  Roadmap (Slide 2)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        c_cov = add_card(sl, 6.88, 5.45, 3.40, 0.62, fill=RGBColor(240, 253, 250), border=TEAL, border_pt=1.3)
        add_text_box(sl, 6.88, 5.45, 3.40, 0.62, [("↑  Back to Cover (Slide 1)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        c_toc.click_action.target_slide = self.prs.slides[1]
        c_cov.click_action.target_slide = self.prs.slides[0]
        add_notes(sl, notes or "Concluding slide with interactive navigation buttons back to Roadmap and Cover.")


def build_dbms_notes_pdf(spec: dict, out_pdf: str, temp_dir: str):
    """Render a cool, colorful A4 portrait Study Notes PDF booklet for SECE2280 DBMS."""
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(temp_dir, exist_ok=True)
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo = _uri(os.path.join(root, "soelogo.png"))
    wm_uri = _uri(os.path.join(root, "watermark.png"))

    toc_html = "".join(
        f'<a href="#sec{i+1}" class="toc-item"><span class="toc-n">{i+1}</span> {html.escape(s["title"])}</a>'
        for i, s in enumerate(spec["sections"])
    ) + '<a href="#quiz" class="toc-item"><span class="toc-n">Q</span> Quick Revision &amp; Exam Viva Questions</a>'

    sec_blocks = []
    for i, s in enumerate(spec["sections"], 1):
        b_items = "".join(f"<li>{item}</li>" for item in s.get("bullets", []))
        analogy_html = (
            f'<div class="analogy"><strong>Real-Life Example:</strong> {s["analogy"]}</div>'
            if s.get("analogy") else ""
        )
        formula_html = (
            f'<div class="formula-box"><strong>Key Rule / Syntax / Formula:</strong> {s["formula"]}</div>'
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
  body {{ margin: 0; font-family: 'Cambria', Georgia, serif; color: #0f172a; font-size: 9.7pt; line-height: 1.45; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  .wm-bg {{ position: fixed; top: 32%; left: 20%; width: 60%; opacity: 0.06; z-index: -1; pointer-events: none; }}
  .hero {{ background: linear-gradient(135deg, #0f294a 0%, #0369a1 58%, #0d7377 100%); color: #fff; border-radius: 12px; padding: 14px 18px; margin-bottom: 11px; }}
  .hero-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }}
  .uni-pill {{ background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.35); padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 700; }}
  .wt-pill {{ background: #fde68a; color: #0f294a; padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 800; }}
  .hero h1 {{ margin: 0 0 3px; font-size: 17.5pt; line-height: 1.18; }}
  .hero p {{ margin: 0; font-size: 9.5pt; color: #e0f2fe; }}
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
  .kt {{ color: #0d7377; font-weight: 700; }}
  .kg {{ color: #15803d; font-weight: 700; }}
  .analogy {{ background: #fef3c7; border-left: 4px solid #b45309; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .formula-box {{ background: #eff6ff; border-left: 4px solid #0369a1; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .tip-box {{ background: #ecfdf5; border-left: 4px solid #15803d; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box {{ text-align: center; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box img {{ max-width: 100%; max-height: 225px; }}
  .tbl {{ width: 100%; border-collapse: collapse; margin: 6px 0; font-size: 8.7pt; page-break-inside: avoid; }}
  .tbl th {{ background: #0f294a; color: #fff; padding: 5px 7px; text-align: left; border: 1px solid #0f294a; }}
  .tbl td {{ padding: 4px 7px; border: 1px solid #cbd5e1; }}
  .tbl tr:nth-child(even) td {{ background: #f8fafc; }}
  .code-card {{ background: #0f1f38; color: #e2e8f0; border: 1.5px solid #0d9488; border-radius: 8px; margin: 6px 0; overflow: hidden; page-break-inside: avoid; }}
  .code-hdr {{ background: #16325c; color: #7dd3fc; padding: 4px 10px; font-size: 8.4pt; font-weight: 700; border-bottom: 1px solid #38bdf8; }}
  .code-card pre {{ margin: 0; padding: 7px 10px; font-family: 'Cambria', monospace; font-size: 8.3pt; line-height: 1.35; white-space: pre-wrap; }}
  .code-out {{ background: #134e4a; color: #ccfbf1; padding: 4px 10px; font-size: 8.2pt; border-top: 1px solid #0d9488; }}
  .quiz-card {{ background: #f0fdf4; border: 1.3px solid #15803d; border-radius: 10px; padding: 10px 13px; page-break-inside: avoid; }}
  .quiz-card h2 {{ margin: 0 0 6px; color: #15803d; font-size: 12pt; }}
  .q-item {{ background: #ffffff; border: 1px solid #bbf7d0; border-radius: 6px; padding: 5px 9px; margin-bottom: 5px; font-size: 9pt; }}
  .q-q {{ font-weight: 700; color: #0f294a; }}
</style></head><body>
  <img src="{wm_uri}" class="wm-bg" alt=""/>
  <div class="hero">
    <div class="hero-top">
      <span class="uni-pill">P. P. SAVANI UNIVERSITY • SECE2280 DATABASE MANAGEMENT SYSTEM</span>
      <span class="wt-pill">{html.escape(spec["mod_num"])} • {html.escape(spec["weightage"])}</span>
    </div>
    <h1>{html.escape(spec["title"])}</h1>
    <p>{html.escape(spec["subtitle"])}</p>
  </div>
  <div class="meta-bar">
    <span><strong>Prepared by:</strong> Mr. Rajkumar Sharma (RKS) &nbsp;|&nbsp; <strong>Sources:</strong> Korth, W3Schools, GeeksforGeeks &amp; PPSU Notes</span>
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

    slug = spec["mod_num"].replace(" ", "_").lower()
    html_p = os.path.join(temp_dir, f"_dbms_notes_{slug}.html")
    raw_pdf = os.path.join(temp_dir, f"_dbms_notes_{slug}_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
         f"--print-to-pdf={raw_pdf}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = fitz.open(raw_pdf)
    tot = len(doc)
    for pi, page in enumerate(doc, 1):
        rect = page.rect
        page.draw_line((36, rect.height - 28), (rect.width - 36, rect.height - 28), color=(0.8, 0.84, 0.88), width=0.7)
        page.insert_text(
            (36, rect.height - 15),
            f"School of Engineering, P P Savani University  |  SECE2280 – Database Management System ({spec['mod_num']})  |  RKS",
            fontsize=8.0, color=(0.28, 0.33, 0.41),
        )
        page.insert_text((rect.width - 92, rect.height - 15), f"Page {pi} of {tot}", fontsize=8.0, color=(0.06, 0.16, 0.29))
    doc.save(out_pdf)
    doc.close()
    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)
    print(f"Saved DBMS Notes PDF ({tot} A4 pages) -> {out_pdf}")
