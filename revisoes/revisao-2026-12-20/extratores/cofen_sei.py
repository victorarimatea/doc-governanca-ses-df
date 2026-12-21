"""Resolução Cofen nº 766/2024: documento do SEI/Cofen impresso pelo Chrome (Skia/PDF) -> corpo Markdown.
Regras: §SEI (parágrafo pelo recuo e pelo espaço entre linhas, assinatura eletrônica no corpo, rodapé fora)
e §WEB (hífen no fim da linha é real). Uso: python3 -I cofen_sei.py <pdf> <saida.body.md>
"""
import re, sys, unicodedata
import pymupdf

src, out = sys.argv[1], sys.argv[2]
d = pymupdf.open(src)
linhas = []   # (pagina, x0, y0, y1, texto, tamanho)
for pn, p in enumerate(d):
    if pn == 3:      # página 4: só "Referência: Processo…", "SEI nº…" e endereço do Cofen (§SEI, regra 6)
        continue
    for b in p.get_text('dict')['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            t = ''.join(s['text'] for s in l['spans'])
            sz = l['spans'][0]['size']
            if sz < 9 and (l['bbox'][1] < 25 or l['bbox'][1] > 810):
                continue  # cabeçalho e rodapé de impressão
            t = unicodedata.normalize('NFC', t.replace('\xa0', ' '))
            if not t.strip():
                continue
            linhas.append((pn, l['bbox'][0], l['bbox'][1], l['bbox'][3], t, sz))

paras = []
assin = []
prev = None
for (pn, x0, y0, y1, t, sz) in linhas:
    t = re.sub(r'[ ]+', ' ', t).strip()
    # bloco de assinatura lado a lado (página 3, y 540–580)
    if pn == 2 and 540 <= y0 <= 580:
        assin.append((x0 > 260, y0, t)); prev = (pn, y1, x0); continue
    novo = True
    if prev is not None:
        mesma_pag = prev[0] == pn
        gap = y0 - prev[1] if mesma_pag else None
        if mesma_pag and gap is not None and gap < 2 and x0 < 100:
            novo = False                    # linha seguinte do mesmo parágrafo (margem 40)
        if mesma_pag and gap is not None and gap < 2 and x0 > 300 and prev[2] > 300:
            novo = False                    # ementa recuada
        if mesma_pag and gap is not None and gap < 2 and sz < 11.5:
            novo = False                    # texto de autenticação (11 pt)
        if not mesma_pag and x0 < 100:
            novo = False                    # continuação na página seguinte
    if novo or not paras:
        paras.append(t)
    else:
        a = paras[-1]
        paras[-1] = a + t if (a.endswith('-') or a.endswith('?')) else a + ' ' + t
    prev = (pn, y1, x0)

# assinatura: coluna esquerda e depois a direita, uma linha por elemento
col = [sorted([a for a in assin if not a[0]], key=lambda a: a[1]), sorted([a for a in assin if a[0]], key=lambda a: a[1])]
blocos_assin = ['  \n'.join(a[2] for a in c) for c in col if c]
# inserir a assinatura antes do primeiro "Documento assinado eletronicamente"
i = next(k for k, p in enumerate(paras) if p.startswith('Documento assinado eletronicamente'))
paras = paras[:i] + blocos_assin + paras[i:]
open(out, 'w', encoding='utf-8').write('\n\n'.join(paras) + '\n')
print(len(paras), 'parágrafos')
