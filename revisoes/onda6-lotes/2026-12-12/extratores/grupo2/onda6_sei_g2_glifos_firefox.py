#!/usr/bin/env python3
"""Extrator de notas técnicas e informativas do SEI-GDF impressas pelo navegador (Onda 6).

CÓPIA AJUSTADA DO GRUPO 2 (lote de 12/12/2026), base ferramentas/onda6_sei.py:
- (g2-a) impressão pelo Firefox (producer "cairo"): título da página e endereço na faixa de cima
  (linha que termina até 12 pt do topo) e "n of N" e data e hora na faixa de baixo saem do corpo;
- (g2-b) glifos de ligadura gravados como caractere de controle (U+0001 a U+001F, inclusive \r) pelo
  Calibri exportado pelo Firefox: cada ocorrência é resolvida pela palavra, testando "ti", "tí",
  "tt", "fi", "fí", "ft" e "tti" contra o dicionário português (pyspellchecker) e as palavras do
  próprio documento ("http"/"https" para os endereços); escolhas e casos sem solução vão para
  <saida>.glifos para conferência visual; a mesma resolução vale no texto do PDF da conferência.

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

NUM = re.compile(r'^(\d+(?:\.\d+)*\.)\s')
# ligaduras sem caractere próprio na fonte do SEI (v1.66.0, EXTRATOR-ONDA6-L2)
LIGADURAS = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
# marcadores de lista escritos como caractere (v1.66.0)
MARC1 = re.compile('^[•●▪■❖➢✓►\uf0b7\uf0a7\uf0d8\uf0fc\uf076\uf0d7\uf0a8]\\s*')
MARC2 = re.compile('^[◦○]\\s*')
MARCADORES_O = [0]  # "o" de segundo nível retirados do texto (descontados do PDF na conferência)
# acentos compostos (v1.71.0, decisão UNICODE-ONDA6-L4): o PDF às vezes grava a letra e o acento
# separados (NFD: 'ça' + '̃o'; 'ı' sem ponto + '́'); o texto sai em NFC e 'ı' + acento vira 'í'
def nfc(s):
    return unicodedata.normalize('NFC', re.sub('\u0131(?=[\u0300-\u036f])', 'i', s))


CTRL = re.compile('[\x01-\x08\x0b\x0c\x0d\x0e-\x1f]')
CANDIDATOS = ['ti', 'tí', 'tt', 'fi', 'fí', 'ft', 'tti']
VOCAB = set()
GLIFOS_LOG = []
_SPELL = []


def _valida(w):
    w = w.lower()
    if w in VOCAB or w in ('http', 'https'):
        return True
    if not _SPELL:
        from spellchecker import SpellChecker
        _SPELL.append(SpellChecker(language='pt'))
    return w in _SPELL[0]


def glifos(t, log=True):
    """(g2-b) resolve os caracteres de controle de ligadura palavra a palavra."""
    if not CTRL.search(t):
        return t
    def rep(m):
        w = m.group(0)
        partes = CTRL.split(w)
        n = len(partes) - 1
        import itertools
        validos = []
        for comb in itertools.product(CANDIDATOS, repeat=n):
            cand = partes[0] + ''.join(c + partes[i + 1] for i, c in enumerate(comb))
            if all(_valida(x) for x in re.findall(r'[^\W\d_]+', cand) if len(x) > 1):
                validos.append(cand)
        if validos:
            # o mais frequente: no documento primeiro, depois no dicionário
            cand = max(validos, key=lambda c: (sum(c.lower() == v for v in VOCAB), max((_SPELL[0].word_usage_frequency(x.lower()) if _SPELL else 0) for x in re.findall(r'[^\W\d_]+', c) or [''])))
            if log: GLIFOS_LOG.append(f'{w!r} -> {cand}' + (f'  (outras: {", ".join(v for v in validos if v != cand)})' if len(validos) > 1 else ''))
            return cand
        cand = CTRL.sub('ti', w)
        if log: GLIFOS_LOG.append(f'SEM SOLUÇÃO {w!r} -> {cand}')
        return cand
    return re.sub(r'[\w\x01-\x08\x0b-\x1f:/.<-]*[\x01-\x08\x0b\x0c\x0d\x0e-\x1f][\w\x01-\x08\x0b-\x1f]*', rep, t)


def continua(paras, t, num, is_bullet, heading):
    """Linha que começa por minúscula e continua parágrafo sem pontuação final (v1.66.0)."""
    if not paras or num or is_bullet or heading or paras[-1]['kind'] == 'h':
        return False
    return t[:1].islower() and re.search(r'[.:;!?]$', paras[-1]['text'].rstrip()) is None


def same_row_num(paras, prev, ln, t):
    # número de item sozinho ("1.") seguido, na mesma altura, do texto separado por tabulação larga
    return bool(paras) and prev is not None and ln['y0'] < prev['y1'] - 1 and ln['x0'] > prev['x1'] and re.fullmatch(r'\d+(\.\d+)*\.', paras[-1]['text'].strip()) is not None


def visual_lines(page):
    spans = []
    for b in page.get_text('dict')['blocks']:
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
        txt = re.sub(r' {2,}', ' ', glifos(txt.translate(LIGADURAS))).strip()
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


def chrome_hf(lines, H):
    """Linhas do cabeçalho e do rodapé de impressão do Chrome (data e hora, título, endereço, n/N)."""
    top = [ln for ln in lines if ln['y1'] <= 27]
    bot = [ln for ln in lines if ln['y0'] >= H - 30]
    out = []
    if any(DATA_HORA.match(ln['text']) for ln in top):
        out += top  # a data e o título da página, lado a lado na faixa de cima
    out += [ln for ln in bot if ENDERECO.match(ln['text']) or CONTADOR.match(ln['text'])]
    # (g2-a) Firefox: título e endereço no alto (até 12 pt), "n of N" e data e hora no pé
    top_ff = [ln for ln in lines if ln['y1'] <= 12]
    if any(ENDERECO.match(ln['text']) for ln in top_ff):
        out += [ln for ln in top_ff if not any(ln is x for x in out)]
    bot_ff = [ln for ln in lines if ln['y0'] >= H - 12]
    out += [ln for ln in bot_ff if (re.match(r'^\d+ of \d+$', ln['text']) or DATA_HORA.match(ln['text'])) and not any(ln is x for x in out)]
    return out


REMOVED = []


def extract(pdf):
    doc = pymupdf.open(pdf)
    paras = []  # dicts: kind, text
    left = 36
    right = 560
    for pno, page in enumerate(doc):
        lines = visual_lines(page)
        hf = chrome_hf(lines, page.rect.height)
        REMOVED.extend(ln['text'] for ln in hf)
        lines = [ln for ln in lines if not any(ln is x for x in hf)]
        bys = bullets(page)
        prev = None
        for ln in lines:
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
                    new = bool(num or is_bullet or heading or centered or re.search(r'[.:;]$', last) or paras[-1]['kind'] == 'h')
                    if continua(paras, t, num, is_bullet, heading):
                        new = False  # parágrafo partido na quebra de página (v1.66.0)
            else:
                gap = ln['y0'] - prev['y1']
                same_row = ln['y0'] < prev['y1'] - 1 and ln['x0'] > prev['x1']
                same_block = abs(ln['x0'] - prev['x0']) <= 0.3
                centered_break = centered and not same_block
                short_end = prev['x1'] < right - 60 and re.search(r'[:.;]$', prev['text'])
                new = (gap > 3 or same_row or short_end or bool(num) or is_bullet or centered_break or heading is not None
                       or paras[-1]['kind'] == 'h' or (paras[-1].get('centered') and not same_block))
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
    md = []
    for p in paras:
        t = p['text'].strip()
        if p['kind'] == 'h':
            md.append(f"{p['level']} {t}")
        elif p['kind'] == 'li':
            md.append(f"- {t}")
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
    pdf_txt = nfc(glifos(' '.join(p.get_text() for p in doc).translate(LIGADURAS), log=False))
    plain = re.sub(r'^#+ |^\s*- ', '', md, flags=re.M)
    a, b = words(pdf_txt) - words(nfc(glifos(' '.join(REMOVED), log=False).translate(LIGADURAS))), words(plain)
    a['o'] -= MARCADORES_O[0]
    a = +a
    falta = a - b
    sobra = b - a
    return sum(a.values()), falta, sobra


if __name__ == '__main__':
    pdf, out = sys.argv[1], sys.argv[2]
    _d = pymupdf.open(pdf)
    for _p in _d:
        for _w in re.findall(r'[^\W\d_]+', _p.get_text()):
            pass
    # vocabulário do próprio documento: palavras inteiras (sem caractere de controle colado)
    for _p in _d:
        for _w in re.split(r'\s+', _p.get_text()):
            if not CTRL.search(_w):
                VOCAB.update(x.lower() for x in re.findall(r'[^\W\d_]+', _w.translate(LIGADURAS)))
    md, doc = extract(pdf)
    md = nfc(md)
    open(out, 'w', encoding='utf-8').write(md)
    open(out + '.removidos', 'w', encoding='utf-8').write('\n'.join(REMOVED) + '\n')
    open(out + '.glifos', 'w', encoding='utf-8').write('\n'.join(GLIFOS_LOG) + '\n')
    n, falta, sobra = conferir(doc, md)
    print(f'paginas={doc.page_count} palavras_pdf={n} faltando={sum(falta.values())} sobrando={sum(sobra.values())} '
          f'cabecalho_rodape_retirados={len(REMOVED)}')
    if falta: print('faltando:', dict(falta.most_common(20)))
    if sobra: print('sobrando:', dict(sobra.most_common(20)))
