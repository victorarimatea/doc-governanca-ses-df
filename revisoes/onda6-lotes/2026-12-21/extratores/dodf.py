"""Reflow de matéria do DODF (fac-símile em colunas). Uso interno da S020."""
import pymupdf, re, sys, unicodedata
sys.path.insert(0, '/home/claude/onda6/s020')
from linhas import linhas

def coletar(pdf, regioes):
    """regioes: lista de (pagina0, x0,y0,x1,y1). Devolve linhas em ordem."""
    out = []
    for pg, *r in regioes:
        ls = linhas(pdf, pg, pymupdf.Rect(*r))
        ls.sort(key=lambda l: (round(l[1]), l[0]))
        # junta trechos na mesma base
        m = []
        for l in ls:
            if m and abs(m[-1][1] - l[1]) < 2:
                a = m[-1]; m[-1] = (min(a[0], l[0]), a[1], max(a[2], l[2]), a[3] + ' ' + l[3] if l[0] > a[0] else l[3] + ' ' + a[3], a[4], a[5])
            else:
                m.append(l)
        out += [(pg,) + l for l in m]
    return out

HIFENS = []
def reflow(ls, direita, tol=8, quebra_antes=None, esquerda=None, hifen_real=False):
    """Junta linhas em parágrafos. Linha curta (x1 < direita-tol) fecha o parágrafo."""
    pars, cur = [], ''
    for i, (pg, x0, y0, x1, t, font, size) in enumerate(ls):
        t = t.strip()
        centrada = esquerda is not None and x0 > esquerda(pg, x0) + 15
        if centrada:
            if cur: pars.append(cur)
            pars.append(t); cur = ''; continue
        if quebra_antes and cur and re.match(quebra_antes, t):
            pars.append(cur); cur = ''
        if not cur:
            cur = t
        elif cur.endswith('-') and not cur.endswith(' -'):
            if hifen_real:
                HIFENS.append('REAL ' + cur.split()[-1] + '|' + t.split()[0]); cur = cur + t
            elif re.search(r'\d-$', cur):
                cur = cur + t
            else:
                HIFENS.append(cur.split()[-1] + '|' + t.split()[0])
                cur = cur[:-1] + t
        else:
            cur = cur + ' ' + t
        cheia = x1 >= direita(pg, x0) - tol
        if not cheia:
            pars.append(cur); cur = ''
    if cur: pars.append(cur)
    return [unicodedata.normalize('NFC', p) for p in pars]
