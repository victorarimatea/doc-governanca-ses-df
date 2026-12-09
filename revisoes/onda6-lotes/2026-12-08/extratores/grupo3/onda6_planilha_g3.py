#!/usr/bin/env python3
"""Lê as planilhas (Excel impresso pelo macOS) dos Anexos 3 a 5 da NT 11/2023 como tabela de linhas por faixa vertical.

Colunas fixas por anexo (limites x); linhas = faixas entre as bordas dos retângulos coloridos (prioridade e
cabeçalhos de consulta). Cada bloco de texto vai para a coluna do seu x central e para a faixa do seu y central.
Linhas que começam por "*" (marcador da planilha) viram itens separados por <br>.
"""
import re, sys, json, unicodedata
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl'})
COR = {(1.0, 0.0, 0.0): 'VERMELHA', (1.0, 1.0, 0.0): 'AMARELA', (0.57, 0.82, 0.31): 'VERDE', (0.25, 0.25, 0.25): 'EMERGÊNCIA',
       (0.85, 0.88, 0.95): 'CAB'}


def nfc(s):
    return unicodedata.normalize('NFC', s.translate(LIG).replace('​', ''))


def faixas(page, y0, y1, xprio):
    ys = {y0, y1}
    for dr in page.get_drawings():
        r = dr['rect']; f = dr.get('fill')
        if not f or r.width < 5 or r.height < 5:
            continue
        k = tuple(round(c, 2) for c in f)
        if k in COR and (r.x0 <= xprio[0] + 3 or k == (0.85, 0.88, 0.95)):
            for y in (r.y0, r.y1):
                if y0 < y < y1:
                    ys.add(round(y, 1))
    ys = sorted(ys)
    out = []
    for a in ys:
        if out and a - out[-1] < 2:
            continue
        out.append(a)
    return list(zip(out[:-1], out[1:]))


def junta(lines):
    itens = []
    for l in lines:
        l = re.sub(r'\s+', ' ', l).strip()
        if not l:
            continue
        if re.match(r'^(\*|[A-Z] ?-|N\d|E\d|Z\d|D\d|R\d|Q\d|\d{2}\.\d|[A-Z]\d{2})', l) or not itens:
            itens.append(l)
        else:
            itens[-1] = itens[-1] + ('' if itens[-1].endswith('-') and not itens[-1].endswith(' -') else ' ') + l
    return ' <br> '.join(i.replace('|', '\\|') for i in itens)


def ler(pdf, pg, y0, y1, cols, xprio, mesclar=True):
    d = pymupdf.open(pdf); p = d[pg - 1]
    bands = faixas(p, y0, y1, xprio)
    rows = [[[] for _ in cols] for _ in bands]
    jp = next(k for k, (a, z) in enumerate(cols) if a <= (xprio[0] + xprio[1]) / 2 < z)
    unidades = []
    for b in p.get_text('dict')['blocks']:
        if 'lines' not in b:
            continue
        bx0, by0, bx1, by1 = b['bbox']
        cx = (bx0 + bx1) / 2
        j = next((k for k, (a, z) in enumerate(cols) if a <= cx < z), None)
        if j is not None and j < jp:
            for l in b['lines']:
                t = ''.join(s_['text'] for s_ in l['spans'])
                if t.strip():
                    rot = abs(l['dir'][0]) < 0.5
                    unidades.append((l['bbox'], t + '\n', rot))
        else:
            t = '\n'.join(''.join(s_['text'] for s_ in l['spans']) for l in b['lines']) + '\n'
            unidades.append((b['bbox'], t, False))
    for (bx0, by0, bx1, by1), t, rot in unidades:
        cy = (by0 + by1) / 2; cx = (bx0 + bx1) / 2
        if not (y0 <= cy <= y1) or not t.strip():
            continue
        j = next((k for k, (a, z) in enumerate(cols) if a <= cx < z), None)
        i = next((k for k, (a, z) in enumerate(bands) if a <= cy < z), None)
        if j is None or i is None:
            print('FORA', round(bx0), round(by0), repr(t[:60]), file=sys.stderr)
            continue
        rows[i][j].append((by0, bx0, nfc(t), rot))
    # células mescladas das colunas à esquerda da prioridade: o texto vai para a primeira linha da seção
    # (seção = do cabeçalho de consulta, linha cujo critério começa por "- " ou "CONSULTA EM", até o próximo)
    jc = jp + 1
    def inicio(r):
        t = ' '.join(x[2] for x in sorted(r[jc])).lstrip()
        return t.startswith('- ') or t.startswith('CONSULTA EM') or t.startswith('-  ')
    secs = [i for i, r in enumerate(rows) if r[jc] and inicio(r)]
    if not secs or secs[0] != 0:
        secs = [0] + secs
    if mesclar:
        for a, z in zip(secs, secs[1:] + [len(rows)]):
            for j in range(jp):
                for i in range(a + 1, z):
                    rows[a][j] += rows[i][j]; rows[i][j] = []
    out = []
    for r in rows:
        cells = []
        for j, c in enumerate(r):
            c.sort(key=lambda x: (0, x[1], x[0]) if x[3] else (1, x[0], x[1]))
            cells.append(junta([ln for _, _, t, _ in c for ln in t.split('\n')]))
        # rótulo de prioridade gravado no mesmo bloco do primeiro critério
        for j in range(1, len(cells)):
            m = re.match(r'^(VERMELHA|AMARELA|VERDE|EMERGÊNCIA) <br> ', cells[j])
            if m and not cells[j - 1].strip():
                cells[j - 1] = m.group(1); cells[j] = cells[j][m.end():]
        cells = [re.sub(r'(^|<br> )\*', r'\1\\*', c) for c in cells]
        if any(cells):
            out.append(cells)
    return out


if __name__ == '__main__':
    cfg = json.loads(sys.argv[2])
    rows = ler(sys.argv[1], cfg['pg'], cfg['y0'], cfg['y1'], cfg['cols'], cfg['xprio'])
    for r in rows:
        print('| ' + ' | '.join(r) + ' |')
