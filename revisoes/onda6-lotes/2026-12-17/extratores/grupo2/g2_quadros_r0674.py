# Monta os quadros (informativos) das páginas 19 a 26 do R6-0674 a partir das linhas do PDF (grupo 2, lote 2026-12-17).
# monta os quadros (informativos) das páginas 19 a 26 a partir das linhas do PDF
import pymupdf, re, unicodedata
d = pymupdf.open('/tmp/g2w/doc.pdf')
L = []
for pn in range(18, 26):
    for ln in d[pn].get_text().split('\n'):
        if 'PROJETO HEPATITES VIRAIS' in ln or ln.strip() == 'DISTRITO FEDERAL' or 'SEI 00060-00319580/2021-25 / pg.' in ln or re.fullmatch(r'\s*\d{1,2}\s*', ln):
            continue
        L.append(ln.rstrip())
txt = '\n'.join(L)
def bloco(ini, fim):
    a = txt.index(ini); b = txt.index(fim, a) + len(fim)
    return txt[a:b]
def fmt(b):
    out = []; cur = None
    def flush():
        nonlocal cur
        if cur is not None: out.append(cur)
        cur = None
    for ln in b.split('\n'):
        s = ln.strip()
        if not s:
            flush(); continue
        if s in ('OU', 'E') or re.fullmatch(r'-{10,}', s):
            flush(); out.append(s); continue
        if s.startswith('Ο') or s.startswith('●'):
            flush(); cur = '- ' + s[1:].strip(); continue
        if re.match(r'- [A-ZÀ-Ú]', s):
            flush(); cur = s; continue
        if s.startswith('Para mais informações') or s.startswith('Para saber mais') or s.startswith('Os medicamentos disponíveis') or s.startswith('Não esqueça') or s.startswith('Aguardamos'):
            flush(); cur = s; continue
        if cur is None:
            cur = s
        elif cur.endswith('-') and not cur.endswith(' -') and re.search(r'https?://\S+-$', cur):
            cur += s
        else:
            cur += ' ' + s
    flush()
    # parágrafos: cada item em linha; parágrafos comuns separados por linha em branco
    res = []
    for x in out:
        x = re.sub(r'  +', ' ', x)
        if res and re.match(r'[(a-zà-ú]', x) and not re.search(r'[.;:!?]$', res[-1]):
            res[-1] += ' ' + x; continue  # item partido na quebra de página
        res.append(x)
    return res
import json, sys
json.dump({'txt': txt}, open('/tmp/g2w/man/quadros_txt.json', 'w'), ensure_ascii=False)
