import re, sys, unicodedata, pymupdf
from collections import Counter
LIG = {'Ɵ':'ti','Ʃ':'tt','İ':'fí','ﬁ':'fi','ﬂ':'fl'}
def norm(t):
    for k,v in LIG.items(): t = t.replace(k, v)
    return unicodedata.normalize('NFKC', t).lower()
def palavras(t): return Counter(re.findall(r'\w+', norm(t)))
def md_texto(md, excluir_figura=True):
    out = []; pular = False
    for l in md.split('\n'):
        if l.startswith('_Texto da figura:_'): pular = excluir_figura; continue
        if pular:
            if l.startswith('#') or re.match(r'^\d+(\.\d+)+\. ', l) or (l and not l.startswith(('-', ' ', '|', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'Quadro', 'Piscinas', 'A coluna'))): pular = False
            else: continue
        if l.startswith('> [') or l.startswith('!['): continue
        l = re.sub(r'^#+ ', '', l); l = l.replace('<br>', ' ').replace('|', ' ')
        l = re.sub(r'^\s*- ', '', l); l = re.sub(r'^-{3,}$', '', l)
        l = re.sub(r'\[([^\]]*)\]\(#[^)]*\)', r'\1', l)
        out.append(l)
    return '\n'.join(out)
def comparar(a, b):
    A, B = palavras(a), palavras(b)
    return dict(A - B), dict(B - A), sum(A.values())
if __name__ == '__main__':
    pdf, md = sys.argv[1], sys.argv[2]
    rem = sys.argv[3] if len(sys.argv) > 3 else None
    d = pymupdf.open(pdf); t = '\n'.join(p.get_text() for p in d)
    if rem:
        for l in open(rem, encoding='utf-8').read().split('\n'):
            if l.strip(): t = t.replace(l.strip(), ' ', 1)
    f, s, n = comparar(t, md_texto(open(md, encoding='utf-8').read()))
    print('palavras_pdf', n, 'faltando', sum(f.values()), f, 'sobrando', sum(s.values()), s)
