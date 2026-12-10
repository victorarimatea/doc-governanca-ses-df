#!/usr/bin/env python3
"""Conferência palavra a palavra (grupo 1, lote 2026-12-09): PDF (páginas A-B, sem o rodapé do SEI
"(nº) SEI processo / pg. N" e sem o cabeçalho/rodapé de impressão) contra o .md (só a Seção 4, entre
'# Conteúdo Integral' e '# Controle', ou o arquivo inteiro), com as mesmas normalizações dos extratores
(NFC, ligaduras, "=" do wkhtmltopdf como "ti", U+202C/U+202D).
Uso: g1_conferir.py <pdf> <md> [--paginas A-B] [--ignorar-texto-figura] [--sem-linhas REGEX]"""
import re, sys, unicodedata
from collections import Counter
import pymupdf
LIG = str.maketrans({'\u202c': '', '\u202d': '', '\r': '', 'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
def nfc(s):
    s = re.sub(r'\S+', lambda m: m.group() if re.search(r'[_&?]|://', m.group()) else
               re.sub(r'(?<=[a-záéíóúâêôãõç])=(?=[a-záéíóúâêôãõç])', 'ti', m.group()), s)
    return unicodedata.normalize('NFC', re.sub('\u0131(?=[\u0300-\u036f])', 'i', s))
RODAPE = re.compile(r'^.*\(\d{6,}\)\s+SEI\s+[\d.\-/]+\s*/\s*pg\.\s*\d+\s*$', re.M)
def W(s):
    return Counter(re.findall(r'\w+', nfc(s.translate(LIG)).lower()))
pdf, md = sys.argv[1], sys.argv[2]
a, b = 1, 10**6
if '--paginas' in sys.argv:
    a, b = map(int, sys.argv[sys.argv.index('--paginas') + 1].split('-'))
doc = pymupdf.open(pdf)
def pagina(p):
    # o rodapé do SEI é a última linha da página (uma linha igual no meio da página é texto colado e fica)
    L = p.get_text().rstrip('\n').split('\n')
    while L and (RODAPE.match(L[-1]) or not L[-1].strip()):
        L.pop()
    return '\n'.join(L)
txt = '\n'.join(pagina(p) for p in doc if a <= p.number + 1 <= b)
for ex in [x for i, x in enumerate(sys.argv) if i and sys.argv[i - 1] == '--sem-linhas']:
    txt = re.sub(ex, '', txt, flags=re.M)
m = open(md).read()
if '# Conteúdo Integral' in m:
    m = m.split('# Conteúdo Integral', 1)[1].split('\n# Controle', 1)[0]
    m = m.split('\n', 1)[1]
m = re.sub(r'^\s*!\[.*$', '', m, flags=re.M)            # linhas de imagem
m = re.sub(r'^> \[.*$', '', m, flags=re.M)              # marcadores
if '--ignorar-texto-figura' in sys.argv:
    m = re.sub(r'_Texto da figura:_.*?(?=\n\n(?!- |\| ))', '', m, flags=re.S)
m = re.sub(r'\|---.*', '', m)
m = re.sub(r'^#+ |^\s*- |\*\*|<br>|<sub>|</sub>|<sup>|</sup>', ' ', m, flags=re.M)
pw, mw = W(txt), W(m)
f, s = pw - mw, mw - pw
print(f'palavras_pdf={sum(pw.values())} faltando={sum(f.values())} sobrando={sum(s.values())}')
if f: print('faltando:', dict(f.most_common(40)))
if s: print('sobrando:', dict(s.most_common(40)))
