import argparse
import math
import os

try:
    import pymupdf as fitz
except ImportError:
    import fitz


def _wrap_text_two_lines(text: str, fontname: str, fontsize: float, max_width: float) -> list[str]:
    """Splits text into 1 or 2 balanced lines if a single line exceeds max_width."""
    if fitz.get_text_length(text, fontname=fontname, fontsize=fontsize) <= max_width:
        return [text]

    # Prefer splitting at a comma near the middle if available
    if "," in text:
        idx = text.find(",")
        left = text[: idx + 1].strip()
        right = text[idx + 1 :].strip()
        if left and right:
            return [left, right]

    words = text.split()
    if len(words) <= 1:
        return [text]

    mid = len(words) // 2
    return [" ".join(words[:mid]), " ".join(words[mid:])]


def add_vertical_watermark(
    input_pdf: str,
    output_pdf: str,
    text: str = "School of Engineering, P.P. Savani University",
    count: int = 7,
    fontsize: float = 12.0,
    opacity: float = 0.22,
    color: tuple = (0.45, 0.45, 0.50),
    rotate: int = 90,
) -> str:
    """
    Adds a vertical text watermark repeated `count` times per page (6 or 7)
    across every page of `input_pdf` and writes the result to `output_pdf`.
    """
    doc = fitz.open(input_pdf)
    fontname = "hebo"
    text_len = fitz.get_text_length(text, fontname=fontname, fontsize=fontsize)

    for page in doc:
        w = page.rect.width
        h = page.rect.height

        usable_h = h - 60.0
        eff_size = fontsize
        eff_len = text_len
        if count == 7 and eff_len * 3 + 40 > usable_h:
            eff_size = fontsize * (usable_h - 40) / (eff_len * 3)
            eff_len = fitz.get_text_length(text, fontname=fontname, fontsize=eff_size)

        col_xs = [w * 0.18, w * 0.50, w * 0.82]
        positions = []
        if count == 6:
            gap_y = (h - 2 * eff_len) / 3.0
            y_top_row = gap_y + eff_len
            y_bot_row = 2 * gap_y + 2 * eff_len
            for x in col_xs:
                positions.append((x, y_top_row))
                positions.append((x, y_bot_row))
        else:
            gap_2 = (h - 2 * eff_len) / 3.0
            y2_top = gap_2 + eff_len
            y2_bot = 2 * gap_2 + 2 * eff_len

            gap_3 = (h - 3 * eff_len) / 4.0
            y3_1 = gap_3 + eff_len
            y3_2 = 2 * gap_3 + 2 * eff_len
            y3_3 = 3 * gap_3 + 3 * eff_len

            for y in (y2_top, y2_bot):
                positions.append((col_xs[0], y))
            for y in (y3_1, y3_2, y3_3):
                positions.append((col_xs[1], y))
            for y in (y2_top, y2_bot):
                positions.append((col_xs[2], y))

        x_offset = eff_size * 0.35
        for x, y in positions:
            page.insert_text(
                fitz.Point(x + x_offset, y),
                text,
                fontname=fontname,
                fontsize=eff_size,
                color=color,
                fill_opacity=opacity,
                rotate=rotate,
                overlay=False,
            )

    os.makedirs(os.path.dirname(os.path.abspath(output_pdf)), exist_ok=True)
    doc.save(output_pdf, garbage=4, deflate=True)
    doc.close()
    return output_pdf


def add_diagonal_watermark(
    input_pdf: str,
    output_pdf: str,
    text: str = "School of Engineering, P.P. Savani University",
    fontsize: float = 60.0,
    angle: float = 45.0,
    opacity: float = 0.16,
    color: tuple = (0.45, 0.45, 0.50),
    colorful: bool = False,
) -> str:
    """
    Adds a large centered diagonal watermark at fixed `fontsize` (e.g. 60pt)
    across every page of `input_pdf` and writes the result to `output_pdf`.
    Automatically wraps long text into 2 centered lines if needed to fit within page bounds.
    """
    doc = fitz.open(input_pdf)
    fontname = "hebo"
    palette = [
        (0.31, 0.27, 0.90),  # Indigo (#4f46e5)
        (0.03, 0.57, 0.70),  # Cyan-Teal (#0891b2)
        (0.86, 0.15, 0.47),  # Rose-Magenta (#db2777)
    ]

    for page in doc:
        w = page.rect.width
        h = page.rect.height
        diag = math.hypot(w, h) - 80.0

        lines = _wrap_text_two_lines(text, fontname, fontsize, max_width=diag * 0.75)
        line_height = fontsize * 1.25
        total_block_h = (len(lines) - 1) * line_height

        cx, cy = w / 2.0, h / 2.0
        pivot = fitz.Point(cx, cy)
        matrix = fitz.Matrix(angle)  # Counter-clockwise rotation (bottom-left to top-right)

        for idx, line in enumerate(lines):
            line_w = fitz.get_text_length(line, fontname=fontname, fontsize=fontsize)
            # Position baseline relative to center before applying rotation around `pivot`
            x = cx - (line_w / 2.0)
            y_offset = (idx * line_height) - (total_block_h / 2.0) + (fontsize * 0.32)
            y = cy + y_offset
            line_color = palette[idx % len(palette)] if colorful else color

            page.insert_text(
                fitz.Point(x, y),
                line,
                fontname=fontname,
                fontsize=fontsize,
                color=line_color,
                fill_opacity=opacity,
                morph=(pivot, matrix),
                overlay=False,
            )

    os.makedirs(os.path.dirname(os.path.abspath(output_pdf)), exist_ok=True)
    doc.save(output_pdf, garbage=4, deflate=True)
    doc.close()
    return output_pdf


def main():
    parser = argparse.ArgumentParser(description="Add vertical or diagonal watermark to a PDF.")
    parser.add_argument("input_pdf", help="Path to source PDF")
    parser.add_argument("output_pdf", help="Path to output watermarked PDF")
    parser.add_argument(
        "--text",
        default="School of Engineering, P.P. Savani University",
        help="Watermark text",
    )
    parser.add_argument("--mode", choices=["diagonal", "vertical"], default="diagonal", help="Watermark orientation mode")
    parser.add_argument("--count", type=int, choices=[6, 7], default=7, help="Watermarks per page (vertical mode)")
    parser.add_argument("--fontsize", type=float, default=60.0, help="Font size in points")
    parser.add_argument("--angle", type=float, default=45.0, help="Diagonal angle in degrees")
    parser.add_argument("--opacity", type=float, default=0.16, help="Fill opacity (0.0 to 1.0)")
    parser.add_argument("--colorful", action="store_true", help="Use vibrant multi-color watermark")
    args = parser.parse_args()

    if args.mode == "diagonal":
        out = add_diagonal_watermark(
            args.input_pdf,
            args.output_pdf,
            text=args.text,
            fontsize=args.fontsize,
            angle=args.angle,
            opacity=args.opacity,
            colorful=args.colorful,
        )
    else:
        out = add_vertical_watermark(
            args.input_pdf,
            args.output_pdf,
            text=args.text,
            count=args.count,
            fontsize=args.fontsize,
            opacity=args.opacity,
        )
    print(f"Watermarked PDF saved to: {out}")


if __name__ == "__main__":
    main()
