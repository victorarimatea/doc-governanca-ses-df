#!/usr/bin/env python3
"""Rotina do grupo 5 (lote 2026-12-09) para as tabelas da NT 17/2020 GESCIR (R6-0524), documento do SEI impresso
pelo Chrome. Não é cópia do onda6_sei.py: monta só as tabelas (e as linhas de texto entre elas) das páginas indicadas;
o texto corrido do resto do documento vem do extrator do repositório.

Uso: python3 g5_tabelas_r0524.py <pdf> <saida.md> <pág. inicial> <pág. final>

Grade pelos traços (regra 11 do §WORD da skill), porque find_tables() perde a última linha de cada página
(sem traço de baixo) e as células de CID mescladas:
- traços finos (retângulos com largura ou altura < 2,5 pt e linhas) de cada página; regiões de tabela = grupos de
  traços verticais que se sobrepõem na altura; colunas = posições x dos verticais (tolerância 2,5 pt);
- faixas de linha = traços horizontais que cruzam a coluna do código; a faixa de cima e a de baixo vão até o fim dos
  verticais (linha partida pela quebra de página);
- célula = palavras de get_text('words') com o centro dentro da coluna e da faixa; linhas da célula pela altura;
  linha terminada em "-" colado junta sem espaço (hífen real do navegador), em " -" junta com espaço;
- coluna CID (tabelas de 6 colunas): células pelos horizontais que cruzam a própria coluna; cada uma vai para a
  linha cuja faixa contém o topo dela; célula no alto da página sem traço de cima continua a CID do registro anterior;
- cabeçalho de dois níveis vira "PROCEDIMENTO: CÓDIGO SIGTAP | DESCRIÇÃO | COMPLEXIDADE | PORTE [| PRIORIDADE | CID]";
- tabela no alto da página sem cabeçalho continua a anterior; linha com a célula do código vazia continua o registro
  anterior (texto acrescentado célula a célula);
- linhas de texto fora das regiões (nome do hospital, títulos) saem como parágrafo, na posição vertical.
"""
import sys, unicodedata
import pymupdf

def nfc(s): return unicodedata.normalize('NFC', s)

def juntar(ws):
    lines = []
    for w in sorted(ws, key=lambda w: ((w[1] + w[3]) / 2, w[0])):
        cy = (w[1] + w[3]) / 2
        if lines and abs(lines[-1][0] - cy) < 3: lines[-1][1].append(w)
        else: lines.append([cy, [w]])
    out = ''
    for _, ln in lines:
        t = ' '.join(w[4] for w in sorted(ln, key=lambda w: w[0]))
        if not out: out = t
        elif out.endswith(' -') or not out.endswith('-'): out += ' ' + t
        else: out += t
    return nfc(out)

def clusters(vals, tol=2.5):
    out = []
    for v in sorted(vals):
        if out and v - out[-1][-1] <= tol: out[-1].append(v)
        else: out.append([v])
    return [sum(c) / len(c) for c in out]

def segmentos(pg):
    H, V = [], []
    for dr in pg.get_drawings():
        for it in dr['items']:
            if it[0] == 're':
                r = it[1]
                if r.height < 2.5 and r.width > 3: H.append((r.x0, r.x1, (r.y0 + r.y1) / 2))
                elif r.width < 2.5 and r.height > 3: V.append(((r.x0 + r.x1) / 2, r.y0, r.y1))
            elif it[0] == 'l':
                p, q = it[1], it[2]
                if abs(p.y - q.y) < 1 and abs(p.x - q.x) > 3: H.append((min(p.x, q.x), max(p.x, q.x), (p.y + q.y) / 2))
                elif abs(p.x - q.x) < 1 and abs(p.y - q.y) > 3: V.append(((p.x + q.x) / 2, min(p.y, q.y), max(p.y, q.y)))
    return H, V

def regioes(V):
    grupos = []
    for v in sorted(V, key=lambda v: v[1]):
        for g in grupos:
            if v[1] <= g['y1'] + 1.5 and v[2] >= g['y0'] - 1.5:
                g['v'].append(v); g['y0'] = min(g['y0'], v[1]); g['y1'] = max(g['y1'], v[2]); break
        else:
            grupos.append({'v': [v], 'y0': v[1], 'y1': v[2]})
    return [g for g in grupos if len(clusters([v[0] for v in g['v']])) >= 3]

def bandas(H, xa, xb, y0, y1):
    xc = (xa + xb) / 2
    ys = [h[2] for h in H if h[0] - 1 <= xc <= h[1] + 1 and y0 - 2 <= h[2] <= y1 + 2]
    ys = clusters(ys, 1.5)
    if not ys or ys[0] - y0 > 2: ys = [y0] + ys
    if y1 - ys[-1] > 2: ys = ys + [y1]
    return [(a, b, i == 0 and abs(a - y0) <= 2 and not any(abs(h - y0) <= 2 for h in clusters([h[2] for h in H if h[0] - 1 <= xc <= h[1] + 1], 1.5)))
            for i, (a, b) in enumerate(zip(ys, ys[1:])) if b - a > 2]

