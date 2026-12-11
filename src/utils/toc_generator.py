try:
    import pymupdf as fitz
except ImportError:
    import fitz


def generate_pdf_toc(pdf_path, output_path, toc_entries):
    """
    Inserts or sets Table of Contents (bookmarks/outlines) in a PDF.
    toc_entries is a list of [lvl, title, page_number]
    e.g., [[1, "Chapter 1", 1], [2, "Section 1.1", 2]]
    """
    doc = fitz.open(pdf_path)
    doc.set_toc(toc_entries)
    doc.save(output_path)
    doc.close()

def extract_pdf_toc(pdf_path):
    """Extracts existing Table of Contents from a PDF document."""
    doc = fitz.open(pdf_path)
    toc = doc.get_toc()
    doc.close()
    return toc
