import json,glob,re,yaml,sys
keys={}
for rel in glob.glob('/home/claude/onda9/relatorio-grupo*.json'):
    for o in json.load(open(rel)):
        p=o['arquivo_md']; m=re.match(r'.*/(LEI-FEDERAL|LEI-COMPLEMENTAR-FEDERAL)-(\d+)-(\d{4})-',p)
        n=f"{int(m.group(2)):,}".replace(',','.')
        keys[(m.group(1),n,m.group(3))]=p.split('/')[-1][:-3]
def match(ref):
    # 26/12/2026: só a lei citada no começo da referência (não a citada entre parênteses)
    ref=re.split(r'\(',ref,1)[0]
    for (esp,n,ano),idd in keys.items():
        if ano not in ref: continue
        if esp.startswith('LEI-COMP'):
            if re.search(r'(Lei Complementar n[ºo°]\s*|LC\s*)'+re.escape(n)+r'(/|,| de )',ref): return idd
        elif re.search(r'(?<!Complementar )Lei n[ºo°]\s*'+re.escape(n)+r'(/|,| de )',ref): return idd
log=[]
for f in sorted(glob.glob('[01]*/*.md')):
    t=open(f,encoding='utf-8').read()
    if not t.startswith('---\n'): continue
    end=t.index('\n---',4); head=t[:end]; body=t[end:]
    lines=head.split('\n'); changed=False
    for i,l in enumerate(lines):
        mref=re.search(r'referencia:\s*"([^"]*)"',l) or re.search(r"referencia:\s*'([^']*)'",l)
        if not mref: continue
        idd=match(mref.group(1))
        if not idd: continue
        if 'alvo: null' in l:
            lines[i]=l.replace('alvo: null',f'alvo: "{idd}"',1); changed=True; log.append((f,mref.group(1),idd)); continue
        for j in range(i+1,min(i+6,len(lines))):
            if re.match(r'\s*- ',lines[j]) or not lines[j].startswith(' '): break
            if re.match(r'\s*alvo:\s*null\s*$',lines[j]):
                lines[j]=lines[j].replace('null',f'"{idd}"'); changed=True; log.append((f,mref.group(1),idd)); break
        # also look backward (alvo before referencia)
        else: pass
    if changed:
        nh='\n'.join(lines); yaml.safe_load(nh[4:])
        open(f,'w',encoding='utf-8').write(nh+body)
for x in log: print(*x,sep=' | ')
print(len(log))
# 29/12/2026: a coordenadora desfez à mão os alvos que caíam em recorte sem o dispositivo alterado
# (Lei 11.340/2006 e Lei 14.344/2022 -> LEP art. 152; Lei 13.146/2015 -> Lei 8.213/1991 fora dos arts. 19 a 23).
