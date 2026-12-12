#!/usr/bin/env python3
"""Extrator do Guia orientativo para prescrição de MIPs na APS (R6-0559), PDF do InDesign (grupo 6, lote 2026-12-12).

Script novo (não é cópia de extrator do repositório), feito para o layout deste guia depois do diagnóstico do
grupo 2 no mesmo lote (hífens condicionais, letras deslocadas nas células, esquemas sem tabela detectada,
títulos). Regras:
- texto lido caractere a caractere (rawdict) na ordem do conteúdo do PDF dentro de cada linha, e não pela
  posição x: o InDesign grava o espaço com largura que faz o PyMuPDF ordenar mal ("casos eja", "p or via oral",
  "D ose máxima"); na ordem do conteúdo a palavra sai inteira ("caso seja");
- hífen condicional U+00AD (hifenização do InDesign): retirado, e as duas partes da palavra juntadas; hífen
  comum no fim da linha é hífen real e a barra no fim da linha continua a expressão ("mL/" + "minuto"): junta
  sem espaço e mantém;
- linhas visuais: linhas do PDF na mesma base (±2,5 pt), ordenadas por x;
- tabelas pela grade de traços escuros (segmentos 'l' com cor de componentes < 0,3; os traços laranja e azul
  são decoração da página; traço horizontal fora da altura dos verticais é sublinhado de texto e não conta); colunas pelos traços verticais, linhas pelos horizontais; células mescladas quando
  falta o traço entre elas; cada caractere vai para a célula que contém o seu centro; célula mesclada fica vazia
  nas linhas seguintes; dentro da célula, espaço entre bases maior que 1,6 vez o corpo também vira " <br> "
  (parágrafos separados na mesma célula), assim como a linha que volta para a esquerda do texto do marcador
  depois de pontuação final ("OBS.:" depois de um item); linha de grade em que todas as células são continuação ou estão vazias (espaço entre
  duas tabelas vizinhas) sai; dentro da célula, linha que
  começa por marcador vira " <br> • ";
- duas tabelas de duas colunas empilhadas com a divisa em x diferente (grade de três colunas em que nenhuma
  linha tem mais de duas células preenchidas) voltam a duas colunas;
- tabela que é o último elemento de uma página e continua como primeiro elemento da seguinte, com o mesmo
  número de colunas, vira uma só (sem repetir cabeçalho);
- títulos: nome do medicamento (corpo 30 pt) -> "###"; seção numerada em maiúsculas ("1. CÓDIGO SES…") ->
  "####"; "3.1. Protocolo SES" e "3.1. Protocolos SES" -> "#####"; APRESENTAÇÃO, SUMÁRIO e REFERÊNCIAS BIBLIOGRÁFICAS -> "###";
- parágrafo novo: título, marcador (inclusive item numerado "1. Texto"), espaço entre bases maior que 1,3 vez o espaço típico da página para o mesmo corpo, ou recuo de primeira linha
  (x acima da margem da linha anterior + 8 pt) depois de linha terminada em pontuação final, salvo a linha
  alinhada ao texto do item de lista em curso (continuação do item); linha que começa
  por minúscula continua o parágrafo; na troca de página, a primeira linha continua o último parágrafo da
  página anterior quando este termina em hífen condicional, ou não termina em pontuação final e a linha começa
  por minúscula (e não é título nem marcador);
- lista: o nível do item sai do recuo do marcador em relação ao item anterior da mesma lista ("- ", "  - ");
- chamada de nota sobrescrita (corpo < 8 pt e só algarismos) vira ¹ ² ³ colada;
- número da página (Arial-Bold 20 pt no pé) e a linha da capa em fonte sem Unicode (AcuminVariableConcept com
  caracteres de controle) saem do corpo e vão para <saida>.removidos.

Uso: python3 g6_guia_mip.py <pdf> <saida.md>
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

MARCA_QUEBRA = False  # regra testada e desligada (falsos positivos: "SES.", "Sistêmica", "Reiter")
QUEBRAS = []
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
BUL = '•●▪'
FINAL = '.:;!?'


def nfc(s):
    s = unicodedata.normalize('NFC', s)
    return re.sub('ı([̀-ͯ])', lambda m: unicodedata.normalize('NFC', 'i' + m.group(1)), s)


def dark(c):
    return c is not None and max(c) < 0.3


def grid(page):
    H, V = [], []
    for dr in page.get_drawings():
        if dr['type'] != 's' or not dark(dr.get('color')):
            continue
        for it in dr['items']:
            if it[0] == 'l':
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1.2 and abs(a.x - b.x) > 3:
                    H.append((min(a.x, b.x), max(a.x, b.x), (a.y + b.y) / 2))
                elif abs(a.x - b.x) < 1.2 and abs(a.y - b.y) > 3:
                    V.append(((a.x + b.x) / 2, min(a.y, b.y), max(a.y, b.y)))
    if len(H) + len(V) < 6 or not V:
        return None
    # traço horizontal fora da altura dos traços verticais é sublinhado de texto ("Uso tópico"), não grade
    vy0, vy1 = min(v[1] for v in V), max(v[2] for v in V)
    H = [h for h in H if vy0 - 3 <= h[2] <= vy1 + 3]

    def clus(vals, tol=2.5):
        out = []
        for v in sorted(vals):
            if out and v - out[-1][-1] <= tol:
                out[-1].append(v)
            else:
                out.append([v])
        return [sum(c) / len(c) for c in out]
    ys = clus([h[2] for h in H])
    xs = clus([v[0] for v in V])
    if len(ys) < 2 or len(xs) < 2:
        return None
    R, C = len(ys) - 1, len(xs) - 1

    def hseg(y, xm):
        return any(abs(h[2] - y) <= 2.5 and h[0] - 2 <= xm <= h[1] + 2 for h in H)

    def vseg(x, ym):
        return any(abs(v[0] - x) <= 2.5 and v[1] - 2 <= ym <= v[2] + 2 for v in V)
    par = {(r, c): (r, c) for r in range(R) for c in range(C)}

    def f(k):
        while par[k] != k:
            par[k] = par[par[k]]; k = par[k]
        return k

    def u(a, b):
        ra, rb = f(a), f(b)
        if ra != rb:
            par[max(ra, rb)] = min(ra, rb)
    for r in range(R):
        ym = (ys[r] + ys[r + 1]) / 2
        for c in range(C - 1):
            if not vseg(xs[c + 1], ym):
                u((r, c), (r, c + 1))
    for c in range(C):
        xm = (xs[c] + xs[c + 1]) / 2
        for r in range(R - 1):
            if not hseg(ys[r + 1], xm):
                u((r, c), (r + 1, c))
    return dict(xs=xs, ys=ys, R=R, C=C, owner={k: f(k) for k in par},
                bbox=pymupdf.Rect(xs[0], ys[0], xs[-1], ys[-1]))


def raw_lines(page):
    """Linhas do PDF: lista de dicts com chars (na ordem do conteúdo), base, x0, tamanho, negrito."""
    out = []
    for b in page.get_text('rawdict', flags=pymupdf.TEXTFLAGS_TEXT & ~pymupdf.TEXT_MEDIABOX_CLIP)['blocks']:
        for l in b.get('lines', []):
            chars = []
            for s in l['spans']:
                sup = s['size'] < 8
                for ch in s['chars']:
                    chars.append(dict(c=ch['c'], bbox=ch['bbox'], size=s['size'], font=s['font'], sup=sup,
                                      oy=ch['origin'][1]))
            if not chars:
                continue
            out.append(chars)
    return out


def chars_text(chars):
    t = ''
    base = max((c['oy'] for c in chars if not c['sup']), default=None)
    for c in chars:
        ch = c['c']
        if c['sup'] and ch.isdigit() and base is not None and c['oy'] < base - 1:
            ch = ch.translate(SUP)
        t += ch
    t = t.replace('\t', ' ').replace('', '•').replace('\xa0', ' ')
    return t


def vlines(lines):
    """agrupa linhas do PDF na mesma base em linhas visuais"""
    items = []
    for chars in lines:
        nonsup = [c for c in chars if not c['sup']] or chars
        base = Counter(round(c['oy'], 1) for c in nonsup).most_common(1)[0][0]
        x0 = min(c['bbox'][0] for c in chars)
        items.append((base, x0, chars))
    items.sort(key=lambda t: (t[0], t[1]))
    groups = []
    for base, x0, chars in items:
        if groups and abs(groups[-1]['base'] - base) <= 2.5:
            groups[-1]['parts'].append((x0, chars))
        else:
            groups.append(dict(base=base, parts=[(x0, chars)]))
    out = []
    for g in groups:
        g['parts'].sort(key=lambda t: t[0])
        allc = [c for _, ch in g['parts'] for c in ch]
        txt = ' '.join(chars_text(ch) for _, ch in g['parts'])
        txt = re.sub(r' {2,}', ' ', txt)
        size = Counter(round(c['size']) for c in allc if c['c'].strip()).most_common(1)
        size = size[0][0] if size else 0
        bold = sum(1 for c in allc if 'Bold' in c['font'] and c['c'].strip()) > 0.6 * max(1, sum(1 for c in allc if c['c'].strip()))
        x0 = min(c['bbox'][0] for c in allc if c['c'].strip()) if any(c['c'].strip() for c in allc) else g['parts'][0][0]
        x1 = max(c['bbox'][2] for c in allc)
        vis = [c for c in allc if c['c'].strip() and c['c'] not in BUL]
        tx0 = min(c['bbox'][0] for c in vis) if vis else 0
        fonts = Counter(c['font'] for c in allc).most_common(1)[0][0]
        out.append(dict(base=g['base'], x0=x0, tx0=tx0, x1=x1, text=txt, size=size, bold=bold, font=fonts,
                        y0=min(c['bbox'][1] for c in allc)))
    return out


def join(a, b):
    a = a.rstrip(' ')
    if a.endswith('\xad'):
        return a[:-1] + b.lstrip()
    if re.search(r'\S/$', a):          # barra no fim da linha ("mL/" + "minuto"): junta sem espaço
        return a + b.lstrip()
    if re.search(r'\w-$', a):           # hífen real no fim da linha (palavra composta): junta sem espaço
        return a + b.lstrip()
    return a + ' ' + b.lstrip()


def cell_text(vls):
    t = ''
    pb = px = None
    for v in vls:
        s = v['text'].strip()
        if not s:
            continue
        gap = v['base'] - pb if pb is not None else 0
        recuo = px is not None and v['x0'] < px - 8 and t.rstrip()[-1:] in FINAL
        pb = v['base']
        if s[0] in BUL:
            px = v['tx0']
        if not t:
            t = s
        elif s[0] in BUL or gap > 1.6 * v['size'] or recuo or (MARCA_QUEBRA and s[:1].isupper() and t.rstrip()[-1:].isalnum()):
            if MARCA_QUEBRA and s[:1].isupper() and t.rstrip()[-1:].isalnum():
                QUEBRAS.append((t[-40:], s[:40]))
            t = t.rstrip().rstrip('\xad') + ' <br> ' + s
        else:
            t = join(t, s)
    t = re.sub(r'([•])\s*', r'\1 ', t)
    return re.sub(r'\s+', ' ', t.replace('\xad', '')).strip().replace('|', '\\|')


def table_rows(page, g, lines):
    cells = {}
    for chars in lines:
        for c in chars:
            x = (c['bbox'][0] + c['bbox'][2]) / 2; y = (c['bbox'][1] + c['bbox'][3]) / 2
            if not g['bbox'].contains(pymupdf.Point(x, y)):
                continue
            ci = max(i for i in range(g['C']) if g['xs'][i] <= x)
            ri = max(i for i in range(g['R']) if g['ys'][i] <= y)
            own = g['owner'][(ri, ci)]
            cells.setdefault(own, {}).setdefault(id(chars), []).append(c)
    texts = {}
    for own, d in cells.items():
        texts[own] = cell_text(vlines(list(d.values())))
    rows = []
    for r in range(g['R']):
        row, real = [], False
        for c in range(g['C']):
            own = g['owner'][(r, c)]
            if own == (r, c):
                row.append(texts.get(own, '')); real = True
            elif own[0] == r:      # mesclada na horizontal: célula vazia
                row.append('')
            else:                  # mesclada na vertical: vazia nas linhas seguintes
                row.append('')
        if real and any(x.strip() for x in row):
            rows.append(row)
    return rows


HEAD_SEC = re.compile(r'^(\d{1,2})\.\s*([A-ZÀ-Ú][A-ZÀ-Ú0-9 ()>%/,\-–.]+?:?)\s*(\([^)]*\))?\s*$')


def extract(pdf):
    doc = pymupdf.open(pdf)
    niveis = []
    item_tx = [0]   # x do texto do item de lista em curso (linha de continuação alinhada a ele não abre parágrafo)
    blocks = []   # elementos: ('p', texto, meta) | ('h', nivel, texto) | ('t', rows, ncols)
    removed = []
    for page in doc:
        pn = page.number + 1
        lines = raw_lines(page)
        g = grid(page)
        keep = []
        for chars in lines:
            txt = ''.join(c['c'] for c in chars)
            if chars[0]['size'] >= 19 and 'Bold' in chars[0]['font'] and txt.strip().isdigit() and chars[0]['bbox'][1] > 790:
                removed.append(txt.strip()); continue
            if any(ord(ch) < 32 and ch not in '\t\n' for ch in txt):
                removed.append(txt); continue
            if not txt.strip():
                continue
            if g is not None:
                inside = [c for c in chars if g['bbox'].contains(pymupdf.Point((c['bbox'][0] + c['bbox'][2]) / 2, (c['bbox'][1] + c['bbox'][3]) / 2))]
                if len(inside) == len(chars):
                    continue
                if inside:
                    chars = [c for c in chars if c not in inside]
            keep.append(chars)
        vls = vlines(keep)
        # espaçamento típico entre bases, por corpo de letra, na página
        gaps = Counter()
        for a, b in zip(vls, vls[1:]):
            gp = round(b['base'] - a['base'], 1)
            if a['size'] == b['size'] and 0 < gp < 2 * b['size']:
                gaps[(b['size'], gp)] += 1
        typ = {}
        for (sz, gp), n in sorted(gaps.items(), key=lambda kv: -kv[1]):
            typ.setdefault(sz, gp)
        els = [('l', v['base'], v) for v in vls]
        if g is not None:
            els.append(('t', g['ys'][0], table_rows(page, g, lines)))
        els.sort(key=lambda e: e[1])
        first = True
        prev = None
        for kind, y, v in els:
            if kind == 't':
                rows = v
                if first and blocks and blocks[-1][0] == 't' and len(blocks[-1][1][0]) == len(rows[0]):
                    blocks[-1][1].extend(rows)
                else:
                    blocks.append(('t', rows, pn))
                first = False; prev = None
                continue
            s = v['text'].strip()
            if not s.replace('\xad', '').strip():
                continue
            # títulos
            if v['size'] >= 25:
                if blocks and blocks[-1][0] == 'h' and blocks[-1][3] == 'drug' and prev is not None and prev['size'] >= 25:
                    blocks[-1] = ('h', 3, blocks[-1][2] + ' ' + s, 'drug', pn)
                else:
                    blocks.append(('h', 3, s, 'drug', pn))
                first = False; prev = v; continue
            m = HEAD_SEC.match(s)
            if m and (v['bold'] or s.upper() == s) and v['size'] >= 11 and not s.startswith('2024'):
                blocks.append(('h', 4, f"{m.group(1)}. {(m.group(2) + (' ' + m.group(3) if m.group(3) else '')).strip()}", 'sec', pn))
                first = False; prev = v; continue
            m31 = re.match(r'^3\.1\.\s*(Protocolos? SES\*?)\s*$', s)
            if m31:
                blocks.append(('h', 5, '3.1. ' + m31.group(1), 'sub', pn))
                first = False; prev = v; continue
            if s in ('APRESENTAÇÃO', 'SUMÁRIO', 'REFERÊNCIAS BIBLIOGRÁFICAS'):
                blocks.append(('h', 3, s, 'top', pn))
                first = False; prev = v; continue
            # parágrafos
            bul = s[0] in BUL or bool(re.match(r'^\d{1,2}\.\s+[A-ZÀ-Ú]', s))
            if s[0] in BUL:
                # nível da lista pelo recuo do marcador (pilha de recuos da lista em curso)
                if not (blocks and blocks[-1][0] == 'p' and blocks[-1][1].lstrip().startswith('- ')):
                    niveis[:] = [v['x0']]
                elif v['x0'] > niveis[-1] + 6:
                    niveis.append(v['x0'])
                else:
                    while len(niveis) > 1 and v['x0'] < niveis[-1] - 6:
                        niveis.pop()
                s = '  ' * (len(niveis) - 1) + '- ' + re.sub(r'^[' + BUL + r']\s*', '', s)
                item_tx[0] = v['tx0']
            newp = True
            if blocks and blocks[-1][0] == 'p' and not bul:
                last = blocks[-1][1]
                if first:
                    newp = not (last.rstrip().endswith('\xad') or (last.rstrip()[-1:] not in FINAL and s[:1].islower()))
                elif prev is not None:
                    gap = v['base'] - prev['base']
                    lim = 1.3 * typ.get(round(v['size']), 1.2 * v['size'])
                    ind = v['x0'] > prev['x0'] + 8
                    if last.rstrip().endswith('\xad') or s[:1].islower():
                        newp = gap > 2.2 * v['size']
                    elif gap > lim or v['size'] != prev['size']:
                        newp = True
                    elif ind and last.rstrip()[-1:] in FINAL and not (last.lstrip().startswith('- ') and abs(v['x0'] - item_tx[0]) < 3):
                        newp = True
                    else:
                        newp = False
            if newp:
                blocks.append(('p', s, pn))
            else:
                blocks[-1] = ('p', join(blocks[-1][1], s), blocks[-1][2])
            first = False; prev = v
    return doc, blocks, removed


def render(blocks):
    out = []
    for b in blocks:
        if b[0] == 'h':
            out.append('#' * b[1] + ' ' + b[2])
        elif b[0] == 'p':
            out.append(b[1].replace('\xad', ''))
        else:
            rows = b[1]
            # duas tabelas de duas colunas com divisão em x diferente, uma sobre a outra, viram grade de três
            # colunas: se nenhuma linha tem mais de duas células preenchidas, volta a duas colunas
            if max(len(r) for r in rows) > 2 and all(sum(1 for x in r if x.strip()) <= 2 for r in rows):
                rows = [[r[0], ' '.join(x for x in r[1:] if x.strip())] if r[0].strip()
                        else [' '.join(x for x in r if x.strip()), ''] for r in rows]
            n = max(len(r) for r in rows)
            rows = [r + [''] * (n - len(r)) for r in rows]
            md = ['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * n]
            md += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
            out.append('\n'.join(md))
    t = '\n\n'.join(out) + '\n'
    return nfc(re.sub(r'[ \t]+\n', '\n', t))


def words(s):
    return Counter(re.findall(r'\w+', s))


def main():
    pdf, saida = sys.argv[1], sys.argv[2]
    doc, blocks, removed = extract(pdf)
    md = render(blocks)
    open(saida, 'w', encoding='utf-8').write(md)
    open(saida + '.removidos', 'w', encoding='utf-8').write('\n'.join(removed) + '\n')
    pdft = nfc(re.sub('\xad\\s*', '', ' '.join(p.get_text(flags=pymupdf.TEXTFLAGS_TEXT & ~pymupdf.TEXT_MEDIABOX_CLIP) for p in doc)))
    a = words(pdft) - words(nfc('\n'.join(removed)))
    b = words(re.sub(r'^#+ |^- |<br>|\|', ' ', md.translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')), flags=re.M))
    fa, so = a - b, b - a
    for q in QUEBRAS:
        print('quebra na célula:', q)
    print(f'paginas={len(doc)} palavras_pdf={sum(a.values())} faltando={sum(fa.values())} sobrando={sum(so.values())} tabelas={sum(1 for x in blocks if x[0]=="t")}')
    if fa: print('faltando:', dict(fa.most_common(40)))
    if so: print('sobrando:', dict(so.most_common(40)))


if __name__ == '__main__':
    main()
