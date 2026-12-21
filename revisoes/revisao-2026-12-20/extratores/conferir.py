"""Conferência palavra a palavra: texto do PDF × Seção 4 do Markdown (ETAPA 5).
Uso: python3 -I conferir.py <pdf> <md-ou-body> [--ignorar-pdf REGEX ...]
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf


def palavras(s):
    s = unicodedata.normalize('NFC', s)
    return Counter(w.lower() for w in re.findall(r'\w+', s))


def corpo_md(path):
    t = open(path, encoding='utf-8').read()
    if '# Conteúdo Integral Transcrito' in t:
        t = t.split('# Conteúdo Integral Transcrito', 1)[1]
        t = t.split('\n# Controle de Integridade', 1)[0]
    t = re.sub(r'<br>', ' ', t)
    t = re.sub(r'^\|?(\s*-{3,}\s*\|)+\s*$', ' ', t, flags=re.M)
    t = re.sub(r'^#{1,6} ', '', t, flags=re.M)
    t = re.sub(r'^> \[[^\]]*\]$', ' ', t, flags=re.M)
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)
    return t.replace('~~', '').replace('**', '').replace('\\|', ' ')


def texto_pdf(path, ignorar=()):
    d = pymupdf.open(path)
    linhas = []
    for p in d:
        for l in p.get_text().split('\n'):
            if any(re.search(r, l) for r in ignorar):
                continue
            linhas.append(l)
    return '\n'.join(linhas), d.page_count


def conferir(pdf, md, ignorar=()):
    tp, n = texto_pdf(pdf, ignorar)
    a, b = palavras(tp), palavras(corpo_md(md))
    falta, sobra = a - b, b - a
    return n, sum(a.values()), sum(b.values()), falta, sobra


if __name__ == '__main__':
    args = sys.argv[1:]
    ign = []
    if '--ignorar-pdf' in args:
        i = args.index('--ignorar-pdf'); ign = args[i + 1:]; args = args[:i]
    n, np_, nm, f, s = conferir(args[0], args[1], ign)
    print(f'páginas {n} · PDF {np_} · MD {nm} · faltando {sum(f.values())} · sobrando {sum(s.values())}')
    if f: print('FALTA', f.most_common(30))
    if s: print('SOBRA', s.most_common(30))
