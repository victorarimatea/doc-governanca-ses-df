#!/usr/bin/env python3
"""Rotina de revisão do grupo 2 (lote 2026-12-08), não é extrator: monta em Markdown as tabelas com grade
do SEI a partir da geometria de page.find_tables() e das palavras de page.get_text('words') (o extract()
do find_tables embaralha letras dentro das palavras nos PDFs do Chrome, como "gelatni a").
Uso: python3 g2_tabela.py <pdf> <pág.>[,<pág.>...] [--trocas t.json] [--min-y Y] [--max-y Y]
- cada palavra vai para a célula que contém o seu centro; dentro da célula, as palavras formam linhas
  pela altura (±2,5 pt), ordenadas por x;
- linhas da mesma célula: "<br>" antes de linha que começa por "- ", "*", "•" ou depois de linha que
  termina em ";" ou ":" ou que é só um número (código); nos demais casos, espaço (hífen colado no fim
  junta sem espaço);
- linha com uma célula só (mesclada) sai com o texto na primeira coluna e as outras vazias;
- imprime as linhas da tabela (sem cabeçalho Markdown), uma por linha da grade, para revisão à mão.
"""
import json, re, sys, unicodedata
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl'})
a = sys.argv[1:]
trocas = []
if '--trocas' in a:
    i = a.index('--trocas'); trocas = json.load(open(a[i + 1])); del a[i:i + 2]
miny = maxy = None
if '--min-y' in a:
    i = a.index('--min-y'); miny = float(a[i + 1]); del a[i:i + 2]
if '--max-y' in a:
    i = a.index('--max-y'); maxy = float(a[i + 1]); del a[i:i + 2]
doc = pymupdf.open(a[0])
pags = [int(x) for x in a[1].split(',')]


def norm(t):
    t = unicodedata.normalize('NFC', t.translate(LIG))
    for x, y in trocas:
        t = re.sub(x, y, t)
    return t


def celula(words, r):
    ws = [w for w in words if r.x0 - 1 <= (w[0] + w[2]) / 2 <= r.x1 + 1 and r.y0 - 1 <= (w[1] + w[3]) / 2 <= r.y1 + 1]
    ws.sort(key=lambda w: ((w[1] + w[3]) / 2, w[0]))
    linhas = []
    for w in ws:
        cy = (w[1] + w[3]) / 2
        if linhas and abs(linhas[-1][0] - cy) <= 2.5:
            linhas[-1][1].append(w)
        else:
            linhas.append([cy, [w]])
    out = ''
    for _, l in linhas:
        t = ' '.join(w[4] for w in sorted(l, key=lambda w: w[0]))
        if not out:
            out = t
        elif re.match(r'^(- |-[A-ZÀ-Ú]|\*|•)', t) or re.search(r'[;:]$', out) or re.fullmatch(r'.*(^|<br> )\d+', out):
            out += ' <br> ' + t
        elif out.endswith('-') and not out.endswith(' -'):
            out += t
        else:
            out += ' ' + t
    return norm(out).replace('|', '\\|')


for pn in pags:
    page = doc[pn - 1]
    words = page.get_text('words')
    for tb in page.find_tables().tables:
        if miny is not None and tb.bbox[1] < miny - 5 and tb.bbox[3] < miny:
            continue
        if maxy is not None and tb.bbox[1] > maxy:
            continue
        ncol = tb.col_count
        for row in tb.rows:
            cells = [pymupdf.Rect(c) if c else None for c in row.cells]
            txt = [celula(words, c) if c else '' for c in cells]
            print(f'<!-- p{pn} -->| ' + ' | '.join(txt) + ' |')
