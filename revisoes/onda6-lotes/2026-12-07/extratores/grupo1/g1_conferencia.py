#!/usr/bin/env python3
"""Conferência palavra a palavra (rotina de revisão do grupo 1, não é extrator).
Uso: conf.py <pdf> <md> [--removidos arq] [--pdftrans trocas.json (lista de [regex, troca])] [--paginas 1-3]
Do .md usa o Conteúdo Integral Transcrito (ou o arquivo todo, se não houver a seção);
tira linhas de imagem (![...]), marcadores (> [...]) e blocos de "_Texto da figura:_"
(até a próxima linha em branco dupla ou título) — o texto lido de imagem sai da conferência.
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})


def nfc(s):
    s = unicodedata.normalize('NFC', s)
    return re.sub('ı([́̀̂])', lambda m: unicodedata.normalize('NFC', 'i' + m.group(1)), s)


def words(s):
    return Counter(re.findall(r'\w+', nfc(s).lower()))


def md_plain(md):
    if '# Conteúdo Integral Transcrito' in md:
        md = md.split('# Conteúdo Integral Transcrito', 1)[1]
        md = md.split('\n# Controle de Integridade', 1)[0]
    out, fig = [], False
    for ln in md.split('\n'):
        if ln.startswith('_Texto da figura:_'):
            fig = True
            continue
        if fig:
            if not ln.strip() or ln[0] in '- |' or ln.startswith('Fluxo:'):
                continue
            fig = False
        if ln.startswith('![') or ln.startswith('> ['):
            continue
        out.append(ln)
    t = '\n'.join(out)
    t = re.sub(r'^#+ |^\s*- ', '', t, flags=re.M)
    t = re.sub(r'<br>|<sub>|</sub>|\*\*|\|---|\\\|', ' ', t)
    t = t.replace('|', ' ')
    return t


def main():
    a = sys.argv[1:]
    pdf, md = a[0], a[1]
    rem = ''
    trans = {}
    pags = None
    if '--removidos' in a:
        rem = open(a[a.index('--removidos') + 1], encoding='utf-8').read()
    if '--pdftrans' in a:
        import json
        for k, v in json.load(open(a[a.index('--pdftrans') + 1], encoding='utf-8')):
            trans[k] = v
    doc = pymupdf.open(pdf)
    if '--paginas' in a:
        i, j = a[a.index('--paginas') + 1].split('-')
        pags = range(int(i) - 1, int(j))
    txt = ' '.join(doc[i].get_text() for i in (pags or range(doc.page_count)))
    txt = nfc(txt.translate(LIG))
    for k, v in trans.items():
        txt = re.sub(k, v, txt)
    A = words(txt) - words(nfc(rem.translate(LIG)))
    B = words(md_plain(open(md, encoding='utf-8').read()))
    f, s = A - B, B - A
    print(f'palavras_pdf={sum(A.values())} palavras_md={sum(B.values())} faltando={sum(f.values())} sobrando={sum(s.values())}')
    if f: print('faltando:', dict(f.most_common(40)))
    if s: print('sobrando:', dict(s.most_common(40)))


main()
