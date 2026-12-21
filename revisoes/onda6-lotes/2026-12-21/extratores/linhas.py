import pymupdf, sys
def linhas(pdf, pag, clip=None):
    d = pymupdf.open(pdf); p = d[pag]
    out = []
    for b in p.get_text('dict', clip=clip)['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans'])
            if not t.strip(): continue
            f = l['spans'][0]
            out.append((round(l['bbox'][0],1), round(l['bbox'][1],1), round(l['bbox'][2],1), t, f['font'], round(f['size'],1)))
    return out
if __name__ == '__main__':
    pdf, pag = sys.argv[1], int(sys.argv[2])
    clip = pymupdf.Rect(*map(float, sys.argv[3].split(','))) if len(sys.argv) > 3 else None
    for l in linhas(pdf, pag, clip): print(l[0], l[1], l[2], l[5], l[4][-12:], '|', l[3])
