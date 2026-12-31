"""Extract all 240 BPSC PYQs & 1,300 STET PYQs from existing verified PDFs grouped by CH 01..CH 17."""
import json
import os
import re
import pymupdf

BPSC_PDF = r"f:\PDF Maker\BPSC TRE 4.0\Part III (Computer Science-80)\BPSC_ALL_PYQs_With_Answers.pdf"
STET_DIR = r"f:\PDF Maker\BPSC TRE 4.0\STET"
OUT_JSON = r"f:\PDF Maker\temp\extracted_pyqs_17.json"
os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)


def parse_pyq_pdf(pdf_path: str, is_stet: bool, year_tag: str = "") -> list[dict]:
    doc = pymupdf.open(pdf_path)
    items = []
    cur_ch = 0
    cur_ch_title = ""
    # Concatenate text page by page skipping page 1 (TOC) unless CH starts on page 1
    lines = []
    for pno in range(1, len(doc)):
        txt = doc[pno].get_text("text").replace("\xa0", " ")
        for raw_l in txt.splitlines():
            l = raw_l.strip()
            if not l:
                continue
            if l.startswith("BPSC TRE 4.0") or re.match(r"^Page \d+ of \d+$", l) or re.match(r"^CH \d+ • ", l):
                continue
            lines.append(l)

    i = 0
    n = len(lines)
    meta_re = re.compile(r"^(BPSC TRE [123]\.0\s*•.*|STET \d{4}\s*•.*)$")
    q_start_re = re.compile(r"^(\d+)\.\s+(.*)$")
    ch_re = re.compile(r"^CH (\d{2})\.\s+(.*)$")

    while i < n:
        line = lines[i]
        m_ch = ch_re.match(line)
        if m_ch:
            cur_ch = int(m_ch.group(1))
            cur_ch_title = m_ch.group(2).strip()
            i += 1
            continue

        m_meta = meta_re.match(line)
        if m_meta and cur_ch > 0:
            src_meta = m_meta.group(1).strip()
            i += 1
            topic = ""
            # Skip optional topic & "Repeated:" lines until N. <stem>
            while i < n and not q_start_re.match(lines[i]) and not meta_re.match(lines[i]) and not ch_re.match(lines[i]):
                if not lines[i].startswith("Repeated:") and not topic and lines[i] not in ("MIMP", "IMP", "PYQ", "MIMP PYQ"):
                    topic = lines[i]
                i += 1
            if i >= n or not q_start_re.match(lines[i]):
                continue
            mq = q_start_re.match(lines[i])
            stem_parts = [mq.group(2).strip()]
            i += 1
            while i < n and not lines[i].startswith("(A) ") and not ch_re.match(lines[i]):
                stem_parts.append(lines[i])
                i += 1
            opts = {}
            cur_opt = None
            while i < n and not lines[i].startswith("Ans:") and not ch_re.match(lines[i]):
                m_o = re.match(r"^\(([A-E])\)\s*(.*)$", lines[i])
                if m_o:
                    cur_opt = m_o.group(1)
                    opts[cur_opt] = m_o.group(2).strip()
                elif cur_opt:
                    opts[cur_opt] += " " + lines[i]
                i += 1
            ans_parts = []
            if i < n and lines[i].startswith("Ans:"):
                ans_parts.append(lines[i])
                i += 1
                while i < n and not meta_re.match(lines[i]) and not ch_re.match(lines[i]) and lines[i] not in ("MIMP", "IMP", "PYQ", "MIMP PYQ"):
                    ans_parts.append(lines[i])
                    i += 1
            ans_blob = " ".join(ans_parts)
            m_ans = re.match(r"^Ans:\s*\(([A-E])\)\s*(.*?)\s*—\s*(.*)$", ans_blob)
            if not m_ans:
                m_ans = re.match(r"^Ans:\s*\(([A-E])\)\s*(.*)$", ans_blob)
            ans_ltr = m_ans.group(1) if m_ans else ""
            expl = m_ans.group(3).strip() if (m_ans and len(m_ans.groups()) >= 3) else (m_ans.group(2).strip() if m_ans else ans_blob)

            items.append({
                "ch": cur_ch,
                "ch_title": cur_ch_title,
                "src": src_meta,
                "is_stet": is_stet,
                "year": year_tag,
                "topic": topic or cur_ch_title,
                "q": " ".join(stem_parts).strip(),
                "opts": opts,
                "ans_ltr": ans_ltr,
                "exp": expl,
            })
            continue
        i += 1
    return items


bpsc = parse_pyq_pdf(BPSC_PDF, is_stet=False)
stet = []
for yr in ("2023", "2024", "2025", "2026"):
    p = os.path.join(STET_DIR, f"STET_ALL_PYQs_{yr}.pdf")
    if os.path.exists(p):
        stet.extend(parse_pyq_pdf(p, is_stet=True, year_tag=yr))

print(f"Extracted BPSC PYQs: {len(bpsc)}, STET PYQs: {len(stet)}")
print(f"{'CH':>2} | {'BPSC':>4} | {'BPSC_AD':>7} | {'STET':>4} | {'STET_AD':>7} | Subject")
print("-" * 70)
by_ch = {}
for ch in range(1, 18):
    b_ch = [x for x in bpsc if x["ch"] == ch]
    b_ad = [x for x in b_ch if x["ans_ltr"] in ("A", "B", "C", "D") and all(k in x["opts"] for k in "ABCD") and "more than one" not in x["opts"].get("D", "").lower()]
    s_ch = [x for x in stet if x["ch"] == ch]
    s_ad = [x for x in s_ch if x["ans_ltr"] in ("A", "B", "C", "D") and all(k in x["opts"] for k in "ABCD")]
    title = (b_ch[0]["ch_title"] if b_ch else (s_ch[0]["ch_title"] if s_ch else f"CH {ch}"))
    print(f"{ch:2d} | {len(b_ch):4d} | {len(b_ad):7d} | {len(s_ch):4d} | {len(s_ad):7d} | {title}")
    by_ch[str(ch)] = {"bpsc": b_ch, "stet": s_ch}

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump({"bpsc": bpsc, "stet": stet}, f, ensure_ascii=False, indent=1)
print(f"\nSaved to {OUT_JSON}")
