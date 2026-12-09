#!/usr/bin/env python3
"""Extrator do grupo 2 (lote 2026-12-08) para notas do SEI-GDF exportadas pelo próprio SEI ("Gerar PDF",
producer wkhtmltopdf). Não é cópia ajustada do onda6_sei.py: é uma rotina própria, guardada para o rastro.

Uso: python3 g2_wk.py <pdf> <saida.md> [--trocas trocas.json] [--sem-tabelas]

- linhas visuais: trechos na mesma altura (±3 pt) formam uma linha, ordenados por x;
- rodapé do wkhtmltopdf ("Nota Técnica N (SEI) SEI <processo> / pg. N", Helvetica 10 no pé) sai do
  corpo e da conferência (gravado em <saida>.removidos);
- parágrafo novo quando a linha anterior termina antes da margem direita (texto justificado: a última
  linha do parágrafo é curta; a margem é o fim de linha mais frequente da página), quando a distância de topo a topo passa de 19 pt (entrelinha simples
  ~15,5 pt), ou quando a linha começa por rótulo de item ("a. ", "ii. ", "1) ", "3.1) ", "1. ");
  na quebra de página, a primeira linha continua o parágrafo se a última linha da página anterior
  chegou à margem direita;
- hífen no fim da linha é hífen real (HTML): junta sem espaço e mantém;
- linha toda em negrito, curta e em maiúsculas, vira título ###;
- tabelas: page.find_tables(); o texto dentro da área da tabela sai das linhas e a tabela entra em
  Markdown na posição vertical dela (salvo --sem-tabelas);
- trocas: lista JSON de [regex, substituição] aplicada ao texto (ligaduras da Calibri trocadas por
  letra ou algarismo no wkhtmltopdf, diferentes em cada arquivo), depois das ligaduras Unicode
  (Ɵ, Ʃ, İ, ﬁ, ﬂ) e da normalização NFC; a conferência aplica as mesmas trocas ao texto do PDF.
"""
import json, re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
ROTULO = re.compile(r'^(\(?[a-z]{1,2}[.)]\s|[ivxl]{1,5}\.\s|\d+(\.\d+)*[.)]\s?\S|\d+(\.\d+)*\)\s)')
RODAPE = re.compile(r'/ pg\. \d+\s*$')


def norm(t, trocas):
    t = unicodedata.normalize('NFC', t.translate(LIG)).replace('ı́', 'í')
    for a, b in trocas:
        t = re.sub(a, b, t)
    return t


def linhas_pagina(page):
    spans = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip():
                    spans.append(s)
    spans.sort(key=lambda s: (s['bbox'][1], s['bbox'][0]))
    linhas = []
    for s in spans:
        cy = (s['bbox'][1] + s['bbox'][3]) / 2
        for L in linhas:
            if abs(L['cy'] - cy) <= 3:
                L['spans'].append(s)
                break
        else:
            linhas.append({'cy': cy, 'spans': [s]})
    out = []
    for L in linhas:
        ss = sorted(L['spans'], key=lambda s: s['bbox'][0])
        txt = ''
        prev = None
        for s in ss:
            if prev is not None and s['bbox'][0] - prev > 1.5 and not txt.endswith(' ') and not s['text'].startswith(' '):
                txt += ' '
            txt += s['text']
            prev = s['bbox'][2]
        out.append({
            'x0': min(s['bbox'][0] for s in ss), 'x1': max(s['bbox'][2] for s in ss),
            'y0': min(s['bbox'][1] for s in ss), 'y1': max(s['bbox'][3] for s in ss),
            'txt': re.sub(r'\s+', ' ', txt).strip(),
            'bold': all(('Bold' in s['font'] or s['flags'] & 16) for s in ss if s['text'].strip()),
            'font': ss[0]['font'], 'size': ss[0]['size'],
        })
    out.sort(key=lambda L: L['y0'])
    return out


def tabela_md(t, trocas):
    rows = t.extract()
    rows = [[norm(re.sub(r'\s+', ' ', (c or '')).strip(), trocas).replace('|', '\\|') for c in r] for r in rows]
    if not rows:
        return ''
    n = max(len(r) for r in rows)
    md = ['| ' + ' | '.join(rows[0] + [''] * (n - len(rows[0]))) + ' |', '|' + '---|' * n]
    for r in rows[1:]:
        md.append('| ' + ' | '.join(r + [''] * (n - len(r))) + ' |')
    return '\n'.join(md)


