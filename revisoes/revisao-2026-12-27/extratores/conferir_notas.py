"""Conferência palavra a palavra com chamadas de nota (ETAPA 5).
Como conferir.py, mas: sobrescritos do Markdown viram dígitos separados; no PDF, dígitos colados ao fim de
uma palavra (chamada de nota "purpose1") são separados; <sub> e os alvos dos links do Sumário (#...) saem.
Uso: python3 -I conferir_notas.py <pdf> <md> [--ignorar-pdf REGEX ...] [--paginas-ignorar-de N] [--rodape-y Y]
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf
SUPM = {c: str(i) for i, c in enumerate('⁰¹²³⁴⁵⁶⁷⁸⁹')}


def pal(s):
    s = unicodedata.normalize('NFC', s)
    s = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹]+', lambda m: ' ' + ''.join(SUPM[c] for c in m.group()) + ' ', s)
    s = re.sub(r'([A-Za-z\)])(\d+)\b', r'\1 \2', s)
    return Counter(w.lower() for w in re.findall(r'\w+', s))


def corpo(path):
    t = open(path, encoding='utf-8').read()
    if '# Conteúdo Integral Transcrito' in t:
        t = t.split('# Conteúdo Integral Transcrito', 1)[1].split('\n# Controle de Integridade', 1)[0]
    t = re.sub(r'</?sub>', ' ', t)
    t = re.sub(r'\]\(#[^)]*\)', ']', t)
    t = re.sub(r'^#{1,6} ', '', t, flags=re.M)
    t = re.sub(r'^\|?(\s*-{3,}\s*\|)+\s*$', ' ', t, flags=re.M)
    return t.replace('**', '').replace('~~', '')


def pdf(path, ign, desde, rodape=None):
    """Linhas do PDF; a partir da página `desde`, retira as que casam com `ign` e, com `rodape`,
    as que começam abaixo dessa altura (número de página)."""
    d = pymupdf.open(path); out = []
    for i, p in enumerate(d, 1):
        for b in p.get_text('dict')['blocks']:
            for ln in b.get('lines', []):
                l = ''.join(s['text'] for s in ln['spans'])
                if i >= desde and (any(re.search(r, l) for r in ign) or (rodape and ln['bbox'][1] > rodape and re.fullmatch(r'\s*\d+\s*', l))):
                    continue
                out.append(l)
    return '\n'.join(out)


if __name__ == '__main__':
    a = sys.argv[1:]; ign = []; desde = 1
    if '--paginas-ignorar-de' in a:
        i = a.index('--paginas-ignorar-de'); desde = int(a[i + 1]); del a[i:i + 2]
    rod = None
    if '--rodape-y' in a:
        i = a.index('--rodape-y'); rod = float(a[i + 1]); del a[i:i + 2]
    if '--ignorar-pdf' in a:
        i = a.index('--ignorar-pdf'); ign = a[i + 1:]; a = a[:i]
    A, B = pal(pdf(a[0], ign, desde, rod)), pal(corpo(a[1]))
    f, s = A - B, B - A
    print(f'PDF {sum(A.values())} · MD {sum(B.values())} · faltando {sum(f.values())} · sobrando {sum(s.values())}')
    if f: print('FALTA', f.most_common(30))
    if s: print('SOBRA', s.most_common(30))
