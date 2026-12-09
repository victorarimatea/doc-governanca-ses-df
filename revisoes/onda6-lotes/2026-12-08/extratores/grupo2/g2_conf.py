#!/usr/bin/env python3
"""Rotina de revisão do grupo 2 (lote 2026-12-08), não é extrator: conferência palavra a palavra do
Conteúdo Integral Transcrito de um .md contra um ou mais PDFs.
Uso: python3 g2_conf.py <arquivo.md> <pdf> [<pdf> ...] [--trocas t.json] [--removidos r.txt]
- texto do PDF: get_text() de cada página, NFC, ligaduras Unicode desfeitas, trocas (regex) aplicadas;
  saem as linhas do rodapé do wkhtmltopdf ("… / pg. N") e as linhas listadas em --removidos
  (cabeçalho e rodapé de impressão do Chrome retirados pelo onda6_sei.py; com --removidos, também o
  contador "n/N" e o endereço, que o onda6_sei.py grava juntos numa linha só);
- texto do .md: só a seção "# Conteúdo Integral Transcrito" até "# Controle de Integridade", sem
  linhas de imagem (![…]), marcadores "> [Imagem …]" e blocos "_Texto da figura:_" (as linhas em
  branco, de lista "- " e de tabela "|" que vêm logo depois), sem os títulos editoriais "### Anexo — …" dos
  anexos publicados em arquivo separado, sem comentários HTML e sem o rótulo "_Rótulo vertical:_", sem marcação Markdown (#, |, **, ---, <br>, "- " de lista);
- nos dois lados, algarismos sobrescritos (¹ ²…) viram algarismos comuns e º/ª viram o/a: o PDF grava a
  chamada de nota e o "o" de "nº" como caractere comum em fonte menor ("20231", "no 345");
- palavras = re.findall(r'\\w+'), com maiúsculas e minúsculas.
"""
import json, re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
a = sys.argv[1:]
trocas, remov = [], set()
if '--trocas' in a:
    i = a.index('--trocas'); trocas = json.load(open(a[i + 1])); del a[i:i + 2]
if '--removidos' in a:
    i = a.index('--removidos'); remov = {l.strip() for l in open(a[i + 1]) if l.strip()}; del a[i:i + 2]
md, pdfs = a[0], a[1:]


SOBRE = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹ºª', '0123456789oa')


def norm(t):
    t = unicodedata.normalize('NFC', t.translate(LIG)).replace('ı́', 'í').translate(SOBRE)
    for x, y in trocas:
        t = re.sub(x, y, t)
    return t


ptxt = []
for f in pdfs:
    for pg in pymupdf.open(f):
        for l in pg.get_text().split('\n'):
            s = l.strip()
            if re.search(r'/ pg\. \d+\s*$', l) or s in remov:
                continue
            if remov and (re.fullmatch(r'\d+/\d+', s) or (len(s) > 20 and any(r.startswith(s) for r in remov))):
                continue
            ptxt.append(l)
cp = Counter(re.findall(r'\w+', norm('\n'.join(ptxt))))
t = open(md).read()
t = t.split('# Conteúdo Integral Transcrito', 1)[1].split('# Controle de Integridade', 1)[0]
linhas, fig = [], False
for l in t.split('\n'):
    if l.startswith('_Texto da figura:_'):
        fig = True; continue
    if fig:
        if not l.strip() or l.lstrip().startswith(('- ', '|')):
            continue
        fig = False
    if l.startswith('![') or l.startswith('> [Imagem') or l.startswith('> [Figura') or l.startswith('> [Fluxograma'):
        continue
    if l.startswith('### Anexo — '):  # título editorial do anexo publicado em arquivo separado
        continue
    linhas.append(l)
t = '\n'.join(linhas)
t = re.sub(r'<!--.*?-->|_Rótulo vertical:_|<br>|</?sub>|</?sup>', ' ', t)
t = re.sub(r'^\s*#+ |^\s*- |\*\*|\|', ' ', t, flags=re.M)
cm = Counter(re.findall(r'\w+', norm(t)))
print(f'palavras_pdf={sum(cp.values())} palavras_md={sum(cm.values())} faltando={sum((cp - cm).values())} sobrando={sum((cm - cp).values())}')
print('faltando:', dict(cp - cm))
print('sobrando:', dict(cm - cp))
