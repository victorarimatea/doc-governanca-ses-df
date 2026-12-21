import sys, re; sys.path.insert(0,'/home/claude/onda6/s020')
import dodf
P='/home/claude/entrada/onda-6-ses-df/R6-0001.pdf'
R=[(6,40,820,390,880),(6,400,50,760,880)]
ls=dodf.coletar(P,R)
if '-v' in sys.argv:
    for l in ls: print(round(l[1]),round(l[2]),round(l[3]),l[4][:90])
    sys.exit()
dir_=lambda pg,x0: 382.7 if x0<395 else 751.2
esq=lambda pg,x0: 42 if x0<395 else 411
Q=r'^(Art\. |[a-z]\. |GERÊNCIA|DIRETORIA|FUNDAÇÃO|APOIO)'
pars=dodf.reflow(ls,dir_,quebra_antes=Q,esquerda=esq)
print('\n'.join(dodf.HIFENS),file=sys.stderr)
open('R6-0001-corpo.md','w').write('\n\n'.join(pars)+'\n')
