#!/usr/bin/env python3
"""Extrai a tabela de planilha do Excel impressa pelo "Microsoft Print to PDF" (Anexo 4 da NT 5/2024
COAPS, R6-0557) para Markdown, pela grade desenhada (traços verticais = colunas; horizontais = linhas).

Script novo do grupo 1 do lote de 12/12/2026 (não é cópia ajustada de extrator do repositório):
cada palavra vai para a célula que contém o seu centro; a faixa acima da primeira linha horizontal
da grade (cabeçalho repetido em cada página e título na primeira) sai separada para conferência.
Uso: python3 onda6_grade_xlsx_g1.py <pdf> <saida.md>
"""
import sys, unicodedata, pymupdf

def grade(p):
    xs, ys = set(), set()
    for D in p.get_drawings():
        for it in D['items']:
            if it[0] == 're':
                r = it[1]
                if r.width < 1.5 and r.height > 3: xs.add(round((r.x0 + r.x1) / 2, 1))
                elif r.height < 1.5 and r.width > 3: ys.add(round((r.y0 + r.y1) / 2, 1))
    return sorted(xs), sorted(ys)

def main(pdf, out):
    d = pymupdf.open(pdf)
    linhas, topo = [], []
    for pn, p in enumerate(d):
        xs, ys = grade(p)
        cel = {}
        for w in p.get_text('words'):
            cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
            if cy < ys[0] or cx < xs[0] or cx > xs[-1] or cy > ys[-1]:
                topo.append((pn + 1, w)); continue
            i = max(k for k in range(len(ys) - 1) if ys[k] <= cy)
            j = max(k for k in range(len(xs) - 1) if xs[k] <= cx)
            cel.setdefault((i, j), []).append(w)
        for i in range(len(ys) - 1):
            row = []
            for j in range(len(xs) - 1):
                ws = sorted(cel.get((i, j), []), key=lambda w: (round(w[3]), w[0]))
                row.append(unicodedata.normalize('NFC', ' '.join(w[4] for w in ws)).replace('|', '\\|'))
            if any(row): linhas.append(row)
    with open(out, 'w', encoding='utf-8') as f:
        for r in linhas: f.write('| ' + ' | '.join(r) + ' |\n')
    with open(out + '.topo', 'w', encoding='utf-8') as f:
        for pn, w in topo: f.write(f'{pn}\t{w[0]:.0f}\t{w[3]:.0f}\t{w[4]}\n')
    print(f'linhas={len(linhas)} palavras_fora_da_grade={len(topo)}')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
