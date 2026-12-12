#!/usr/bin/env python3
"""Extrator de protocolos e manuais da CPPAS/SES-DF gerados pelo Word (Onda 6, §WORD da skill).

CÓPIA AJUSTADA DO GRUPO 2 (lote de 12/12/2026), base ferramentas/onda6_word.py:
- (g2-c) glifos de ligadura do Calibri sem caractere próprio, gravados pelo wkhtmltopdf do SEI como
  ":" entre duas letras ("par:culares", "Polí:ca"), como U+FFFD, como "\r" ou como caractere de
  controle: cada ocorrência é resolvida pela palavra, testando "ti", "tí", "tt", "fi", "fí", "ft" e
  "tti" contra o dicionário português (pyspellchecker) e as palavras do próprio documento
  ("http"/"https" para endereços); escolhas e casos sem solução vão para <saida>.glifos para
  conferência visual; a mesma resolução vale no texto do PDF da conferência. Os dois-pontos com
  espaço depois, os de endereço ("https://") e os de hora ("10:47") não são tocados.

Uso:
    python3 ferramentas/onda6_word.py <arquivo.pdf> <saida_corpo.md> [--id ID_DOCUMENTO] [--assets DIR] [--grade]

Gera o corpo (Seção 4 da skill) e confere palavra a palavra com o PDF. Com --id e --assets,
guarda as figuras com informação em DIR/<ID>/pNNN-figura-N.<ext> e escreve o marcador e o
link no corpo; o texto da figura (leitura visual) fica para quem revisa, marcado com
"_Texto da figura:_ [LEITURA VISUAL PENDENTE]".

Regras (validadas nos protocolos da CPPAS de 2023 a 2026):
- cabeçalho e rodapé repetidos saem do corpo, inclusive na página 1: cada linha perto da borda
  (15% de cima, 20% de baixo da página) é partida em trechos pelos espaços largos, e cada trecho
  é comparado pelo texto normalizado (sem números, sem espaços, em minúsculas), qualquer que
  seja a altura. É repetido o trecho que aparece na mesma borda em pelo menos 40% das páginas
  (mínimo 2) e quase nunca no meio da página (subtítulo repetido não conta); o rodapé que só
  existe nas páginas de texto (anexos em imagem sem rodapé) basta estar em 3 páginas, na
  beirada, na mesma linha do número da página e nunca no meio. Sai a linha cujos trechos são
  todos repetidos, número de página ("12", "Página 12", "12/40", "- 12 -", até 4 dígitos) ou
  pedaço de um trecho repetido (rodapé colado por cima de outro). Linhas dentro de tabelas não
  saem, salvo a linha de célula igual a um rodapé repetido (tabela que invade a borda). Tudo o
  que sai fica em <saida>.removidos e é descontado do PDF na conferência;
- linhas visuais: trechos na mesma base (±3 pt), ordenados por x;
- parágrafo novo: recuo de primeira linha (x0 acima da margem + 8 pt), espaço entre linhas
  maior que 1,6 vez o espaçamento típico, marcador de lista (•, ●, ▪, -, a), 1), I -),
  linha anterior curta terminada em pontuação final, troca de tamanho de fonte, título,
  linhas curtas seguidas em negrito (listas de abreviaturas);
- capa: na página 1, as linhas antes do primeiro título numerado em negrito alinhado à
  esquerda ("1- Metodologia"; "6 HORAS" centralizado não conta) são a capa; ali cada linha
  vira parágrafo, salvo a continuação de um título ou campo quebrado em duas linhas (mesmo
  tamanho e negrito, sem ponto final, e linha anterior larga, terminada em palavra minúscula
  ou seguida de linha que começa por minúscula). Depois do título, a página 1 segue as regras
  do corpo (títulos incluídos);
- letra capitular e versalete ficam na mesma linha pela linha de base; chamada de nota
  sobrescrita vira ¹²³ colada à palavra (regra 14): trecho acima da base com fonte < 7,5 pt
  ou com o sinalizador de sobrescrito da fonte (span['flags'] & 1) e texto curto de números
  ("3,4", "30,33-35"), mantendo o espaço que vem depois dele no PDF ("n⁰ 2048"); a
  conferência normaliza por NFKC (¹ = 1);
- hífen colado no fim da linha é hífen real (o Word não hifeniza): junta sem espaço;
- título: linha toda em negrito, até 160 caracteres, com numeração (1. → ###, 1.1 → ####,
  1.1.1 → #####; também "1- Título", o padrão da CPPAS) ou toda em maiúsculas (###), fora da capa;
- sumário com pontilhado ("Item ....... 12") vira tabela Item | Página (PDF) (D3);
- tabelas: find_tables() com 2 ou mais linhas e colunas (com --grade, só pela grade de traços
  finos, ignorando retângulos de sombreamento que partem linhas); tabela que contém outra
  (moldura de formulário) é descartada e fica a de dentro, para o texto não sair duas vezes;
  células com `|` escapado; quebra de linha dentro da célula vira espaço (hífen no fim da linha
  junta sem espaço) e só fica ` <br> ` quando a linha seguinte começa por marcador (•, -, –,
  "1.", "1)", "a)") ou entre numerador e denominador de fórmula (traço horizontal desenhado
  dentro da célula entre as duas linhas, sob todo o numerador, com numerador e denominador
  centrados um sobre o outro; sublinhado de parte da linha ou de campo de formulário não conta);
- tabela que continua na página seguinte (mesmo número de colunas) é unida, sem repetir o
  cabeçalho, só quando é o último elemento da página anterior e o primeiro da página nova
  (sem legenda, título nem texto entre as duas); a linha partida entre páginas (1ª célula
  vazia na continuação) volta à última linha;
- figuras: imagens com mais de 8% da largura e da altura da página e que não se repetem em
  várias páginas (logotipos) são guardadas no formato original; as demais ficam de fora;
- páginas com muitos traços vetoriais fora de tabelas (possível fluxograma desenhado) são
  apontadas no relatório para recorte e leitura visual;
- (v1.64.0) espaço de largura zero U+200B (PDFs do Google Docs) e espaço U+F020 da fonte
  Symbol viram espaço; marcador no começo da linha das fontes Symbol/Wingdings (U+F0B7,
  U+F0A7, U+F0D8, U+F0FC, U+F076, U+F0D7, U+F0A8) ou •, ●, ▪ vira "- " e o "o" de segundo
  nível em Courier vira "  - " (testado em R6-0043, R6-0051 e R6-0057: conferência palavra a
  palavra igual; 62, 8 e 78 itens de lista reconhecidos, antes 0, 0 e 1);
- (v1.66.0, decisão EXTRATOR-ONDA6-L2) ligaduras sem caractere próprio (Ɵ = ti, Ʃ = tt,
  İ = fí, ﬁ = fi, ﬂ = fl, ﬀ, ﬃ, ﬄ) são desfeitas; também ❖, ➢, ✓, ►, ■ no começo da linha
  viram "- " e ◦, ○ viram "  - ". A conferência palavra a palavra normaliza os dois lados:
  desfaz as ligaduras no texto do PDF e desconta do PDF os "o" de segundo nível retirados
  (o marcador não é palavra; antes apareciam como "o" faltando);
- (v1.66.0) a linha que começa por minúscula continua o parágrafo anterior sem pontuação
  final, mesmo com recuo, salvo marcador ou numeração: na quebra de página (item de lista
  partido entre páginas) e, na mesma página, sem espaço maior entre as linhas e no mesmo
  tamanho de fonte (recuo pendente do item numerado). Figura entre as duas partes (logotipo
  repetido em objetos diferentes) ainda impede a junção: a revisão manual une.
"""
import re, sys, os, unicodedata, statistics
from collections import Counter, defaultdict
import pymupdf

