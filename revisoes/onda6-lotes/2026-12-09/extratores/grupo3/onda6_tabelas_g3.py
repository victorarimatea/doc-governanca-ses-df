# Rotina do grupo 3, lote noturno de 2026-12-09 da Onda 6 (cópia de /home/claude/onda6/g3/ferr.py): tabelas sem grade, células com grade e conferência palavra a palavra (importada pelas outras como 'ferr').
# Não altera ferramentas/onda6_sei.py; roda depois dele. Os scripts por obra (R6-NNNN.py) ficam em revisoes/onda6-lotes/2026-12-09/extratores/grupo3/obras/ se a coordenadora os guardar.
#!/usr/bin/env python3
"""Rotinas do grupo 3 (lote 2026-12-09): tabela sem grade pelas posições das palavras e conferência
palavra a palavra do .md final contra o PDF (mesma normalização do ferramentas/onda6_sei.py)."""
import re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})


def nfc(s):
    return unicodedata.normalize('NFC', re.sub('ı(?=[̀-ͯ])', 'i', s))


def palavras_regiao(page, y0, y1, x0=0, x1=10000):
    ws = [w for w in page.get_text('words') if w[1] >= y0 - 1 and w[3] <= y1 + 1 and w[0] >= x0 - 1 and w[2] <= x1 + 1]
    return ws


def linhas(ws, tol=2.5):
    ws = sorted(ws, key=lambda w: (w[1], w[0]))
    out = []
    for w in ws:
        for l in out:
            if abs(l['y0'] - w[1]) <= tol:
                l['w'].append(w); l['y1'] = max(l['y1'], w[3]); break
        else:
            out.append({'y0': w[1], 'y1': w[3], 'w': [w]})
    for l in out:
        l['w'].sort(key=lambda w: w[0])
        l['t'] = ' '.join(w[4] for w in l['w'])
    return sorted(out, key=lambda l: l['y0'])


def tabela(pdf, pno, y0, y1, cols, gap=4.0, sep=' ', x0=0, x1=10000, cabecalho=True):
    """cols: lista das bordas esquerdas das colunas (x). Devolve as linhas da tabela (lista de listas)."""
    doc = pymupdf.open(pdf)
    page = doc[pno]
    ws = palavras_regiao(page, y0, y1, x0, x1)
    bordas = list(cols) + [10000]
    porcol = [[] for _ in cols]
    for w in ws:
        cx = w[0] + 0.5
        for i in range(len(cols)):
            if bordas[i] - 1 <= cx < bordas[i + 1] - 1:
                porcol[i].append(w); break
    blocos = []  # (y0, y1, col, texto)
    for i, cw in enumerate(porcol):
        ls = linhas(cw)
        cur = None
        for l in ls:
            if cur and l['y0'] - cur['y1'] <= gap:
                cur['ls'].append(l); cur['y1'] = l['y1']
            else:
                cur = {'y0': l['y0'], 'y1': l['y1'], 'ls': [l], 'c': i}
                blocos.append(cur)
    # intervalos de linha da tabela: união de blocos que se sobrepõem
    ivs = []
    for b in sorted(blocos, key=lambda b: b['y0']):
        if ivs and b['y0'] < ivs[-1][1] - 0.5:
            ivs[-1][1] = max(ivs[-1][1], b['y1']); ivs[-1][2].append(b)
        else:
            ivs.append([b['y0'], b['y1'], [b]])
    rows = []
    for a, z, bs in ivs:
        row = [''] * len(cols)
        for b in sorted(bs, key=lambda b: b['y0']):
            txt = ''
            for l in b['ls']:
                txt = txt + l['t'] if (txt.endswith('-') and not txt.endswith(' -')) or not txt else txt + ' ' + l['t']
            row[b['c']] = (row[b['c']] + sep + txt).strip() if row[b['c']] else txt
        rows.append(row)
    return rows


def md_tabela(rows, cabecalho=None):
    rows = [[nfc(c.translate(LIG)).replace('|', '\\|') for c in r] for r in rows]
    if cabecalho is None:
        cabecalho, rows = rows[0], rows[1:]
    out = ['| ' + ' | '.join(cabecalho) + ' |', '|' + '---|' * len(cabecalho)]
    out += ['| ' + ' | '.join(r) + ' |' for r in rows]
    return '\n'.join(out)


def words(s):
    s = unicodedata.normalize('NFC', s).lower()
    return Counter(re.findall(r'\w+', s))


def plano(md):
    """Conteúdo Integral Transcrito sem marcação Markdown e sem o texto lido de imagem."""
    if '# Conteúdo Integral Transcrito' in md:
        md = md.split('# Conteúdo Integral Transcrito', 1)[1].split('\n# Controle de Integridade', 1)[0]
    md = re.sub(r'<!-- leitura-visual -->.*?<!-- /leitura-visual -->', ' ', md, flags=re.S)
    md = re.sub(r'^!\[.*$', ' ', md, flags=re.M)
    md = re.sub(r'^_Texto da figura:_.*$', ' ', md, flags=re.M)
    md = re.sub(r'^> \[.*$', ' ', md, flags=re.M)
    md = re.sub(r'<br>|<sub>|</sub>|<sup>|</sup>', ' ', md)
    md = re.sub(r'^\|?\s*-{3,}.*$', ' ', md, flags=re.M)
    md = re.sub(r'^#+ |^\s*- ', '', md, flags=re.M)
    md = md.replace('**', ' ').replace('|', ' ').replace('\\', ' ')
    return md


