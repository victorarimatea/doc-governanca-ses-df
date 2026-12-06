#!/usr/bin/env python3
"""Rotina de revisão (grupo 9, lote 2026-12-05; não é extrator): conferência palavra a palavra de um
.md (corpo inteiro ou só a Seção 4) contra um ou mais PDFs, com as mesmas normalizações do
onda6_word.py (NFKC, minúsculas, ligaduras desfeitas, `<br>` e marcadores Markdown fora).
Saem da transcrição: títulos editoriais de anexo ("### Anexo — …"), linhas de imagem e o bloco
"_Texto da figura:_" (até a próxima linha em branco seguida de texto que não seja lista).
Saem do PDF: as linhas listadas em <pdf>.removidos (rodapé/cabeçalho retirados) e, se dado,
o texto dentro de retângulos de exclusão (--fora pág,x0,y0,x1,y1: caixas de fluxograma lidas
como texto da figura).

Uso: g9_conferencia.py <md> <pdf>[:<removidos>] [<pdf>[:<removidos>] ...] [--fora PDFIDX:pág:x0:y0:x1:y1 ...]
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl'})

def words(s):
    return Counter(re.findall(r'\w+', unicodedata.normalize('NFKC', s.translate(LIG)).lower()))

def corpo(txt):
    if '# Conteúdo Integral Transcrito' in txt:
        txt = txt.split('# Conteúdo Integral Transcrito', 1)[1].split('\n# Controle de Integridade', 1)[0]
    out, fig = [], False
    for l in txt.split('\n'):
        if l.startswith('_Texto da figura:_'):
            fig = True; continue
        if fig:
            if l.strip() == '' or re.match(r'\s*([-*] |\d+\. |\|)', l):
                continue
            fig = False
        if re.match(r'^### Anexo — ', l) or re.match(r'^> \[(Imagem|Diagrama|Gráfico)', l) or l.startswith('!['):
            continue
        out.append(l)
    t = '\n'.join(out)
    t = re.sub(r'^#+ ', '', t, flags=re.M).replace('<br>', ' ')
    t = re.sub(r'<sub>|</sub>|<sup>|</sup>', ' ', t)
    return t

def main():
    args = sys.argv[1:]
    fora = []
    if '--fora' in args:
        k = args.index('--fora'); fora = [f.split(':') for f in args[k + 1:]]; args = args[:k]
    md, pdfs = args[0], args[1:]
    a = Counter()
    for n, spec in enumerate(pdfs):
        pdf, _, rem = spec.partition(':')
        d = pymupdf.open(pdf)
        txt = []
        for pi, p in enumerate(d):
            rects = [pymupdf.Rect(*map(float, f[2:6])) for f in fora if int(f[0]) == n and int(f[1]) == pi + 1]
            if rects:
                ws = [w[4] for w in p.get_text('words') if not any(r.contains(pymupdf.Point((w[0]+w[2])/2, (w[1]+w[3])/2)) for r in rects)]
                txt.append(' '.join(ws))
            else:
                txt.append(p.get_text())
        c = words(' '.join(txt))
        if rem:
            c = c - words(open(rem, encoding='utf-8').read())
        a += c
    b = words(corpo(open(md, encoding='utf-8').read()))
    falta, sobra = a - b, b - a
    print(f'palavras_pdf={sum(a.values())} palavras_md={sum(b.values())} faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
    if falta: print('faltando:', dict(falta.most_common(40)))
    if sobra: print('sobrando:', dict(sobra.most_common(40)))

main()