BUL = re.compile(r'^\s*([•●▪■◦○\-–]\s|[a-z]\)\s|\d{1,2}\)\s|[IVXL]+\s*[-–—]\s|\d+(\.\d+)*\.?\s+[A-ZÀ-Ú])')
NUMH = re.compile(r'^(\d+(?:\.\d+)*)(?:\.|\s?[-–])?\s+\S')
SUM = re.compile(r'^(.*?\S)\s*\.{4,}\s*(\d+)\s*$')
# ligaduras sem caractere próprio (v1.66.0, EXTRATOR-ONDA6-L2)
LIGADURAS = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
MARCADORES_O = [0]  # "o" de segundo nível retirados do texto (descontados do PDF na conferência)
# acentos compostos (v1.71.0, decisão UNICODE-ONDA6-L4): o PDF às vezes grava a letra e o acento
# separados (NFD: 'ça' + '̃o'; 'ı' sem ponto + '́'); o texto sai em NFC e 'ı' + acento vira 'í'
def nfc(s):
    return unicodedata.normalize('NFC', re.sub('\u0131(?=[\u0300-\u036f])', 'i', s))


# (g2-c) glifos de ligadura sem caractere próprio
GLIFO = '\x07'
CTRL = re.compile('[\x01-\x08\x0b\x0c\x0d\x0e-\x1f\ufffd]')
COLON = re.compile(r'(?<=[^\W\d_]):(?=[^\W\d_])')
CANDIDATOS = ['ti', 'tí', 'tt', 'fi', 'fí', 'ft', 'tti']
VOCAB = set()
GLIFOS_LOG = []
_SPELL = []


