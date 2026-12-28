"""IMDRF N88 (PDF do Word/Acrobat PDFMaker) -> corpo Markdown da versão EN.
Uso: python3 -I imdrf_n88.py <pdf> <saida.body.md>
Regras: skill v1.22, ETAPA 1 (portais internacionais), §WORD regras 1, 2, 14 e 15.
- Linhas agrupadas pela posição vertical; parágrafo novo quando o espaço entre linhas passa de 14 pt
  (entrelinha de 12 pt, espaço entre parágrafos de 18 pt) ou na troca de tamanho de fonte.
- Títulos de 30 pt com ###; número do princípio (x=43) unido ao texto (x=65) como item de lista.
- Trecho em negrito no começo do princípio vai entre ** **.
- Chamadas de nota (fonte < 8 pt no corpo) viram sobrescritos; notas (9 pt) vão depois do trecho da página, em <sub>.
- Sai do corpo: cabeçalho corrido "IMDRF/AIML WG/N88 FINAL: 2025" (págs. 3 a 9) e número de página (9 pt negrito, rodapé).
- Hífen no fim da linha é mantido (Word sem hifenização automática: "real-" + "world").
"""
import re, sys, unicodedata
import pymupdf

SUP = str.maketrans('0123456789,', '⁰¹²³⁴⁵⁶⁷⁸⁹،')


def sup(t):
    t = t.strip()
    return ''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(c)] if c.isdigit() else ('˒' if c == ',' else c) for c in t)


def linhas(page, pg):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            spans = [s for s in l['spans'] if s['text'].strip()]
            if not spans: continue
            y = round(l['bbox'][1]); x = round(l['bbox'][0])
            out.append(dict(x=x, y=y, spans=spans, size=max(s['size'] for s in spans)))
    # junta linhas na mesma base (até 3 pt)
    out.sort(key=lambda r: (r['y'], r['x']))
    res = []
    for r in out:
        if res and abs(res[-1]['y'] - r['y']) <= 3:
            res[-1]['spans'] += r['spans']; res[-1]['size'] = max(res[-1]['size'], r['size']); continue
        res.append(r)
    return res


def texto_linha(r, nota=False):
    partes = []
    for s in r['spans']:
        t = s['text']
        bold = bool(s['flags'] & 16)
        if s['size'] < 8 and not nota:
            partes.append(('S', sup(t)))
        elif s['size'] < 8 and nota:
            partes.append(('N', t.strip()))
        else:
            partes.append(('B' if bold else 'T', t))
    return partes


def main(pdf, saida):
    d = pymupdf.open(pdf)
    md = []
    for pg, page in enumerate(d, 1):
        L = linhas(page, pg)
        corpo, notas = [], []
        for r in L:
            txt = ''.join(s['text'] for s in r['spans']).strip()
            if txt == 'IMDRF/AIML WG/N88 FINAL: 2025' and r['y'] < 60 and pg >= 3: continue
            if re.fullmatch(r'\d+', txt) and r['y'] > 780 and r['size'] < 10: continue
            if r['size'] < 9.5 and r['size'] >= 8.5 and r['y'] > 500 and pg in (6, 7):
                notas.append(r); continue
            if r['spans'][0]['size'] < 8 and pg in (6, 7):
                notas.append(r); continue
            corpo.append(r)
        # parágrafos
        paras = []
        prev = None
        for r in corpo:
            txt = ''.join(s['text'] for s in r['spans'])
            novo = prev is None or (r['y'] - prev['y']) > 14 or abs(r['size'] - prev['size']) > 0.5
            # número do princípio sozinho na linha (x=43) seguido do texto em x=65
            if prev is not None and re.fullmatch(r'\d+\.\s*', ''.join(s['text'] for s in prev['spans'])) and r['x'] > 55:
                novo = False
            if novo:
                paras.append([r])
            else:
                paras[-1].append(r)
            prev = r
        for p in paras:
            size = max(r['size'] for r in p)
            segs = []
            for r in p:
                segs.append(texto_linha(r))
            # monta o texto: linhas unidas com espaço; hífen final mantido sem espaço
            out = ''
            bold_on = False
            for k, seg in enumerate(segs):
                linha = ''
                for tipo, t in seg:
                    if tipo == 'B' and not bold_on:
                        linha += '**'; bold_on = True
                    elif tipo in ('T',) and bold_on and t.strip():
                        linha = linha.rstrip() + '** ' if not linha.rstrip().endswith(':') else linha.rstrip() + '** '
                        bold_on = False
                    linha += t
                linha = re.sub(r'\s+', ' ', linha)
                if out and not out.endswith('-'):
                    out = out.rstrip() + ' '
                out += linha.strip() if out else linha.strip()
            if bold_on: out = out.rstrip() + '**'
            out = re.sub(r'\*\*\s+\*\*', ' ', out)
            out = re.sub(r'\s+([⁰¹²³⁴⁵⁶⁷⁸⁹˒]+)', r'\1', out)  # chamada colada à palavra
            out = re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹˒]+)\s+([.,;:])', r'\1\2', out)
            out = out.replace('˒', ',')
            out = unicodedata.normalize('NFC', out).strip()
            m = re.match(r'^(\d+)\.\s*(.*)$', out)
            if size >= 29:
                md.append('### ' + out.replace('**', ''))
            elif m and pg >= 6 and p[0]['x'] < 50 and pg != 3:
                md.append(f'{m.group(1)}. {m.group(2)}')
            else:
                md.append(out)
        if notas:
            ns = []
            for r in notas:
                t = ''.join(('' if s['size'] < 8 else '') + (sup(s['text']) + ' ' if s['size'] < 8 else s['text']) for s in r['spans'])
                t = re.sub(r'\s+', ' ', t).strip()
                if r['spans'][0]['size'] < 8: ns.append(t)
                else: ns[-1] = ns[-1] + ' ' + t
            for t in ns:
                md.append('<sub>' + unicodedata.normalize('NFC', t) + '</sub>')
    open(saida, 'w', encoding='utf-8').write('\n\n'.join(md) + '\n')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
