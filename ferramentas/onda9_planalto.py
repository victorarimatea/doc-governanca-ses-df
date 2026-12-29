#!/usr/bin/env python3
"""Leis federais do Planalto: baixa a página, gera o PDF, converte em Markdown e confere (Onda 9).

Uso:
    python3 ferramentas/onda9_planalto.py baixar <url> <NOME-BASE> [--dir DIR]
    python3 ferramentas/onda9_planalto.py converter <arquivo.html> <saida-corpo.md>
    python3 ferramentas/onda9_planalto.py conferir <arquivo.pdf> <arquivo.md>
    python3 ferramentas/onda9_planalto.py tudo <url> <NOME-BASE> [--dir DIR]

Segue o §HTML da skill de transcrição documental (v1.22):
  - baixar: abre a página no Chromium sem interface (o Planalto não responde ao curl da nuvem),
    espera a carga e mais 2 s, salva o HTML montado (sem <script>, com <meta charset="utf-8">)
    em DIR/NOME.html e gera DIR/NOME.pdf com o WeasyPrint e a folha de estilo do §HTML, item 2
    (tabelas de 7 ou mais colunas na horizontal, `largo`; de 15 ou mais, `muitolargo`). Grava
    DIR/NOME.json com endereço, data e hora do download (horário de Brasília), tamanho e SHA-256
    do HTML e do PDF e o número de páginas do PDF;
  - converter: HTML -> corpo em Markdown (só o "Conteúdo Integral Transcrito", sem o título da
    seção): retira o quadro de topo do Planalto (Presidência da República, Casa Civil,
    Secretaria-Geral, Subchefia ou Secretaria Especial para Assuntos Jurídicos, brasão) e os
    controles da página (Não remover, Down, Up, Texto para impressão); texto dentro de <strike>,
    <s> ou <del> vai entre ~~ ~~ (D9), unindo trechos riscados vizinhos; <br> vira quebra de
    linha; itens de <ol> recebem "N. "; títulos pela D11 (TÍTULO, LIVRO, PARTE e ANEXO com ###,
    CAPÍTULO com ####, Seção com #####, Subseção com ######; linha só com o rótulo reunida à
    seguinte com " — "); tabelas de dados em Markdown (colspan repete a coluna vazia, vários
    parágrafos na célula unidos por " <br> ", "|" escapado, tabela de uma linha vira parágrafo);
    tabelas de leiaute (uma coluna) viram blocos comuns; imagens viram marcador; texto em NFC;
  - conferir: palavra a palavra, em minúsculas e NFC, o texto do PDF (sem o quadro de topo) e o
    corpo do .md (sem a marcação Markdown). Imprime o total de cada lado, as palavras faltando e
    sobrando (com contexto) e sai com código 1 se houver diferença;
  - tudo: baixar + converter (DIR/NOME-corpo.md) + conferir.

O corpo gerado é o ponto de partida: quem transcreve revisa contra a página (títulos, tabelas,
anotações de alteração, recortes) antes de montar o documento com as cinco seções.
Validado em 24/12/2026 nas Leis 6.259/1975, 10.216/2001 e 14.510/2022, já no acervo.
Ajustes de 24/12/2026 (lote 1 da Onda 9, cópia do grupo 3, revisoes/onda9-lotes/2026-12-24/extratores/):
riscado também por estilo (text-decoration: line-through, sem <strike>); rowspan respeitado nas tabelas
(a célula mesclada fica vazia nas linhas seguintes); rótulo e nome de TÍTULO/CAPÍTULO no mesmo parágrafo,
separados por <br>, reunidos pela D11; linha seguinte ao nome do título (rubrica) em parágrafo próprio.
Testados pela coordenadora em 36 leis (as 3 acima, com saída idêntica, e as 33 do lote): conferência palavra
a palavra igual em todas; mais trechos riscados em 13 e mais títulos reconhecidos em 4.
Ajuste de 28/12/2026 (cópia do grupo 4, revisoes/onda9-lotes/2026-12-28/extratores/): botões do menu do leiaute
novo ("Ver mais...", "Ocultar", "Texto atualizado Texto compilado") entram nos controles retirados. Testado pela
coordenadora nas Leis 11.343/2006, 13.989/2020, 14.063/2020 e 11.105/2005: conferência igual nas quatro.
"""
import datetime, difflib, hashlib, json, os, re, sys, unicodedata
from collections import Counter

