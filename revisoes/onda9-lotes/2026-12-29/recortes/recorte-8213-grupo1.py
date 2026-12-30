"""Corta o HTML montado da Lei 8.213/1991 nos pontos do recorte (arts. 19 a 23) e gera o PDF do recorte
com a mesma folha de estilo do onda9_planalto.py (importado, sem alteração)."""
import re, sys, os, json, hashlib
sys.path.insert(0, '/home/claude/doc-governanca-ses-df/ferramentas')
import onda9_planalto as op
from bs4 import BeautifulSoup, Tag

SRC = '/home/claude/onda9/fontes/grupo1/LEI-FEDERAL-8213-1991-PREVIDENCIA-SOCIAL-ACIDENTE-DO-TRABALHO.html'
OUT = '/home/claude/onda9/trabalho/grupo1/recorte-cons'
URL = 'https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm'
soup = BeautifulSoup(open(SRC, encoding='utf-8').read(), 'lxml')
kids = list(soup.body.children)

def txt(k):
    return re.sub(r'\s+', ' ', k.get_text(' ') if isinstance(k, Tag) else str(k)).strip()

def idx(pred, start=0):
    for i in range(start, len(kids)):
        if isinstance(kids[i], Tag) and pred(txt(kids[i])):
            return i
    raise SystemExit('ponto de corte não achado')

pre = idx(lambda t: t.startswith('O PRESIDENTE DA REPÚBLICA'))
t3 = idx(lambda t: t == 'TÍTULO III')
t3n = idx(lambda t: True, t3 + 1)
c2 = idx(lambda t: t == 'Capítulo II', t3n)
c2n = idx(lambda t: True, c2 + 1)
s1 = idx(lambda t: t == 'Seção I', c2n)
s1n = idx(lambda t: True, s1 + 1)
a19 = idx(lambda t: t.startswith('Art. 19.'), s1n)
s2 = idx(lambda t: t == 'Seção II', a19)
fecho = idx(lambda t: t.startswith('Brasília, em 24 de julho de 1991'), s2)
manter = set(range(0, pre + 1)) | {t3, t3n, c2, c2n, s1, s1n} | set(range(a19, s2)) | set(range(fecho, len(kids)))
print('cortes:', dict(pre=pre, t3=t3, t3n=t3n, c2=c2, c2n=c2n, s1=s1, s1n=s1n, a19=a19, s2=s2, fecho=fecho))
for i, k in enumerate(kids):
    if i not in manter:
        k.extract()
ph = os.path.join(OUT, 'RECORTE-8213-ARTS-19-23.html')
open(ph, 'w', encoding='utf-8').write(op.nfc(str(soup)))
from weasyprint import HTML, CSS as WCSS
pp = os.path.join(OUT, 'RECORTE-8213-ARTS-19-23.pdf')
HTML(filename=ph, base_url=URL).write_pdf(pp, stylesheets=[WCSS(string=op.CSS)])
import pymupdf
print(json.dumps({'html_bytes': os.path.getsize(ph), 'pdf_bytes': os.path.getsize(pp), 'pdf_sha256': op.sha(pp),
                  'pdf_paginas': pymupdf.open(pp).page_count}))
op.converter(ph, os.path.join(OUT, 'RECORTE-8213-ARTS-19-23-corpo.md'))
