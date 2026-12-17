#!/usr/bin/env python3
"""Grupo 7, lote 2026-12-17 — script auxiliar (não substitui o extrator) usado no R6-0803 (Nota Informativa 1/2025 -
SES/SVS/DIVEP/GIASS): lê as listas de códigos da CID-10 dos anexos em planilha (pp. 6 a 15, 17 e 18) caractere a
caractere (get_text("rawdict")), separa as duas colunas pela linha vertical da grade (x = 88 pt nas pp. 6-15 e 97 pt nas
pp. 17-18), agrupa as linhas visuais pela altura (±3 pt), junta numa linha da tabela a linha visual cuja coluna do código
está vazia (descrição em duas linhas) e marca em **negrito** os trechos em fonte negrita (na lista de alterações o negrito
indica código novo ou descrição alterada). Os espaços de preenchimento das células são reduzidos a um.
Uso: python3 g7_tabela_cid_r0803.py <pdf> <pag_ini> <pag_fim> <x_coluna>   (páginas contadas de 1)"""
import sys, re, unicodedata, pymupdf

def linhas(page, xcol, ytop):
    chars = []
    for b in page.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                bold = bool(s['flags'] & 16) or 'Bold' in s['font']
                for c in s['chars']:
                    x0, y0, x1, y1 = c['bbox']
                    if y0 < ytop: continue
                    chars.append(((y0 + y1) / 2, x0, c['c'], bold))
    chars.sort()
    rows = []
    for ch in chars:
        if rows and abs(rows[-1][0] - ch[0]) < 3:
            rows[-1][1].append(ch)
        else:
            rows.append([ch[0], [ch]])
    out = []
    for y, cs in rows:
        cs.sort(key=lambda c: c[1])
        cols = []
        for parte in ([c for c in cs if c[1] < xcol], [c for c in cs if c[1] >= xcol]):
            txt = ''; cur = None
            for _, _, c, b in parte:
                if c.strip() == '':
                    txt += ' '; continue
                if b != cur:
                    if cur: txt = txt.rstrip() + '** ' if txt.endswith(' ') else txt + '**'
                    if b: txt += '**'
                    cur = b
                txt += c
            if cur: txt += '**'
            txt = re.sub(r'\s+', ' ', txt).strip()
            txt = re.sub(r'\*\*\s*\*\*', ' ', txt)
            txt = re.sub(r'\*\*\s+', '** ', txt)
            txt = re.sub(r'(\S)\*\* (\S)', r'\1** \2', txt)
            txt = re.sub(r'\*\*(\s+)\*\*', ' ', txt)
            txt = re.sub(r'\s+', ' ', txt).strip()
            # negrito com espaço por dentro: "** abc**" -> " **abc**"
            txt = re.sub(r'\*\*\s+([^*]+?)\*\*', r' **\1**', txt).strip()
            txt = re.sub(r'\*\*([^*]+?)\s+\*\*', r'**\1** ', txt).strip()
            txt = re.sub(r'\s+', ' ', txt)
            cols.append(unicodedata.normalize('NFC', txt))
        out.append(cols)
    return out

if __name__ == '__main__':
    pdf, a, b, xcol = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    d = pymupdf.open(pdf)
    for pg in range(a - 1, b):
        print(f'<!-- pagina {pg+1} -->')
        for c1, c2 in linhas(d[pg], xcol, 0):
            print(f'{c1}\t{c2}')