def main():
    a = sys.argv[1:]
    pdf, saida = a[0], a[1]
    trocas = []
    if '--trocas' in a:
        trocas = json.load(open(a[a.index('--trocas') + 1]))
    sem_tab = '--sem-tabelas' in a
    doc = pymupdf.open(pdf)
    blocos = []  # lista de parágrafos/tabelas
    removidos = []
    cont = False  # parágrafo aberto pode continuar
    for pno, page in enumerate(doc):
        L = linhas_pagina(page)
        corpo = []
        for l in L:
            if l['y0'] > page.rect.height - 35 and RODAPE.search(l['txt']):
                removidos.append(l['txt'])
                continue
            corpo.append(l)
        tabs = [] if sem_tab else page.find_tables().tables
        itens = []
        for t in tabs:
            r = pymupdf.Rect(t.bbox)
            itens.append(('tab', max(r.y0, 0), t))
        for l in corpo:
            cx, cy = (l['x0'] + l['x1']) / 2, (l['y0'] + l['y1']) / 2
            if any(pymupdf.Rect(t.bbox).contains(pymupdf.Point(cx, cy)) for t in tabs):
                continue
            itens.append(('lin', l['y0'], l))
        itens.sort(key=lambda x: x[1])
        # margem direita do texto justificado: o fim de linha mais frequente (arredondado a 2 pt) entre as
        # linhas que passam de 60% da largura da página (uma linha mais longa, como um endereço, não a desloca)
        fins = Counter(round(l['x1'] / 2) * 2 for k, _, l in itens if k == 'lin' and l['x1'] > page.rect.width * .6)
        rmarg = fins.most_common(1)[0][0] if fins else 550
        prev = None
        for kind, y, obj in itens:
            if kind == 'tab':
                blocos.append({'tipo': 'tab', 'txt': tabela_md(obj, trocas)})
                prev = None
                cont = False
                continue
            l = obj
            t = norm(l['txt'], trocas)
            novo = True
            if prev is None:
                novo = not (cont and blocos and blocos[-1]['tipo'] == 'par' and not ROTULO.match(t))
            else:
                gap = l['y0'] - prev['y0']
                curta = prev['x1'] < rmarg - 25
                novo = curta or gap > 19 or bool(ROTULO.match(t)) or prev['bold'] != l['bold']
            if novo:
                tipo = 'par'
                if l['bold'] and len(t) < 90 and t.upper() == t and re.search('[A-ZÀ-Ú]', t):
                    tipo = 'tit'
                blocos.append({'tipo': tipo, 'txt': t})
            else:
                b = blocos[-1]
                if b['txt'].endswith('-') and not b['txt'].endswith(' -'):
                    b['txt'] += t
                else:
                    b['txt'] += ' ' + t
            prev = l
        cont = prev is not None and prev['x1'] >= rmarg - 25
    md = []
    for b in blocos:
        if b['tipo'] == 'tit':
            md.append('### ' + b['txt'])
        else:
            md.append(b['txt'])
    open(saida, 'w').write('\n\n'.join(md) + '\n')
    open(saida + '.removidos', 'w').write('\n'.join(removidos) + '\n')
    # conferência
    pdf_txt = []
    for page in doc:
        for l in linhas_pagina(page):
            if l['y0'] > page.rect.height - 35 and RODAPE.search(l['txt']):
                continue
            pdf_txt.append(norm(l['txt'], trocas))
    cp = Counter(re.findall(r'\w+', '\n'.join(pdf_txt)))
    mdt = re.sub(r'^#+ |\|', ' ', '\n'.join(md), flags=re.M)
    cm = Counter(re.findall(r'\w+', mdt))
    print(f'paginas={doc.page_count} palavras_pdf={sum(cp.values())} faltando={sum((cp-cm).values())} sobrando={sum((cm-cp).values())} rodape_retirado={len(removidos)}')
    print('faltando:', dict(cp - cm))
    print('sobrando:', dict(cm - cp))


if __name__ == '__main__':
    main()