TOPO = {'presidência da república', 'casa civil', 'secretaria-geral', 'subchefia para assuntos jurídicos',
        'secretaria especial para assuntos jurídicos', 'secretaria-geral subchefia para assuntos jurídicos',
        'casa civil subchefia para assuntos jurídicos', 'presidência da república casa civil subchefia para assuntos jurídicos',
        'presidência da república secretaria-geral subchefia para assuntos jurídicos',
        'presidência da república casa civil secretaria especial para assuntos jurídicos'}
CONTROLES = {'não remover', 'down', 'up', 'texto para impressão', 'imprimir',
             # 28/12/2026 (grupo 4 do lote): botões do menu do leiaute novo do Planalto (<nav>), que mostram e ocultam
             # a lista de links do topo e alternam o texto compilado e o atualizado; não são links para outro texto
             'ver mais...', 'ocultar', 'texto atualizado texto compilado', 'texto compilado texto atualizado'}
BLOCO = {'p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'blockquote', 'center', 'dd', 'dt', 'ul', 'ol',
         'tr', 'td', 'th', 'table', 'tbody', 'thead', 'tfoot', 'body', 'html', 'form', 'section', 'article', 'pre', 'hr'}
RISCO = {'strike', 's', 'del'}
PULA = {'script', 'style', 'head', 'title', 'meta', 'link', 'noscript', 'iframe', 'button', 'input', 'select'}

CSS = """
@page { size: A4; margin: 12mm 10mm; }
@page largo { size: A4 landscape; margin: 10mm 8mm; }
table { max-width: 100% !important; font-size: 7.5pt; }
img { max-width: 100%; height: auto; }
html, body, #corpo, div, p, span, blockquote { max-width: 100% !important; box-sizing: border-box; }
#corpo, body { width: auto !important; margin-left: 0 !important; margin-right: 0 !important; }
table.largo { page: largo; }
table.largo, table.largo * { font-size: 6pt !important; }
table.largo td, table.largo th { width: auto !important; }
table.muitolargo { page: largo; }
table.muitolargo, table.muitolargo * { font-size: 4pt !important; line-height: 1.1 !important; }
table.muitolargo td, table.muitolargo th { padding: 0 1px; }
"""


def nfc(s):
    return unicodedata.normalize('NFC', s)


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


