#!/usr/bin/env python3
"""Extrator de protocolos e manuais da CPPAS/SES-DF gerados pelo Word (Onda 6, §WORD da skill).

Uso:
    python3 ferramentas/onda6_word.py <arquivo.pdf> <saida_corpo.md> [--id ID_DOCUMENTO] [--assets DIR]

Gera o corpo (Seção 4 da skill) e confere palavra a palavra com o PDF. Com --id e --assets,
guarda as figuras com informação em DIR/<ID>/pNNN-figura-N.<ext> e escreve o marcador e o
link no corpo; o texto da figura (leitura visual) fica para quem revisa, marcado com
"_Texto da figura:_ [LEITURA VISUAL PENDENTE]".

Regras (validadas nos protocolos da CPPAS de 2023 a 2026):
- cabeçalho e rodapé repetidos (mesma linha, mesma altura, em pelo menos metade das páginas)
  e números de página isolados saem do corpo; ficam registrados no relatório;
- linhas visuais: trechos na mesma base (±3 pt), ordenados por x;
- parágrafo novo: recuo de primeira linha (x0 acima da margem + 8 pt), espaço entre linhas
  maior que 1,6 vez o espaçamento típico, marcador de lista (•, ●, ▪, -, a), 1), I -),
  linha anterior curta terminada em pontuação final, troca de tamanho de fonte, título,
  linhas curtas seguidas em negrito (listas de abreviaturas) e cada linha da capa (página 1);
- letra capitular e versalete ficam na mesma linha pela linha de base; chamada de nota
  sobrescrita (fonte < 7,5 pt acima da base) vira ¹²³ colada à palavra (regra 14);
- hífen colado no fim da linha é hífen real (o Word não hifeniza): junta sem espaço;
- título: linha toda em negrito, até 160 caracteres, com numeração (1. → ###, 1.1 → ####,
  1.1.1 → #####) ou toda em maiúsculas (###), fora da capa (página 1);
- sumário com pontilhado ("Item ....... 12") vira tabela Item | Página (PDF) (D3);
- tabelas: find_tables() com 2 ou mais linhas e colunas (com --grade, só pela grade de traços
  finos, ignorando retângulos de sombreamento que partem linhas); células com `|` escapado e quebras
  de linha como ` <br> `; tabela que continua na página seguinte (mesmo número de colunas,
  no topo da página) é unida, sem repetir o cabeçalho, e a linha partida entre páginas
  (1ª célula vazia na continuação) volta à última linha;
- figuras: imagens com mais de 8% da largura e da altura da página e que não se repetem em
  várias páginas (logotipos) são guardadas no formato original; as demais ficam de fora;
- páginas com muitos traços vetoriais fora de tabelas (possível fluxograma desenhado) são
  apontadas no relatório para recorte e leitura visual.
"""
import re, sys, os, unicodedata, statistics
from collections import Counter, defaultdict
import pymupdf

BUL = re.compile(r'^([•●▪■◦○\-–]\s|[a-z]\)\s|\d{1,2}\)\s|[IVXL]+\s*[-–—]\s|\d+(\.\d+)*\.?\s+[A-ZÀ-Ú])')
NUMH = re.compile(r'^(\d+(?:\.\d+)*)\.?\s+\S')
SUM = re.compile(r'^(.*?\S)\s*\.{4,}\s*(\d+)\s*$')


