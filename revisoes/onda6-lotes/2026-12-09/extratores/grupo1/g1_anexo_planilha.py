#!/usr/bin/env python3
"""Rotina do grupo 1 (lote 2026-12-09) para o Anexo 1 da NT 3/2024 DUAEC (R6-0363, p. 55 a 67): planilha
paisagem impressa pelo wkhtmltopdf, com seis colunas fixas (grupo em texto girado; nº; nível de
encaminhamento; prioridade pela cor; descrição; descritivo mínimo). Lê as linhas de texto e os traços
horizontais de cada página, monta uma sequência contínua entre as páginas e separa:
- grupos pelos traços que cruzam a página inteira (x0 < 52 e x1 > 740, topo da faixa cinza "DOS MOTIVOS…");
- níveis (1, 2, 3…) pelos traços que começam na coluna do nº (x0 < 112);
- linhas da descrição pelos traços que começam na coluna da prioridade (x0 ≈ 212);
- a cor de cada linha (azul = condição; preto, vermelho, amarelo, verde = prioridade) pelo preenchimento.
Imprime um JSON com a estrutura, para montar o Markdown e revisar contra a imagem.
Uso: g1_anexo_planilha.py <pdf> <pag_ini> <pag_fim> <y_ini_primeira_pagina> > saida.json"""
import json, re, sys, unicodedata
import pymupdf

LIG = str.maketrans({'‬': '', '‭': '', '\r': ''})
def nfc(s):
    s = re.sub(r'\S+', lambda m: m.group() if re.search(r'[_&?]|://', m.group()) else
               re.sub(r'(?<=[a-záéíóúâêôãõç])=(?=[a-záéíóúâêôãõç])', 'ti', m.group()), s.translate(LIG))
    return unicodedata.normalize('NFC', s)

SP = 0.22
C1, C2, C3, C4, C5, C6, C7 = 49.7, 110, 161.5, 212.1, 300.9, 565.9, 741.9
def cor(f):
    if f is None: return None
    f = tuple(round(x, 2) for x in f)
    return {(0.79, 0.85, 0.97): 'azul', (0.0, 0.0, 0.0): 'preto', (1.0, 0.0, 0.0): 'vermelho',
            (1.0, 1.0, 0.0): 'amarelo', (0.2, 0.66, 0.33): 'verde', (0.6, 0.6, 0.6): 'cinza',
            (0.8, 0.8, 0.8): 'cinza-claro'}.get(f, str(f))

