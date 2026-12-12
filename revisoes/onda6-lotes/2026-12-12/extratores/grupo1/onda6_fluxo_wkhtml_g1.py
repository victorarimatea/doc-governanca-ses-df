"""Script auxiliar do grupo 1 do lote de 12/12/2026 (não é cópia ajustada de extrator do repositório):
fluxo de texto de PDF do SEI exportado pelo wkhtmltopdf com recuo de primeira linha, parágrafo pelo
espaço entre linhas (> 6 pt) e chamadas de nota sobrescritas como ¹ ² ³. Usado na obra R6-0573."""
"""Fluxo de texto de PDF do SEI exportado pelo wkhtmltopdf: linhas pela linha de base, sobrescritos
(fonte menor e base elevada) como ¹²³, parágrafo novo pelo espaço entre linhas."""
import pymupdf, re, unicodedata
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def spans(page, excl=()):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if not s['text'].strip() and not s['text']: continue
                x0, y0, x1, y1 = s['bbox']
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                if any(e.contains(pymupdf.Point(cx, cy)) for e in excl): continue
                out.append(dict(t=s['text'], size=s['size'], oy=s['origin'][1], x0=x0, x1=x1, y0=y0, y1=y1,
                                bold='Bold' in s['font']))
    return out
def linhas(page, excl=(), corpo=12.3):
    ss = [s for s in spans(page, excl)]
    main = sorted([s for s in ss if s['size'] >= corpo - .5], key=lambda s: (s['oy'], s['x0']))
    ls = []
    for s in main:
        if ls and abs(ls[-1]['oy'] - s['oy']) < 2: ls[-1]['s'].append(s)
        else: ls.append({'oy': s['oy'], 's': [s]})
    for s in ss:
        if s['size'] < corpo - .5:
            # sobrescrito: liga à linha cuja base está 3 a 7 pt abaixo
            cand = [l for l in ls if 2.5 < l['oy'] - s['oy'] < 8]
            if cand and re.fullmatch(r'\s*\d+\s*', s['t']):
                s = dict(s, t=s['t'].strip().translate(SUP), sup=True)
                cand[0]['s'].append(s)
            else:
                ls.append({'oy': s['oy'], 's': [s]})
    ls.sort(key=lambda l: l['oy'])
    res = []
    for l in ls:
        l['s'].sort(key=lambda s: s['x0'])
        t = ''; px = None
        for s in l['s']:
            if s.get('sup'): t = t.rstrip() + s['t']
            else:
                if px is not None and s['x0'] - px > 1.5 and t and not t.endswith(' ') and not s['t'].startswith(' '): t += ' '
                t += s['t']
            px = s['x1']
        t = re.sub(r'\s+', ' ', t).strip()
        if not t: continue
        res.append(dict(t=unicodedata.normalize('NFC', t), x0=min(s['x0'] for s in l['s']), x1=max(s['x1'] for s in l['s']),
                        y0=min(s['y0'] for s in l['s'] if not s.get('sup')) if any(not s.get('sup') for s in l['s']) else l['oy'] - 9,
                        y1=max(s['y1'] for s in l['s']), bold=all(s['bold'] for s in l['s'] if s['t'].strip())))
    return res
def paragrafos(page, excl=(), gap=6, corpo=12.3):
    ps = []; prev = None
    for l in linhas(page, excl, corpo):
        if prev is None or l['y0'] - prev['y1'] > gap:
            ps.append(dict(t=l['t'], bold=l['bold'], x0=l['x0'], y0=l['y0']))
        else:
            t = ps[-1]['t']
            ps[-1]['t'] = t + ('' if (t.endswith('-') and not t.endswith(' -')) else ' ') + l['t']
            ps[-1]['bold'] = ps[-1]['bold'] and l['bold']
        prev = l
    return ps