def _sp():
    if not _SPELL:
        from spellchecker import SpellChecker
        _SPELL.append(SpellChecker(language='pt'))
    return _SPELL[0]


def _valida(w):
    w = w.lower()
    return w in VOCAB or w in ('http', 'https') or w in _sp()


def glifos(t, log=True):
    t = COLON.sub(GLIFO, CTRL.sub(GLIFO, t))
    if GLIFO not in t:
        return t
    import itertools
    def rep(m):
        w = m.group(0)
        partes = w.split(GLIFO)
        validos = []
        for comb in itertools.product(CANDIDATOS, repeat=len(partes) - 1):
            cand = partes[0] + ''.join(c + partes[i + 1] for i, c in enumerate(comb))
            if all(_valida(x) for x in re.findall(r'[^\W\d_]+', cand) if len(x) > 1):
                validos.append(cand)
        if validos:
            cand = max(validos, key=lambda c: (sum(c.lower() == v for v in VOCAB), max(_sp().word_usage_frequency(x.lower()) for x in re.findall(r'[^\W\d_]+', c) or [''])))
            if log: GLIFOS_LOG.append(f'{w!r} -> {cand}' + (f'  (outras: {", ".join(v for v in validos if v != cand)})' if len(validos) > 1 else ''))
            return cand
        cand = w.replace(GLIFO, 'ti')
        if log: GLIFOS_LOG.append(f'SEM SOLUÇÃO {w!r} -> {cand}')
        return cand
    return re.sub(r'[\w/.:<-]*\x07[\w\x07]*', rep, t)


def carregar_vocab(doc):
    for p in doc:
        for w in re.split(r'\s+', p.get_text().translate(LIGADURAS)):
            if not CTRL.search(w) and not COLON.search(w):
                VOCAB.update(x.lower() for x in re.findall(r'[^\W\d_]+', w))


SUPTXT = re.compile(r'[\d,;\-–.\s*†‡]{1,16}')


def _span_sup(s):
    """Trecho marcado como sobrescrito pela fonte (flags & 1) com cara de chamada de nota."""
    t = s['text'].strip()
    return bool(s['flags'] & 1) and bool(t) and (SUPTXT.fullmatch(t) is not None or len(t) <= 2)


