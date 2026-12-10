"""Candidatos a quebra de parágrafo: linha visual que termina em . ; : e linha seguinte que começa por maiúscula ou número,
na mesma página e com espaço pequeno entre elas (o extrator juntou). Uso: python3 quebras.py pdf"""
import pymupdf, sys, re
d = pymupdf.open(sys.argv[1])
for pi, pg in enumerate(d):
    rows = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if not t: continue
            y = l['bbox'][1]
            for r in rows:
                if abs(r[0] - y) < 2.5: r[1].append((l['bbox'][0], t, l['bbox'][2])); break
            else: rows.append([y, [(l['bbox'][0], t, l['bbox'][2])], ])
    rows.sort(key=lambda r: r[0])
    L = [(r[0], ' '.join(x[1] for x in sorted(r[1])), max(x[2] for x in r[1])) for r in rows]
    for a, b in zip(L, L[1:]):
        if re.search(r'[.;:]$', a[1]) and re.match(r'^[A-ZÀ-Ú0-9]', b[1]) and b[0] - a[0] < 16:
            print(f'p{pi+1} ...{a[1][-45:]!r} || {b[1][:50]!r}')