def main(pdf, a, b, y0):
    doc = pymupdf.open(pdf)
    itens, hs, fills = [], [], []
    for pn in range(a, b + 1):
        p = doc[pn - 1]; off = (pn - a) * 1000
        H = p.rect.height
        for dr in p.get_drawings():
            f = dr.get('fill')
            for it in dr['items']:
                if it[0] == 'l' and abs(it[1].y - it[2].y) < 1:
                    hs.append((it[1].y + off, min(it[1].x, it[2].x), max(it[1].x, it[2].x)))
                if it[0] == 're' and f and dr['type'] == 'f' and it[1].width > 20 and it[1].height > 2.5:
                    r = it[1]; fills.append((r.y0 + off, r.y1 + off, r.x0, r.x1, cor(f)))
        # caracteres da página, reunidos em linhas visuais pela linha de base e ordenados por x; a linha é
        # partida em trechos onde há vão de mais de 3 pt sobre uma divisa de coluna (o texto miúdo de algumas
        # observações atravessa as colunas e tem trechos gravados fora de ordem)
        chars = []
        for bl in p.get_text('rawdict')['blocks']:
            for l in bl.get('lines', []):
                rot = l['dir'] != (1.0, 0.0)
                for sp in l['spans']:
                    for ch in sp['chars']:
                        chars.append((rot, ch['origin'][1] if not rot else ch['origin'][0], ch['bbox'], ch['c'], sp['size'], 'Bold' in sp['font'], l['bbox'] if rot else None))
        rots = {}
        for c in chars:
            if c[0]:
                rots.setdefault(tuple(round(v, 1) for v in c[6]), []).append(c)
        for bb, cs in rots.items():
            cs.sort(key=lambda c: -c[2][1])
            t = nfc(''.join(c[3] for c in cs)).strip()
            if t and not (pn == a and bb[1] < y0):
                itens.append({'p': pn, 'y': bb[1] + off, 'y1': bb[3] + off, 'x0': bb[0], 'x1': bb[2], 't': re.sub(' +', ' ', t), 'rot': True, 'size': round(cs[0][4], 1), 'bold': cs[0][5]})
        hz = sorted([c for c in chars if not c[0]], key=lambda c: (round(c[1], 1), c[2][0]))
        linhas = []
        for c in hz:
            if linhas and abs(linhas[-1][0] - c[1]) <= 1.2:
                linhas[-1][1].append(c)
            else:
                linhas.append([c[1], [c]])
        DIV = [C2, C3, C4, C5, C6]
        for base, cs in linhas:
            cs.sort(key=lambda c: c[2][0])
            segs, cur = [], []
            for c in cs:
                if cur:
                    gap = c[2][0] - cur[-1][2][2]
                    if gap > 3 and any(cur[-1][2][2] - 1 <= dv <= c[2][0] + 1 for dv in DIV):
                        segs.append(cur); cur = []
                cur.append(c)
            if cur: segs.append(cur)
            for sg in segs:
                txt = ''
                for k, c in enumerate(sg):
                    if k and c[3] != ' ' and not txt.endswith(' ') and c[2][0] - sg[k - 1][2][2] > SP * c[4]:
                        txt += ' '
                    txt += c[3]
                t = re.sub(' +', ' ', nfc(txt)).strip()
                x0 = min(c[2][0] for c in sg); x1 = max(c[2][2] for c in sg)
                yy0 = min(c[2][1] for c in sg); yy1 = max(c[2][3] for c in sg)
                if not t or yy0 > H - 40: continue
                if pn == a and yy0 < y0: continue
                itens.append({'p': pn, 'y': yy0 + off, 'y1': yy1 + off, 'x0': x0, 'x1': x1, 't': t, 'rot': False,
                              'size': round(max(c[4] for c in sg), 1), 'bold': all(c[5] for c in sg if c[3].strip())})
    itens.sort(key=lambda i: (round(i['y']), i['x0']))
    def col(i):
        cx = (i['x0'] + i['x1']) / 2
        if i['rot']: return 1 if i['x0'] < C2 else (3 if i['x0'] < C4 else 4)
        if i['x0'] >= C6 - 1: return 6
        if i['x0'] < C2 - 1: return 0  # linha que atravessa a planilha (rodapé final)
        if i['x0'] < C3 - 1: return 2
        if i['x0'] < C4 - 1: return 3
        if i['x1'] <= C5 + 2: return 4
        if i['x0'] >= C5 - 1: return 5
        return 45  # atravessa prioridade e descrição
    for i in itens: i['c'] = col(i)
    def fill_at(x, y):
        best = None
        for f in fills:
            if f[0] - .5 <= y <= f[1] + .5 and f[2] - .5 <= x <= f[3] + .5:
                best = f[4]
        return best
    grp_b = sorted({round(h[0], 1) for h in hs if h[1] < 52 and h[2] > 740})
    lvl_b = sorted({round(h[0], 1) for h in hs if h[1] < 112 and h[2] > 560})
    row_b = sorted({round(h[0], 1) for h in hs if h[1] < 215 and h[2] > 560})
    for i in itens:
        ym = (i['y'] + i['y1']) / 2
        i['g'] = sum(1 for g in grp_b if g < ym)
        i['n'] = sum(1 for g in lvl_b if g < ym)
        i['r'] = sum(1 for g in row_b if g < ym)
        i['fill'] = fill_at((i['x0'] + i['x1']) / 2 if i['c'] != 45 else i['x0'] + 2, ym)
        if i['c'] in (5, 45):
            i['fill4'] = fill_at((C4 + C5) / 2, ym)
    json.dump(itens, sys.stdout, ensure_ascii=False, indent=0)

if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]))
