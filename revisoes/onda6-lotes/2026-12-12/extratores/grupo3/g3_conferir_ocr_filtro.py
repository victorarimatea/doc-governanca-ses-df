#!/usr/bin/env python3
"""Rotina de revisão do grupo 3 (lote 2026-12-12), não é extrator: separa as diferenças da conferência
contra o OCR bruto (g3_conferir_ocr.py) em (a) ruído do OCR — tokens que não são palavra do dicionário
português (pyspellchecker), nem aparecem no texto final, nem são número — e (b) palavras reais, que têm de
ser explicadas uma a uma (correção de leitura, texto de figura, cabeçalho editorial).
Uso: python3 g3_conferir_ocr_filtro.py <arquivo.md> <ocr1.txt> [...]"""
import os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g3_conferir import tok, corpo_md
from spellchecker import SpellChecker
SP = SpellChecker(language='pt')
md, ocrs = sys.argv[1], sys.argv[2:]
o = tok('\n'.join(open(f, encoding='utf-8').read() for f in ocrs))
m = tok(corpo_md(open(md, encoding='utf-8').read()))
voc = set(tok(open(md, encoding='utf-8').read()))
falta, sobra = o - m, m - o
ruido = Counter({w: n for w, n in falta.items() if not w.isdigit() and w not in SP and w not in voc})
real = falta - ruido
print(f'palavras_ocr={sum(o.values())} palavras_md={sum(m.values())} faltando={sum(falta.values())} (ruído={sum(ruido.values())}, reais={sum(real.values())}) sobrando={sum(sobra.values())}')
print('faltando_reais:', dict(real.most_common()))
print('sobrando:', dict(sobra.most_common()))
