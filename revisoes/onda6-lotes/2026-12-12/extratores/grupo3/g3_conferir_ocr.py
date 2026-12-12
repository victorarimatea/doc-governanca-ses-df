#!/usr/bin/env python3
"""Rotina de revisão do grupo 3 (lote 2026-12-12), não é extrator: conferência palavra a palavra do
texto final (Conteúdo Integral Transcrito, ou corpo solto) contra o OCR bruto do Tesseract, para PDFs
sem camada de texto utilizável (digitalizados ou com fonte sem tabela Unicode). Usa a mesma limpeza do
Markdown que a g3_conferir.py (sem marcação, imagens, marcadores e texto de figura) e a mesma
tokenização (NFKC, minúsculas, letras e números separados). Imprime faltando (no OCR e não no texto) e
sobrando (no texto e não no OCR), para cada diferença ser explicada (erro de OCR corrigido, ruído).
Uso: python3 g3_conferir_ocr.py <arquivo.md> <ocr1.txt> [<ocr2.txt> ...] [--max N]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g3_conferir import tok, corpo_md
a = sys.argv[1:]
mx = 400
if '--max' in a:
    k = a.index('--max'); mx = int(a[k + 1]); a = a[:k] + a[k + 2:]
md, ocrs = a[0], a[1:]
o = tok('\n'.join(open(f, encoding='utf-8').read() for f in ocrs))
m = tok(corpo_md(open(md, encoding='utf-8').read()))
falta, sobra = o - m, m - o
print(f'palavras_ocr={sum(o.values())} palavras_md={sum(m.values())} faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
if falta: print('faltando:', dict(falta.most_common(mx)))
if sobra: print('sobrando:', dict(sobra.most_common(mx)))
