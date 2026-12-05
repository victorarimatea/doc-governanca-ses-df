"""Une ao item de lista anterior o parágrafo que, no PDF, começa numa linha de continuação do item
(recuo pendente alinhado ao texto do item, depois de linhas do item). uso: itemjoin.py pdf corpo.md [--dry]"""
import sys, re, pymupdf
pdf, md = sys.argv[1], sys.argv[2]
dry = '--dry' in sys.argv
skips = [a[7:] for a in sys.argv if a.startswith('--skip=')]
BUL = set('•●▪■◦○❖➢✓►-–')
doc = pymupdf.open(pdf)
lines = []  # (texto normalizado, x0, tipo) tipo: 'bul' (linha de item), 'cont', 'other'
def norm(t): return re.sub(r'\s+', ' ', t).strip()
for p in doc:
    rows = []
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip(): rows.append(s)
    rows.sort(key=lambda s: (round(s['bbox'][3]), s['bbox'][0]))
    # agrupar por base
    grp = []
    for s in rows:
        if grp and abs(s['bbox'][3] - grp[-1][0]) <= 3: grp[-1][1].append(s)
        else: grp.append([s['bbox'][3], [s]])
    state = None  # x do texto do item corrente
    for y, ss in grp:
        ss.sort(key=lambda s: s['bbox'][0])
        t = norm(''.join(s['text'] for s in ss))
        x0 = ss[0]['bbox'][0]
        first = ss[0]['text'].strip()
        if first and first[0] in BUL and len(first) <= 2:
            tx = ss[1]['bbox'][0] if len(ss) > 1 else x0 + 15
            state = tx
            lines.append((norm(''.join(s['text'] for s in ss[1:])), x0, 'bul'))
        elif state is not None and abs(x0 - state) <= 3:
            lines.append((t, x0, 'cont'))
        else:
            state = None
            lines.append((t, x0, 'other'))
txt = open(md, encoding='utf-8').read()
paras = txt.split('\n\n')
def key(s): return re.sub(r'[^\w]', '', s)[:40]
cont = {}
for t, x, k in lines:
    kk = key(t)
    if len(kk) >= 12: cont.setdefault(kk, set()).add(k)
out = []
n = 0
for para in paras:
    prev = out[-1] if out else ''
    isitem = re.match(r'^\s*- ', prev or '')
    if isitem and para and not re.match(r'^(\s*- |#|\||>|!\[|_Texto)', para):
        kk = key(para)
        ks = [v for k2, v in cont.items() if k2.startswith(kk[:30]) or kk.startswith(k2[:30])] if len(kk) >= 12 else []
        if ks and all(v == {'cont'} for v in ks) and not any(para.startswith(x) for x in skips):
            print('UNIDO:', prev[:50].replace('\n',' '), '<<', para[:70].replace('\n',' '))
            out[-1] = prev + ' ' + para; n += 1
            continue
    out.append(para)
if not dry:
    open(md, 'w', encoding='utf-8').write('\n\n'.join(out))
print('total', n)
