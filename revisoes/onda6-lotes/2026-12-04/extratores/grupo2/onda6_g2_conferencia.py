"""Conferência palavra a palavra: PDFs (menos linhas retiradas pelo extrator) x corpo Markdown
(sem marcadores, imagens, texto de figura e títulos editoriais de anexo).
uso: conf.py corpo.md pdf1:removidos1 [pdf2:removidos2 ...]"""
import sys, re, unicodedata
from collections import Counter
import pymupdf
LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
def words(t): return Counter(w for w in re.findall(r'\w+', unicodedata.normalize('NFKC', t).lower().replace('_', ' ')))
md = open(sys.argv[1], encoding='utf-8').read()
a = Counter()
for arg in sys.argv[2:]:
    pdf, rem = arg.split(':')
    d = pymupdf.open(pdf)
    a += words(' '.join(p.get_text() for p in d).translate(LIG))
    a -= words(open(rem, encoding='utf-8').read().translate(LIG))
# corpo sem texto de figura (do "_Texto da figura:_" até o próximo bloco que não seja lista)
out, skip = [], False
for blk in md.split('\n\n'):
    if blk.startswith('_Texto da figura:_'):
        skip = True; continue
    if skip and re.match(r'^\s*- ', blk):
        continue
    skip = False
    if re.match(r'^(> \[Imagem|!\[|### Anexo — )', blk):
        continue
    out.append(blk)
plain = '\n\n'.join(out)
plain = re.sub(r'^#+ ', '', plain, flags=re.M).replace('<br>', ' ').replace('\\_', ' ')
b = words(plain)
falta, sobra = a - b, b - a
print(f'palavras_pdf={sum(a.values())} palavras_md={sum(b.values())} faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
print('faltando:', dict(falta.most_common(60)))
print('sobrando:', dict(sobra.most_common(60)))
