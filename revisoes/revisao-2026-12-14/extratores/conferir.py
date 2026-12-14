"""Conferência palavra a palavra: PDF do CFM (sem cabeçalho e rodapé) × Seção 4 do Markdown.
Uso: conferir.py arquivo.pdf arquivo.md"""
import sys, re, unicodedata, pymupdf
from collections import Counter
LIG = {'Ɵ': 'ti', 'Ʃ': 'tt', 'ﬁ': 'fi', 'ﬂ': 'fl'}
RODAPE = [r'^SGAS', r'^CEP 70\.200-760', r'^Bairro: Asa Sul', r'^CONSELHO FEDERAL DE MEDICINA\s*$', r'^\d{1,2}\s*$']
def norm(s):
    s = unicodedata.normalize('NFC', s)
    for a, b in LIG.items(): s = s.replace(a, b)
    return s
def pdf_words(path):
    out = []
    for p in pymupdf.open(path):
        for ln in p.get_text().split('\n'):
            if any(re.match(r, ln.strip()) for r in RODAPE): continue
            out.append(ln)
    t = norm('\n'.join(out))
    t = re.sub(r'-\n', '-', t)   # hífen real do Word: junta sem espaço
    return Counter(w.lower() for w in re.findall(r'\w+', t))
def md_words(path):
    t = open(path, encoding='utf-8').read()
    a = t.index('# Conteúdo Integral Transcrito') + len('# Conteúdo Integral Transcrito')
    b = t.index('# Controle de Integridade')
    t = norm(t[a:b])
    t = re.sub(r'^\s*---\s*$', '', t, flags=re.M)
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = t.replace('~~', '').replace('**', '')
    t = re.sub(r'^#+\s*', '', t, flags=re.M)
    return Counter(w.lower() for w in re.findall(r'\w+', t))
if __name__ == '__main__':
    a, b = pdf_words(sys.argv[1]), md_words(sys.argv[2])
    fmt = lambda n: format(n, ',').replace(',', '.')
    print('PDF', fmt(sum(a.values())), 'MD', fmt(sum(b.values())), 'faltando', dict(a - b), 'sobrando', dict(b - a))
