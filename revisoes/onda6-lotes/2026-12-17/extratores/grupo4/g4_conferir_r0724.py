#!/usr/bin/env python3
"""Grupo 4, lote 2026-12-17, R6-0724: conferência palavra a palavra do Conteúdo Integral contra o texto
do PDF, com as mesmas trocas dos dois lados (ligaduras Unicode, g4_ligaduras.lig, NFC). Do Markdown saem a
marcação (#, |, ---, links de âncora) e o cabeçalho editorial 'Item | Página (PDF)' do Sumário.
Uso: g4_conferir_r0724.py <pdf> <arquivo.md>"""
import re, sys, os, unicodedata, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g4_ligaduras import lig
import pymupdf
LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl', '\u200b': ''})
def norm(s):
    return unicodedata.normalize('NFC', s.translate(LIG))
pdf = '\n'.join(p.get_text() for p in pymupdf.open(sys.argv[1]))
pdf = lig(norm(pdf))
md = open(sys.argv[2]).read()
md = md.split('# Conteúdo Integral Transcrito', 1)[1].split('\n# Controle de Integridade', 1)[0]
md = md.replace('| Item | Página (PDF) |', '')
md = re.sub(r'\]\(#[^)]*\)', ']', md)
md = norm(md)
W = lambda s: collections.Counter(re.findall(r'\w+', s))
a, b = W(pdf), W(md)
falt, sobr = a - b, b - a
print(f'palavras_pdf={sum(a.values())} palavras_md={sum(b.values())} faltando={sum(falt.values())} sobrando={sum(sobr.values())}')
print('faltando:', dict(falt)); print('sobrando:', dict(sobr))
