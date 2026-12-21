import sys, re; sys.path.insert(0,'/home/claude/onda6/s020')
import dodf
P='/home/claude/entrada/onda-6-ses-df/R6-0002.pdf'
ls=dodf.coletar(P,[(0,40,232,300,770),(0,305,55,565,770),(1,40,55,300,770),(1,305,55,565,770)])
dir_=lambda pg,x0: 293 if x0<300 else 560
esq=lambda pg,x0: 42 if x0<300 else 309
Q=r'^(A SECRETÁRIA|Considerando|Art\. |§ |Parágrafo único|[IVXL]+ - |[a-z]\) |CAPÍTULO|Seção )'
pars=dodf.reflow(ls,dir_,quebra_antes=Q,esquerda=esq,hifen_real=True)
print('\n'.join(dodf.HIFENS),file=sys.stderr)
out=[];i=0
while i<len(pars):
    p=pars[i]
    if re.match(r'^CAPÍTULO [IVXL]+$',p): out.append('#### '+p+' — '+pars[i+1]); i+=2; continue
    if re.match(r'^Seção [IVXL]+$',p): out.append('##### '+p+' — '+pars[i+1]); i+=2; continue
    out.append(p); i+=1
open('R6-0002-corpo.md','w').write('\n\n'.join(out)+'\n')
