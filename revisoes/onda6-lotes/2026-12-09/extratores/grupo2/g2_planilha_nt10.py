#!/usr/bin/env python3
"""Extrator do grupo 2 (lote 2026-12-09) para os Anexos 3 a 7 da NT 10/2023 DUAEC (R6-0367 a R6-0371):
planilhas do Excel impressas pelo macOS (Quartz PDFContext), em letra de 2,5 a 7 pt, com texto girado,
células mescladas e células de prioridade coloridas. Rotina própria (não é cópia de extrator do
repositório), feita a partir das ideias do g2_excel.py (lote 2026-12-08, grupo 2) e do
onda6_planilha_g3.py (grupo 3).

Uso: python3 g2_planilha_nt10.py <pdf> <saida.md> <perfil>
     perfis: a2, a3, a4, a5, a6, a7 (colunas de cada planilha, abaixo)

Leitura:
- colunas fixas por perfil (limites x das bordas verticais da planilha) com um papel cada: grupo
  (condição, texto girado), panorama, servico (consulta, SIGTAP, código interno), prio (células
  coloridas da classificação de risco), main (critérios "A - …" e faixas de título), dir (descritivo
  mínimo e CID-10). Cada linha de texto vai para a coluna do seu centro;
- faixas: cada página é cortada nas bordas horizontais que atravessam a planilha inteira; dentro da
  faixa, blocos de serviço pelas bordas que cruzam a coluna servico; linhas da coluna main pelas
  bordas e pelos preenchimentos que cruzam main e pelas bordas das células coloridas de prio;
- ordem de saída em cada faixa: rótulo da coluna grupo; para cada bloco de serviço, o texto de
  panorama e de servico que começa nele, depois cada linha de main com o rótulo de prioridade que
  está na mesma faixa vertical (**VERMELHA**) e o texto; os blocos da coluna dir (cortados pelas
  bordas e preenchimentos que a cruzam) saem logo depois da linha de main que os contém; se ocupam
  várias linhas, no fim do bloco de serviço; se ocupam vários blocos, no fim da faixa;
- faixas em tabela (código das consultas): perfil "tabelas" (página, y0, y1) → tabela Markdown, colunas
  pelos x do cabeçalho;
- texto girado (dir 0,-1): linhas da mesma célula lidas da esquerda para a direita, como parágrafo
  "_Rótulo vertical:_ …" (rótulos de prioridade girados viram **VERMELHA**);
- parágrafo: linha que começa por espaço continua a anterior; linha nova em item ("A - ", "*", código
  CID, "1. "), depois de pontuação final, depois de linha curta ou em troca do tamanho da letra;
  "*" de item vira "- "; critérios "A - …" viram itens "- A - …";
- algarismos sobrescritos (chamadas de nota) viram ¹ ² ³; "Página N" do pé sai (gravado em
  <saida>.removidos); NFC; espaço de largura zero retirado.
Imprime a conferência palavra a palavra (PDF sem "Página N" × saída sem marcação).
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

PERFIS = {
    'a2': dict(cols=[(68, 131, 'grupo'), (131, 429, 'main'), (429, 544, 'dir')], tabelas=[(1, 569, 634, 'cab'), (1, 645, 686, 'cab')]),
    'a3': dict(cols=[(57, 97, 'grupo'), (97, 138, 'panorama'), (138, 181, 'servico'), (181, 221, 'prio'), (221, 424, 'main'), (424, 556, 'dir')],
               tabelas=[(1, 158, 224, 'nota'), (1, 235, 270, 'nota')]),
    'a4': dict(cols=[(49, 103, 'grupo'), (103, 153, 'prio'), (153, 390, 'main'), (390, 563, 'dir')], tabelas=[(1, 150, 225, 'cab')]),
    'a5': dict(cols=[(57, 110, 'grupo'), (110, 158, 'prio'), (158, 388, 'main'), (388, 556, 'dir')], tabelas=[(1, 148, 210, 'cab')]),
    'a6': dict(cols=[(56, 116, 'grupo'), (116, 395, 'main'), (395, 556, 'dir')], tabelas=[]),
    'a7': dict(cols=[(72, 134, 'grupo'), (134, 387, 'main'), (387, 540, 'dir')], tabelas=[]),
}
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
ITEM = re.compile(r'^(\*|[A-Z] ?[-–] |[A-Z]\d\d(\.\d)?\s|0\d\d\.\d\s|\d+\.\s|•)')
PRIO = re.compile(r'^(VERMELHA|AMARELA|VERDE|AZUL|EMERGÊNCIA|VERMELHO|AMARELO)$')


def nfc(s):
    return unicodedata.normalize('NFC', s.replace('​', ''))


def linhas(page):
    out = []
    for b in page.get_text('dict', flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_MEDIABOX_CLIP)['blocks']:
        for l in b.get('lines', []):
            txt = ''
            for s in l['spans']:
                t = s['text']
                if s['flags'] & 1 and t.strip().isdigit():
                    t = t.strip().translate(SUP)
                txt += t
            txt = nfc(txt)
            if not txt.strip():
                continue
            x0, y0, x1, y1 = l['bbox']
            out.append(dict(t=txt, x0=x0, y0=y0, x1=x1, y1=y1, rot=abs(l['dir'][0]) < 0.5,
                            size=round(l['spans'][0]['size'], 1), cx=(x0 + x1) / 2, cy=(y0 + y1) / 2))
    return out


def segmentos(page):
    """bordas horizontais (x0, x1, y) e preenchimentos (rect, cor)"""
    hs, fills = [], []
    for d in page.get_drawings():
        f = d.get('fill')
        for it in d['items']:
            if it[0] == 're':
                r = it[1]
                if r.height < 1.2 and r.width > 3:
                    hs.append((r.x0, r.x1, (r.y0 + r.y1) / 2))
                elif r.width >= 1.2 and r.height >= 1.2 and f and f != (1.0, 1.0, 1.0) and r.width > 8:
                    fills.append((r, tuple(round(c, 2) for c in f)))
            elif it[0] == 'l' and abs(it[1].y - it[2].y) < 1:
                hs.append((min(it[1].x, it[2].x), max(it[1].x, it[2].x), it[1].y))
    return hs, fills


def cortes(hs, fills, x, y0, y1, com_fill=True):
    ys = {y0, y1}
    for a, b, y in hs:
        if a - 1 <= x <= b + 1 and y0 < y < y1:
            ys.add(y)
    if com_fill:
        for r, c in fills:
            if r.x0 - 1 <= x <= r.x1 + 1:
                for y in (r.y0, r.y1):
                    if y0 < y < y1:
                        ys.add(y)
    ys = sorted(ys)
    res = []
    for y in ys:
        if not res or y - res[-1] > 1.5:
            res.append(y)
    res[-1] = y1
    return list(zip(res[:-1], res[1:]))


def paragrafos(ls, direita=None):
    """junta linhas de uma célula em parágrafos (lista de strings)"""
    ls = sorted([l for l in ls if not l['rot']], key=lambda l: (round(l['y0'], 0), l['x0']))
    pars, ant = [], None
    for l in ls:
        raw = l['t']
        s = re.sub(r'\s+', ' ', raw).strip()
        cont = False
        if ant is not None and re.match(r'^[a-z] ?[-–] ', s):
            pars.append('\x01' + s); ant = l; continue
        if ant is not None and s.startswith('- ') and raw[:1].isspace():
            pars.append('\x01' + s[2:]); ant = l; continue
        if ant is not None and s.startswith('- '):
            pars.append(s); ant = l; continue
        if ant is not None:
            gap = l['y0'] - ant['y1']
            if raw[:1].isspace() and not ITEM.match(s):
                cont = True
            elif ITEM.match(s):
                cont = False
            elif s[:1].islower() or s[:1] in '(,;':
                cont = True
            elif ant['size'] == l['size'] and gap < l['y1'] - l['y0'] and re.search(r'\b(de|da|do|das|dos|e|ou|para|com|em|na|no|a|ao|por|DE|DA|DO|E|OU|PARA|COM|EM|NA|NO|AO|POR)$', pars[-1]):
                cont = True
            elif ant['size'] == l['size'] and gap < l['y1'] - l['y0'] and not re.search(r'[.;:!?]$', pars[-1]) \
                    and direita is not None and ant['x1'] > direita - 25 and abs(l['x0'] - ant['x0']) < 4:
                cont = True
        if cont and pars:
            sep = '' if pars[-1].endswith('/') else ' '
            pars[-1] = pars[-1] + sep + s
        else:
            pars.append(s)
        ant = l
    return pars


def rotulo(ls):
    ls = sorted([l for l in ls if l['rot']], key=lambda l: l['x0'])
    return ' '.join(re.sub(r'\s+', ' ', l['t']).strip() for l in ls)


def fmt(p, papel):
    if p.startswith('\x01'):
        return '  - ' + p[1:]
    if p.startswith('*') and papel == 'dir' and not p.startswith('**'):
        return '- ' + p.lstrip('*').strip()
    if p.startswith('•'):
        return '- ' + p.lstrip('•').strip()
    if papel == 'main' and re.match(r'^[A-Z] ?[-–] ', p):
        return '- ' + p
    return p


def esc(p):
    return p.replace('|', '\\|')


def tabela(ls):
    ls = [l for l in ls if not l['rot']]
    rows = []
    for l in sorted(ls, key=lambda l: l['cy']):
        if rows and abs(l['cy'] - rows[-1][0]['cy']) < 2.2:
            rows[-1].append(l)
        else:
            rows.append([l])
    cab = sorted(rows[0], key=lambda l: l['x0'])
    xs = [l['x0'] for l in cab]
    out = []
    for r in rows:
        cel = [''] * len(xs)
        for l in sorted(r, key=lambda l: l['x0']):
            k = min(range(len(xs)), key=lambda i: abs(l['cx'] - (cab[i]['x0'] + cab[i]['x1']) / 2))
            cel[k] = (cel[k] + ' ' + re.sub(r'\s+', ' ', l['t']).strip()).strip()
        out.append('| ' + ' | '.join(esc(c) for c in cel) + ' |')
    out.insert(1, '|' + '---|' * len(xs))
    return out


def faixa(pg, ls, hs, fills, y0, y1, cols):
    papel = {p: (a, b) for a, b, p in cols}
    mid = {p: (a + b) / 2 for a, b, p in cols}
    def col(l):
        for a, b, p in cols:
            if a <= l['cx'] < b:
                return p
        return 'main'
    for l in ls:
        l['col'] = col(l)
        if l['col'] == 'prio':
            pa, pb = papel['prio']
            if not any(r.x0 >= pa - 2 and r.x1 <= pb + 2 and r.y0 - 1 <= l['cy'] <= r.y1 + 1 for r, c in fills):
                l['col'] = 'main'
    # continuação de linha larga (texto que atravessa várias colunas): mesma coluna da linha anterior
    hz = sorted([l for l in ls if not l['rot']], key=lambda l: (l['y0'], l['x0']))
    for a, b in zip(hz, hz[1:]):
        if a['x1'] - a['x0'] > 180 and abs(b['x0'] - a['x0']) < 3 and -1 <= b['y0'] - a['y1'] < 3 and b['col'] != a['col']:
            b['col'] = a['col']
    out = []
    g = [l for l in ls if l['col'] == 'grupo']
    if g:
        r = rotulo(g)
        if r:
            out.append('_Rótulo vertical:_ ' + r)
        out += [fmt(p, 'grupo') for p in paragrafos(g, papel['grupo'][1])]
    # blocos de serviço
    if 'servico' in papel:
        blocos = cortes(hs, fills, mid['servico'], y0, y1, com_fill=False)
    else:
        blocos = [(y0, y1)]
    # linhas de main
    xs_main = mid['main']
    rows = set()
    for a, b in cortes(hs, fills, xs_main, y0, y1):
        rows.add((a, b))
    cuts = sorted({y for r in rows for y in r})
    if 'prio' in papel:
        pa, pb = papel['prio']
        for r, c in fills:
            if r.x0 >= pa - 2 and r.x1 <= pb + 2 and r.y1 > y0 and r.y0 < y1:
                cuts += [max(y0, r.y0), min(y1, r.y1)]
    for a, b in blocos:
        cuts += [a, b]
    cuts = sorted(set(round(c, 1) for c in cuts))
    mrows = [(a, b) for a, b in zip(cuts[:-1], cuts[1:]) if b - a > 1]
    # blocos da direita
    dls = [l for l in ls if l['col'] == 'dir']
    dblocos = []
    if 'dir' in papel:
        for a, b in cortes(hs, fills, mid['dir'], y0, y1):
            bl = [l for l in dls if a <= l['cy'] < b]
            if bl:
                dblocos.append((min(l['y0'] for l in bl), max(l['y1'] for l in bl), bl))
    usados = set()

    def dtexto(bl):
        r = rotulo(bl)
        res = ['_Rótulo vertical:_ ' + r] if r else []
        return res + [fmt(p, 'dir') for p in paragrafos(bl, papel['dir'][1])]

    fim_faixa = []
    for ba, bb in blocos:
        sl = [l for l in ls if l['col'] in ('panorama', 'servico') and ba <= l['cy'] < bb]
        for c in ('panorama', 'servico'):
            cl = [l for l in sl if l['col'] == c]
            if cl:
                r = rotulo(cl)
                if r:
                    out.append('_Rótulo vertical:_ ' + r)
                out += [fmt(p, c) for p in paragrafos(cl, papel[c][1])]
        fim_bloco = []
        for i, (bl0, bl1, bl) in enumerate(dblocos):
            if i in usados:
                continue
            if not (ba - 1 <= bl0 < bb):
                continue
        brows = [r for r in mrows if ba <= (r[0] + r[1]) / 2 < bb]
        apos = {}
        for i, (bl0, bl1, bl) in enumerate(dblocos):
            if i in usados or not (ba - 1.5 <= bl0 and bl1 <= bb + 1.5):
                continue
            k = max([j for j, (ra, rb) in enumerate(brows) if ra < bl1 - 1] or [len(brows) - 1])
            apos.setdefault(k, []).append(i)
        for j, (ra, rb) in enumerate(brows):
            pl = [l for l in ls if l['col'] == 'prio' and ra <= l['cy'] < rb]
            if pl:
                r = rotulo(pl)
                for l in sorted(pl, key=lambda l: (l['y0'], l['x0'])):
                    s = re.sub(r'\s+', ' ', l['t']).strip()
                    if l['rot']:
                        continue
                    out.append('**' + s + '**' if PRIO.match(s) else s)
                if r:
                    out.append('**' + r + '**' if PRIO.match(r) else '_Rótulo vertical:_ ' + r)
            ml = [l for l in ls if l['col'] == 'main' and ra <= l['cy'] < rb]
            if ml:
                r = rotulo(ml)
                if r:
                    out.append('_Rótulo vertical:_ ' + r)
                out += [fmt(p, 'main') for p in paragrafos(ml, papel['main'][1])]
            for i in apos.get(j, []):
                out += dtexto(dblocos[i][2]); usados.add(i)
        for i in [i for k in apos for i in apos[k]]:
            if i not in usados:
                out += dtexto(dblocos[i][2]); usados.add(i)
    for i, (bl0, bl1, bl) in enumerate(dblocos):
        if i not in usados:
            out += dtexto(bl); usados.add(i)
    return out


def main():
    pdf, saida, perfil = sys.argv[1:4]
    cfg = PERFIS[perfil]
    cols = cfg['cols']
    doc = pymupdf.open(pdf)
    out, removidos, ptxt = [], [], []
    for pn, page in enumerate(doc, 1):
        ls = linhas(page)
        rod = [l for l in ls if re.fullmatch(r'Página \d+', l['t'].strip())]
        removidos += [l['t'].strip() for l in rod]
        ls = [l for l in ls if l not in rod]
        ptxt.append(page.get_text())
        hs, fills = segmentos(page)
        largura = cols[-1][1] - cols[0][0]
        gx = (cols[0][0] + cols[0][1]) / 2
        full = sorted({round(y, 1) for a, b, y in hs if b - a > 0.8 * largura or (a - 1 <= gx <= b + 1)})
        top = min(l['y0'] for l in ls) - 1
        bot = max(l['y1'] for l in ls) + 1
        tabs0 = [(a, b) for p, a, b, _ in cfg['tabelas'] if p == pn]
        full = [y for y in full if not any(a + 1 < y < b - 1 for a, b in tabs0)]
        ys = sorted(set([top] + [y for y in full if top < y < bot] + [bot] + [v for ab in tabs0 for v in ab]))
        out.append(f'<!-- página {pn} do PDF -->')
        tabs = [(a, b, m) for p, a, b, m in cfg['tabelas'] if p == pn]
        for y0, y1 in zip(ys[:-1], ys[1:]):
            fl = [l for l in ls if y0 <= l['cy'] < y1]
            if not fl:
                continue
            tb = [(a, b, m) for a, b, m in tabs if a - 1 <= y0 and y1 <= b + 1]
            if tb:
                # linhas fora das colunas da tabela (notas à direita) saem depois
                dentro = [l for l in fl if l['x0'] < cols[-1][0] - 2 or tb[0][2] != 'nota']
                fora = [l for l in fl if l not in dentro]
                antes = [l for l in dentro if l['cy'] < min(x['cy'] for x in dentro if re.match(r'Panorama|GRUPO|Código', x['t'].strip()))] if any(re.match(r'Panorama|GRUPO|Código', x['t'].strip()) for x in dentro) else []
                for p in paragrafos(antes, 600):
                    out += ['', p]
                tl = [l for l in dentro if l not in antes]
                out += [''] + tabela(tl)
                for p in paragrafos(fora, cols[-1][1]):
                    out += ['', fmt(p, 'dir')]
                continue
            for p in faixa(pn, fl, hs, fills, y0, y1, cols):
                out += ['', p]
        out.append('')
    md = '\n'.join(out)
    md = re.sub(r'\n{3,}', '\n\n', md).strip() + '\n'
    open(saida, 'w').write(md)
    open(saida + '.removidos', 'w').write('\n'.join(removidos) + '\n')
    # conferência
    LIGA = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
    pt = nfc('\n'.join(ptxt))
    for r in removidos:
        pt = pt.replace(r, ' ', 1)
    cp = Counter(re.findall(r'\w+', pt.replace('​', '')))
    m = re.sub(r'<!--.*?-->', ' ', md)
    m = m.replace('_Rótulo vertical:_', ' ').translate(LIGA)
    m = re.sub(r'(?m)^\|(---\|)+$', ' ', m)
    cm = Counter(re.findall(r'\w+', m))
    f, s = cp - cm, cm - cp
    print(f'paginas={len(doc)} palavras_pdf={sum(cp.values())} faltando={sum(f.values())} sobrando={sum(s.values())}')
    print('faltando:', dict(f.most_common(40)))
    print('sobrando:', dict(s.most_common(40)))


if __name__ == '__main__':
    main()
