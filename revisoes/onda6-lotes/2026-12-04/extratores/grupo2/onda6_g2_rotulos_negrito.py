"""Separa rótulos em negrito (linha inteira em negrito) colados ao parágrafo seguinte pelo extrator.
uso: splitbold.py pdf corpo.md  (reescreve corpo.md; imprime as separações)"""
import sys, re, pymupdf
pdf, md = sys.argv[1], sys.argv[2]
doc = pymupdf.open(pdf)
bold = []
for p in doc:
    rows = {}
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if not s['text'].strip(): continue
                k = round(s['bbox'][3])
                rows.setdefault(k, []).append(s)
    # junta bases próximas
    ks = sorted(rows)
    merged = []
    for k in ks:
        if merged and k - merged[-1][0] <= 3:
            merged[-1][1].extend(rows[k])
        else:
            merged.append([k, list(rows[k])])
    for k, ss in merged:
        ss.sort(key=lambda s: s['bbox'][0])
        if all(s['flags'] & 16 or 'Bold' in s['font'] for s in ss):
            t = ''
            for j, sp in enumerate(ss):
                if j and sp['bbox'][0] - ss[j-1]['bbox'][2] > 1 and not t.endswith(' '): t += ' '
                t += sp['text']
            t = re.sub(r'\s+', ' ', t).strip()
            if len(t) >= 3 and re.match(r'^(\d+[A-Z]?(\.\d+)*\)?[\.\-)]?|[A-Za-z]\))', t):
                bold.append(t)
txt = open(md, encoding='utf-8').read()
paras = txt.split('\n\n')
out = []
n = 0
for para in paras:
    done = False
    for b in sorted(set(bold), key=len, reverse=True):
        if para.startswith(b + ' ') and len(para) > len(b) + 1 and not para.startswith('|') and not para.startswith('#'):
            out.append(b); out.append(para[len(b) + 1:]); n += 1; done = True
            print('separado:', b)
            break
    if not done:
        out.append(para)
open(md, 'w', encoding='utf-8').write('\n\n'.join(out))
print('total', n)