def _row_sup(r):
    sp = [x for x in r['spans'] if x['text'].strip()]
    return max(x['size'] for x in r['spans']) < 7.5 or (bool(sp) and all(_span_sup(x) for x in sp))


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
    # sobrescritos: linha só com fonte pequena ou só com trechos marcados como sobrescrito pela
    # fonte (flags & 1) e texto curto de números, dentro da altura de outra linha -> junta como sobrescrito
    main = [r for r in rows if not _row_sup(r)]
    for r in [r for r in rows if _row_sup(r)]:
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
            sup = s.get('_sup') or (prev is not None and (s['size'] < 7.5 or _span_sup(s)) and s['origin'][1] < prev['origin'][1] - 1.5)
            if sup:
                t = t.strip().translate(SUPT) if re.fullmatch(r'[\d,\-\s]+', t.strip()) else t.strip()
                txt = txt.rstrip() + t + (' ' if s['text'][-1:].isspace() else ''); prev = s; continue
            if prev is not None and s['bbox'][0] - prev['bbox'][2] > 1.2 and not txt.endswith(' ') and not t.startswith(' '):
                txt += ' '
            txt += t; prev = s
        txt = re.sub(r'\s+', ' ', txt.replace('\xa0', ' ').replace('\u200b', ' ').replace('\uf020', ' ')).strip()
        # marcadores das fontes Symbol/Wingdings e "o" de segundo nível em Courier viram item de lista (v1.64.0)
        txt = glifos(txt.translate(LIGADURAS))
        txt = re.sub(r'^[\uf0b7\uf0a7\uf0d8\uf0fc\uf076\uf0d7\uf0a8•●▪■❖➢✓►]\s*', '- ', txt)
        txt = re.sub(r'^[◦○]\s*', '  - ', txt)
        _fs = [x for x in r['spans'] if x['text'].strip()]
        if len(_fs) > 1 and _fs[0]['text'].strip() == 'o' and 'Courier' in _fs[0]['font']:
            txt = '  - ' + txt[1:].lstrip()
            r['_omarc'] = True  # contado na conferência quando a linha sai no corpo
        if not txt:
            continue
        sizes = [round(s['size']) for s in r['spans'] if not s.get('_sup')] or [round(r['spans'][0]['size'])]
        bold = all(('Bold' in s['font'] or 'bold' in s['font'].lower() or s['flags'] & 16) for s in r['spans'] if s['text'].strip())
        r.update(bold_start=bool('Bold' in r['spans'][0]['font'] or r['spans'][0]['flags'] & 16), text=txt, size=max(set(sizes), key=sizes.count), bold=bold, x0=r['spans'][0]['bbox'][0])
        out.append(r)
    out.sort(key=lambda r: (r['base'], r['x0']))
    return out


def norm_rep(t):
    """Texto normalizado para reconhecer cabeçalho e rodapé: sem números, sem espaços, minúsculo."""
    return re.sub(r'\s+', '', re.sub(r'\d+', '#', t)).lower()


# número de página (no texto bruto do trecho; até 4 dígitos, para não levar telefone ou código)
PGNUM = re.compile(r'^(p[áa]g(ina|\.)?\s*)?\d{1,4}(\s*(de|/)\s*\d{1,4})?$|^[-–]\s*\d{1,4}\s*[-–]$', re.I)
TOPB, BOTB = 0.15, 0.80  # faixas de borda (fração da altura da página)


def pieces(row):
    """Parte a linha em trechos separados por espaço largo (> 15 pt) ou sobrepostos (rodapé colado)."""
    out = []
    for sp in sorted(row['spans'], key=lambda s: s['bbox'][0]):
        if out and -2 <= sp['bbox'][0] - out[-1]['x1'] <= 15:
            out[-1]['t'] += sp['text']; out[-1]['x1'] = max(out[-1]['x1'], sp['bbox'][2])
        else:
            out.append({'t': sp['text'], 'x1': sp['bbox'][2]})
    return [(norm_rep(p['t']), p['t'].strip()) for p in out if p['t'].strip()]


