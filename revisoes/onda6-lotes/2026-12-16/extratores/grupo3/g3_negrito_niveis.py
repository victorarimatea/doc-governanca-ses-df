#!/usr/bin/env python3
"""Pós-processamento do corpo extraído pelo ferramentas/onda6_sei.py (grupo 3, lote 2026-12-16).

Uso:
    python3 g3_negrito_niveis.py <arquivo.pdf> <corpo.md> <saida.md> [--niveis X1,X2] [--paginas A-B] [--sem-negrito]

O extrator do repositório põe todos os itens de lista no primeiro nível ("- ") e não marca o
negrito do meio do texto. Este script alinha, caractere a caractere (sem espaços), o texto do
corpo com o texto do PDF (spans do get_text("dict"), sem as faixas de cabeçalho e rodapé de
impressão do Chrome, a menos de 30 pt do topo e do pé), e:
- marca com ** os trechos em negrito do PDF (fonte com "Bold" no nome ou flag de negrito),
  fora das linhas de título (#) e das linhas de tabela (|);
- dá o nível dos itens "- " pela posição horizontal (x0, em pt) da linha do PDF onde o item
  começa: com --niveis auto, em cada lista (itens seguidos, separados só por linhas em branco),
  as posições distintas (agrupadas a menos de 10 pt) são ordenadas e dão o 1º, o 2º e o 3º
  nível ("- ", "  - ", "    - "); sem --niveis, só lista o x0 de cada item;
- escapa o asterisco literal do texto ("respiratória*" → "respiratória\\*").
Não muda nenhuma palavra: a conferência palavra a palavra continua a mesma.
"""
import re, sys, unicodedata, pymupdf
LIG = {'ơ': 'tí', 'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}

def pdf_chars(pdf, pags):
    d = pymupdf.open(pdf); out = []
    for pn in pags or range(d.page_count):
        pg = d[pn]; H = pg.rect.height
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                if l['bbox'][3] < 30 or l['bbox'][1] > H - 30: continue
                x0 = None
                for s in l['spans']:
                    bold = bool(s['flags'] & 16) or 'bold' in s['font'].lower()
                    for ch in unicodedata.normalize('NFC', s['text']):
                        if ch.isspace(): continue
                        if x0 is None: x0 = s['bbox'][0]
                        for c in LIG.get(ch, ch): out.append((c, bold, x0, pn + 1))
    return out

def main():
    a = sys.argv[1:]; pdf, md, saida = a[0], a[1], a[2]
    niveis = None; pags = None; negrito = '--sem-negrito' not in a
    if '--niveis' in a: niveis = a[a.index('--niveis') + 1]
    if '--paginas' in a:
        i, j = map(int, a[a.index('--paginas') + 1].split('-')); pags = range(i - 1, j)
    P = pdf_chars(pdf, pags)
    linhas = open(md, encoding='utf-8').read().split('\n')
    M = []  # (char, linha, col)
    pref = []
    for li, l in enumerate(linhas):
        m = re.match(r'^(#+ |\s*- |\| )?', l); p = len(m.group(0)) if m else 0
        pref.append(p)
        for ci in range(p, len(l)):
            if not l[ci].isspace(): M.append((l[ci], li, ci))
    # alinhamento guloso com ressincronização
    al = {}; i = j = 0; perdas = 0
    while i < len(M) and j < len(P):
        if M[i][0] == P[j][0]: al[i] = j; i += 1; j += 1; continue
        ok = False
        for k in range(1, 400):
            for di, dj in ((0, k), (k, 0), (k, k)):
                if i + di + 8 <= len(M) and j + dj + 8 <= len(P) and all(M[i+di+t][0] == P[j+dj+t][0] for t in range(8)):
                    i += di; j += dj; ok = True; break
            if ok: break
        if not ok: i += 1; perdas += 1
    print(f'caracteres md={len(M)} pdf={len(P)} alinhados={len(al)} sem_par={len(M)-len(al)}', file=sys.stderr)
    bold = {}; x0 = {}
    for mi, pj in al.items():
        bold[(M[mi][1], M[mi][2])] = P[pj][1]
        x0.setdefault(M[mi][1], (P[pj][2], P[pj][3]))
    nivel = {}
    blocos = []; atual = []
    for li, l in enumerate(linhas):
        if re.match(r'^\s*- ', l): atual.append(li)
        elif l.strip() == '': continue
        elif atual: blocos.append(atual); atual = []
    if atual: blocos.append(atual)
    for bl in blocos:
        xs = sorted(x0[li][0] for li in bl if li in x0)
        cl = []
        for x in xs:
            if not cl or x - cl[-1] >= 10: cl.append(x)
        for li in bl:
            xx = x0.get(li, (cl[0] if cl else 0,))[0]
            nivel[li] = max(k for k, c in enumerate(cl) if xx >= c - 0.01) if cl else 0
    novas = []
    for li, l in enumerate(linhas):
        p = pref[li]
        corpo = l[p:]; head = l[:p]
        if head.strip() == '-' :
            if niveis is None:
                print(f'x0={x0.get(li, ("?",))[0]!s:>8} pág={x0.get(li, (0,0))[1]} {corpo[:60]}', file=sys.stderr)
            else:
                head = '  ' * min(nivel.get(li, 0), 2) + '- ' 
        marcar = negrito and not l.startswith('#') and not l.startswith('|')
        res = []; aberto = False
        idx = [ci for ci in range(p, len(l)) if not l[ci].isspace()]
        for n, ci in enumerate(idx):
            b = marcar and bold.get((li, ci), False)
            ant = idx[n-1] if n else None
            if b and not aberto:
                res.append((ci, '**')); aberto = True
            if not b and aberto:
                res.append((idx[n-1] + 1, '/**')); aberto = False
        if aberto: res.append((idx[-1] + 1, '/**'))
        s = ''; pos = p
        ins = {}
        for c, t in res: ins.setdefault(c, []).append(t)
        for ci in range(p, len(l) + 1):
            for t in ins.get(ci, []):
                if t == '/**': s = s.rstrip(' ') + '**' + (' ' if s != s.rstrip(' ') else '')
                else: s += '**'
            if ci < len(l): s += '\\*' if l[ci] == '*' else l[ci]
        s = s.replace('** **', ' ')  # trechos vizinhos
        novas.append(head + s)
    open(saida, 'w', encoding='utf-8').write('\n'.join(novas))

main()
