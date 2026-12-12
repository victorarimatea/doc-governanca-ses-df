#!/usr/bin/env python3
"""Conferência palavra a palavra do grupo 8 (lote 2026-12-12), para o .md pronto.

Uso:
    python3 g8_conferir.py <pdf> <arquivo.md> [--removidos ARQ] [--trocas ARQ.json] [--paginas A-B]
                           [--recorte p:x0,y0,x1,y1 ...] [--sem-tabelas]

- Lado do PDF: texto de todas as páginas (ou das páginas indicadas; recortes por página quando a obra é só
  parte da página, como uma nota dentro do DODF), sem as linhas do arquivo de removidos (cabeçalho e
  rodapé de impressão, uma por linha, comparadas como palavras), com as ligaduras desfeitas (como em
  ferramentas/onda6_sei.py) e, se houver, a tabela de trocas da obra aplicada (ligaduras trocadas do
  wkhtmltopdf: {"errada": "certa"} por palavra inteira).
- Lado do Markdown: só a seção "# Conteúdo Integral Transcrito" até "# Controle de Integridade", sem
  marcadores de imagem ("> [..."), linhas de imagem ("![...") e o bloco "_Texto da figura:_" (itens de lista
  e linhas de tabela que seguem o rótulo, até o primeiro parágrafo comum), sem marcação Markdown
  (#, "- ", "|", "**", "<br>", "<sup>", "<sub>", linha separadora de tabela).
Imprime as palavras faltando e sobrando.
"""
import json, re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl',
                     '‬': '', '‭': '', '​': ' '})


def nfc(s):
    return unicodedata.normalize('NFC', re.sub('ı(?=[̀-ͯ])', 'i', s))


def words(s):
    return Counter(re.findall(r'\w+', nfc(s).lower()))


def corpo_md(txt):
    a = txt.index('# Conteúdo Integral Transcrito')
    b = txt.find('# Controle de Integridade', a)
    body = txt[a + len('# Conteúdo Integral Transcrito'):b if b > 0 else None]
    out, fig = [], False
    for ln in body.split('\n'):
        s = ln.strip()
        if s.startswith('_Texto da figura:_'):
            fig = True; continue
        if fig:
            if not s or s.startswith(('-', '|')) or ln.startswith('  '):
                continue
            fig = False
        if s.startswith('> [') or s.startswith('![') or s == '---' or re.fullmatch(r'\|?[\s:|-]+\|?', s or 'x'):
            continue
        s = re.sub(r'^#+\s+', '', s)
        s = re.sub(r'^-\s+', '', s)
        s = re.sub(r'</?(sup|sub|br|u)\s*/?>', ' ', s)
        s = s.replace('**', ' ').replace('|', ' ').replace('\\_', '_').replace('\\*', '*')
        out.append(s)
    return '\n'.join(out)


def main():
    a = sys.argv[1:]
    pdf, md = a[0], a[1]
    rem, trocas, pags, recs = [], {}, None, {}
    i = 2
    while i < len(a):
        if a[i] == '--removidos':
            rem = [l for l in open(a[i + 1], encoding='utf-8').read().split('\n') if l.strip()]; i += 2
        elif a[i] == '--trocas':
            trocas = json.load(open(a[i + 1], encoding='utf-8')); i += 2
        elif a[i] == '--paginas':
            x, y = a[i + 1].split('-'); pags = range(int(x) - 1, int(y)); i += 2
        elif a[i] == '--recorte':
            p, r = a[i + 1].split(':'); recs.setdefault(int(p) - 1, []).append(pymupdf.Rect(*map(float, r.split(',')))); i += 2
        else:
            i += 1
    doc = pymupdf.open(pdf)
    partes = []
    for n, pg in enumerate(doc):
        if pags is not None and n not in pags and n not in recs:
            continue
        if n in recs:
            partes += [pg.get_text(clip=r) for r in recs[n]]
        else:
            partes.append(pg.get_text())
    t = nfc(' '.join(partes).translate(LIG))
    if trocas:
        t = re.sub(r'\S+', lambda m: trocas.get(m.group(), m.group()), t)
        # troca também dentro de tokens com pontuação colada
        for k, v in sorted(trocas.items(), key=lambda kv: -len(kv[0])):
            t = re.sub(r'(?<![\w>=])' + re.escape(k) + r'(?![\w>=])', v, t)
    pa = words(t) - words(nfc(' '.join(rem).translate(LIG)))
    mb = words(corpo_md(open(md, encoding='utf-8').read()))
    falta, sobra = pa - mb, mb - pa
    print(f'palavras_pdf={sum(pa.values())} palavras_md={sum(mb.values())} faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
    if falta: print('faltando:', dict(falta.most_common(40)))
    if sobra: print('sobrando:', dict(sobra.most_common(40)))


if __name__ == '__main__':
    main()