def main(pdf, saida, paginas):
    d = pymupdf.open(pdf)
    md, cur, ncols = [], None, None
    def fecha():
        nonlocal cur
        if cur:
            md.append('\n'.join(r if isinstance(r, str) else '| ' + ' | '.join(c.replace('|', '\\|') for c in r) + ' |' for r in cur))
        cur = None
    for pn in paginas:
        pg = d[pn - 1]; Hp = pg.rect.height
        words = [w for w in pg.get_text('words') if w[1] > 27 and w[1] < Hp - 28]
        H, V = segmentos(pg)
        V = [v for v in V if v[1] > 25 and v[2] < Hp - 25]
        regs = regioes(V)
        usadas = set(); itens = []
        for g in regs:
            xs = clusters([v[0] for v in g['v']])
            y0, y1 = g['y0'], g['y1']
            inreg = [w for w in words if xs[0] <= (w[0] + w[2]) / 2 <= xs[-1] and y0 <= (w[1] + w[3]) / 2 <= y1]
            usadas.update(id(w) for w in inreg)
            nc = len(xs) - 1
            rowb = bandas(H, xs[0], xs[1], y0, y1)
            rows = []
            for a, b, _ in rowb:
                cells = []
                for j in range(nc if nc < 6 else 5):
                    cells.append(juntar([w for w in inreg if xs[j] <= (w[0] + w[2]) / 2 <= xs[j + 1] and a <= (w[1] + w[3]) / 2 <= b]))
                rows.append([a, b, cells])
            cids = []
            if nc == 6:
                for a, b, semtopo in bandas(H, xs[5], xs[6], y0, y1):
                    t = juntar([w for w in inreg if xs[5] <= (w[0] + w[2]) / 2 <= xs[6] and a <= (w[1] + w[3]) / 2 <= b])
                    cids.append((a, b, semtopo, t))
            itens.append((y0, 'tab', (nc, rows, cids)))
        linhas = []
        for w in words:
            if id(w) in usadas: continue
            cy = (w[1] + w[3]) / 2
            if linhas and abs(linhas[-1][0] - cy) < 3: linhas[-1][1].append(w)
            else: linhas.append([cy, [w]])
        for cy, ln in linhas:
            itens.append((cy, 'txt', nfc(' '.join(w[4] for w in sorted(ln, key=lambda w: w[0])))))
        itens.sort(key=lambda x: x[0])
        for y, kind, obj in itens:
            if kind == 'txt':
                fecha(); md.append(obj); continue
            nc, rows, cids = obj
            k = 0
            if rows and rows[0][2][0] == 'PROCEDIMENTO':
                fecha(); ncols = nc
                head = ['PROCEDIMENTO: CÓDIGO SIGTAP', 'DESCRIÇÃO', 'COMPLEXIDADE', 'PORTE'] + (['PRIORIDADE', 'CID'] if nc == 6 else [])
                cur = [head, '|' + '---|' * nc]
                k = 2
            elif cur is None:
                print(f'aviso: tabela sem cabeçalho e sem tabela aberta na p. {pn}', file=sys.stderr)
                ncols = nc; cur = [[''] * nc, '|' + '---|' * nc]
            base = len(cur)
            novos = []   # índices em cur dos registros desta região, com a faixa
            for a, b, cells in rows[k:]:
                cells = cells + [''] * (ncols - len(cells))
                if all(not c for c in cells[:5]):
                    novos.append((a, b, None)); continue
                if not cells[0] and len(cur) > 2:
                    cur[-1] = [(p + ' ' + c).strip() if c else p for p, c in zip(cur[-1], cells)]
                    novos.append((a, b, len(cur) - 1))
                else:
                    cur.append(cells); novos.append((a, b, len(cur) - 1))
            for a, b, semtopo, t in cids:
                if not t or t == 'CID': continue
                alvo = next((idx for ra, rb, idx in novos if ra - 1 <= a + 2 <= rb + 1 and idx is not None), None)
                if semtopo or alvo is None:
                    alvo = next((idx for ra, rb, idx in novos if idx is not None), len(cur) - 1)
                    if semtopo and novos and novos[0][2] is not None and novos[0][2] >= base:
                        alvo = base - 1 if base - 1 >= 2 else novos[0][2]
                cur[alvo][5] = (cur[alvo][5] + ' ' + t).strip()
    fecha()
    open(saida, 'w').write('\n\n'.join(md) + '\n')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], range(int(sys.argv[3]), int(sys.argv[4]) + 1))
