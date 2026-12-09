#!/usr/bin/env python3
"""Rotina de revisão do grupo 4 (lote 2026-12-08), não é extrator: refaz o quadro de
classificação de risco das notas do SEI (cor | critérios) a partir da grade do PDF.

Uso:
    python3 g4_tabela_risco.py <arquivo.pdf> [--pagina N ...]

Para cada tabela de duas colunas que `page.find_tables()` acha, lê as linhas de texto de cada
célula da segunda coluna (get_text("dict"), linhas visuais pela altura, ±2 pt) e as reúne em
parágrafos pelo espaço entre linhas (parágrafo novo quando o espaço passa de 3 pt). Imprime
o quadro em blocos (D1): a cor em negrito e cada parágrafo da célula como item "- ".
O `onda6_sei.py` lê esse quadro em linhas soltas e mistura as cores com os critérios.
"""
import re, sys, unicodedata
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl'})


def nfc(s):
    s = unicodedata.normalize('NFC', s.translate(LIG))
    return re.sub('ı([́])', 'í', s)


def linhas(page, rect):
    """Linhas visuais (y0, y1, texto) dentro do retângulo, com os trechos ordenados por x."""
    trechos = []
    for b in page.get_text('dict', clip=rect)['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if not s['text'].strip():
                    continue
                x0, y0, x1, y1 = s['bbox']
                cy = (y0 + y1) / 2
                if not (rect.y0 - 1 <= cy <= rect.y1 + 1 and rect.x0 - 1 <= (x0 + x1) / 2 <= rect.x1 + 1):
                    continue
                sup = s['size'] < 8 and s['text'].strip().isdigit()
                trechos.append([y0, y1, x0, s['text'], sup, s['size']])
    trechos.sort(key=lambda t: ((t[0] + t[1]) / 2, t[2]))
    out = []
    for t in trechos:
        cy = (t[0] + t[1]) / 2
        if out and (abs(cy - out[-1]['cy']) <= 2.5 or (t[4] and abs(cy - out[-1]['cy']) <= 5)):
            out[-1]['t'].append(t)
            if not t[4]:
                out[-1]['y0'] = min(out[-1]['y0'], t[0]); out[-1]['y1'] = max(out[-1]['y1'], t[1])
        else:
            out.append({'cy': cy, 'y0': t[0], 'y1': t[1], 't': [t]})
    res = []
    for o in out:
        o['t'].sort(key=lambda t: t[2])
        txt = ''
        for t in o['t']:
            s = t[3]
            if t[4]:
                s = s.strip().translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))
                txt = txt.rstrip() + s
            else:
                txt += s
        res.append((o['y0'], o['y1'], re.sub(r'\s+', ' ', nfc(txt)).strip()))
    return res


def paragrafos(ls, limiar=3.0):
    pars = []
    prev = None
    for y0, y1, t in ls:
        if prev is not None and y0 - prev <= limiar and pars:
            a = pars[-1]
            pars[-1] = a + ('' if a.endswith('-') and not a.endswith(' -') else ' ') + t
        else:
            pars.append(t)
        prev = y1
    return pars


def quadro(pdf, paginas=None):
    doc = pymupdf.open(pdf)
    blocos = []
    for i, page in enumerate(doc):
        if paginas and i + 1 not in paginas:
            continue
        for tb in page.find_tables().tables:
            if tb.col_count != 2:
                continue
            for row in tb.rows:
                c0, c1 = row.cells
                if not c0 or not c1:
                    continue
                cor = ' '.join(t for _, _, t in linhas(page, pymupdf.Rect(c0)))
                itens = paragrafos(linhas(page, pymupdf.Rect(c1)))
                blocos.append((i + 1, cor, itens))
    return blocos


def markdown(blocos):
    out = []
    for _, cor, itens in blocos:
        out.append(f'**{cor}**')
        out.append('')
        out.extend('- ' + it for it in itens)
        out.append('')
    return '\n'.join(out).rstrip() + '\n'


if __name__ == '__main__':
    pdf = sys.argv[1]
    pags = [int(a) for a in sys.argv[2:] if a.isdigit()]
    print(markdown(quadro(pdf, pags or None)))
