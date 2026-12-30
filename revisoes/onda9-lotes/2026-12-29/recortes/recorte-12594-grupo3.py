#!/usr/bin/env python3
"""Recorte da Lei 12.594/2012 (R9-141): Título II, Capítulo V (arts. 60 a 66, o 66 vetado).

Corta o HTML montado nos mesmos pontos do recorte do .md (quadro de topo, título, links do topo e
ementa, preâmbulo, rótulo e nome do Título II, Capítulo V inteiro, fecho) e gera o PDF do recorte com a
mesma folha de estilo do ferramentas/onda9_planalto.py (importado, sem alteração); depois converte o
HTML do recorte e roda o conferir sobre o PDF do recorte.
"""
import hashlib, json, os, sys
sys.path.insert(0, '/home/claude/doc-governanca-ses-df/ferramentas')
import onda9_planalto as P
from bs4 import BeautifulSoup, Tag

F = '/home/claude/onda9/fontes/grupo3/'
NB = 'LEI-FEDERAL-12594-2012-SINASE-ATENCAO-A-SAUDE'
W = '/home/claude/onda9/trabalho/grupo3/'
url = json.load(open(F + NB + '.json'))['url']

soup = BeautifulSoup(open(F + NB + '.html', encoding='utf-8').read(), 'lxml')
font = [c for c in soup.body.children if isinstance(c, Tag)][2]
ch = [c for c in font.children if isinstance(c, Tag)]


def idx(pred, ini=0):
    return next(i for i in range(ini, len(ch)) if pred(ch[i].get_text(' ', strip=True)))


t2 = idx(lambda t: t == 'TÍTULO II')
c5 = idx(lambda t: t == 'CAPÍTULO V', t2)
c6 = idx(lambda t: t == 'CAPÍTULO VI', c5)
fe = idx(lambda t: t.startswith('Brasília, 18 de janeiro de 2012'), c6)
manter = set(range(0, 2)) | {t2, t2 + 1} | set(range(c5, c6)) | set(range(fe, len(ch)))
assert ch[t2 + 1].get_text(' ', strip=True) == 'DA EXECUÇÃO DAS MEDIDAS SOCIOEDUCATIVAS'
assert ch[c6 - 1].get_text(' ', strip=True).startswith('Art. 66.')
print('mantidos (índices dos filhos do <font>):', 0, 1, t2, t2 + 1, f'{c5}-{c6 - 1}', f'{fe}-{len(ch) - 1}')
# retira o que fica fora do recorte, com o texto solto entre os elementos (só espaços)
for i, c in enumerate(ch):
    if i not in manter:
        c.decompose()
ph = W + NB + '-RECORTE.html'
open(ph, 'w', encoding='utf-8').write(P.nfc(str(soup)))
from weasyprint import HTML, CSS as WCSS
pp = W + NB + '-RECORTE.pdf'
HTML(filename=ph, base_url=url).write_pdf(pp, stylesheets=[WCSS(string=P.CSS)])
import pymupdf
info = {'html': ph, 'html_bytes': os.path.getsize(ph), 'html_sha256': P.sha(ph),
        'pdf': pp, 'pdf_bytes': os.path.getsize(pp), 'pdf_sha256': P.sha(pp), 'pdf_paginas': pymupdf.open(pp).page_count}
json.dump(info, open(W + NB + '-RECORTE.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(info, ensure_ascii=False))
P.converter(ph, W + NB + '-RECORTE-corpo.md')
P.conferir(pp, W + NB + '-RECORTE-corpo.md')
