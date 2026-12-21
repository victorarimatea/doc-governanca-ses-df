"""AnvisaLegis (texto do ato) -> corpo Markdown + HTML limpo do bloco do ato (para o PDF).

Uso: python3 -I anvisa_md.py <pagina.html> <saida-sem-extensao>
Gera <saida>.body.md (Seção 4), <saida>.bloco.html e <saida>.pdf (WeasyPrint).
Regras: skill v1.20, §HTML itens 1 a 4 e 8.
"""
import re, sys, unicodedata, html as H
import html5lib
from xml.etree import ElementTree as ET

NS = ''
ICONE = 'anexosportal.datalegis.net/imagens/1885351.png'   # caixa de marcação vazia (14 px)


def ler(path):
    raw = open(path, 'rb').read()
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return raw.decode('cp1252')


def tag(e):
    return e.tag.replace(NS, '') if isinstance(e.tag, str) else ''


def bloco_ato(doc):
    for e in doc.iter():
        if tag(e) == 'div' and (e.get('class') or '').split() == ['ato']:
            return e
    raise SystemExit('div.ato não encontrado')


def limpar(ato):
    """Retira 'Redações Anteriores', o aviso final e scripts; links javascript viram texto."""
    removidos = {'redacoes_anteriores': 0, 'aviso': 0, 'del7f': 0}
    pais = {c: p for p in ato.iter() for c in p}
    for e in list(ato.iter()):
        t = tag(e)
        if t == 'em' and 'Redações Anteriores' in ''.join(e.itertext()) and 'border-bottom' in (e.get('style') or ''):
            p = pais[e]; _remover(p, e); removidos['redacoes_anteriores'] += 1
        elif t == 'p' and ''.join(e.itertext()).strip() == 'Este texto não substitui a Publicação Oficial.':
            p = pais[e]; _remover(p, e); removidos['aviso'] += 1
        elif t == 'script':
            _remover(pais[e], e)
    for e in ato.iter():
        if tag(e) == 'a':
            e.attrib.pop('href', None)
        for att in ('text', 'tail'):
            v = getattr(e, att)
            if v and '\x7f' in v:
                removidos['del7f'] += v.count('\x7f'); setattr(e, att, v.replace('\x7f', ''))
    return removidos


def _remover(pai, filho):
    # preserva o tail do elemento removido
    idx = list(pai).index(filho)
    if filho.tail:
        if idx > 0:
            prev = pai[idx - 1]; prev.tail = (prev.tail or '') + filho.tail
        else:
            pai.text = (pai.text or '') + filho.tail
    pai.remove(filho)


def norm(s):
    s = unicodedata.normalize('NFC', s).replace('\xa0', ' ')
    return s


def inline(e, partes):
    """Texto de um elemento inline; <br> vira \n; ícone vira ☐."""
    t = tag(e)
    if t == 'br':
        partes.append('\n')
    elif t == 'img':
        partes.append(' ☐ ' if ICONE in (e.get('src') or '') else ' [IMAGEM] ')
    else:
        if e.text: partes.append(e.text)
        for c in e:
            inline(c, partes)
            if c.tail: partes.append(c.tail)


def texto(e):
    partes = []
    if e.text: partes.append(e.text)
    for c in e:
        if tag(c) in ('p', 'table', 'div'):
            continue  # tratados como blocos
        inline(c, partes)
        if c.tail: partes.append(c.tail)
    s = norm(''.join(partes))
    linhas = [re.sub(r'[ \t\r\f\v]+', ' ', l).strip() for l in s.split('\n')]
    return '\n'.join(l for l in linhas if l != '' ) if any(linhas) else ''


def celula(td):
    paras = []
    t0 = texto(td)
    if t0: paras.append(t0)
    for c in td:
        if tag(c) == 'p':
            x = texto(c)
            if x: paras.append(x)
    s = ' <br> '.join(p.replace('\n', ' <br> ') for p in paras)
    return s.replace('|', '\\|')


def tabela(tb):
    linhas = []
    for tr in tb.iter(NS + 'tr'):
        row = []
        for td in tr:
            if tag(td) not in ('td', 'th'): continue
            row.append(celula(td))
            for _ in range(int(td.get('colspan') or 1) - 1):
                row.append('')
        linhas.append(row)
    linhas = [r for r in linhas if r]
    if not linhas: return []
    n = max(len(r) for r in linhas)
    if len(linhas) == 1 and n == 1:
        return [linhas[0][0]]
    out = []
    for i, r in enumerate(linhas):
        r = r + [''] * (n - len(r))
        out.append('| ' + ' | '.join(c if c else ' ' for c in r).replace('|  |', '|   |') + ' |')
        if i == 0:
            out.append('|' + '---|' * n)
    return ['\n'.join(out)]


