"""Monta parágrafos das linhas de cfm_linhas.py (PDFs do CFM em Word, modelo 2026). Uso: cfm_paragrafos.py arq.pdf"""
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cfm_linhas import linhas
RODAPE = [r'^SGAS', r'^CEP 70\.200-760', r'^Bairro: Asa Sul', r'^CONSELHO FEDERAL DE MEDICINA\s*$', r'^\d{1,2}\s*$']
MARC = re.compile(r'^(~~)?(\*?RESOLUÇÃO|Publicado em:|RESOLVE:|CONSIDERANDO|Art\. ?\d|§ ?\d|Parágrafo único|[IVXL]+ [–-] |[IVXL]+\.|[a-z]\) |EXPOSIÇÃO DE MOTIVOS|REFERÊNCIAS|BRASIL\.|CONSELHO FEDERAL DE MEDICINA\.|[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{3,}, [A-Z]\.)')
def assin(t):
    s = t.strip()
    return (s.isupper() and len(s) < 60 and not s.endswith(':') and not MARC.match(s)) or re.match(r'^(Presidente|Secretári[oa]-Geral|Conselheir[oa] [Rr]elator|Relator)', s)
def montar(path):
    L = [l for l in linhas(path) if not any(re.match(r, l['t'].strip()) for r in RODAPE)]
    margem = min(l['x0'] for l in L)
    gs = sorted(b['y0'] - a['y1'] for a, b in zip(L, L[1:]) if a['p'] == b['p'] and 0 < b['y0'] - a['y1'] < 30)
    g = gs[len(gs) // 2] if gs else 3
    P = []; prev = None
    for l in L:
        t = l['t'].strip()
        novo = False
        if prev is None: novo = True
        elif MARC.match(t) or assin(t) or assin(prev['t']): novo = True
        elif l['p'] != prev['p']:
            novo = l['x0'] > margem + 10    # recuo de primeira linha na página nova
        else:
            gap = l['y0'] - prev['y1']
            if gap > g * 1.8 + 2: novo = True
            elif l['x0'] > prev['x0'] + 10: novo = True
        if novo: P.append(t)
        else:
            a = P[-1]
            P[-1] = (a + t) if a.endswith('-') and not a.endswith(' -') else (a + ' ' + t)
        prev = l
    out = []
    for p in P:
        p = re.sub(r'\s+', ' ', p).replace('~~ ~~', ' ').replace(' ~~', '~~ ').replace('~~ ', '~~ ') 
        out.append(p.strip())
    return out
if __name__ == '__main__':
    for p in montar(sys.argv[1]): print(p + '\n')
