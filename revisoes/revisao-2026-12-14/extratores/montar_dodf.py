import re, html, hashlib, unicodedata, weasyprint, pymupdf
S = '<pasta de trabalho>/dodf/'
R = '<acervo>/02-legislacao-distrital/'
def ler(k):
    out = []
    for l in open(S + k + '.txt', encoding='utf-8').read().split('\n'):
        if not l: continue
        c = l.startswith('[C] '); out.append((c, l[4:] if c else l))
    return out
def pdf(k, ps, edicao, url, nome):
    corpo = ''.join(f'<p class="{"c" if c else "j"}">{html.escape(t)}</p>' for c, t in ps[1:])
    h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 18mm 16mm; }} body {{ font-family: serif; font-size: 11pt; }}
.c {{ text-align: center; }} .j {{ text-align: justify; }} .cab {{ text-align:center; text-transform: uppercase; margin:0; }}
.tit {{ text-align:center; font-weight:bold; }} .pub {{ text-align:center; font-size:9pt; margin-top:2em; }}
</style></head><body>
<p class="cab">Governo do Distrito Federal</p><p class="cab">Casa Civil</p><p class="cab">Secretaria Executiva de Atos Oficiais</p>
<p class="c">Seção I &gt;&gt; Secretaria de Estado de Saúde</p>
<p class="tit">{html.escape(ps[0][1])}</p>{corpo}
<p class="pub">{html.escape(edicao)}</p><p class="pub">{html.escape(url)}</p></body></html>'''
    weasyprint.HTML(string=h).write_pdf(S + nome + '.pdf')
    d = pymupdf.open(S + nome + '.pdf'); n = d.page_count
    sha = hashlib.sha256(open(S + nome + '.pdf', 'rb').read()).hexdigest()
    txt = '\n'.join(p.get_text() for p in d)
    return n, sha, txt
def words(s): 
    from collections import Counter
    return Counter(w.lower() for w in re.findall(r'\w+', unicodedata.normalize('NFC', s)))
