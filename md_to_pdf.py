"""Convierte un CV (o cualquier documento) en Markdown a un PDF limpio y listo para ATS.

Uso:
    python md_to_pdf.py entrada.md
    python md_to_pdf.py entrada.md -o salida.pdf

Soporta encabezados (#, ##, ###) y listas (- ). El resto se trata como párrafos.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from textwrap import wrap

from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas


def draw_wrapped_text(
    pdf: canvas.Canvas,
    text: str,
    x: int,
    y: int,
    max_width: int,
    font_name: str,
    font_size: int,
    leading: int,
) -> int:
    """Dibuja texto con salto de línea automático y devuelve la nueva posición Y."""
    pdf.setFont(font_name, font_size)
    avg_char_width = pdfmetrics.stringWidth("M", font_name, font_size)
    max_chars = max(20, int(max_width / max(avg_char_width, 1)))

    for line in wrap(text, width=max_chars) or [""]:
        pdf.drawString(x, y, line)
        y -= leading
    return y


def convert(input_md: Path, output_pdf: Path) -> Path:
    content = input_md.read_text(encoding="utf-8").splitlines()

    page_width, page_height = A4
    left_margin = right_margin = 48
    top_margin = bottom_margin = 40
    usable_width = page_width - left_margin - right_margin

    pdf = canvas.Canvas(str(output_pdf), pagesize=A4)
    y = page_height - top_margin

    for raw_line in content:
        line = raw_line.strip()

        if not line:
            y -= 8
        elif line.startswith("# "):
            y -= 6
            y = draw_wrapped_text(pdf, line[2:].upper(), left_margin, y, usable_width, "Helvetica-Bold", 16, 20)
            y -= 4
        elif line.startswith("## "):
            y -= 6
            y = draw_wrapped_text(pdf, line[3:].upper(), left_margin, y, usable_width, "Helvetica-Bold", 12, 16)
            y -= 2
        elif line.startswith("### "):
            y = draw_wrapped_text(pdf, line[4:], left_margin, y, usable_width, "Helvetica-Bold", 10, 14)
        elif line.startswith("- "):
            y = draw_wrapped_text(pdf, f"- {line[2:]}", left_margin + 10, y, usable_width - 10, "Helvetica", 10, 14)
        else:
            y = draw_wrapped_text(pdf, line.replace("  ", " "), left_margin, y, usable_width, "Helvetica", 10, 14)

        if y < bottom_margin + 20:
            pdf.showPage()
            y = page_height - top_margin

    pdf.save()
    return output_pdf


def main() -> None:
    parser = argparse.ArgumentParser(description="Convierte un archivo Markdown a PDF.")
    parser.add_argument("input", type=Path, help="Ruta al archivo .md de entrada")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Ruta del PDF de salida (opcional)")
    args = parser.parse_args()

    input_md: Path = args.input.resolve()
    if not input_md.exists():
        parser.error(f"No se encontró el archivo: {input_md}")

    output_pdf: Path = (args.output or input_md.with_suffix(".pdf")).resolve()
    result = convert(input_md, output_pdf)
    print(f"PDF generado: {result}")


if __name__ == "__main__":
    main()
