#!/usr/bin/env python3
"""Rotina de revisão (grupo 9, lote 2026-12-05): monta em Markdown uma tabela de grade fixa
que atravessa várias páginas (escala BPRS-A do R6-0227), lendo a grade pelos traços (regra 11
do §WORD): colunas pelos traços verticais, linhas pelos horizontais, cada palavra na célula do
seu centro; células com notas 0-6 ficam com um número por linha (` <br> `) e a descrição
de cada nível começa em linha cujo primeiro trecho está em negrito.

Uso: g9_grade_bprs.py <pdf> <pag_ini> <pag_fim> <y_min_pag_ini> > saida.md
"""
import sys, re, pymupdf

def grade(p):
    V, H = [], []
    for dr in p.get_drawings():
        for it in dr['items']:
            if it[0] == 're':
                r = it[1]
                if r.width < 2.5 and r.height > 3: V.append((r.x0, r.y0, r.y1))
                elif r.height < 2.5 and r.width > 3: H.append((r.y0, r.x0, r.x1))
            elif it[0] == 'l':
                a, b = it[1], it[2]
                if abs(a.x - b.x) < 1: V.append((a.x, min(a.y, b.y), max(a.y, b.y)))
                elif abs(a.y - b.y) < 1: H.append((a.y, min(a.x, b.x), max(a.x, b.x)))
    return V, H

def linhas(words):
    words.sort(key=lambda w: (w[1], w[0])); out = []
    for w in words:
        if out and abs(out[-1][0] - w[1]) < 3: out[-1][1].append(w)
        else: out.append([w[1], [w]])
    return [sorted(l[1], key=lambda w: w[0]) for l in out]

def main():
    pdf, a, b, ymin = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    d = pymupdf.open(pdf)
    COLS = [83, 114, 213, 514]
    rows = []
    for pn in range(a - 1, b):
        p = d[pn]
        V, H = grade(p)
        ys = sorted({round(h[0]) for h in H if h[1] < 120 or h[2] > 500})
        ys = [y for y in ys if y >= (ymin if pn == a - 1 else 0)]
        # negrito por palavra
        bold = []
        for bl in p.get_text('dict')['blocks']:
            for ln in bl.get('lines', []):
                for s in ln['spans']:
                    if s['flags'] & 16 or 'Bold' in s['font']:
                        bold.append(pymupdf.Rect(s['bbox']))
        W = p.get_text('words')
        for y0, y1 in zip(ys, ys[1:]):
            if y1 - y0 < 4: continue
            # célula 1 e 2 unidas se não há traço vertical em x=114 nessa faixa
            div = any(abs(v[0] - 114) < 2.5 and v[1] < y0 + 5 and v[2] > y1 - 5 for v in V)
            cells = [[], [], []]
            for w in W:
                cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
                if not (y0 < cy < y1): continue
                for i in range(3):
                    if COLS[i] <= cx < COLS[i + 1]:
                        isb = any(r.contains(pymupdf.Point(cx, cy)) for r in bold)
                        cells[i].append((w[0], w[1], w[2], w[3], w[4], isb))
            rows.append((pn + 1, div, cells))
    for pg, div, cells in rows:
        out = []
        for i, c in enumerate(cells):
            ls = linhas(list(c))
            if i == 1 and all(re.fullmatch(r'\d', w[4]) for l in ls for w in l) and ls:
                out.append(' <br> '.join(' '.join(w[4] for w in l) for l in ls)); continue
            txts = []
            score = False
            for l in ls:
                t = ' '.join(w[4] for w in l)
                if score and txts and l[0][5]:
                    txts.append('<br>'); txts.append(t)
                elif txts and txts[-1].endswith('-') and txts[-1] != '<br>':
                    txts[-1] += t
                else:
                    txts.append(t)
            out.append(' '.join(txts).replace(' <br> ', ' <br> ').replace('|', '\\|'))
        if out[1] == 'Pergunta-guia' and not out[0]:
            out[0], out[1] = out[1], ''  # célula mesclada das colunas 1 e 2: texto na primeira
        if out[1].startswith('0 <br>'):
            out[2] = re.sub(r'(?<!<br>) (?=(Muito leve|Leve|Moderado|Moderadamente grave|Grave|Muito grave)\s*:)', ' <br> ', out[2])
        print('| ' + ' | '.join(out) + ' |')

main()