def lines_of(page):
    spans = []
    for b in page.get_text('dict', flags=pymupdf.TEXT_PRESERVE_WHITESPACE)['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip():
                    spans.append(s)
    rows = []
    # agrupa pela linha de base (origin), que é a mesma para letras capitulares e versaletes
    for s in sorted(spans, key=lambda s: (round(s['origin'][1], 1), s['bbox'][0])):
        base = s['origin'][1]
        for r in rows:
            if abs(r['base'] - base) <= 2:
                r['spans'].append(s); r['x1'] = max(r['x1'], s['bbox'][2]); r['y0'] = min(r['y0'], s['bbox'][1])
                break
        else:
            rows.append({'base': base, 'y0': s['bbox'][1], 'x0': s['bbox'][0], 'x1': s['bbox'][2], 'spans': [s]})
    # sobrescritos: linha só com fonte pequena, dentro da altura de outra linha -> junta como sobrescrito
    main = [r for r in rows if max(x['size'] for x in r['spans']) >= 7.5]
    for r in [r for r in rows if max(x['size'] for x in r['spans']) < 7.5]:
        alvo = [m for m in main if m['y0'] - 2 <= r['base'] <= m['base'] + 1 and m['x0'] - 5 <= r['x0'] <= m['x1'] + 5]
        if alvo:
            m = alvo[0]
            for x in r['spans']:
                x['_sup'] = True
            m['spans'].extend(r['spans']); m['x1'] = max(m['x1'], r['x1'])
            r['_merged'] = True
    rows = [r for r in rows if not r.get('_merged')]
    out = []
    for r in rows:
        r['spans'].sort(key=lambda s: s['bbox'][0])
        txt, prev = '', None
        SUPT = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
        for s in r['spans']:
            t = s['text']
            sup = s.get('_sup') or (prev is not None and s['size'] < 7.5 and s['origin'][1] < prev['origin'][1] - 1.5)
            if sup:
                t = t.strip().translate(SUPT) if re.fullmatch(r'[\d,\-\s]+', t.strip()) else t.strip()
                txt = txt.rstrip() + t; prev = s; continue
            if prev is not None and s['bbox'][0] - prev['bbox'][2] > 1.2 and not txt.endswith(' ') and not t.startswith(' '):
                txt += ' '
            txt += t; prev = s
        txt = re.sub(r'\s+', ' ', txt.replace('\xa0', ' ')).strip()
        if not txt:
            continue
        sizes = [round(s['size']) for s in r['spans'] if not s.get('_sup')] or [round(r['spans'][0]['size'])]
        bold = all(('Bold' in s['font'] or 'bold' in s['font'].lower() or s['flags'] & 16) for s in r['spans'] if s['text'].strip())
        r.update(bold_start=bool('Bold' in r['spans'][0]['font'] or r['spans'][0]['flags'] & 16), text=txt, size=max(set(sizes), key=sizes.count), bold=bold, x0=r['spans'][0]['bbox'][0])
        out.append(r)
    out.sort(key=lambda r: (r['base'], r['x0']))
    return out


def norm_rep(t):
    return re.sub(r'\d+', '#', t)


def _light(c):
    return c is not None and len(c) >= 3 and min(c[:3]) > 0.6


def grid_tables(page):
    """Tabelas pela grade dos traços finos (regra 11 do §WORD): ignora os retângulos de sombreamento."""
    keep = []
    for d in page.get_drawings():
        items = []
        for it in d['items']:
            if it[0] == 're':
                r = it[1]
                if (r.height < 2.5 and r.width > 0.3) or (r.width < 2.5 and r.height > 0.3):
                    items.append(it)
            elif it[0] == 'l':
                items.append(it)
        if items and not (_light(d.get('fill')) and (d.get('color') is None or _light(d.get('color')))):
            dd = dict(d); dd['items'] = items
            keep.append(dd)
    try:
        return page.find_tables(paths=keep, use_layout=False).tables
    except Exception as e:
        print('grid_tables: erro', e)
        return page.find_tables().tables


def main():
    pdf, out = sys.argv[1], sys.argv[2]
    did = sys.argv[sys.argv.index('--id') + 1] if '--id' in sys.argv else None
    adir = sys.argv[sys.argv.index('--assets') + 1] if '--assets' in sys.argv else None
    grade = '--grade' in sys.argv  # tabelas pela grade de traços, ignorando sombreamento
    doc = pymupdf.open(pdf)
    W, H = doc[0].rect.width, doc[0].rect.height
    allpages = [lines_of(p) for p in doc]
    # cabeçalho/rodapé repetidos
    cnt = Counter()
    for ls in allpages:
        seen = set()
        for l in ls:
            if l['base'] < H * 0.12 or l['base'] > H * 0.88:
                k = (norm_rep(l['text']), round(l['base'] / 4))
                if k not in seen:
                    cnt[k] += 1; seen.add(k)
    npg = len(doc)
    rep = {k for k, v in cnt.items() if npg >= 3 and v >= max(2, npg * 0.5)}
    removed = []
    # imagens repetidas (logotipos)
    xref_pages = defaultdict(set)
    for i, p in enumerate(doc):
        for im in p.get_images(full=True):
            xref_pages[im[0]].add(i)
    blocks = []  # (page, y, kind, payload)
    figs = 0
    vec_pages = []
    prev_table = None
    for i, page in enumerate(doc):
        ls = allpages[i]
        keep = []
        for l in ls:
            k = (norm_rep(l['text']), round(l['base'] / 4))
            if k in rep or (re.fullmatch(r'\d{1,4}', l['text']) and (l['base'] > H * 0.88 or l['base'] < H * 0.12)):
                removed.append(l['text']); continue
            keep.append(l)
        tabs = [t for t in (grid_tables(page) if grade else page.find_tables().tables) if t.row_count >= 2 and t.col_count >= 2]
        tboxes = [pymupdf.Rect(t.bbox) for t in tabs]
        for t in tabs:
            data = t.extract()
            if any(re.search(r'\.{6,}', c or '') for row in data for c in row):
                for row in data:
                    lin = re.sub(r'\s+', ' ', ' '.join((c or '') for c in row)).strip()
                    if lin:
                        blocks.append((i, t.bbox[1] + 0.001 * len(blocks), 'line', {'text': lin, 'x0': t.bbox[0], 'x1': t.bbox[2], 'y0': t.bbox[1], 'base': t.bbox[1], 'size': 11, 'bold': False, 'bold_start': False, 'spans': []}))
                tboxes_toc = True
                continue
            cells = [[re.sub(r'\s*\n\s*', ' <br> ', (c or '').strip()).replace('|', '\\|') for c in row] for row in data]
            top = t.bbox[1] < H * 0.2
            if prev_table is not None and prev_table['page'] == i - 1 and top and len(cells[0]) == prev_table['ncol']:
                hdr = prev_table['rows'][0]
                body = cells[1:] if cells and cells[0] == hdr else cells
                if body and not body[0][0].strip() and any(c.strip() for c in body[0]) and len(prev_table['rows']) > 1:
                    last = prev_table['rows'][-1]
                    for ci, c in enumerate(body[0]):
                        if c.strip():
                            last[ci] = (last[ci] + ' <br> ' + c).strip() if last[ci].strip() else c
                    body = body[1:]
                prev_table['rows'].extend(body)
                prev_table['page'] = i
                continue
            tb = {'page': i, 'ncol': len(cells[0]), 'rows': cells}
            blocks.append((i, t.bbox[1], 'table', tb))
            prev_table = tb
        if not tabs and keep:
            prev_table = None if keep and keep[0]['base'] < H * 0.3 else prev_table
        # figuras
        for info in page.get_image_info(xrefs=True):
            bb = pymupdf.Rect(info['bbox']); xr = info.get('xref', 0)
            if bb.width < W * 0.08 or bb.height < H * 0.08:
                continue
            if xr and len(xref_pages[xr]) > 2:
                continue
            if i == 0 and bb.y1 < H * 0.3:
                continue
            figs += 1
            link = None
            if did and adir and xr:
                try:
                    img = doc.extract_image(xr)
                    ext = img.get('ext', 'png')
                    os.makedirs(os.path.join(adir, did), exist_ok=True)
                    fn = f'p{i+1:03d}-figura-{figs}.{ext}'
                    open(os.path.join(adir, did, fn), 'wb').write(img['image'])
                    link = f'../assets/{did}/{fn}'
                except Exception:
                    link = None
            blocks.append((i, bb.y0, 'fig', {'page': i + 1, 'link': link}))
        # traços vetoriais fora de tabela
        nd = 0
        for d in page.get_drawings():
            r = d['rect']
            if any(tb.contains(r) for tb in tboxes):
                continue
            if r.width > 30 and r.height > 12:
                nd += 1
        if nd >= 8:
            vec_pages.append((i + 1, nd))
        # texto fora de tabelas
        body = [l for l in keep if not any(tb.intersects(pymupdf.Rect(l['x0'], l['y0'], l['x1'], l['base'])) and tb.contains(pymupdf.Point((l['x0'] + l['x1']) / 2, (l['y0'] + l['base']) / 2)) for tb in tboxes)]
        for l in body:
            blocks.append((i, l['y0'], 'line', l))
    blocks.sort(key=lambda b: (b[0], b[1]))
    # margem e espaçamento típicos
    xs = [b[3]['x0'] for b in blocks if b[2] == 'line']
    margin = statistics.mode([round(x) for x in xs]) if xs else 60
    rmax = max([b[3]['x1'] for b in blocks if b[2] == 'line'] or [W - 60])
    gaps = []
    lastl = None
    for b in blocks:
        if b[2] == 'line':
            if lastl is not None and lastl[0] == b[0]:
                g = b[3]['base'] - lastl[3]['base']
                if 0 < g < 40:
                    gaps.append(g)
            lastl = b
    lead = statistics.median(gaps) if gaps else 14
    md, para, prevl, sumario = [], None, None, []

    def flush():
        nonlocal para
        if para:
            md.append(para)
        para = None

    def flush_sum():
        if sumario:
            md.append('| Item | Página (PDF) |\n|---|---|\n' + '\n'.join(f'| {a.replace("|", chr(92) + "|")} | {p} |' for a, p in sumario))
            sumario.clear()

    for b in blocks:
        pg, y, kind, x = b
        if kind == 'table':
            flush(); flush_sum()
            rows = x['rows']; n = x['ncol']
            rows = [r + [''] * (n - len(r)) for r in rows]
            t = '| ' + ' | '.join(rows[0]) + ' |\n|' + '---|' * n + '\n' + '\n'.join('| ' + ' | '.join(r) + ' |' for r in rows[1:])
            md.append(t); prevl = None; continue
        if kind == 'fig':
            flush(); flush_sum()
            s = f"> [Imagem identificada na página {x['page']}]"
            if x['link']:
                s += f"\n\n![Figura da página {x['page']}]({x['link']})\n\n_Texto da figura:_ [LEITURA VISUAL PENDENTE]"
            md.append(s); prevl = None; continue
        t = x['text']
        m = SUM.match(t)
        if m and pg > 0:
            flush(); sumario.append((m.group(1).strip(), m.group(2))); prevl = x; continue
        elif sumario and prevl is not None and not m:
            flush_sum()
        heading = None
        if pg > 0 and x['bold'] and len(t) <= 160 and not t.endswith(','):
            mh = NUMH.match(t)
            if mh and len(mh.group(1).split('.')) <= 4 and not re.match(r'^\d+(\.\d+)*\.?\s+\d', t):
                lvl = len([p for p in mh.group(1).split('.') if p])
                heading = '#' * min(5, lvl + 2)
            elif t.upper() == t and re.search(r'[A-ZÀ-Ú]{3,}', t):
                heading = '###'
        if heading:
            flush()
            if md and md[-1].startswith('#') and prevl is not None and prevl.get('_h') and prevl['_h'] == heading and x['base'] - prevl['base'] < lead * 1.6:
                md[-1] += ' ' + t
            else:
                md.append(f'{heading} {t}')
            x['_h'] = heading; prevl = x; continue
        new = para is None or prevl is None or pg == 0
        if not new:
            gap = x['base'] - prevl['base'] if pg == prevl.get('_pg', pg) else None
            prev_text = para.rstrip()
            if gap is not None:
                new = (gap > lead * 1.6 or (x.get('bold_start') and prevl.get('bold_start') and prevl['x1'] < rmax - 40) or x['x0'] > margin + 8 and x['x0'] - prevl['x0'] > 4
                       or BUL.match(t) is not None
                       or (prevl['x1'] < rmax - 40 and re.search(r'[.:;!?]$', prev_text))
                       or abs(x['size'] - prevl['size']) >= 2)
            else:  # quebra de página
                new = (BUL.match(t) is not None or re.search(r'[.:;!?]$', prev_text) is not None
                       or x['x0'] > margin + 8)
        if new:
            flush(); para = t
        else:
            para = para + t if para.endswith('-') and not para.endswith(' -') else para + ' ' + t
        x['_pg'] = pg; prevl = x
    flush(); flush_sum()
    body = '\n\n'.join(md) + '\n'
    open(out, 'w', encoding='utf-8').write(body)
    # conferência
    def words(s):
        return Counter(re.findall(r'\w+', unicodedata.normalize('NFKC', s).lower()))
    pdf_txt = ' '.join(p.get_text() for p in doc)
    a = words(pdf_txt) - words(' '.join(removed))
    plain = re.sub(r'^#+ |^> \[Imagem.*$|^!\[.*$|^_Texto da figura:_.*$', '', body, flags=re.M)
    plain = plain.replace('<br>', ' ')
    plain = re.sub(r'^\| Item \| Página \(PDF\) \|$', '', plain, flags=re.M)
    b = words(plain)
    falta, sobra = a - b, b - a
    print(f'paginas={npg} palavras_pdf={sum(a.values())} faltando={sum(falta.values())} sobrando={sum(sobra.values())} '
          f'cabecalho_rodape_retirados={len(removed)} figuras={figs} paginas_com_tracos={vec_pages[:20]}')
    if falta: print('faltando:', dict(falta.most_common(25)))
    if sobra: print('sobrando:', dict(sobra.most_common(25)))


if __name__ == '__main__':
    main()
