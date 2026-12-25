import sys,re,unicodedata,glob,os,json
from bs4 import BeautifulSoup
def norm(x): return ' '.join(unicodedata.normalize('NFC',x).replace('~~','').split())
tot={}
for i in range(1,6):
    rel=json.load(open(f'/home/claude/onda9/relatorio-grupo{i}.json'))
    for o in rel:
        md='/home/claude/doc-governanca-ses-df/'+o['arquivo_md'] if not o['arquivo_md'].startswith('/') else o['arquivo_md']
        base=os.path.basename(md)[:-3]
        html=f'/home/claude/onda9/fontes/grupo{i}/{base}.html'
        if not os.path.exists(html): print('SEM HTML',html); continue
        s=BeautifulSoup(open(html,encoding='utf-8').read(),'lxml')
        t=unicodedata.normalize('NFC',open(md,encoding='utf-8').read())
        segs=[norm(r) for r in re.findall(r'~~(.+?)~~',t,flags=re.S)]
        segj=' ¦ '.join(segs)
        falta=[]
        for el in s.find_all(style=re.compile(r'line-through',re.I)):
            if el.find_parent(style=re.compile(r'line-through',re.I)): continue
            tx=norm(el.get_text(''))
            if len(tx)<2: continue
            # check every 8-word window present in some struck segment
            w=tx.split(); chunk=' '.join(w[:8]) if len(w)>=8 else tx
            if chunk not in segj: falta.append(tx[:90])
        print(f'grupo{i} {o["id"]} css={len(s.find_all(style=re.compile("line-through",re.I)))} faltando_risco={len(falta)}')
        for f in falta: print('    ',f)
