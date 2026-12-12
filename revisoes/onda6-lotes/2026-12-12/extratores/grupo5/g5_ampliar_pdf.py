#!/usr/bin/env python3
"""Cópia ampliada de um PDF (grupo 5, lote 2026-12-12): cada página é redesenhada (show_pdf_page) numa
página N vezes maior, com texto e imagens preservados. Usada no R6-0533, exportado pelo wkhtmltopdf em escala
1:2 (corpo de 5,5 pt), para que os limites em pontos do extrator do SEI valessem.
Uso: python3 g5_ampliar_pdf.py <entrada.pdf> <saida.pdf> [fator=2]"""
import sys
import pymupdf

src = pymupdf.open(sys.argv[1])
f = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
out = pymupdf.open()
for p in src:
    np_ = out.new_page(width=p.rect.width * f, height=p.rect.height * f)
    np_.show_pdf_page(np_.rect, src, p.number)
out.save(sys.argv[2])