def band(l, H):
    return 't' if l['base'] < H * TOPB else ('b' if l['base'] > H * BOTB else None)


CELLBUL = re.compile(r'^([•●▪■◦○►➢✓\uf000-\uf0ff]|[-–—]\s|\d{1,3}[.)](\s|$)|[a-z]\)\s)')


def hbars(page):
    """Traços horizontais finos desenhados na página (candidatos a barra de fração)."""
    out = []
    for d in page.get_drawings():
        for it in d['items']:
            if it[0] == 'l':
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 0.6 and abs(a.x - b.x) > 6:
                    out.append((min(a.x, b.x), max(a.x, b.x), (a.y + b.y) / 2))
            elif it[0] == 're':
                r = it[1]
                if r.height < 1.5 and r.width > 6:
                    out.append((r.x0, r.x1, (r.y0 + r.y1) / 2))
    return out


def cell_text(raw, page, bbox, bars):
    """Une as linhas da célula com espaço; ` <br> ` antes de marcador ou na barra de fração."""
    lines = [glifos(l.strip().translate(LIGADURAS)) for l in (raw or '').split('\n') if l.strip()]
    if not lines:
        return ''
    frac = set()
    if len(lines) > 1 and bbox is not None:
        x0, y0, x1, y1 = bbox
        inside = [(a, b, y) for a, b, y in bars if a >= x0 - 1 and b <= x1 + 1 and y0 + 2 < y < y1 - 2 and (b - a) < (x1 - x0) - 4]
        if inside:
            ws = sorted(page.get_text('words', clip=pymupdf.Rect(bbox)), key=lambda w: ((w[1] + w[3]) / 2, w[0]))
            grp = []
            for w in ws:
                c = (w[1] + w[3]) / 2
                if grp and abs(c - grp[-1]['c']) <= 3:
                    g = grp[-1]
                    g['y0'] = min(g['y0'], w[1]); g['y1'] = max(g['y1'], w[3]); g['x0'] = min(g['x0'], w[0]); g['x1'] = max(g['x1'], w[2])
                else:
                    grp.append({'c': c, 'y0': w[1], 'y1': w[3], 'x0': w[0], 'x1': w[2]})

            def cover(g, a, b):  # fração do texto da linha que fica sobre o traço
                return (min(g['x1'], b) - max(g['x0'], a)) / max(1, g['x1'] - g['x0'])

            if len(grp) == len(lines):
                for k in range(1, len(grp)):
                    g1, g2 = grp[k - 1], grp[k]
                    # fração: traço entre as duas linhas (ou sublinhando o numerador inteiro), as duas
                    # centradas uma sobre a outra; sublinhado de parte da linha ou campo não conta
                    if abs((g1['x0'] + g1['x1']) / 2 - (g2['x0'] + g2['x1']) / 2) > 12:
                        continue
                    for a, b, y in inside:
                        if g1['c'] < y < g2['c'] and cover(g1, a, b) >= 0.9 and cover(g2, a, b) >= 0.6:
                            frac.add(k)
    out = lines[0]
    for k in range(1, len(lines)):
        out = join_cell_line(out, lines[k], k in frac)
    return out.replace('|', '\\|')


def join_cell_line(a, b, force_br=False):
    if force_br or CELLBUL.match(b):
        return a + ' <br> ' + b
    if a.endswith('-') and not a.endswith(' -'):
        return a + b
    return a + ' ' + b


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


def _contains(a, b):
    """a contém b (tolerância de 2 pt) e b é menor que a."""
    return (a.x0 - 2 <= b.x0 and a.y0 - 2 <= b.y0 and b.x1 <= a.x1 + 2 and b.y1 <= a.y1 + 2
            and b.get_area() < a.get_area() * 0.98)


