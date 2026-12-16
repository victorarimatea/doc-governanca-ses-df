#!/usr/bin/env python3
"""Rotina de revisão do grupo 4 (lote 2026-12-16): conferência palavra a palavra (não é extrator).

Uso: python3 g4_conferir.py <pdf> <arquivo.md> [--remover REGEX ...] [--sem-figuras]
- PDF: texto de todas as páginas (get_text), sem as linhas que casam com cada REGEX (rodapé do SEI
  "/ pg. N", cabeçalho de impressão etc.), ligaduras desfeitas, NFC, minúsculas.
- Markdown: só o Conteúdo Integral Transcrito (se houver as seções), sem marcação Markdown
  (#, -, **, *, _itálico_, |, <br>, <sub>; <sup> sai sem espaço, colando a chamada à palavra como no texto do PDF), sem linhas de imagem (![..](..)), marcadores "> [" e o texto
  das figuras (de "_Texto da figura:_" até a linha "<!-- fim do texto da figura -->" ou o próximo
  título/linha em branco dupla), lido de imagem.
Imprime palavras do PDF, faltando e sobrando (Counter de \\w+).
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl', 'ƫ': 'tti', 'ơ': 'tí'})


def nfc(s):
    return unicodedata.normalize('NFC', re.sub('ı(?=[̀-ͯ])', 'i', s)).translate(LIG)


def palavras(s):
    return Counter(re.findall(r'\w+', nfc(s).lower()))


def texto_md(md):
    if '# Conteúdo Integral Transcrito' in md:
        md = md.split('# Conteúdo Integral Transcrito', 1)[1].split('# Controle de Integridade', 1)[0]
        md = md.rsplit('\n---', 1)[0]
    out, fig = [], False
    for ln in md.split('\n'):
        s = ln.strip()
        if s.startswith('_Texto da figura:_'):
            fig = True; continue
        if fig:
            if s == '<!-- fim do texto da figura -->' or s.startswith('#'):
                fig = False
            if s.startswith('#'):
                out.append(ln)
            continue
        if s.startswith('![') or s.startswith('> [') or s.startswith('<!--'):
            continue
        if re.fullmatch(r'\|?[\s:|-]+\|?', s) and '-' in s:
            continue
        ln = re.sub(r'<br\s*/?>|</?sub>', ' ', ln)
        ln = re.sub(r'</?sup>', '', ln)  # chamada sobrescrita colada à palavra, como no texto do PDF
        ln = re.sub(r'(?<![\w\\])_|(?<![\\])_(?!\w)', ' ', ln)  # itálico com _..._ (o _ dentro de endereço e o \_ escapado ficam)
        ln = re.sub(r'\\([_*])', r'\1', ln)  # caractere escapado no Markdown volta ao original
        ln = re.sub(r'^\s*(#+|[-*]|>)\s', ' ', ln)
        ln = ln.replace('**', ' ').replace('|', ' ').replace('~~', ' ')
        out.append(ln)
    return '\n'.join(out)


def main():
    a = sys.argv[1:]
    pdf, mdp = a[0], a[1]
    rem = []
    if '--remover' in a:
        rem = [re.compile(r) for r in a[a.index('--remover') + 1:] if not r.startswith('--')]
    doc = pymupdf.open(pdf)
    linhas = []
    for p in doc:
        for ln in p.get_text().split('\n'):
            if any(r.search(ln) for r in rem):
                continue
            linhas.append(ln)
    pa = palavras('\n'.join(linhas))
    mb = palavras(texto_md(open(mdp, encoding='utf-8').read()))
    falta, sobra = pa - mb, mb - pa
    fmt = lambda n: format(n, ',').replace(',', '.')
    print(f'palavras_pdf={fmt(sum(pa.values()))} palavras_md={fmt(sum(mb.values()))} faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
    if falta: print('faltando:', dict(falta.most_common(40)))
    if sobra: print('sobrando:', dict(sobra.most_common(40)))


if __name__ == '__main__':
    main()