def conferir(pdf, md, removidos=(), menos_pdf=(), menos_md=(), trocas=None):
    doc = pymupdf.open(pdf)
    t = ' '.join(p.get_text() for p in doc)
    if trocas:
        for a, b in trocas:
            t = t.replace(a, b)
    a = words(nfc(t.translate(LIG))) - words(nfc(' '.join(removidos).translate(LIG)))
    for x in menos_pdf:
        a -= words(x)
    b = words(plano(md))
    for x in menos_md:
        b -= words(x)
    a, b = +a, +b
    return sum(a.values()), sum(b.values()), a - b, b - a


if __name__ == '__main__':
    pdf, mdf = sys.argv[1], sys.argv[2]
    rem = []
    if len(sys.argv) > 3:
        rem = open(sys.argv[3], encoding='utf-8').read().split('\n')
    n, m, f, s = conferir(pdf, open(mdf, encoding='utf-8').read(), rem)
    print(f'pdf={n} md={m} faltando={sum(f.values())} sobrando={sum(s.values())}')
    if f: print('faltando:', dict(f.most_common(40)))
    if s: print('sobrando:', dict(s.most_common(40)))


def tabela_multi(pdf, partes, cols, gap=3.0, continuar=None):
    """partes: [(pno, y0, y1), ...]. continuar: lista de bool por quebra de página (True = 1ª linha da página
    seguinte continua a última linha da anterior, célula a célula)."""
    rows = []
    for i, (pno, y0, y1) in enumerate(partes):
        r = tabela(pdf, pno, y0, y1, cols, gap=gap)
        if i > 0 and rows and r and (continuar is None or continuar[i - 1]):
            rows[-1] = [(a + ' ' + b).strip() for a, b in zip(rows[-1], r[0])]
            r = r[1:]
        rows += r
    return rows


def bullets_pag(page):
    out = []
    for d in page.get_drawings():
        rc = d['rect']
        if 1.0 <= rc.width <= 4.5 and 1.0 <= rc.height <= 4.5 and abs(rc.width - rc.height) <= 0.8:
            out.append(rc)
    return out


def celula(page, rect, bys=None, sep_item=' <br>', marcador='- '):
    """Texto de uma célula (retângulo): linhas pelas palavras; item novo em cada marcador desenhado à esquerda da linha."""
    if bys is None:
        bys = bullets_pag(page)
    ws = [w for w in page.get_text('words') if rect.x0 - 1 <= (w[0] + w[2]) / 2 <= rect.x1 + 1 and rect.y0 - 1 <= (w[1] + w[3]) / 2 <= rect.y1 + 1]
    ls = linhas(ws)
    itens = []
    for l in ls:
        x0 = l['w'][0][0]
        temb = any(rect.x0 - 1 <= b.x0 and b.x1 <= x0 + 1 and x0 - b.x1 < 40 and l['y0'] - 2 <= (b.y0 + b.y1) / 2 <= l['y1'] + 2 for b in bys)
        if temb or not itens:
            itens.append([temb, l['t']])
        else:
            t = itens[-1][1]
            itens[-1][1] = t + l['t'] if (t.endswith('-') and not t.endswith(' -')) else t + ' ' + l['t']
    partes = [(marcador if b else '') + re.sub(' {2,}', ' ', t) for b, t in itens]
    return sep_item.join(partes)


def grade(page, tab, **kw):
    bys = bullets_pag(page)
    rows = []
    for r in tab.rows:
        rows.append([celula(page, pymupdf.Rect(c), bys, **kw) if c else '' for c in r.cells])
    return rows


def celula_br(page, rect, folga=18):
    """Célula com uma entrada por linha (<br>), juntando a linha quebrada pela largura (linha anterior que chega
    perto da borda direita, ou linha seguinte que começa por minúscula ou parêntese)."""
    ws = [w for w in page.get_text('words') if rect.x0 - 1 <= (w[0] + w[2]) / 2 <= rect.x1 + 1 and rect.y0 - 1 <= (w[1] + w[3]) / 2 <= rect.y1 + 1]
    ls = linhas(ws)
    out = []
    for l in ls:
        x1 = l['w'][-1][2]
        t = l['t']
        if out and (re.match(r'[a-zà-ú(]', t) or (out[-1][1] > rect.x1 - folga and not re.search(r'[.;:]$', out[-1][0]) and not t.startswith('-'))):
            out[-1][0] += ('' if out[-1][0].endswith('-') and not out[-1][0].endswith(' -') else ' ') + t
            out[-1][1] = x1
        else:
            out.append([t, x1])
    return ' <br>'.join(re.sub(' {2,}', ' ', o[0]) for o in out)
