#!/usr/bin/env python3
"""Extrator de notas técnicas e informativas do SEI-GDF impressas pelo navegador (Onda 6).

CÓPIA AJUSTADA DO GRUPO 9 (lote 2026-12-12), base onda6_sei_g6_wk_lig.py do grupo 6 (mesmo lote, cópia
guardada em revisoes/onda6-lotes/2026-12-12/extratores/grupo6/): (g) figuras de conteúdo (imagens com mais de
150 px de lado; ficam de fora o brasão e os selos de assinatura do SEI) entram no fluxo do texto na altura em que
estão na página, com o marcador "> [Imagem identificada na página N — figura]", o link para
<assets>/<ID>/pNNN-figura-K.<ext> (com --id e --assets, a imagem é gravada no formato original) e
"_Texto da figura:_ [LEITURA VISUAL PENDENTE]"; as três linhas saem da conferência; (h) --linha-cheia: linha que
chega à margem direita (a menos de 8 pt da borda usada) seguida de linha na mesma margem esquerda, no mesmo tamanho
de fonte, continua o parágrafo mesmo com entrelinha maior que 3 pt (referências bibliográficas em corpo 10 com
entrelinha de 17 pt, que o extrator partia a cada linha); (i) moldura de uma célula só (quadro desenhado em volta de
uma lista ou de um parágrafo) não vira tabela: o texto segue o fluxo normal, com os marcadores de lista.

CÓPIA AJUSTADA DO GRUPO 5 (lote 2026-12-12), base onda6_sei_g1_wk.py do grupo 1 (lote 2026-12-09): lê o texto
sem o corte na borda da página (TEXT_MEDIABOX_CLIP desligado e clip infinito), para recuperar o fim das linhas
que o wkhtmltopdf grava além da margem direita.

CÓPIA AJUSTADA DO GRUPO 1 (lote 2026-12-09), base onda6_sei_g1_grade.py (lote 2026-12-08): para os PDFs
que o SEI exporta pelo wkhtmltopdf ("Nota Técnica 3 (157260338) SEI 00060-.../2024-26 / pg. N"):
(a) tira o rodapé do SEI "<documento> (<nº SEI>) SEI <processo> / pg. N" da faixa de baixo (sai também do
PDF na conferência); (b) tira os caracteres de direção U+202C/U+202D e o \r; (c) desfaz a ligadura "ti"
gravada como "=" entre letras ("a=vidades"); (d) junta a tabela que continua na página seguinte (primeiro
elemento da página, mesmo número de colunas da última tabela da página anterior, sem cabeçalho novo);
(e) --quebra-autor: no texto alinhado à esquerda, abre parágrafo quando a primeira palavra da linha caberia no fim da
linha anterior (a quebra foi do autor; lista gravada em <saida>.quebras para revisão); (f) --paginas A-B limita as páginas lidas (as do anexo em planilha são lidas à parte).

CÓPIA AJUSTADA DO GRUPO 1 (lote 2026-12-08), base ferramentas/onda6_sei.py: lê as tabelas do SEI pela
grade desenhada (segmentos horizontais e verticais finos de get_drawings(), inclusive as bordas
traçadas como contorno de preenchimento, que page.find_tables() não reconhece), monta as células
(mescladas quando falta o traço entre elas), atribui cada palavra à célula do seu centro, retira
essas linhas do fluxo de texto e põe a tabela Markdown no lugar (uma tabela por página, §WEB regra 5).

Uso:
    python3 ferramentas/onda6_sei.py <arquivo.pdf> <saida_corpo.md> [--relatorio]

As linhas retiradas (cabeçalho e rodapé de impressão) ficam em <saida_corpo.md>.removidos e
saem também do PDF na conferência.

Gera o corpo (Seção 4 da skill de transcrição) e confere palavra a palavra com o PDF.
Família: documentos do SEI-GDF abertos no visualizador do SEI e impressos pelo Chrome
(producer "Skia/PDF"). Regras:
- cabeçalho e rodapé de impressão do Chrome saem do corpo: na faixa de cima (linha que termina
  até 27 pt do topo), a data e hora ("11/11/2019", "01/12/2026 10:22", "1/12/26, 10:22 AM") e,
  na mesma página, o título da página ao lado dela; na faixa de baixo (linha que começa a menos
  de 30 pt do pé), o endereço ("https://…", "file://…", "about:blank") e o contador "n/N".
  O texto do documento do SEI (brasão, cabeçalho institucional, assinaturas, conferência de
  autenticidade, rodapé do SEI) não é tocado;
- linhas visuais: trechos na mesma altura (±2 pt) formam uma linha; trechos a mais de 60 pt
  de distância na mesma altura viram linhas separadas (ex.: número da nota e data);
- parágrafo novo quando o espaço entre linhas passa de 3 pt, quando a linha começa por
  numeração (1., 5.3.1.), por marcador de lista (quadrado ou bolinha desenhados, de 1 a 4,5 pt,
  quase tão largos quanto altos, à esquerda do começo da linha, a até 120 pt dele, na altura dela — o SEI separa marcador e texto por tabulação larga; v1.56.0), quando
  divide a mesma altura com a linha anterior (salvo número de item sozinho, como "1.", que se junta ao texto da mesma altura; v1.56.0) ou quando é centralizada e não alinhada à
  esquerda com a anterior (o bloco de assinaturas do SEI é alinhado à esquerda no meio da
  página); nos demais casos a linha continua o parágrafo, com espaço (sem espaço depois de
  "?" e "&", para não partir o endereço de conferência do SEI); linha terminada em " -"
  (traço com espaço antes) continua com espaço; linha curta (termina antes de 60 pt da
  margem direita) e terminada em : . ; fecha o parágrafo (campos de formulário);
- hífen no fim da linha é hífen real (impressão do navegador): junta sem espaço e mantém;
- numeração seguida de texto todo em negrito vira título (### no 1º nível, #### abaixo);
  linha isolada em negrito começando por "Anexo" vira ###;
- quebra de página: a primeira linha continua o parágrafo anterior, salvo numeração,
  marcador, título ou parágrafo anterior terminado em . : ;
- brasão do topo e selos de assinatura (imagens) não são transcritos;
- (v1.66.0, decisão EXTRATOR-ONDA6-L2) ligaduras que a fonte Calibri do SEI exporta como
  caractere errado são desfeitas: Ɵ = ti, Ʃ = tt, İ = fí ("diİcil" = difícil), ﬁ = fi, ﬂ = fl
  (e ﬀ, ﬃ, ﬄ); a conferência palavra a palavra desfaz as ligaduras também no texto do PDF;
- (v1.66.0) marcador de lista escrito como caractere no começo da linha (•, ●, ▪, ■, ❖, ➢, ✓,
  ►, marcadores Symbol/Wingdings U+F0B7, U+F0A7, U+F0D8, U+F0FC, U+F076, U+F0D7, U+F0A8) vira
  item "- "; ◦, ○ e o "o" em Courier (segundo nível do Word colado no SEI) viram "  - ". O "o"
  marcador sai do texto e é descontado do PDF na conferência (não é palavra);
- (v1.66.0) linha que começa por minúscula, depois de parágrafo sem pontuação final (. : ; ! ?),
  continua o parágrafo quando não é numeração, marcador nem título: na quebra de página (antes
  a linha recuada, como a do bloco de assinaturas, abria parágrafo) e, na mesma página, quando
  começa na mesma margem da linha anterior (listas com entrelinha dupla).
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf
# (grupo 5, lote 2026-12-12) texto lido sem o corte na borda da página: o wkhtmltopdf grava linhas
# que passam da margem direita (até x=885 numa página de 595 pt), invisíveis na página impressa
CLIPFLAGS = pymupdf.TEXTFLAGS_TEXT & ~pymupdf.TEXT_MEDIABOX_CLIP

NUM = re.compile(r'^(\d+(?:\.\d+)*\.)\s')
# ligaduras sem caractere próprio na fonte do SEI (v1.66.0, EXTRATOR-ONDA6-L2)
LIGADURAS = str.maketrans({'\u202c': '', '\u202d': '', '\r': '', 'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
# marcadores de lista escritos como caractere (v1.66.0)
MARC1 = re.compile('^[•●▪■❖➢✓►\uf0b7\uf0a7\uf0d8\uf0fc\uf076\uf0d7\uf0a8]\\s*')
MARC2 = re.compile('^[◦○]\\s*')
MARCADORES_O = [0]
TABELAS = [0]  # "o" de segundo nível retirados do texto (descontados do PDF na conferência)
# acentos compostos (v1.71.0, decisão UNICODE-ONDA6-L4): o PDF às vezes grava a letra e o acento
# separados (NFD: 'ça' + '̃o'; 'ı' sem ponto + '́'); o texto sai em NFC e 'ı' + acento vira 'í'
def nfc(s):
    # ligadura "ti" do wkhtmltopdf gravada como "=" (g1, 2026-12-09); endereços (com "_", "&", "?") ficam
    s = re.sub(r'\S+', lambda m: m.group() if re.search(r'[_&?]|://', m.group()) else
               re.sub(r'(?<=[a-záéíóúâêôãõç])=(?=[a-záéíóúâêôãõç])', 'ti', m.group()), s)
    return unicodedata.normalize('NFC', re.sub('\u0131(?=[\u0300-\u036f])', 'i', s))


def continua(paras, t, num, is_bullet, heading):
    """Linha que começa por minúscula e continua parágrafo sem pontuação final (v1.66.0)."""
    if not paras or num or is_bullet or heading or paras[-1]['kind'] in ('h', 'tab'):
        return False
    return t[:1].islower() and re.search(r'[.:;!?]$', paras[-1]['text'].rstrip()) is None


def same_row_num(paras, prev, ln, t):
    # número de item sozinho ("1.") seguido, na mesma altura, do texto separado por tabulação larga
    return bool(paras) and prev is not None and ln['y0'] < prev['y1'] - 1 and ln['x0'] > prev['x1'] and re.fullmatch(r'\d+(\.\d+)*\.', paras[-1]['text'].strip()) is not None


def visual_lines(page):
    spans = []
    for b in page.get_text('dict', flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_MEDIABOX_CLIP, clip=pymupdf.INFINITE_RECT())['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip() or s['text'] == '\xa0':
                    spans.append(s)
    spans.sort(key=lambda s: (round(s['bbox'][1]), s['bbox'][0]))
    rows = []
    for s in spans:
        y = s['bbox'][1]
        for r in rows:
            if abs(r['y0'] - y) <= 2 and s['bbox'][0] - r['x1'] < 60:
                r['spans'].append(s); r['x1'] = max(r['x1'], s['bbox'][2]); r['y1'] = max(r['y1'], s['bbox'][3])
                break
        else:
            rows.append({'y0': y, 'y1': s['bbox'][3], 'x0': s['bbox'][0], 'x1': s['bbox'][2], 'spans': [s]})
    out = []
    for r in rows:
        r['spans'].sort(key=lambda s: s['bbox'][0])
        txt = ''
        prev = None
        for s in r['spans']:
            t = s['text']
            if prev is not None and s['bbox'][0] - prev['bbox'][2] > 1.5 and not txt.endswith(' ') and not t.startswith(' '):
                txt += ' '
            txt += t
            prev = s
        txt = txt.replace('\xa0', ' ')
        txt = re.sub(r' {2,}', ' ', txt).strip().translate(LIGADURAS)
        if not txt:
            continue
        fs = [s for s in r['spans'] if s['text'].strip()]
        r['o_courier'] = len(fs) > 1 and fs[0]['text'].strip() == 'o' and 'Courier' in fs[0]['font']
        bold = [('Bold' in s['font'] or s['flags'] & 16) for s in r['spans'] if s['text'].strip()]
        r['text'] = txt
        r['bold_tail'] = all(bold[1:]) if len(bold) > 1 else all(bold)
        r['all_bold'] = all(bold)
        out.append(r)
    out.sort(key=lambda r: (r['y0'], r['x0']))
    return out


def bullets(page):
    """Marcadores de lista desenhados: quadrados ou bolinhas de 1 a 4,5 pt (o SEI usa 2,1 a 3,75 pt)."""
    out = []
    for d in page.get_drawings():
        rc = d['rect']
        if 1.0 <= rc.width <= 4.5 and 1.0 <= rc.height <= 4.5 and abs(rc.width - rc.height) <= 0.8:
            out.append(rc)
    return out


DATA_HORA = re.compile(r'^\d{1,2}/\d{1,2}/\d{2,4}(,?\s+\d{1,2}:\d{2}(:\d{2})?(\s*[AaPp]\.?\s?[Mm]\.?)?)?$')
ENDERECO = re.compile(r'^(https?://|file://|about:blank)')
CONTADOR = re.compile(r'^\d+\s*/\s*\d+$')
RODAPE_SEI = re.compile(r'\(\d{6,}\)\s+SEI\s+[\d.\-/]+\s*/\s*pg\.\s*\d+$')


def chrome_hf(lines, H):
    """Linhas do cabeçalho e do rodapé de impressão do Chrome (data e hora, título, endereço, n/N)."""
    top = [ln for ln in lines if ln['y1'] <= 27]
    bot = [ln for ln in lines if ln['y0'] >= H - 30]
    out = []
    if any(DATA_HORA.match(ln['text']) for ln in top):
        out += top  # a data e o título da página, lado a lado na faixa de cima
    out += [ln for ln in bot if ENDERECO.match(ln['text']) or CONTADOR.match(ln['text'])]
    # rodapé do SEI exportado pelo wkhtmltopdf (g1, 2026-12-09)
    out += [ln for ln in lines if ln['y0'] >= H - 45 and RODAPE_SEI.search(ln['text']) and ln not in out]
    return out


REMOVED = []
PAGINAS = []


def _segmentos(page):
    hs, vs = [], []
    for dr in page.get_drawings():
        for it in dr['items']:
            if it[0] == 're':
                r = it[1]
                if r.height < 2.5 and r.width > 8:
                    hs.append([r.x0, r.x1, (r.y0 + r.y1) / 2])
                elif r.width < 2.5 and r.height > 8:
                    vs.append([(r.x0 + r.x1) / 2, r.y0, r.y1])
            elif it[0] == 'l':
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1 and abs(a.x - b.x) > 8:
                    hs.append([min(a.x, b.x), max(a.x, b.x), (a.y + b.y) / 2])
                elif abs(a.x - b.x) < 1 and abs(a.y - b.y) > 8:
                    vs.append([(a.x + b.x) / 2, min(a.y, b.y), max(a.y, b.y)])
    return hs, vs


def _cluster(vals, tol):
    vals = sorted(vals); out = []
    for v in vals:
        if out and v - out[-1][-1] <= tol:
            out[-1].append(v)
        else:
            out.append([v])
    return [sum(g) / len(g) for g in out]


def _cobre(segs, fixo, a, b, tol=2.5):
    """fração de [a,b] coberta por segmentos na coordenada fixo"""
    iv = sorted((max(a, s0), min(b, s1)) for f, s0, s1 in segs if abs(f - fixo) <= tol and min(b, s1) > max(a, s0))
    tot, cur = 0, None
    for x0, x1 in iv:
        if cur is None or x0 > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [x0, x1]
        else:
            cur[1] = max(cur[1], x1)
    if cur: tot += cur[1] - cur[0]
    return tot / max(b - a, 0.01)


def tabelas_grade(page):
    hs, vs = _segmentos(page)
    if not hs or not vs:
        return []
    # componentes conexos de segmentos
    segs = [('h', h) for h in hs] + [('v', v) for v in vs]
    n = len(segs); pai = list(range(n))
    def ach(i):
        while pai[i] != i:
            pai[i] = pai[pai[i]]; i = pai[i]
        return i
    def box(sg):
        t, z = sg
        return (z[0], z[2] - 1, z[1], z[2] + 1) if t == 'h' else (z[0] - 1, z[1], z[0] + 1, z[2])
    bx = [box(sg) for sg in segs]
    for i in range(n):
        for j in range(i + 1, n):
            a, b = bx[i], bx[j]
            if a[0] <= b[2] + 2 and b[0] <= a[2] + 2 and a[1] <= b[3] + 2 and b[1] <= a[3] + 2:
                pai[ach(i)] = ach(j)
    grupos = {}
    for i in range(n):
        grupos.setdefault(ach(i), []).append(segs[i])
    tabs = []
    for g in grupos.values():
        gh = [z for t, z in g if t == 'h']; gv = [z for t, z in g if t == 'v']
        if len(gh) < 2 or len(gv) < 2:
            continue
        x0 = min(z[0] for z in gh); x1 = max(z[1] for z in gh)
        y0 = min(z[2] for z in gh); y1 = max(z[2] for z in gh)
        if x1 - x0 < 100 or y1 - y0 < 12:
            continue
        xs = _cluster([z[0] for z in gv] + [x0, x1], 3)
        ys = _cluster([z[2] for z in gh], 2.5)
        xs = [x for x in xs if x0 - 3 <= x <= x1 + 3]
        nr, nc = len(ys) - 1, len(xs) - 1
        if nr < 1 or nc < 1:
            continue
        # união das células sem traço entre elas
        cel = {(r, c): (r, c) for r in range(nr) for c in range(nc)}
        def raiz(k):
            while cel[k] != k:
                k = cel[k]
            return k
        def une(a, b):
            ra, rb = raiz(a), raiz(b)
            if ra != rb:
                if rb < ra: ra, rb = rb, ra
                cel[rb] = ra
        for r in range(nr):
            for c in range(nc - 1):
                if _cobre(gv, xs[c + 1], ys[r], ys[r + 1]) < 0.5:
                    une((r, c), (r, c + 1))
        for r in range(nr - 1):
            for c in range(nc):
                if _cobre([[z[2], z[0], z[1]] for z in gh], ys[r + 1], xs[c], xs[c + 1]) < 0.5:
                    une((r, c), (r + 1, c))
        palavras = {}
        for w in page.get_text('words', flags=pymupdf.TEXTFLAGS_WORDS & ~pymupdf.TEXT_MEDIABOX_CLIP, clip=pymupdf.INFINITE_RECT()):
            cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
            if not (xs[0] < cx < xs[-1] and ys[0] < cy < ys[-1]):
                continue
            c = max(i for i in range(nc) if xs[i] <= cx)
            r = max(i for i in range(nr) if ys[i] <= cy)
            palavras.setdefault(raiz((r, c)), []).append(w)
        texto = {}
        for k, ws in palavras.items():
            ws.sort(key=lambda w: ((w[1] + w[3]) / 2, w[0]))
            linhas = []
            for w in ws:
                cy = (w[1] + w[3]) / 2
                if linhas and abs(linhas[-1][0] - cy) <= 3:
                    linhas[-1][1].append(w)
                else:
                    linhas.append([cy, [w]])
            out = ''
            for _, lw in linhas:
                lt = ' '.join(x[4] for x in sorted(lw, key=lambda w: w[0]))
                if not out:
                    out = lt
                elif out.endswith('-') and not out.endswith(' -'):
                    out += lt
                else:
                    out += ' ' + lt
            texto[k] = nfc(out.translate(LIGADURAS)).replace('|', '\\|')
        linhas_md = []
        for r in range(nr):
            row = [texto.get((r, c), '') if raiz((r, c)) == (r, c) else '' for c in range(nc)]
            if any(x.strip() for x in row):
                linhas_md.append(row)
        if not linhas_md:
            continue
        # colunas sempre vazias saem
        keep = [c for c in range(nc) if any(row[c].strip() for row in linhas_md)]
        linhas_md = [[row[c] for c in keep] for row in linhas_md]
        if len(keep) == 1:
            md = '\n'.join('| ' + row[0] + ' |' if i else '| ' + row[0] + ' |\n|---|' for i, row in enumerate(linhas_md))
        else:
            md = '| ' + ' | '.join(linhas_md[0]) + ' |\n|' + '---|' * len(keep) + '\n' + '\n'.join('| ' + ' | '.join(r) + ' |' for r in linhas_md[1:])
        tabs.append({'bbox': (xs[0], ys[0], xs[-1], ys[-1]), 'md': md})
    tabs.sort(key=lambda t: t['bbox'][1])
    return tabs


CONTINUACOES = [0]
CABE = [False]
CABES = []
CAB_TAB = re.compile(r'CONDIÇÕES CLÍNICAS|CRITÉRIO|SIGTAP')


FIGS = [0]
FIG_ID = [None]
FIG_DIR = [None]
LINHA_CHEIA = [False]


def _ncol(md):
    return md.split('\n')[0].count('|') - 1


def extract(pdf):
    doc = pymupdf.open(pdf)
    paras = []  # dicts: kind, text
    left = 36
    right = 560
    for pno, page in enumerate(doc):
        if PAGINAS and not (PAGINAS[0] <= pno + 1 <= PAGINAS[1]):
            continue
        lines = visual_lines(page)
        hf = chrome_hf(lines, page.rect.height)
        REMOVED.extend(ln['text'] for ln in hf)
        lines = [ln for ln in lines if not any(ln is x for x in hf)]
        bys = bullets(page)
        tabs = tabelas_grade(page)
        # (g9, i) moldura de uma célula só (quadro em volta de uma lista) não é tabela: o texto segue o fluxo
        tabs = [tb for tb in tabs if not (_ncol(tb['md']) == 1 and len(tb['md'].strip().split('\n')) <= 2)]
        def dentro(ln):
            cx, cy = (ln['x0'] + ln['x1']) / 2, (ln['y0'] + ln['y1']) / 2
            return any(tb['bbox'][0] - 2 <= cx <= tb['bbox'][2] + 2 and tb['bbox'][1] - 2 <= cy <= tb['bbox'][3] + 2 for tb in tabs)
        prev = None
        first_on_page = [True]
        _x1 = sorted(ln['x1'] for ln in lines if not dentro(ln))
        borda_dir = _x1[int(len(_x1) * 0.95)] if _x1 else right
        pend = list(tabs)
        for im in page.get_images(full=True):
            if im[2] < 150 and im[3] < 150:
                continue
            try:
                bb = page.get_image_bbox(im)
            except Exception:
                continue
            FIGS[0] += 1
            k = sum(1 for x in pend if x.get('fig')) + 1
            nome = None
            if FIG_ID[0]:
                info = doc.extract_image(im[0])
                nome = f"p{pno+1:03d}-figura-{k}.{info['ext']}"
                if FIG_DIR[0]:
                    import os
                    d = os.path.join(FIG_DIR[0], FIG_ID[0]); os.makedirs(d, exist_ok=True)
                    open(os.path.join(d, nome), 'wb').write(info['image'])
            pend.append({'fig': True, 'bbox': tuple(bb), 'md': f"> [Imagem identificada na página {pno+1} — figura]\n\n![Figura](../assets/{FIG_ID[0]}/{nome})\n\n_Texto da figura:_ [LEITURA VISUAL PENDENTE]"})
        pend.sort(key=lambda x: x['bbox'][1])
        def solta_tabelas(ymax):
            nonlocal prev
            while pend and pend[0]['bbox'][1] < ymax:
                tb = pend.pop(0)
                if tb.get('fig'):
                    paras.append({'kind': 'tab', 'level': None, 'text': tb['md'], 'centered': False, 'fig': True})
                    prev = None
                    continue
                if prev is None and first_on_page[0] and paras and paras[-1]['kind'] == 'tab' and _ncol(paras[-1]['text']) == _ncol(tb['md']) and not CAB_TAB.search(tb['md'].split('\n')[0]):
                    # continuação da tabela da página anterior (g1, 2026-12-09)
                    linhas = tb['md'].split('\n')
                    paras[-1]['text'] += '\n' + '\n'.join([linhas[0]] + linhas[2:])
                    CONTINUACOES[0] += 1
                    first_on_page[0] = False
                    prev = None
                    continue
                first_on_page[0] = False
                paras.append({'kind': 'tab', 'level': None, 'text': tb['md'], 'centered': False})
                TABELAS[0] += 1
                prev = None
        for ln in lines:
            if dentro(ln):
                continue
            solta_tabelas(ln['y0'])
            first_on_page[0] = False
            t = ln['text']
            nivel = 0  # marcador escrito como caractere: 1 = "- ", 2 = "  - "
            if MARC1.match(t):
                t, nivel = MARC1.sub('', t), 1
            elif MARC2.match(t):
                t, nivel = MARC2.sub('', t), 2
            elif ln.get('o_courier'):
                t, nivel = t[1:].lstrip(), 2
                MARCADORES_O[0] += 1
            is_bullet = nivel > 0 or any(ln['y0'] - 1 <= (b.y0 + b.y1) / 2 <= ln['y1'] + 1 and b.x1 <= ln['x0'] + 1 and ln['x0'] - b.x1 < 120
                            for b in bys)
            num = NUM.match(t + ' ')
            centered = ln['x0'] > left + 80 and (ln['x1'] < right - 40)
            heading = None
            if num and ln['bold_tail'] and len(ln['spans']) > 1:
                lvl = num.group(1).count('.')
                heading = '###' if lvl == 1 else '####'
            elif ln['all_bold'] and re.match(r'^Anexo\b', t, re.I):
                heading = '###'
            if prev is None:
                if pno == 0 or not paras:
                    new = True
                else:
                    last = paras[-1]['text']
                    new = bool(num or is_bullet or heading or centered or re.search(r'[.:;]$', last) or paras[-1]['kind'] in ('h', 'tab'))
                    if continua(paras, t, num, is_bullet, heading):
                        new = False  # parágrafo partido na quebra de página (v1.66.0)
            else:
                gap = ln['y0'] - prev['y1']
                same_row = ln['y0'] < prev['y1'] - 1 and ln['x0'] > prev['x1']
                same_block = abs(ln['x0'] - prev['x0']) <= 0.3
                centered_break = centered and not same_block
                short_end = prev['x1'] < right - 60 and re.search(r'[:.;]$', prev['text'])
                # (g1, 2026-12-09) texto alinhado à esquerda: a primeira palavra da linha caberia no fim da
                # anterior, então a quebra é do autor (itens sem pontuação, como "Resultados dos exames")
                cabe = False
                if CABE[0] and t[:1].isupper() or (CABE[0] and t[:1].isdigit()):
                    sp = [x for x in ln['spans'] if x['text'].strip()][0]
                    w1 = (sp['bbox'][2] - sp['bbox'][0]) / max(len(sp['text']), 1) * (len(t.split()[0]) + 1)
                    cabe = prev['x1'] + w1 < borda_dir - 2 and not same_row and gap <= 3
                    if cabe:
                        CABES.append((pno + 1, prev['text'][-40:], t[:40]))
                new = (gap > 3 or same_row or short_end or cabe or bool(num) or is_bullet or centered_break or heading is not None
                       or paras[-1]['kind'] == 'h' or (paras[-1].get('centered') and not same_block))
                if (LINHA_CHEIA[0] and new and gap > 3 and not same_row and same_block and not num and not is_bullet and heading is None
                        and paras[-1]['kind'] == 'p' and prev['x1'] >= borda_dir - 8
                        and abs(prev['spans'][0]['size'] - ln['spans'][0]['size']) < 0.3):
                    new = False  # (g9) linha cheia: o parágrafo continua apesar da entrelinha maior
                if new and not same_row and same_block and continua(paras, t, num, is_bullet, heading):
                    new = False  # mesma margem, começa por minúscula e o anterior não fechou a frase (v1.66.0)
            if new and same_row_num(paras, prev, ln, t):
                paras[-1]['text'] += ' ' + t; prev = ln; continue
            if new:
                kind = 'h' if heading else ('li2' if nivel == 2 else ('li' if is_bullet else 'p'))
                paras.append({'kind': kind, 'level': heading, 'text': t, 'centered': centered})
            else:
                cur = paras[-1]
                if cur['text'].endswith(('-', '?', '&')) and not cur['text'].endswith(' -'):
                    cur['text'] += t
                else:
                    cur['text'] += ' ' + t
            prev = ln
        solta_tabelas(1e9)
    md = []
    for p in paras:
        t = p['text'].strip()
        if p['kind'] == 'h':
            md.append(f"{p['level']} {t}")
        elif p['kind'] == 'li':
            md.append(f"- {t}")
        elif p['kind'] == 'tab':
            md.append(p['text'])
        elif p['kind'] == 'li2':
            md.append(f"  - {t}")
        else:
            md.append(t)
    return '\n\n'.join(md) + '\n', doc


def words(s):
    s = unicodedata.normalize('NFC', s).lower()
    return Counter(re.findall(r'\w+', s))


def conferir(doc, md):
    # normalização dos dois lados (v1.66.0): ligaduras desfeitas e "o" marcador descontado
    pdf_txt = nfc(' '.join(p.get_text(flags=CLIPFLAGS, clip=pymupdf.INFINITE_RECT()) for p in doc if not PAGINAS or PAGINAS[0] <= p.number + 1 <= PAGINAS[1]).translate(LIGADURAS))
    md = re.sub(r'^(> \[Imagem identificada.*|!\[.*|_Texto da figura:_.*)$', '', md, flags=re.M)  # (g9)
    plain = re.sub(r'^#+ |^\s*- ', '', md, flags=re.M)
    a, b = words(pdf_txt) - words(nfc(' '.join(REMOVED).translate(LIGADURAS))), words(plain)
    a['o'] -= MARCADORES_O[0]
    a = +a
    falta = a - b
    sobra = b - a
    return sum(a.values()), falta, sobra


if __name__ == '__main__':
    pdf, out = sys.argv[1], sys.argv[2]
    if '--paginas' in sys.argv:
        a, b = sys.argv[sys.argv.index('--paginas') + 1].split('-')
        PAGINAS[:] = [int(a), int(b)]
    CABE[0] = '--quebra-autor' in sys.argv
    LINHA_CHEIA[0] = '--linha-cheia' in sys.argv
    if '--id' in sys.argv:
        FIG_ID[0] = sys.argv[sys.argv.index('--id') + 1]
    if '--assets' in sys.argv:
        FIG_DIR[0] = sys.argv[sys.argv.index('--assets') + 1]
    md, doc = extract(pdf)
    md = nfc(md)
    open(out, 'w', encoding='utf-8').write(md)
    open(out + '.removidos', 'w', encoding='utf-8').write('\n'.join(REMOVED) + '\n')
    n, falta, sobra = conferir(doc, md)
    print(f'paginas={doc.page_count} figuras={FIGS[0]} tabelas_grade={TABELAS[0]} continuacoes={CONTINUACOES[0]} palavras_pdf={n} faltando={sum(falta.values())} sobrando={sum(sobra.values())} '
          f'cabecalho_rodape_retirados={len(REMOVED)}')
    if CABES:
        open(out + '.quebras', 'w').write('\n'.join(f'p{a}: ...{b!r} || {c!r}...' for a, b, c in CABES) + '\n')
    if falta: print('faltando:', dict(falta.most_common(20)))
    if sobra: print('sobrando:', dict(sobra.most_common(20)))
