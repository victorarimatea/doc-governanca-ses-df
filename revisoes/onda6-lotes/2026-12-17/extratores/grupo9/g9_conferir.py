#!/usr/bin/env python3
"""Conferência palavra a palavra do grupo 9 (lote 2026-12-17).

Uso: python3 g9_conferir.py <pdf> <arquivo.md> [--removidos ARQ] [--tirar-pdf REGEX ...] [--lig A=B ...]

- PDF: texto de page.get_text() de todas as páginas; saem as linhas listadas em --removidos (igualdade
  exata, depois de strip) e as que casam com --tirar-pdf (regex sobre a linha); ligaduras desfeitas
  (Ɵ=ti, Ʃ=tt, İ=fí, ﬁ=fi, ﬂ=fl) e trocas extras --lig (ex.: 7=ti, só entre minúsculas, com --lig-num);
  NFC.
- MD: só a seção "# Conteúdo Integral Transcrito"; saem linhas de marcador de imagem ("> [Imagem",
  "> [Gráfico", "> [Tabela em imagem"), linhas "![" e o bloco de "_Texto da figura:_" (até a próxima
  linha em branco seguida de linha que não começa por "-", espaço, "|" ou "→"); "[dado pessoal omitido]"
  sai; sintaxe Markdown não conta (\\w+).
Imprime contagem, faltando (no PDF e não no MD) e sobrando.
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = {'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}


def nfc(s):
    s = unicodedata.normalize('NFC', s)
    s = re.sub('ı\u0301', 'í', s)
    return unicodedata.normalize('NFC', s)


def lig(s, extra, num):
    for a, b in LIG.items():
        s = s.replace(a, b)
    for a, b in extra:
        if num:
            s = re.sub(r'(?<=[a-zà-ú])' + re.escape(a) + r'(?=[a-zà-ú])', b, s)
        else:
            s = s.replace(a, b)
    return s


def palavras(s):
    return Counter(w.lower() for w in re.findall(r'\w+', s))


def main():
    a = sys.argv[1:]
    pdf, md = a[0], a[1]
    rem, tirar, extra, num = set(), [], [], False
    i = 2
    while i < len(a):
        if a[i] == '--removidos':
            rem |= {' '.join(l.split()) for l in open(a[i + 1]) if l.strip()}; i += 2
        elif a[i] == '--tirar-pdf':
            tirar.append(re.compile(a[i + 1])); i += 2
        elif a[i] == '--lig':
            x, y = a[i + 1].split('=', 1); extra.append((x, y)); i += 2
        elif a[i] == '--lig-num':
            num = True; i += 1
        else:
            sys.exit('arg? ' + a[i])
    doc = pymupdf.open(pdf)
    linhas = []
    for p in doc:
        for l in p.get_text().split('\n'):
            ls = ' '.join(l.split())
            if ls in rem or any(r.search(ls) for r in tirar):
                continue
            linhas.append(l)
    tp = nfc(lig('\n'.join(linhas), extra, num))
    t = open(md).read()
    t = t.split('# Conteúdo Integral Transcrito', 1)[1].split('# Controle de Integridade', 1)[0]
    out, fig = [], False
    L = t.split('\n')
    for k, l in enumerate(L):
        if fig:
            if l.strip() == '':
                nxt = next((x for x in L[k + 1:] if x.strip()), '')
                if not re.match(r'^(-|\s|\||→)', nxt):
                    fig = False
            continue
        if l.startswith('_Texto da figura:_'):
            fig = True; continue
        if re.match(r'^> \[(Imagem|Gráfico|Tabela em imagem|Figura)', l) or l.startswith('!['):
            continue
        out.append(l)
    tm = nfc('\n'.join(out).replace('<br>', ' ').replace('[dado pessoal omitido]', ' ').replace('[número omitido]', ' '))
    cp, cm = palavras(tp), palavras(tm)
    falt, sob = cp - cm, cm - cp
    print(f'palavras_pdf={sum(cp.values())} palavras_md={sum(cm.values())} faltando={sum(falt.values())} sobrando={sum(sob.values())}')
    if falt: print('FALTANDO', dict(falt.most_common(60)))
    if sob: print('SOBRANDO', dict(sob.most_common(60)))


if __name__ == '__main__':
    main()
