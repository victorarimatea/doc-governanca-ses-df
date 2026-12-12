#!/usr/bin/env python3
"""Rotina de revisão do grupo 4 (lote 2026-12-08), copiada pelo grupo 3 (lote 2026-12-12), não é extrator: conferência palavra a palavra
de um .md pronto (Conteúdo Integral Transcrito) contra o PDF.

Uso:
    python3 g4_conferir.py <arquivo.md> <arquivo.pdf> [--removidos arq ...] [--trocas arq.json]
                           [--paginas 1-3,5]

- do .md: só o Conteúdo Integral Transcrito; saem a marcação Markdown (#, "- ", **, _, |,
  separadores de tabela, <br>, <sub>), as linhas de imagem "![...](...)", os marcadores
  "> [...]" e os blocos de texto de figura ("_Texto da figura:_" e o bloco contínuo de lista
  ou tabela que o segue, até a primeira linha em branco depois dele; ajuste do grupo 3: o bloco continua
  quando a linha seguinte não vazia começa outra tabela ou lista, para figuras com duas tabelas);
- do PDF: o texto de todas as páginas, menos as linhas listadas em --removidos (rodapé do SEI,
  cabeçalho de impressão), descontadas palavra a palavra;
- dos dois lados: ligaduras desfeitas (Ɵ, Ʃ, İ, ﬁ, ﬂ), NFKC (o sobrescrito "¹" vira "1"),
  minúsculas e palavras separadas dos números ("cardiopatias¹" = "cardiopatias" + "1"); as
  trocas de --trocas (lista de [regex, substituto], as correções de ligadura do wkhtmltopdf)
  são aplicadas ao texto do PDF, para comparar com o texto corrigido.
Imprime palavras do PDF, faltando e sobrando (as 40 mais comuns de cada).
"""
import json, re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})


def tok(s):
    s = unicodedata.normalize('NFKC', s.translate(LIG)).lower()
    return Counter(re.findall(r'[^\W\d_]+|\d+', s))


def corpo_md(txt):
    if '# Conteúdo Integral Transcrito' in txt:
        txt = txt.split('# Conteúdo Integral Transcrito', 1)[1]
        txt = txt.split('\n# Controle de Integridade', 1)[0]
        txt = txt.rsplit('\n---', 1)[0] if txt.rstrip().endswith('---') else txt
    out, fig, conteudo = [], False, False
    linhas = txt.split('\n')
    for i, l in enumerate(linhas):
        s = l.strip()
        if s.startswith('_Texto da figura:_'):
            fig, conteudo = True, bool(s[len('_Texto da figura:_'):].strip())
            continue
        if fig:
            if s:
                conteudo = True
                continue
            # (grupo 3, 2026-12-12) o bloco continua quando a próxima linha não vazia é outra tabela ou lista
            prox = next((x.strip() for x in linhas[i + 1:] if x.strip()), '')
            if conteudo and not (prox.startswith('|') or prox.startswith('- ')):
                fig = False
            continue
        if s.startswith('![') or re.match(r'^>\s*\[', s):
            continue
        if re.match(r'^\|?\s*:?-{3,}', s):
            continue
        l = re.sub(r'<br\s*/?>|</?sub>|</?sup>', ' ', l)
        l = re.sub(r'^#+\s', '', l)
        l = re.sub(r'^\s*[-*+]\s', '', l)
        l = l.replace('**', ' ').replace('|', ' ')
        out.append(l)
    return '\n'.join(out)


def faixa(spec, n):
    if not spec:
        return list(range(n))
    r = []
    for parte in spec.split(','):
        a, _, b = parte.partition('-')
        r += list(range(int(a) - 1, int(b or a)))
    return r


def main():
    a = sys.argv[1:]
    md, pdf = a[0], a[1]
    rem, trocas, pags = [], [], None
    i = 2
    while i < len(a):
        if a[i] == '--removidos':
            i += 1
            while i < len(a) and not a[i].startswith('--'):
                rem += [x for x in open(a[i], encoding='utf-8').read().split('\n') if x.strip()]
                i += 1
        elif a[i] == '--trocas':
            trocas = json.load(open(a[i + 1], encoding='utf-8')); i += 2
        elif a[i] == '--paginas':
            pags = a[i + 1]; i += 2
        else:
            i += 1
    doc = pymupdf.open(pdf)
    ptxt = '\n'.join(doc[j].get_text() for j in faixa(pags, doc.page_count))
    for pat, sub in trocas:
        ptxt = re.sub(pat, sub, ptxt)
    p = tok(ptxt) - tok('\n'.join(rem))
    m = tok(corpo_md(open(md, encoding='utf-8').read()))
    falta, sobra = p - m, m - p
    print(f'palavras_pdf={sum(p.values())} palavras_md={sum(m.values())} faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
    if falta: print('faltando:', dict(falta.most_common(40)))
    if sobra: print('sobrando:', dict(sobra.most_common(40)))


if __name__ == '__main__':
    main()