# ------------------------------------------------------------------ baixar
def baixar(url, nome, d):
    from playwright.sync_api import sync_playwright
    from bs4 import BeautifulSoup
    os.makedirs(d, exist_ok=True)
    agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        r = pg.goto(url, timeout=90000, wait_until='load')
        pg.wait_for_timeout(2000)
        status = r.status if r else None
        html = pg.content()
        b.close()
    if status != 200:
        sys.exit(f'página respondeu {status}: {url}')
    soup = BeautifulSoup(html, 'lxml')
    for t in soup.find_all(['script', 'noscript']):
        t.decompose()
    if not soup.head:
        soup.html.insert(0, soup.new_tag('head'))
    for m in soup.find_all('meta'):
        if m.get('charset') or 'charset' in (m.get('content') or '').lower():
            m.decompose()
    meta = soup.new_tag('meta'); meta['charset'] = 'utf-8'
    soup.head.insert(0, meta)
    base = soup.new_tag('base'); base['href'] = url
    soup.head.insert(1, base)
    for t in soup.find_all('table'):
        ncol = max((sum(int(c.get('colspan') or 1) for c in tr.find_all(['td', 'th'], recursive=False))
                    for tr in t.find_all('tr')), default=0)
        if ncol >= 15:
            t['class'] = (t.get('class') or []) + ['muitolargo']
        elif ncol >= 7:
            t['class'] = (t.get('class') or []) + ['largo']
    ph = os.path.join(d, nome + '.html')
    open(ph, 'w', encoding='utf-8').write(nfc(str(soup)))
    from weasyprint import HTML, CSS as WCSS
    pp = os.path.join(d, nome + '.pdf')
    HTML(filename=ph, base_url=url).write_pdf(pp, stylesheets=[WCSS(string=CSS)])
    import pymupdf
    npag = pymupdf.open(pp).page_count
    info = {'url': url, 'baixado_em': agora.strftime('%Y-%m-%d %H:%M'), 'fuso': 'America/Sao_Paulo',
            'html': os.path.basename(ph), 'html_bytes': os.path.getsize(ph), 'html_sha256': sha(ph),
            'pdf': os.path.basename(pp), 'pdf_bytes': os.path.getsize(pp), 'pdf_sha256': sha(pp),
            'pdf_paginas': npag, 'gerador_pdf': 'WeasyPrint ' + __import__('weasyprint').__version__}
    json.dump(info, open(os.path.join(d, nome + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False))
    return info


# ------------------------------------------------------------------ converter
class Conv:
    def __init__(self):
        self.blocos = []      # cada bloco: ('txt', [linhas de runs]) | ('tab', linhas) | ('img', alt)
        self.runs = [[]]      # linhas do bloco atual; cada linha: lista de (texto, riscado)
        self.ol = []

    def flush(self):
        if any(t.strip() for l in self.runs for t, _ in l):
            self.blocos.append(('txt', self.runs))
        self.runs = [[]]

    def texto(self, s, risco):
        s = re.sub(r'[\s\u00a0]+', ' ', s)
        if s:
            self.runs[-1].append((s, risco))

    def walk(self, n, risco=False):
        from bs4 import NavigableString, Comment, Doctype, Tag
        if isinstance(n, (Comment, Doctype)):
            return
        if isinstance(n, NavigableString):
            self.texto(str(n), risco); return
        if not isinstance(n, Tag):
            return
        nm = n.name.lower()
        if nm in PULA:
            return
        if nm == 'br':
            self.runs.append([]); return
        if nm == 'img':
            alt = (n.get('alt') or '').strip()
            if re.search(r'bras[ãa]o|brastra', alt + ' ' + (n.get('src') or ''), re.I):
                return
            self.flush(); self.blocos.append(('img', alt or os.path.basename(n.get('src') or ''))); return
        if nm == 'table' and self.tabela_de_dados(n):
            self.flush(); self.blocos.append(('tab', self.tabela(n))); return
        if nm in RISCO or 'line-through' in re.sub(r'\s+', '', (n.get('style') or '')).lower():
            # ajuste do grupo3 (24/12/2026): o Planalto também risca por CSS (style="text-decoration:line-through")
            for c in n.children:
                self.walk(c, True)
            return
        bloco = nm in BLOCO
        if bloco:
            self.flush()
        if nm == 'ol':
            self.ol.append(int(n.get('start') or 1))
        if nm == 'li' and n.parent is not None and n.parent.name == 'ol' and self.ol:
            self.texto(f'{self.ol[-1]}. ', risco); self.ol[-1] += 1
        for c in n.children:
            self.walk(c, risco)
        if nm == 'ol' and self.ol:
            self.ol.pop()
        if bloco:
            self.flush()

    @staticmethod
    def linhas_tab(t):
        return [tr for tr in t.find_all('tr') if tr.find_parent('table') is t]

    def tabela_de_dados(self, t):
        rows = self.linhas_tab(t)
        if not rows:
            return False
        txt = t.get_text(' ', strip=True).lower()
        if 'presidência da república' in txt[:200] or 'assuntos jurídicos' in txt[:300]:
            return False  # quadro de topo
        ncol = max(sum(int(c.get('colspan') or 1) for c in tr.find_all(['td', 'th'], recursive=False)) for tr in rows)
        if ncol < 2:
            return False
        # leiaute: uma célula carrega quase todo o texto e tem parágrafos de lei dentro
        cells = [c for tr in rows for c in tr.find_all(['td', 'th'], recursive=False)]
        if t.find('table') and len(rows) <= 3:
            return False
        if any(c.find(['p', 'div']) and len(c.get_text(' ', strip=True)) > 0.9 * max(1, len(t.get_text(' ', strip=True)))
               for c in cells) and len(rows) <= 2:
            return False
        return True

    def celula(self, c):
        sub = Conv()
        for x in c.children:
            sub.walk(x)
        sub.flush()
        partes = []
        for tipo, conteudo in sub.blocos:
            if tipo == 'txt':
                partes.append(' <br> '.join(l for l in (render_linha(l) for l in conteudo) if l))
            elif tipo == 'img':
                partes.append(f'[Imagem: {conteudo}]')
            else:
                partes.append(' <br> '.join(' ; '.join(r) for r in conteudo))
        return ' <br> '.join(p for p in partes if p).replace('|', '\\|')

    def tabela(self, t):
        # ajuste do grupo3 (24/12/2026): rowspan respeitado; a célula mesclada fica vazia nas linhas
        # seguintes (regra 4 do §SINJ), em vez de deslocar as células da linha para a esquerda
        def num(v):
            try:
                return max(1, int(str(v or 1).strip()))
            except ValueError:
                return 1
        out, pend = [], {}
        for tr in self.linhas_tab(t):
            row, col = [], 0
            for c in tr.find_all(['td', 'th'], recursive=False):
                while pend.get(col, 0) > 0:
                    row.append(''); pend[col] -= 1; col += 1
                cs, rs = num(c.get('colspan')), num(c.get('rowspan'))
                row.append(self.celula(c))
                row += [''] * (cs - 1)
                if rs > 1:
                    for k in range(col, col + cs):
                        pend[k] = rs - 1
                col += cs
            resto = [k for k, v in pend.items() if k >= col and v > 0]
            while resto and col <= max(resto):
                row.append('')
                if pend.get(col, 0) > 0:
                    pend[col] -= 1
                col += 1
            if any(x.strip() for x in row):
                out.append(row)
        return out


def render_linha(runs):
    """Junta os trechos de uma linha, com ~~ ~~ nos riscados (vizinhos unidos)."""
    grupos = []
    for t, r in runs:
        if grupos and (grupos[-1][1] == r or not t.strip()):
            grupos[-1][0] += t
        else:
            grupos.append([t, r])
    s = ''
    for t, r in grupos:
        if r and t.strip():
            lead = ' ' if t[:1] == ' ' else ''
            trail = ' ' if t[-1:] == ' ' else ''
            s += f'{lead}~~{t.strip()}~~{trail}'
        else:
            s += t
    s = re.sub(r' {2,}', ' ', s).strip()
    s = re.sub(r'~~\s*~~', ' ', s)
    return nfc(s)


ROT = re.compile(r'^(~~)?\s*(T[ÍI]TULO|LIVRO|PARTE|ANEXO|CAP[ÍI]TULO|SE[ÇC][ÃA]O|SUBSE[ÇC][ÃA]O)\b\s*([IVXLCDM]+|[ÚU]NICO|[ÚU]NICA|\d+|[A-Z]\b|GERAL|ESPECIAL)?(-[A-Z])?\s*(~~)?$', re.I)
NIVEL = {'TÍTULO': '###', 'TITULO': '###', 'LIVRO': '###', 'PARTE': '###', 'ANEXO': '###',
         'CAPÍTULO': '####', 'CAPITULO': '####', 'SEÇÃO': '#####', 'SECAO': '#####', 'SEÇAO': '#####', 'SECÃO': '#####',
         'SUBSEÇÃO': '######', 'SUBSECAO': '######', 'SUBSEÇAO': '######', 'SUBSECÃO': '######'}


def nivel(linha):
    m = ROT.match(linha.strip())
    if not m:
        return None
    return NIVEL.get(m.group(2).upper())


def converter(ph, saida=None):
    from bs4 import BeautifulSoup
    raw = open(ph, 'rb').read()
    try:
        html = raw.decode('utf-8')
    except UnicodeDecodeError:
        html = raw.decode('cp1252')
    soup = BeautifulSoup(html, 'lxml')
    cv = Conv()
    cv.walk(soup)
    cv.flush()
    linhas = []  # (tipo, texto)
    for tipo, c in cv.blocos:
        if tipo == 'txt':
            ls = [render_linha(l) for l in c]
            ls = [l for l in ls if l]
            if ls:
                linhas.append(('p', '\n'.join(ls)))
        elif tipo == 'img':
            linhas.append(('p', f'> [Imagem identificada — arquivo {c}; conteúdo em imagem não transcrito nesta versão]'))
        else:
            if len(c) == 1:  # tabela de uma linha: cada célula vira parágrafo
                for x in c[0]:
                    if x.strip():
                        linhas.append(('p', x.replace(' <br> ', '\n').replace('\\|', '|')))
            elif c:
                n = max(len(r) for r in c)
                rows = [r + [''] * (n - len(r)) for r in c]
                t = ['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * n] + ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
                linhas.append(('t', '\n'.join(t)))
    # retira o topo do portal e os controles da página
    limpo, inicio = [], True
    for tp, l in linhas:
        k = re.sub(r'\s+', ' ', l.replace('~~', '')).strip().lower()
        if k in CONTROLES:
            continue
        if inicio and (k in TOPO or not k):
            continue
        if inicio and re.match(r'^(lei|decreto|emenda|constitui|medida provis)', k):
            inicio = False
        limpo.append((tp, l))
    # ajuste do grupo3 (24/12/2026): rótulo e nome no mesmo parágrafo, separados por <br>
    # ("TÍTULO I<br>Disposições Preliminares"): o rótulo vira linha própria e o resto do nome,
    # partido em várias linhas, é reunido numa só (riscados vizinhos unidos), para a D11 reunir os dois
    sep = []
    for tp, l in limpo:
        ls = l.split('\n')
        if tp == 'p' and len(ls) > 1 and nivel(ls[0]) and not re.match(r'^(~~)?\s*Art', ls[1]) \
                and len(' '.join(ls[1:])) < 300:
            resto = re.sub(r'~~\s+~~', ' ', ' '.join(x.strip() for x in ls[1:]))
            sep += [('p', ls[0].strip()), ('p', resto)]
        else:
            sep.append((tp, l))
    limpo = sep
    # títulos (D11)
    out, i = [], 0
    while i < len(limpo):
        tp, l = limpo[i]
        nv = nivel(l) if tp == 'p' and '\n' not in l else None
        if nv:
            rot = l.strip()
            if i + 1 < len(limpo) and limpo[i + 1][0] == 'p' and not nivel(limpo[i + 1][1]) and '\n' not in limpo[i + 1][1] \
                    and not re.match(r'^(~~)?\s*Art', limpo[i + 1][1]) and len(limpo[i + 1][1]) < 300:
                prox = limpo[i + 1][1].strip()
                if prox.startswith('(') and i + 2 < len(limpo) and limpo[i + 2][0] == 'p' and not nivel(limpo[i + 2][1]) \
                        and not re.match(r'^(~~)?\s*Art', limpo[i + 2][1]):
                    nome, _, resto = limpo[i + 2][1].strip().partition('\n')
                    out.append(f'{nv} {rot} {prox} — {nome.strip()}')
                    if resto.strip():  # ajuste do grupo3: linha seguinte ao nome (ex.: rubrica do artigo) fica em parágrafo próprio
                        out.append(resto.strip())
                    i += 3; continue
                out.append(f'{nv} {rot} — {prox}'); i += 2; continue
            out.append(f'{nv} {rot}'); i += 1; continue
        out.append(l); i += 1
    corpo = nfc('\n\n'.join(out).strip() + '\n')
    if saida:
        open(saida, 'w', encoding='utf-8').write(corpo)
    return corpo


# ------------------------------------------------------------------ conferir
def palavras(s):
    s = nfc(s).lower()
    return re.findall(r'[\wºª°§]+(?:[-–][\wºª°]+)*', s)


def texto_md(p):
    t = open(p, encoding='utf-8').read()
    if '# Conteúdo Integral Transcrito' in t:
        t = t.split('# Conteúdo Integral Transcrito', 1)[1].split('\n# Controle de Integridade', 1)[0]
    t = re.sub(r'^\s*#{1,6}\s+', '', t, flags=re.M)
    t = re.sub(r'^\|?(\s*-{3,}\s*\|)+\s*$', '', t, flags=re.M)
    t = t.replace('~~', '').replace(' <br> ', ' ').replace('\\|', ' ').replace('|', ' ')
    t = re.sub(r'^\s*>\s*\[Imagem identificada[^\]]*\]', ' ', t, flags=re.M)
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)
    t = re.sub(r'(?<!\w)---(?!\w)', ' ', t)
    return t


def texto_pdf(p):
    import pymupdf
    d = pymupdf.open(p)
    t = '\n'.join(pg.get_text() for pg in d)
    t = re.sub(r'-\n(?=\w)', '-', t)  # o WeasyPrint não hifeniza: hífen no fim da linha é da palavra
    # sem o quadro de topo do portal
    ls = t.split('\n'); i = 0
    while i < len(ls) and (not ls[i].strip() or ls[i].strip().lower() in TOPO or ls[i].strip().lower() in CONTROLES):
        i += 1
    t = '\n'.join(l for l in ls[i:] if l.strip().lower() not in CONTROLES)
    # texto alternativo do brasão, que o WeasyPrint escreve quando a imagem não carrega (sai da conferência)
    t = re.sub(r'Bras[ãa]o das Armas Nacionais da Rep[úu]blica Federativa do Brasil', ' ', t, flags=re.I)
    return re.sub(r'\bbrastra\.gif\s*\(\s*[\d.]+\s*bytes\s*\)', ' ', t, flags=re.I)


def conferir(pdf, md, mostrar=15):
    a, b = palavras(texto_pdf(pdf)), palavras(texto_md(md))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    falt, sobr = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ('delete', 'replace'):
            falt.append((i1, ' '.join(a[i1:i2]), ' '.join(a[max(0, i1 - 5):i1])))
        if op in ('insert', 'replace'):
            sobr.append((j1, ' '.join(b[j1:j2]), ' '.join(b[max(0, j1 - 5):j1])))
    nf = sum(len(x[1].split()) for x in falt); ns = sum(len(x[1].split()) for x in sobr)
    print(f'PDF: {len(a)} palavras; Markdown: {len(b)} palavras; faltando no .md: {nf}; sobrando no .md: {ns}')
    ca, cb = Counter(a), Counter(b)
    if (nf or ns) and ca == cb:
        print('  mesmas palavras nos dois lados: a diferença é só de ordem (em geral, células de tabela lidas do PDF em outra ordem)')
    elif nf or ns:
        print(f'  sem contar a ordem: faltando {sum((ca - cb).values())}, sobrando {sum((cb - ca).values())}')
    for _, w, ctx in falt[:mostrar]:
        print(f'  FALTA  «{w}»  depois de «{ctx}»')
    for _, w, ctx in sobr[:mostrar]:
        print(f'  SOBRA  «{w}»  depois de «{ctx}»')
    return {'palavras_pdf': len(a), 'palavras_md': len(b), 'faltando': nf, 'sobrando': ns}


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    d = sys.argv[sys.argv.index('--dir') + 1] if '--dir' in sys.argv else '.'
    if cmd == 'baixar':
        baixar(sys.argv[2], sys.argv[3], d)
    elif cmd == 'converter':
        converter(sys.argv[2], sys.argv[3])
    elif cmd == 'conferir':
        r = conferir(sys.argv[2], sys.argv[3])
        sys.exit(1 if r['faltando'] or r['sobrando'] else 0)
    elif cmd == 'tudo':
        url, nome = sys.argv[2], sys.argv[3]
        baixar(url, nome, d)
        corpo = os.path.join(d, nome + '-corpo.md')
        converter(os.path.join(d, nome + '.html'), corpo)
        r = conferir(os.path.join(d, nome + '.pdf'), corpo)
        sys.exit(1 if r['faltando'] or r['sobrando'] else 0)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
