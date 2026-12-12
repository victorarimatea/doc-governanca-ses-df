"""Script auxiliar do grupo 1 do lote de 12/12/2026 (não é cópia ajustada de extrator do repositório):
texto de uma área retangular da página (célula de tabela do SEI impresso pelo Chrome ou exportado pelo
wkhtmltopdf), em linhas pela altura e em parágrafos pelo espaço entre linhas, linha curta terminada em
pontuação e marcador de lista desenhado. Usado nas tabelas das obras R6-0544 e R6-0546."""
"""Texto de uma área retangular da página, em parágrafos (para células de tabela do SEI)."""
import pymupdf, unicodedata, re
LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
def nfc(s): return unicodedata.normalize('NFC', s.translate(LIG))
def bullets(page):
    return [d['rect'] for d in page.get_drawings() if 1.0 <= d['rect'].width <= 4.5 and 1.0 <= d['rect'].height <= 4.5 and abs(d['rect'].width - d['rect'].height) <= .8]
def linhas(page, rect, excl=()):
    ws = [w for w in page.get_text('words') if rect.x0 <= (w[0]+w[2])/2 <= rect.x1 and rect.y0 <= (w[1]+w[3])/2 <= rect.y1
          and not any(e.x0 <= (w[0]+w[2])/2 <= e.x1 and e.y0 <= (w[1]+w[3])/2 <= e.y1 for e in excl)]
    ws.sort(key=lambda w: ((w[1]+w[3])/2, w[0]))
    out = []
    for w in ws:
        cy = (w[1]+w[3])/2
        if out and abs(out[-1]['cy'] - cy) < 2.5:
            out[-1]['w'].append(w)
        else:
            out.append({'cy': cy, 'w': [w]})
    res = []
    for l in out:
        l['w'].sort(key=lambda w: w[0])
        res.append({'x0': l['w'][0][0], 'x1': l['w'][-1][2], 'y0': min(w[1] for w in l['w']), 'y1': max(w[3] for w in l['w']),
                    't': nfc(' '.join(w[4] for w in l['w']))})
    return res
def paragrafos(page, rect, excl=(), gap=2.0, marca='- '):
    bs = [b for b in bullets(page) if rect.contains(b)]
    ls = linhas(page, rect, excl)
    ps = []
    prev = None
    mx = max([l['x1'] for l in ls] or [0])
    for l in ls:
        bul = any(abs((b.y0+b.y1)/2 - (l['y0']+l['y1'])/2) < 3 and b.x1 < l['x0'] for b in bs)
        novo = prev is None or bul or (l['y0'] - prev['y1'] > gap) or (prev['x1'] < mx - 30 and re.search(r'[.:;]$', prev['t']))
        if novo:
            ps.append({'t': l['t'], 'b': bul})
        else:
            t = ps[-1]['t']
            ps[-1]['t'] = t + ('' if t.endswith('-') and not t.endswith(' -') else ' ') + l['t']
        prev = l
    return [(marca if p['b'] else '') + p['t'] for p in ps]
