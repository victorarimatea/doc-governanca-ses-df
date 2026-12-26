import json,glob,re,sys,unicodedata
from bs4 import BeautifulSoup
def norm(s): return re.sub(r'\s+','',unicodedata.normalize('NFC',s)).lower()
for rel in sorted(glob.glob('/home/claude/onda9/relatorio-grupo*.json')):
    g=re.search(r'grupo\d',rel).group()
    for o in json.load(open(rel)):
        base=o['arquivo_md'].split('/')[-1][:-3]
        h=open(f'/home/claude/onda9/fontes/{g}/{base}.html',encoding='utf-8').read()
        soup=BeautifulSoup(h,'lxml')
        els=soup.find_all(['strike','s','del'])+soup.find_all(style=re.compile(r'line-through',re.I))
        # keep outermost
        S=set(id(e) for e in els); out=[e for e in els if not any(id(p) in S for p in e.parents)]
        hs=norm(''.join(e.get_text() for e in out))
        md=open('/home/claude/doc-governanca-ses-df/'+o['arquivo_md'],encoding='utf-8').read()
        ms=norm(''.join(re.findall(r'~~(.+?)~~',md,re.S)))
        ms=re.sub(r'[*#>|\\]','',ms); hs2=hs
        flag='OK' if abs(len(hs2)-len(ms))<=max(10,len(hs2)*0.01) else 'VER'
        print(flag,o['id'],len(out),'elem',len(hs2),'chars html',len(ms),'chars md')