def merge_tables(blocks):
    """Une a tabela que continua na página seguinte: só quando a anterior é o último elemento da
    página dela e a nova é o primeiro elemento da página seguinte (sem legenda, título ou texto
    entre as duas) e as duas têm o mesmo número de colunas."""
    out = []
    for b in blocks:
        pg, y, kind, x = b
        prev = out[-1] if out else None
        if (kind == 'table' and prev is not None and prev[2] == 'table' and prev[3]['page'] == pg - 1
                and prev[3]['ncol'] == x['ncol']):
            pt = prev[3]
            cells = x['rows']
            hdr = pt['rows'][0]
            body = cells[1:] if cells and cells[0] == hdr else cells
            if body and not body[0][0].strip() and any(c.strip() for c in body[0]) and len(pt['rows']) > 1:
                last = pt['rows'][-1]
                for ci, c in enumerate(body[0]):
                    if c.strip():
                        last[ci] = join_cell_line(last[ci], c) if last[ci].strip() else c
                body = body[1:]
            pt['rows'].extend(body)
            pt['page'] = pg
            continue
        out.append(b)
    return out


def main():
    pdf, out = sys.argv[1], sys.argv[2]
    did = sys.argv[sys.argv.index('--id') + 1] if '--id' in sys.argv else None
    adir = sys.argv[sys.argv.index('--assets') + 1] if '--assets' in sys.argv else None
    grade = '--grade' in sys.argv  # tabelas pela grade de traços, ignorando sombreamento
    doc = pymupdf.open(pdf)
    carregar_vocab(doc)  # (g2-c)
    W, H = doc[0].rect.width, doc[0].rect.height
    allpages = [lines_of(p) for p in doc]
    npg = len(doc)
    # tabelas de cada página (antes do cabeçalho/rodapé: linha dentro de tabela nunca é rodapé)
    alltabs = []
    for page in doc:
        tabs = [t for t in (grid_tables(page) if grade else page.find_tables().tables) if t.row_count >= 2 and t.col_count >= 2]
        # tabela que contém outra (moldura de formulário) sai: fica a de dentro, sem texto em dobro
        boxes = [pymupdf.Rect(t.bbox) for t in tabs]
        tabs = [t for k, t in enumerate(tabs) if not any(k2 != k and _contains(boxes[k], boxes[k2]) for k2 in range(len(boxes)))]
        alltabs.append(tabs)

    def in_tab(l, tabs):
        pt = pymupdf.Point((l['x0'] + l['x1']) / 2, (l['y0'] + l['base']) / 2)
        return any(pymupdf.Rect(t.bbox).contains(pt) for t in tabs)

    # cabeçalho/rodapé repetidos: trechos normalizados na mesma borda em várias páginas
    cnt, edge, inner = Counter(), Counter(), Counter()
    for pno, ls in enumerate(allpages):
        Hp = doc[pno].rect.height
        seen = set()
        for li, l in enumerate(ls):
            bd = band(l, Hp)
            if bd and not in_tab(l, alltabs[pno]):
                l['_pieces'] = pieces(l)
                outer = li < 2 if bd == 't' else li >= len(ls) - 2
                compag = any(PGNUM.match(raw) for _, raw in l['_pieces'])
                for pc, raw in l['_pieces']:
                    if not PGNUM.match(raw) and (pc, bd) not in seen:
                        cnt[(pc, bd)] += 1; seen.add((pc, bd))
                        if outer and compag:
                            edge[(pc, bd)] += 1
            elif not bd:
                for pc, _ in pieces(l):
                    inner[pc] += 1
    # repetido: na mesma borda em 40% das páginas; ou, se o trecho é longo (rodapé que só aparece
    # nas páginas de texto), na beirada da página, na mesma linha do número da página, em 3 páginas
    # ou mais, e nunca no meio de uma página
    # (um subtítulo que se repete e às vezes cai perto da borda também aparece no meio das páginas:
    # o trecho que aparece no meio de mais de 10% das páginas em que está na borda não é rodapé)
    rep = {k for k, v in cnt.items() if npg >= 3 and inner[k[0]] <= max(1, 0.1 * v)
           and (v >= max(2, npg * 0.4) or (len(k[0]) >= 15 and edge[k] >= 3 and not inner[k[0]]))}
    repkeys = {bd: [k for k, b2 in rep if b2 == bd] for bd in 'tb'}

    def cell_footer(line):
        """Linha de célula que é rodapé/cabeçalho repetido (tabela que invade a borda da página)."""
        def strip(x):
            return re.sub(r'(p[áa]g(ina|\.)?)?#((de|/)#)?$', '', x)
        k = strip(norm_rep(line))
        return len(k) >= 12 and any(k == strip(r) for r, _ in rep)

    def removable(pc, raw, bd):
        if PGNUM.match(raw) or (pc, bd) in rep:
            return True
        return len(pc) >= 12 and any(pc in k for k in repkeys[bd])

    removed = []
    # imagens repetidas (logotipos)
    xref_pages = defaultdict(set)
    for i, p in enumerate(doc):
        for im in p.get_images(full=True):
            xref_pages[im[0]].add(i)
    blocks = []  # (page, y, kind, payload)
    figs = 0
    vec_pages = []
    for i, page in enumerate(doc):
        ls = allpages[i]
        Hp = page.rect.height
        keep = []
        for l in ls:
            bd = band(l, Hp)
            if bd and l.get('_pieces') and all(removable(pc, raw, bd) for pc, raw in l['_pieces']):
                removed.append(l['text']); continue
            keep.append(l)
        tabs = alltabs[i]
        tboxes = [pymupdf.Rect(t.bbox) for t in tabs]
        bars = hbars(page) if tabs else []
        for t in tabs:
            data = t.extract()
            if any(re.search(r'\.{6,}', c or '') for row in data for c in row):
                for row in data:
                    lin = re.sub(r'\s+', ' ', ' '.join((c or '') for c in row)).strip()
                    if lin:
                        blocks.append((i, t.bbox[1] + 0.001 * len(blocks), 'line', {'text': lin, 'x0': t.bbox[0], 'x1': t.bbox[2], 'y0': t.bbox[1], 'base': t.bbox[1], 'size': 11, 'bold': False, 'bold_start': False, 'spans': []}))
                continue
            cells = []
            for ri, row in enumerate(data):
                rc = t.rows[ri].cells if ri < len(t.rows) else [None] * len(row)
                if any(c and any(cell_footer(x) for x in c.split('\n')) for c in row):
                    removed.extend(x for c in row if c for x in c.split('\n') if cell_footer(x))
                    row = ['\n'.join(x for x in c.split('\n') if not cell_footer(x)) if c else c for c in row]
                cells.append([cell_text(c, page, rc[ci] if ci < len(rc) else None, bars) for ci, c in enumerate(row)])
            blocks.append((i, t.bbox[1], 'table', {'page': i, 'ncol': len(cells[0]), 'rows': cells}))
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
    blocks = merge_tables(blocks)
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

    def heading_of(x, cover_ok=False):
        t = x['text']
        if not (x['bold'] and len(t) <= 160 and not t.endswith(',')):
            return None
        mh = NUMH.match(t)
        if mh and len(mh.group(1).split('.')) <= 4 and not re.match(r'^\d+(\.\d+)*\.?\s+\d', t):
            lvl = len([p for p in mh.group(1).split('.') if p])
            return '#' * min(5, lvl + 2)
        if not cover_ok and t.upper() == t and re.search(r'[A-ZÀ-Ú]{3,}', t):
            return '###'
        return None

    # capa: linhas da página 1 antes do primeiro título numerado em negrito
    cover = set()
    for b in blocks:
        if b[0] != 0:
            break
        if b[2] == 'line':
            l = b[3]
            if heading_of(l, cover_ok=True) and l['x0'] < W * 0.25 and abs((l['x0'] + l['x1']) / 2 - W / 2) > 30:
                break
            cover.add(id(b[3]))

    def cover_join(p, x):
        """Na capa, junta só a continuação de título ou campo quebrado em duas linhas."""
        if p is None or id(p) not in cover or para is None:
            return False
        gap = x['base'] - p['base']
        return (p['size'] == x['size'] and p['bold'] == x['bold'] and 0 < gap <= 2.2 * x['size']
                and not re.search(r'[.:;]$', para.rstrip())
                and (x['text'][:1].islower() or p['x1'] - p['x0'] >= 0.55 * W
                     or re.search(r'(^|\s)[a-zà-ú]+$', para.rstrip()) is not None))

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
        if x.get('_omarc'):
            MARCADORES_O[0] += 1
        m = SUM.match(t)
        if m and pg > 0:
            flush(); sumario.append((m.group(1).strip(), m.group(2))); prevl = x; continue
        elif sumario and prevl is not None and not m:
            flush_sum()
        in_cover = id(x) in cover
        heading = None if in_cover else heading_of(x)
        if heading:
            flush()
            if md and md[-1].startswith('#') and prevl is not None and prevl.get('_h') and prevl['_h'] == heading and x['base'] - prevl['base'] < lead * 1.6:
                md[-1] += ' ' + t
            else:
                md.append(f'{heading} {t}')
            x['_h'] = heading; prevl = x; continue
        new = para is None or prevl is None
        if in_cover:
            new = not cover_join(prevl, x)
        elif not new:
            gap = x['base'] - prevl['base'] if pg == prevl.get('_pg', pg) else None
            prev_text = para.rstrip()
            if gap is not None:
                new = (gap > lead * 1.6 or (x.get('bold_start') and prevl.get('bold_start') and prevl['x1'] < rmax - 40) or x['x0'] > margin + 8 and x['x0'] - prevl['x0'] > 4
                       or BUL.match(t) is not None
                       or (prevl['x1'] < rmax - 40 and re.search(r'[.:;!?]$', prev_text))
                       or abs(x['size'] - prevl['size']) >= 2)
                # recuo pendente (continuação de item numerado ou de lista alinhada ao texto do item):
                # começa por minúscula, sem espaço maior e o anterior não fechou a frase (v1.66.0)
                if (new and gap <= lead * 1.6 and t[:1].islower() and BUL.match(t) is None
                        and abs(x['size'] - prevl['size']) < 2 and re.search(r'[.:;!?]$', prev_text) is None):
                    new = False
            else:  # quebra de página
                new = (BUL.match(t) is not None or re.search(r'[.:;!?]$', prev_text) is not None
                       or x['x0'] > margin + 8)
                # começa por minúscula e o parágrafo anterior não fechou a frase: continua (v1.66.0)
                if new and t[:1].islower() and BUL.match(t) is None and re.search(r'[.:;!?]$', prev_text) is None:
                    new = False
        if new:
            flush(); para = t
        else:
            para = para + t if para.endswith('-') and not para.endswith(' -') else para + ' ' + t
        x['_pg'] = pg; prevl = x
    flush(); flush_sum()
    body = nfc('\n\n'.join(md) + '\n')
    open(out, 'w', encoding='utf-8').write(body)
    open(out + '.removidos', 'w', encoding='utf-8').write('\n'.join(removed) + '\n')
    open(out + '.glifos', 'w', encoding='utf-8').write('\n'.join(GLIFOS_LOG) + '\n')
    # conferência
    def words(s):
        return Counter(re.findall(r'\w+', unicodedata.normalize('NFKC', s).lower()))
    # normalização dos dois lados (v1.66.0): ligaduras desfeitas e "o" marcador descontado
    pdf_txt = nfc(glifos(' '.join(p.get_text() for p in doc).translate(LIGADURAS), log=False))
    a = words(pdf_txt) - words(nfc(' '.join(removed).translate(LIGADURAS)))
    a['o'] -= MARCADORES_O[0]
    a = +a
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
