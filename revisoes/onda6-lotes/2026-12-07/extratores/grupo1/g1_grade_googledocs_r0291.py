#!/usr/bin/env python3
"""Rotina de revisão do grupo 1 (não é extrator): lê as tabelas do R6-0291 (Google Docs).
Usa a geometria das linhas de find_tables(); a coluna que o detector perde (borda direita não
desenhada) recebe o x da linha mais completa da tabela. Cada linha de texto vai para a célula
que contém o seu centro. Grava JSON: página -> tabelas -> linhas -> células -> [linhas de texto
{t, x0, x1, b(negrito)}]. Uso: grade0291.py <pdf> <saida.json>"""
import json, sys, unicodedata
import pymupdf


def main():
    d = pymupdf.open(sys.argv[1])
    res = {}
    for pn, p in enumerate(d):
        lines = []
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                sp = [s for s in l['spans'] if s['text'].strip()]
                if not sp:
                    continue
                t = ''.join(s['text'] for s in l['spans'])
                bold = ('Bold' in sp[0]['font'] or bool(sp[0]['flags'] & 16))
                x0, y0, x1, y1 = l['bbox']
                lines.append({'t': unicodedata.normalize('NFC', t), 'x0': x0, 'x1': x1, 'y0': y0, 'y1': y1,
                              'cx': (x0 + x1) / 2, 'cy': (y0 + y1) / 2, 'b': bold})
        usadas = set()
        tabs = []
        for tb in p.find_tables().tables:
            full = max(tb.rows, key=lambda r: sum(1 for c in r.cells if c))
            cols = [(c[0], c[2]) if c else None for c in full.cells]
            T = []
            for r in tb.rows:
                hs = sorted(((c[3] - c[1]), c[1], c[3]) for c in r.cells if c)
                y0, y1 = hs[0][1], hs[0][2]  # faixa da célula mais baixa (a mesclada na vertical é mais alta)
                row = []
                for k, c in enumerate(r.cells):
                    if c:
                        x0, x1 = c[0], c[2]
                        cy0, cy1 = c[1], c[3]
                    elif cols[k]:
                        x0, x1 = cols[k]
                        cy0, cy1 = y0, y1
                    else:
                        row.append(None); continue
                    cel = []
                    for i, ln in enumerate(lines):
                        if x0 <= ln['cx'] <= x1 and cy0 <= ln['cy'] <= cy1 and i not in usadas:
                            cel.append(ln); usadas.add(i)
                    cel.sort(key=lambda l: (round(l['y0']), l['x0']))
                    row.append([{k2: l[k2] for k2 in ('t', 'x0', 'x1', 'y0', 'b')} for l in cel] if c or cel else [])
                T.append(row)
            tabs.append({'bbox': list(tb.bbox), 'rows': T})
        fora = [{k2: l[k2] for k2 in ('t', 'x0', 'x1', 'y0', 'b')} for i, l in enumerate(lines) if i not in usadas]
        res[pn + 1] = {'tabelas': tabs, 'fora': fora}
    json.dump(res, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)


main()
