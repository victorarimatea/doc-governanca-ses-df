import pymupdf, re, unicodedata
d=pymupdf.open('/home/claude/entrada/onda-6-ses-df/R6-0791.pdf')
L=str.maketrans({'Ɵ':'ti','Ʃ':'tt','İ':'fí','ﬁ':'fi','ﬂ':'fl'})
def hlines(p):
    ys=[]
    for dr in p.get_drawings():
        for it in dr['items']:
            if it[0]=='re' and it[1].height<2 and it[1].width>50: ys.append(it[1].y0)
            elif it[0]=='l' and abs(it[1].y-it[2].y)<1 and abs(it[1].x-it[2].x)>50: ys.append(it[1].y)
    ys=sorted(ys); out=[]
    for y in ys:
        if not out or y-out[-1]>4: out.append(y)
    return out
def lines(p,y0,y1):
    res=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            bb=l['bbox']; t=''.join(s['text'] for s in l['spans'])
            if not t.strip(): continue
            yc=(bb[1]+bb[3])/2
            if yc<27 or yc>815: continue
            if y0<yc<y1: res.append((bb[0],bb[1],bb[3],t))
    return res
def cells(p,y0,y1,split):
    ls=lines(p,y0,y1); col={0:[],1:[]}
    for x,ya,yb,t in ls: col[0 if x<split else 1].append((ya,yb,x,t))
    out=[]
    for c in (0,1):
        items=sorted(col[c]); paras=[]; last=None
        # merge same-baseline fragments
        merged=[]
        for ya,yb,x,t in items:
            if merged and abs(merged[-1][0]-ya)<2: merged[-1]=(merged[-1][0],yb,merged[-1][2],merged[-1][3]+' '+t if x>merged[-1][2] else t+' '+merged[-1][3])
            else: merged.append((ya,yb,x,t))
        for ya,yb,x,t in merged:
            t=re.sub(r'\s+',' ',t).strip()
            if last is not None and ya-last<4: paras[-1]+=' '+t
            else: paras.append(t)
            last=yb
        out.append(paras)
    return out
def table(spec):
    rows=[]
    for pg,y0,y1,split,cont in spec:
        p=d[pg-1]; hs=[y for y in hlines(p) if y0-1<=y<=y1+1]
        bounds=[y0]+hs+[y1] if hs and hs[0]>y0+3 else hs+[y1] if hs else [y0,y1]
        if not hs: bounds=[y0,y1]
        if hs and hs[0]-y0<=3: bounds=hs+([y1] if y1-hs[-1]>3 else [])
        else: bounds=[y0]+hs+([y1] if y1-hs[-1]>3 else [])
        for i in range(len(bounds)-1):
            a,b=cells(p,bounds[i],bounds[i+1],split)
            if not a and not b: continue
            if i==0 and cont and rows:
                rows[-1][0]+=a; rows[-1][1]+=b
            else: rows.append([a,b])
    return rows
def md(rows):
    o=[]
    for a,b in rows:
        f=lambda ps:' <br> '.join(ps).replace('|','\\|')
        o.append(f'| {f(a)} | {f(b)} |')
    o.insert(1,'|---|---|')
    return '\n'.join(o)
T1=table([(2,378,812,161,False),(3,0,527,161,True)])
T2=table([(3,561,812,195,False),(4,0,812,195,True),(5,0,812,195,True),(6,0,111,195,True)])
s=md(T1)+'\n\nSÍFILIS CONGÊNITA\n\n'+md(T2)
s=unicodedata.normalize('NFC',s.translate(L))
open('/tmp/g6/0791-tabs.md','w').write(s); print(s)
