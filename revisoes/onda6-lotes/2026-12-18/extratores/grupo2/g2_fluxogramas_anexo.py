#!/usr/bin/env python3
"""Grupo 2, lote de 18/12/2026 — texto do anexo de fluxogramas (R6-0242) do Protocolo de
Atenção à Saúde da Mulher no Pré-natal, Puerpério e Cuidados ao Recém-nascido (2017).

Uso: python3 g2_fluxogramas_anexo.py <anexo-limpo.pdf> <saida.md> <dir_assets> <prefixo_link>

O anexo é um documento do Word com fluxogramas desenhados em vetor (caixas preenchidas com
texto por cima) intercalados com páginas de notas (um cartão preenchido, com as notas
numeradas). Script próprio desta obra, não é cópia ajustada de extrator do repositório:
- página de fluxograma (título "FLUXOGRAMA N – …" e várias caixas preenchidas): recorta a
  área do desenho em 200 dpi (anexo-pNNN-figura-N.png) e lista o texto de cada caixa
  (cada linha vai para a menor caixa preenchida que contém o seu centro), em ordem de
  leitura (faixas de 12 pt de cima para baixo, da esquerda para a direita); itens com
  marcador "•" dentro de uma caixa viram sublista. As setas não têm texto e não são
  reproduzidas;
- página de notas: o número sobrescrito (fonte < 7 pt) abre nota nova (vira ¹²³ no
  começo do parágrafo), linha que começa por "- " ou "•" abre item de lista, e as
  demais continuam a anterior (hífen no fim da linha é hífen real);
- chamadas sobrescritas no meio do texto viram ¹²³ coladas à palavra anterior;
- texto em NFC, sem U+200B.
"""
import re, sys, os, unicodedata
import pymupdf

SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
BUL = '•●\uf0b7\uf02d'

def nfc(s):
    return unicodedata.normalize('NFC', s.replace('\u200b', ''))

def lines_of(page):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            sp = [x for x in l['spans'] if x['text'].strip()]
            if not sp:
                continue
            txt = ''
            for i, x in enumerate(l['spans']):
                t = x['text']
                if x['size'] < 7 and re.fullmatch(r'\s*[\d,\-–]+\s*', t) and t.strip():
                    txt = txt.rstrip() + t.strip().translate(SUP) if i else t.strip().translate(SUP) + ' '
                else:
                    txt += t
            r = pymupdf.Rect(l['bbox'])
            out.append({'r': r, 't': nfc(re.sub(r'\s+', ' ', txt).strip()), 'x0': r.x0})
    # junta trechos na mesma linha visual (mesma base ±2,5 pt) dentro da mesma caixa depois
    return out

def shapes(page):
    sh = []
    for d in page.get_drawings():
        r = d['rect']
        if d.get('fill') and r.width > 15 and r.height > 8:
            sh.append(pymupdf.Rect(r))
    return sh

def merge_rows(ls):
    ls = sorted(ls, key=lambda l: (round(l['r'].y1), l['r'].x0))
    rows = []
    for l in ls:
        if rows and abs(rows[-1]['r'].y1 - l['r'].y1) < 2.5:
            rows[-1]['t'] += ' ' + l['t']; rows[-1]['r'] |= l['r']
        else:
            rows.append(dict(l))
    return rows

def join(a, b):
    return a + b if a.endswith('-') and not a.endswith(' -') else a + ' ' + b

def notes_text(rows):
    paras = []
    for r in rows:
        t = r['t']
        if re.match(r'^[⁰¹²³⁴⁵⁶⁷⁸⁹]+ ', t) or t[:1] in BUL or t.startswith('- ') or not paras:
            if t[:1] in BUL:
                t = '- ' + t[1:].strip()
            paras.append(t)
        else:
            paras[-1] = join(paras[-1], t)
    return paras

def main():
    src, out, adir, pref = sys.argv[1:5]
    doc = pymupdf.open(src)
    os.makedirs(adir, exist_ok=True)
    md = []; fig = 0
    for page in doc:
        pn = page.number + 1
        ls = lines_of(page)
        sh = shapes(page)
        titulo = [l for l in ls if l['t'].startswith('FLUXOGRAMA ')]
        if len(sh) >= 5:
            # título (pode ocupar duas linhas)
            tl = [l for l in ls if titulo and abs(l['r'].y0 - titulo[0]['r'].y0) < 30 and not any(s.contains(pymupdf.Point((l['r'].x0+l['r'].x1)/2, (l['r'].y0+l['r'].y1)/2)) for s in sh)]
            tl = sorted(tl, key=lambda l: l['r'].y0)
            ttxt = ' '.join(l['t'] for l in tl)
            md.append('#### ' + ttxt)
            area = pymupdf.Rect()
            for s in sh: area |= s
            for d in page.get_drawings(): 
                if d['rect'].y0 > (tl[-1]['r'].y1 if tl else 0): area |= d['rect']
            area = (area + (-6, -6, 6, 6)) & page.rect
            fig += 1
            nome = f'anexo-p{pn:03d}-figura-{fig}.png'
            pix = page.get_pixmap(dpi=200, clip=area)
            pix.save(os.path.join(adir, nome))
            md.append(f'> [Fluxograma desenhado em vetor na página {pn} do PDF do anexo; recorte em 200 dpi; o texto das caixas é texto do PDF, listado abaixo caixa a caixa em ordem de leitura (de cima para baixo e da esquerda para a direita); as setas não têm texto e a ordem do fluxo deve ser conferida na imagem]')
            md.append(f'![{ttxt}]({pref}{nome})')
            grupos = {}
            soltas = []
            for l in ls:
                if l in tl:
                    continue
                c = pymupdf.Point((l['r'].x0+l['r'].x1)/2, (l['r'].y0+l['r'].y1)/2)
                cont = [s for s in sh if s.contains(c)]
                if cont:
                    s = min(cont, key=lambda s: s.get_area())
                    grupos.setdefault(tuple(s), []).append(l)
                else:
                    soltas.append(l)
            itens = []
            for k, g in grupos.items():
                rows = merge_rows(g)
                if any(r['t'][:1] in BUL for r in rows):
                    ps = notes_text(rows)
                    itens.append((pymupdf.Rect(k), ps))
                else:
                    txt = ''
                    for r in rows:
                        txt = join(txt, r['t']) if txt else r['t']
                    itens.append((pymupdf.Rect(k), [txt]))
            for l in merge_rows(soltas):
                itens.append((l['r'], [l['t']]))
            itens.sort(key=lambda it: (round(it[0].y0 / 12), it[0].x0))
            lst = []
            for r, ps in itens:
                if len(ps) == 1 and not ps[0].startswith('- '):
                    lst.append('- ' + ps[0])
                else:
                    head = [p for p in ps if not p.startswith('- ')]
                    if head:
                        lst.append('- ' + ' '.join(head))
                        lst += ['  ' + p for p in ps if p.startswith('- ')]
                    else:  # caixa só com itens de lista: os itens entram no primeiro nível
                        lst += [p for p in ps if p.startswith('- ')]
            md.append('\n'.join(lst))
        else:
            rows = merge_rows(ls)
            md += notes_text(rows)
    open(out, 'w', encoding='utf-8').write('\n\n'.join(md) + '\n')
    print('figuras', fig)

if __name__ == '__main__':
    main()
