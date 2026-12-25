import sys,re,unicodedata
from bs4 import BeautifulSoup
html,md,aplicar=sys.argv[1],sys.argv[2],len(sys.argv)>3
def N(x): return unicodedata.normalize('NFC',x)
s=BeautifulSoup(open(html,encoding='utf-8').read(),'lxml')
linhas=N(open(md,encoding='utf-8').read()).split('\n')
n=0
for el in s.find_all(style=re.compile(r'line-through',re.I)):
    if el.find_parent(style=re.compile(r'line-through',re.I)): continue
    tx=' '.join(N(el.get_text('')).split())
    if len(tx)<2: continue
    achou=False
    for k,l in enumerate(linhas):
        lc=' '.join(l.split())
        if tx in lc and '~~'+tx not in lc and not lc.startswith('~~'+tx[:20]):
            if '~~' in lc and tx in ''.join(re.findall(r'~~(.+?)~~',lc)): continue
            novo=lc.replace(tx,'~~'+tx+'~~',1)
            print(f'L{k+1}\n  - {lc[:220]}\n  + {novo[:220]}')
            linhas[k]=novo; achou=True; n+=1; break
    if not achou: print('NAO ACHEI:',tx[:120])
if aplicar: open(md,'w',encoding='utf-8').write('\n'.join(linhas))
print('trocas',n)
