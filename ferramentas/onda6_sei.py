#!/usr/bin/env python3
"""Extrator de notas técnicas e informativas do SEI-GDF impressas pelo navegador (Onda 6).

Uso:
    python3 ferramentas/onda6_sei.py <arquivo.pdf> <saida_corpo.md> [--relatorio]

Gera o corpo (Seção 4 da skill de transcrição) e confere palavra a palavra com o PDF.
Família: documentos do SEI-GDF abertos no visualizador do SEI e impressos pelo Chrome
(producer "Skia/PDF"). Regras:
- linhas visuais: trechos na mesma altura (±2 pt) formam uma linha; trechos a mais de 60 pt
  de distância na mesma altura viram linhas separadas (ex.: número da nota e data);
- parágrafo novo quando o espaço entre linhas passa de 3 pt, quando a linha começa por
  numeração (1., 5.3.1.), por marcador de lista (quadradinho desenhado de ~2 pt), quando
  divide a mesma altura com a linha anterior ou quando é centralizada e não alinhada à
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
- brasão do topo e selos de assinatura (imagens) não são transcritos.
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

NUM = re.compile(r'^(\d+(?:\.\d+)*\.)\s')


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
        txt = re.sub(r' {2,}', ' ', txt).strip()
        if not txt:
            continue
        bold = [('Bold' in s['font'] or s['flags'] & 16) for s in r['spans'] if s['text'].strip()]
        r['text'] = txt
        r['bold_tail'] = all(bold[1:]) if len(bold) > 1 else all(bold)
        r['all_bold'] = all(bold)
        out.append(r)
    out.sort(key=lambda r: (r['y0'], r['x0']))
    return out


def bullets(page):
    ys = []
    for d in page.get_drawings():
        rc = d['rect']
        if rc.width < 3.5 and rc.height < 3.5 and rc.width > 0.8:
            ys.append((rc.y0 + rc.y1) / 2)
    return ys


def extract(pdf):
    doc = pymupdf.open(pdf)
    paras = []  # dicts: kind, text
    left = 36
    right = 560
    for pno, page in enumerate(doc):
        lines = visual_lines(page)
        bys = bullets(page)
        prev = None
        for ln in lines:
            t = ln['text']
            is_bullet = any(ln['y0'] - 1 <= by <= ln['y1'] + 1 for by in bys)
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
            else:
                gap = ln['y0'] - prev['y1']
                same_row = ln['y0'] < prev['y1'] - 1 and ln['x0'] > prev['x1']
                same_block = abs(ln['x0'] - prev['x0']) <= 0.3
                centered_break = centered and not same_block
                short_end = prev['x1'] < right - 60 and re.search(r'[:.;]$', prev['text'])
                new = (gap > 3 or same_row or short_end or bool(num) or is_bullet or centered_break or heading is not None
                       or paras[-1]['kind'] == 'h' or (paras[-1].get('centered') and not same_block))
            if new:
                kind = 'h' if heading else ('li' if is_bullet else 'p')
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
        else:
            md.append(t)
    return '\n\n'.join(md) + '\n', doc


def words(s):
    s = unicodedata.normalize('NFC', s).lower()
    return Counter(re.findall(r'\w+', s))


def conferir(doc, md):
    pdf_txt = ' '.join(p.get_text() for p in doc)
    plain = re.sub(r'^#+ |^- ', '', md, flags=re.M)
    a, b = words(pdf_txt), words(plain)
    falta = a - b
    sobra = b - a
    return sum(a.values()), falta, sobra


if __name__ == '__main__':
    pdf, out = sys.argv[1], sys.argv[2]
    md, doc = extract(pdf)
    open(out, 'w', encoding='utf-8').write(md)
    n, falta, sobra = conferir(doc, md)
    print(f'paginas={doc.page_count} palavras_pdf={n} faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
    if falta: print('faltando:', dict(falta.most_common(20)))
    if sobra: print('sobrando:', dict(sobra.most_common(20)))
