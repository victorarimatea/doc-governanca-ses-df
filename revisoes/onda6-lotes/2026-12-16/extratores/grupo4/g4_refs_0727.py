# Rotina de revisão do grupo 4 (lote 2026-12-16), não é extrator: remonta a lista de referências da
# NT 5/2021 CAT-COVID19 (R6-0727) pela linha de base de cada trecho, com o número do item à esquerda (x < 60).
import pymupdf,re,unicodedata
LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl', 'ƫ': 'tti'})
d=pymupdf.open('/home/claude/entrada/onda-6-ses-df/R6-0727.pdf')
items=[];started=False;done=False
for pno in range(6,10):
    if done: break
    p=d[pno]
    lines=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['text'].strip(): lines.append((s['bbox'][3],s['bbox'][0],s['text'],s['bbox'][2]))
    lines.sort()
    rows=[]
    for y,x,t,x1 in lines:
        if rows and abs(rows[-1][0]-y)<=2.5: rows[-1][1].append((x,t,x1))
        else: rows.append([y,[(x,t,x1)]])
    for y,parts in rows:
        parts.sort()
        txt=''
        prev=None
        for x,t,x1 in parts:
            if prev is not None and x-prev>1.5 and not txt.endswith(' ') and not t.startswith(' '): txt+=' '
            txt+=t; prev=x1
        txt=re.sub(r' {2,}',' ',txt).strip()
        if 'REFERÊNCIAS BIBLIOGRÁFICAS' in txt: started=True; continue
        if not started: continue
        if txt.startswith('Elaborado por'): done=True; break
        if re.match(r'^\d{2}/\d{2}/\d{4}|^https://sei.df.gov.br/sei/controlador', txt): continue
        m=re.match(r'^(\d+\.)\s+(.*)$',txt)
        if m and parts[0][0]<60:
            items.append([m.group(1), m.group(2)])
        elif items and items[-1][1].endswith('–'):
            items[-1][1]+=txt
        else:
            items[-1][1]+=('' if items[-1][1].endswith('-') and not items[-1][1].endswith(' -') else ' ')+txt
out='\n'.join(f'{n} {unicodedata.normalize("NFC",t.translate(LIG))}' for n,t in items)
print(out)