def blocos(e, out):
    """Percorre na ordem do navegador: parágrafos, tabelas e texto solto."""
    t = tag(e)
    if t == 'table':
        out.extend(('T', x) for x in tabela(e)); return
    if t == 'p':
        x = texto(e)
        if x: out.append(('P', x))
        for c in e:
            if tag(c) in ('p', 'table', 'div'):
                blocos(c, out)
                if c.tail and c.tail.strip(): out.append(('P', norm(c.tail).strip()))
        return
    if e.text and e.text.strip(): out.append(('P', norm(e.text).strip()))
    for c in e:
        blocos(c, out)
        if c.tail and c.tail.strip(): out.append(('P', norm(c.tail).strip()))


ROT = [
    (re.compile(r'^ANEXO( [IVXLC]+)?$'), '###'),
    (re.compile(r'^T[ÍI]TULO [IVXLC]+$'), '###'),
    (re.compile(r'^CAP[ÍI]TULO [IVXLC]+$', re.I), '####'),
    (re.compile(r'^Se[çc][ãa]o [IVXLC]+$', re.I), '#####'),
    (re.compile(r'^Subse[çc][ãa]o [IVXLC]+$', re.I), '######'),
]


def markdown(bl):
    out = []; i = 0
    while i < len(bl):
        k, x = bl[i]
        if k == 'P':
            hit = next((h for r, h in ROT if r.match(x)), None)
            if hit:
                if i + 1 < len(bl) and bl[i + 1][0] == 'P' and not any(r.match(bl[i + 1][1]) for r, _ in ROT) \
                        and not re.match(r'^(Art\.|§|Parágrafo)', bl[i + 1][1]) and len(bl[i + 1][1]) < 200:
                    out.append(f'{hit} {x} — {bl[i + 1][1]}'); i += 2; continue
                out.append(f'{hit} {x}'); i += 1; continue
            out.append(x.replace('\n', '  \n'))
        else:
            out.append(x)
        i += 1
    return '\n\n'.join(out) + '\n'


CSS = '''@page { size: A4; margin: 12mm 10mm; }
@page largo { size: A4 landscape; margin: 10mm 8mm; }
body { font-family: serif; font-size: 10pt; }
table { max-width: 100% !important; font-size: 7.5pt; border-collapse: collapse; }
td, th { border: 0.5px solid #999; vertical-align: top; }
img { max-width: 100%; height: auto; }
html, body, div, p, span, blockquote { max-width: 100% !important; box-sizing: border-box; }
table.largo { page: largo; }
table.largo, table.largo * { font-size: 6pt !important; }
table.muitolargo { page: largo; }
table.muitolargo, table.muitolargo * { font-size: 4pt !important; line-height: 1.1 !important; }
'''


def html_bloco(ato):
    for tb in ato.iter(NS + 'table'):
        n = max((sum(int(td.get('colspan') or 1) for td in tr if tag(td) in ('td', 'th')) for tr in tb.iter(NS + 'tr')), default=0)
        if n >= 15: tb.set('class', 'muitolargo')
        elif n >= 7: tb.set('class', 'largo')
    corpo = ET.tostring(ato, encoding='unicode', method='html').replace('html:', '').replace(' xmlns:html="http://www.w3.org/1999/xhtml"', '')
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{corpo}</body></html>'


if __name__ == '__main__':
    src, saida = sys.argv[1], sys.argv[2]
    doc = html5lib.parse(ler(src), namespaceHTMLElements=False)
    ato = bloco_ato(doc)
    rem = limpar(ato)
    bl = []
    blocos(ato, bl)
    md = markdown(bl)
    open(saida + '.body.md', 'w', encoding='utf-8').write(md)
    h = html_bloco(ato)
    open(saida + '.bloco.html', 'w', encoding='utf-8').write(h)
    import weasyprint
    weasyprint.HTML(string=h, base_url='https://anvisalegis.datalegis.net/').write_pdf(saida + '.pdf')
    print('removidos', rem, 'blocos', len(bl), 'tabelas', sum(1 for k, _ in bl if k == 'T'))
