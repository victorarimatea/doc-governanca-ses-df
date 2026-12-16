"""Conferência palavra a palavra do grupo 5 (lote de 16/12/2026): Conteúdo Integral do .md
(sem marcação Markdown, imagens, comentários e texto de figura) contra o texto do PDF, sem as
linhas retiradas (arquivo .removidos ou =linha literal); ligaduras desfeitas, NFC e NFKC nos dois
lados; --ti=CARACTERES troca esses caracteres entre letras por "ti" nos dois lados (ligadura
trocada pelo wkhtmltopdf/Calibri).
Uso: g5_conferir.py <pdf> <md> [removidos|=linha ...] [--ti=38\\x0e]"""
import sys, re, unicodedata, pymupdf
from collections import Counter
TI=''
LIG = str.maketrans({'Ɵ':'ti','Ʃ':'tt','İ':'fí','ﬁ':'fi','ﬂ':'fl','ﬀ':'ff','ﬃ':'ffi','ﬄ':'ffl','​':' '})
def norm(t):
    if TI: t = re.sub('(?<=[a-zà-ÿA-ZÀ-Ý])['+re.escape(TI)+'](?=[a-zà-ÿ])', 'ti', t)
    t = unicodedata.normalize('NFC', t.translate(LIG)).replace('ı́','í')
    t = unicodedata.normalize('NFKC', t)
    return t
def words(t): return Counter(w.lower() for w in re.findall(r'\w+', norm(t)))
def corpo(md):
    t = open(md, encoding='utf-8').read()
    if '# Conteúdo Integral Transcrito' in t:
        t = t.split('# Conteúdo Integral Transcrito',1)[1].split('\n# Controle de Integridade',1)[0]
    out=[]; skip=False
    for l in t.split('\n'):
        s=l.strip()
        if s.startswith('_Texto da figura:_'):
            skip=True; continue
        if skip:
            if s=='' or s.startswith(('-','|','>','  ')) or l.startswith('  '): continue
            skip=False
        if s.startswith('> [') or s.startswith('![') : continue
        if s.startswith('<!--'): continue
        if re.match(r'^\|(\s*-+\s*\|)+$', s): continue
        l = re.sub(r'<br>|<sub>|</sub>|<sup>|</sup>',' ', l)
        out.append(l)
    return '\n'.join(out)
args=[a for a in sys.argv[1:] if not a.startswith('--ti=')]
TI=[a[5:] for a in sys.argv[1:] if a.startswith('--ti=')]
TI=TI[0].encode().decode('unicode_escape') if TI else ''
pdf, md = args[0], args[1]
rem = args[2:]   # files with removed lines, or literal strings prefixed by '='
d = pymupdf.open(pdf)
pt = '\n'.join(p.get_text() for p in d)
P = words(pt)
for r in rem:
    lines = [r[1:]] if r.startswith('=') else open(r,encoding='utf-8').read().split('\n')
    for l in lines:
        P -= words(l) if False else Counter()
        for w,c in words(l).items():
            P[w]-=c
P = +P
M = words(corpo(md))
falta = P - M; sobra = M - P
print('palavras PDF', sum(P.values()), 'MD', sum(M.values()))
print('faltando', sum(falta.values()), dict(falta.most_common(60)))
print('sobrando', sum(sobra.values()), dict(sobra.most_common(60)))
