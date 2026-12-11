try:
    import pymupdf as fitz
except ImportError:
    import fitz

import sys
import os

def add_page_numbers(pdf_path, output_path, start_page_idx=1, footer_text="Academic Notes"):
    doc = fitz.open(pdf_path)
    for page_num in range(start_page_idx, len(doc)):
        page = doc[page_num]
        rect = page.rect
        y = rect.height - 25

        # Footer Left
        page.insert_text(
            fitz.Point(45, y),
            footer_text,
            fontsize=9,
            color=(0.35, 0.45, 0.50)
        )

        # Footer Right (Page number)
        page_str = f"Page {page_num + 1}"
        page.insert_text(
            fitz.Point(rect.width - 90, y),
            page_str,
            fontsize=9,
            color=(0.35, 0.45, 0.50)
        )

    doc.save(output_path)
    doc.close()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python paginator.py <input.pdf> <output.pdf> [--start-page 1] [--footer 'text']")
        sys.exit(1)
    start_idx = 1
    if "--start-page" in sys.argv:
        start_idx = int(sys.argv[sys.argv.index("--start-page") + 1])
    footer = "Academic Notes"
    if "--footer" in sys.argv:
        footer = sys.argv[sys.argv.index("--footer") + 1]
    add_page_numbers(sys.argv[1], sys.argv[2], start_page_idx=start_idx, footer_text=footer)
