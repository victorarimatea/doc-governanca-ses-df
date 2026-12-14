"""Extrai linhas de PDFs do CFM caractere a caractere (rawdict), com marcação de riscado
(traço preto fino no meio da letra) — §HTML item 10 da skill v1.20. Uso: cfm_linhas.py arquivo.pdf"""
import sys, json, unicodedata, pymupdf

def tracos(page):
    out = []
    for d in page.get_drawings():
        cor = d.get('fill') or d.get('color')
        if cor and not (max(cor) < 0.35):      # só traços escuros (o sublinhado de link é azul)
            continue
        for it in d['items']:
            if it[0] == 're' and it[1].height < 2.2 and it[1].width > 2:
                r = it[1]; out.append((r.x0, r.x1, (r.y0 + r.y1) / 2))
            elif it[0] == 'l' and abs(it[1].y - it[2].y) < 1 and abs(it[1].x - it[2].x) > 2:
                out.append((min(it[1].x, it[2].x), max(it[1].x, it[2].x), (it[1].y + it[2].y) / 2))
            elif it[0] == 'qu':
                q = it[1].rect
                if q.height < 2.2 and q.width > 2: out.append((q.x0, q.x1, (q.y0 + q.y1) / 2))
    return out

def riscado(b, segs):
    x0, y0, x1, y1 = b; h = y1 - y0; cx = (x0 + x1) / 2
    return any(a - .5 <= cx <= c + .5 and y0 + .30 * h <= y <= y0 + .78 * h for a, c, y in segs)

def linhas(path):
    doc = pymupdf.open(path)
    res = []
    for pn, page in enumerate(doc, 1):
        segs = tracos(page)
        raw = page.get_text('rawdict', flags=pymupdf.TEXT_PRESERVE_WHITESPACE)
        L = []
        for bl in raw['blocks']:
            for ln in bl.get('lines', []):
                chars = []
                for sp in ln['spans']:
                    for c in sp['chars']:
                        chars.append((c['c'], c['bbox'], sp['size'], 'Bold' in sp['font'] or sp['flags'] & 16))
                if not chars: continue
                txt = ''.join(c[0] for c in chars)
                if not txt.strip(): continue
                # monta trechos com ~~ por riscado
                out = []; cur = None
                for ch, b, sz, bold in chars:
                    s = riscado(b, segs) and ch.strip() != ''
                    if ch.strip() == '' and cur is not None: s = cur  # espaço herda o estado
                    if s != cur:
                        out.append('~~' if (cur is not None and cur) or s else '')
                        cur = s
                    out.append(ch)
                if cur: out.append('~~')
                t = ''.join(out)
                t = t.replace('~~~~', '')
                bb = ln['bbox']
                L.append({'p': pn, 'x0': round(bb[0], 1), 'y0': round(bb[1], 1), 'x1': round(bb[2], 1), 'y1': round(bb[3], 1),
                          'size': round(chars[0][2], 1), 'bold': bool(chars[0][3]), 't': unicodedata.normalize('NFC', t)})
        # junta trechos da mesma linha visual (mesma base, ±2 pt)
        L.sort(key=lambda r: (round(r['y1']), r['x0']))
        M = []
        for r in L:
            if M and abs(M[-1]['y1'] - r['y1']) < 2.0 and r['x0'] >= M[-1]['x1'] - 1:
                gap = r['x0'] - M[-1]['x1']
                M[-1]['t'] = M[-1]['t'].rstrip() + (' ' if gap > 1.5 else '') + r['t'].lstrip()
                M[-1]['x1'] = r['x1']
            else:
                M.append(dict(r))
        res.extend(M)
    return res

if __name__ == '__main__':
    for r in linhas(sys.argv[1]):
        print(json.dumps(r, ensure_ascii=False))
