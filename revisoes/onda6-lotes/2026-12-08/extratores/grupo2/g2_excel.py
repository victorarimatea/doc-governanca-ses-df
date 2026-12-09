#!/usr/bin/env python3
"""Extrator do grupo 2 (lote 2026-12-08) para os anexos da NT 12/2023 DUAEC: planilhas do Excel (macOS,
Quartz PDFContext) com o quadro "Condições clínicas para encaminhamento para regulação de cirurgia
ginecológica eletiva". Não é cópia ajustada de extrator do repositório: rotina própria, guardada para o rastro.

Uso: python3 g2_excel.py <pdf> <saida.md>

Leitura do quadro (página A4 em retrato; as colunas mudam de arquivo para arquivo):
- cada linha do PDF é partida nos vãos de mais de 6 pt entre trechos (o PDF junta na mesma linha textos
  de colunas vizinhas na mesma altura);
- coluna da direita: começa onde começa "Conteúdo descritivo mínimo…" no arquivo (menos 5 pt);
- coluna da prioridade: células preenchidas de vermelho, amarelo ou verde (largura de 30 a 70 pt), com o
  rótulo (VERMELHA, AMARELA, VERDE); os critérios ("A - …", "B - …") da coluna do meio (até a direita) que
  caem na faixa vertical da célula colorida ficam debaixo do rótulo, em lista;
- coluna da direita (x ≥ 385): CID-10, "Conteúdo descritivo mínimo…", lista de órgãos do cabeçalho e
  "Descritivo mínimo UNIFICADO"; cada bloco contínuo (linhas a menos de 10 pt, sem borda de célula entre
  elas) sai depois do texto da
  esquerda da mesma faixa, quando aparece a primeira linha larga ou célula de prioridade abaixo dele;
- linhas da esquerda que não estão em célula de prioridade (títulos, procedimentos "CE - … SIGTAP",
  títulos das condições "20.1. …") saem na ordem vertical;
- texto vertical: linhas vizinhas (até 14 pt) que se sobrepõem na altura formam um rótulo (rótulos laterais "XX. CIRURGIA DE GRANDE PORTE…", "GRUPO", "CLASSIFICAÇÃO DE RISCO E
  PRIORIDADE") sai como parágrafo "_Rótulo vertical:_ …": logo depois da linha da esquerda que começa pelo
  mesmo numeral romano (o rótulo repete o título da seção) ou, sem ela, no topo da menor célula preenchida
  que contém o rótulo;
- bloco da direita novo também em "Conteúdo descritivo mínimo", "Propedêutica mínima" e "Descritivo mínimo";
- linhas: linha que segue outra terminada em " -" ou "/" continua o item; linha longa (mais de 200 pt) sem pontuação final continua na seguinte de mesma fonte;
  item novo quando começa por "•", "*", "A - ", "CE - ", código CID ou numeração; linha que
  começa por espaço continua o item anterior; "•" e "*" viram "- ";
- "Página N" do pé sai do corpo e da conferência (gravado em <saida>.removidos);
- texto em NFC; espaço de largura zero (U+200B) retirado.
Imprime a conferência palavra a palavra (PDF sem "Página N" × saída).
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

ITEM = re.compile(r'^(•|\*|[A-Z] - |CE ?[-–] |[A-Z]\d{2}(\.\d)?\s|\d+(\.\d+)*\.?\s|[IVXL]+\.\s|Q\d|N\d|D\d)')


def nfc(t):
    return unicodedata.normalize('NFC', t.replace('​', ''))


def cor(f):
    if not f:
        return None
    r, g, b = f
    if r > .9 and g < .2 and b < .2:
        return 'VERMELHA'
    if r > .9 and g > .9 and b < .2:
        return 'AMARELA'
    if g > .7 and r < .7 and b < .5:
        return 'VERDE'
    return None


def juntar(linhas, marcador=True, direita=False):
    """Junta as linhas de um bloco em itens/parágrafos."""
    out = []
    ant = None
    for l in linhas:
        raw = l['raw']
        t = nfc(raw).strip()
        if not t:
            continue
        cont = out and (raw[:1] == ' ' and not ITEM.match(t)) or (out and t[:1].islower() and not ITEM.match(t))
        # linha longa (texto quebrado pela largura da célula) sem pontuação final continua na seguinte
        if out and not cont and ant is not None and ant['x1'] - ant['x0'] > 200 and not re.search(r'[.;:]$', out[-1]) \
                and abs(ant['size'] - l['size']) < .3 and ant['bold'] == l['bold'] and not ITEM.match(t) and l['y0'] - ant['y1'] < 4:
            cont = True
        if out and not cont and (out[-1].endswith(' -') or out[-1].endswith('/')) and not re.match(r'^(•|\*)', t):
            cont = True
        # coluna da direita: dentro de um item de lista ("•", "*") ou de um código CID, a linha que não abre
        # item novo continua o item ("…recomendação do" / "MS;", "Z12.8 - …" / "(espessamento endometrial)")
        if out and not cont and direita and re.match(r'^(•|\*|[A-Z]\d{2})', out[-1]) and not ITEM.match(t) and not out[-1].endswith(':'):
            cont = True
        ant = l
        if cont:
            out[-1] = out[-1] + ('' if out[-1].endswith('-') and not out[-1].endswith(' -') else ' ') + t
        else:
            out.append(t)
    res = []
    for t in out:
        t = re.sub(r'\s{2,}', ' ', t)
        if marcador and re.match(r'^[•*]\s*', t):
            t = '- ' + re.sub(r'^[•*]\s*', '', t)
        res.append(t)
    return res


def main():
    pdf, saida = sys.argv[1], sys.argv[2]
    doc = pymupdf.open(pdf)
    md, removidos = [], []
    # coluna da direita: onde começa "Conteúdo descritivo mínimo…" (o mesmo em todo o arquivo)
    xs = Counter()
    for page in doc:
        for r in page.search_for('Conteúdo descritivo mínimo'):
            xs[round(r.x0)] += 1
    XDIR = xs.most_common(1)[0][0] if xs else 390
    for pno, page in enumerate(doc):
        hor, rot = [], []
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                horizontal = abs(l['dir'][0] - 1) < .01
                # a mesma linha do PDF pode juntar trechos de colunas diferentes: separar nos vãos > 6 pt
                segs = []
                for s in (sorted(l['spans'], key=lambda s: s['bbox'][0]) if horizontal else l['spans']):
                    if horizontal and segs and s['bbox'][0] - segs[-1][-1]['bbox'][2] > 6 and s['text'].strip():
                        segs.append([s])
                    elif segs:
                        segs[-1].append(s)
                    else:
                        segs.append([s])
                for sg in segs:
                    raw = ''.join(s['text'] for s in sg)
                    if not raw.strip():
                        continue
                    cheios = [s for s in sg if s['text'].strip()]
                    x0 = min(s['bbox'][0] for s in cheios) if horizontal else l['bbox'][0]
                    d = {'x0': x0, 'y0': min(s['bbox'][1] for s in sg), 'x1': max(s['bbox'][2] for s in sg),
                         'y1': max(s['bbox'][3] for s in sg), 'raw': raw,
                         'bold': all('Bold' in s['font'] for s in cheios), 'size': cheios[0]['size']}
                    if re.fullmatch(r'Página \d+', raw.strip()) and d['y0'] > page.rect.height - 40:
                        removidos.append(raw.strip())
                        continue
                    (hor if horizontal else rot).append(d)
        bandas = []
        for dr in page.get_drawings():
            c = cor(dr.get('fill'))
            r = dr['rect']
            if c and r.x0 > 60 and r.x1 < 200 and 30 < r.width < 70:
                bandas.append({'r': r, 'cor': c})
        BX0 = min([bd['r'].x0 for bd in bandas] or [95]); BX1 = max([bd['r'].x1 for bd in bandas] or [145])
        RX = XDIR - 5
        eventos = []  # (y, tipo, dados)
        usados = set()
        for bd in bandas:
            r = bd['r']
            lab = [l for l in hor if l['x0'] >= BX0 - 1 and l['x1'] <= BX1 + 1 and r.y0 - 1 <= (l['y0'] + l['y1']) / 2 <= r.y1 + 1]
            mid = [l for l in hor if BX1 - 5 <= l['x0'] < RX and r.y0 - 1 <= (l['y0'] + l['y1']) / 2 <= r.y1 + 1]
            for l in lab + mid:
                usados.add(id(l))
            rot_txt = ' '.join(nfc(l['raw']).strip() for l in lab) or bd['cor']
            eventos.append((r.y0, 'banda', {'rotulo': rot_txt, 'itens': juntar(sorted(mid, key=lambda l: l['y0']))}))
        # colunas
        esq = [l for l in hor if id(l) not in usados and l['x0'] < RX]
        dirc = sorted([l for l in hor if id(l) not in usados and l['x0'] >= RX], key=lambda l: l['y0'])
        for l in esq:
            eventos.append((l['y0'], 'linha', l))
        # rótulos verticais: agrupar por faixa vertical sobreposta e x próximo
        rot.sort(key=lambda l: (l['x0']))
        grupos = []
        for l in rot:
            for g in grupos:
                gy0 = min(m['y0'] for m in g); gy1 = max(m['y1'] for m in g)
                sob = min(l['y1'], gy1) - max(l['y0'], gy0)  # sobreposição vertical (mesma célula mesclada)
                if l['x0'] - g[-1]['x1'] < 14 and sob > 0.3 * min(l['y1'] - l['y0'], gy1 - gy0):
                    g.append(l); break
            else:
                grupos.append([l])
        retangulos = [dr['rect'] for dr in page.get_drawings() if dr.get('fill') and dr['rect'].width > 20 and dr['rect'].height > 10]
        for g in grupos:
            txt = re.sub(r'\s+', ' ', ' '.join(nfc(l['raw']).strip() for l in g))
            num = re.match(r'^([IVXL]+)\.', txt)
            alvo = None
            if num:  # rótulo lateral que repete o título da seção (mesmo numeral romano): sai logo depois dele
                cand = [l for l in esq if re.match(re.escape(num.group(1)) + r'\.\s', nfc(l['raw']).strip())]
                if cand:
                    alvo = cand[0]['y0'] + 0.01
            if alvo is None:  # senão, no topo da menor célula preenchida que contém o centro do rótulo
                cx = sum((l['x0'] + l['x1']) / 2 for l in g) / len(g); cy = sum((l['y0'] + l['y1']) / 2 for l in g) / len(g)
                cont = [r for r in retangulos if r.contains(pymupdf.Point(cx, cy))]
                alvo = min(cont, key=lambda r: r.width * r.height).y0 if cont else min(l['y0'] for l in g)
            eventos.append((alvo, 'rotulo', txt))
        # blocos da direita
        # traços horizontais que cruzam a coluna da direita (bordas de célula): um bloco nunca os atravessa
        regras = []
        for dr in page.get_drawings():
            for it in dr['items']:
                if it[0] == 're' and it[1].height < 1.5 and it[1].x0 <= RX + 20 and it[1].x1 >= RX + 60:
                    regras.append((it[1].y0 + it[1].y1) / 2)
                elif it[0] == 'l' and abs(it[1].y - it[2].y) < .5 and min(it[1].x, it[2].x) <= RX + 20 and max(it[1].x, it[2].x) >= RX + 60:
                    regras.append(it[1].y)
        blocos = []
        for l in dirc:
            if blocos and l['y0'] - blocos[-1][-1]['y1'] < 10 and not re.match(r'\s*(Conteúdo descritivo mínimo|Propedêutica mínima|Descritivo mínimo)', l['raw']) and not any(blocos[-1][-1]['y1'] - 1 <= y <= l['y0'] + 1 for y in regras):
                blocos[-1].append(l)
            else:
                blocos.append([l])
        eventos.sort(key=lambda e: e[0])
        pend = sorted(blocos, key=lambda b: b[0]['y0'])
        saida_pag = []

        def flush(ate_y):
            while pend and pend[0][-1]['y1'] <= ate_y + 0.5:
                b = pend.pop(0)
                saida_pag.extend(juntar(b, direita=True))

        buf = []  # linhas da esquerda consecutivas

        def flush_buf():
            if buf:
                saida_pag.extend(juntar(buf))
                buf.clear()

        for y, tipo, dado in eventos:
            if tipo == 'linha':
                if pend and pend[0][-1]['y1'] <= y + 0.5:
                    flush_buf()
                    flush(y)
                buf.append(dado)
                continue
            flush_buf()
            flush(y)
            if tipo == 'banda':
                saida_pag.append(f"**{dado['rotulo']}**")
                saida_pag.extend(dado['itens'])
            else:
                saida_pag.append(f'_Rótulo vertical:_ {dado}')
        flush_buf()
        flush(1e9)
        md.append(f'<!-- página {pno + 1} do PDF -->')
        md.extend(saida_pag)
    txt = '\n\n'.join(md) + '\n'
    open(saida, 'w').write(txt)
    open(saida + '.removidos', 'w').write('\n'.join(removidos) + '\n')
    cp = Counter()
    for page in doc:
        t = nfc(page.get_text())
        t = re.sub(r'^Página \d+$', '', t, flags=re.M)
        cp.update(re.findall(r'\w+', t))
    cm = Counter(re.findall(r'\w+', re.sub(r'<!--.*?-->|_Rótulo vertical:_|\*\*', ' ', txt)))
    print(f'paginas={doc.page_count} palavras_pdf={sum(cp.values())} faltando={sum((cp - cm).values())} sobrando={sum((cm - cp).values())}')
    print('faltando:', dict(cp - cm))
    print('sobrando:', dict(cm - cp))


if __name__ == '__main__':
    main()
