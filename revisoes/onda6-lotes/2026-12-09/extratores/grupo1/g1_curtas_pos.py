import re,sys
sys.path.insert(0,'/home/claude/onda6/extratores/grupo1')
from g1_ligaduras_wk import corrigir
from g1_juntar import juntar
def P(f): return open(f).read().strip('\n').split('\n\n')
def rep(t,pairs):
    for a,b in pairs:
        assert a in t, (a[:50])
        t=t.replace(a,b,1)
    return t
def heads(t,rules):
    out=[]
    for p in t.split('\n\n'):
        q=re.sub(r'^#+ ','',p)
        for rx,lv in rules:
            if re.match(rx,q): p=lv+' '+q; break
        else:
            if p.startswith('#') and not any(re.match(rx,q) for rx,_ in rules): p=q
        out.append(p)
    return '\n\n'.join(out)
TR={}
def force(t,idxs):
    P=t.split('\n\n'); out=[]
    for i,p in enumerate(P):
        if i in idxs and out:
            q=out[-1]; out[-1]=q+('' if q.endswith('-') and not q.endswith(' -') and not re.search(r'\d-$',q) else ' ')+p
        else: out.append(p)
    return '\n\n'.join(out)
# ---------- 0430 (Chrome)
t='\n\n'.join(P('0430-sei.md'))
t=rep(t,[('Brasília-DF, 16 de outubro de 2018 Nota Técnica SEI-GDF n.º 14/2018 - SES/SAIS/COASIS/DASIS','Nota Técnica SEI-GDF n.º 14/2018 - SES/SAIS/COASIS/DASIS\n\nBrasília-DF, 16 de outubro de 2018'),
 ('consulta de Cardiologia\n\nPediátrica','consulta de Cardiologia Pediátrica')])
t=heads(t,[(r'^(DO OBJETIVO|DOS MOTIVOS DE ENCAMINHAMENTO|DA CONCLUSÃO)$','###'),(r'^[4-7]\. [A-ZÁ]','####')])
open('0430-s4.md','w').write(t+'\n')
# ---------- 0438
p=P('0438-wk.md'); p=juntar(p,{3,4,5,60},log=False); t='\n\n'.join(p)
t,TR['0438']=corrigir(t,{'1':'ti',';':'ti','T':'tt'})
t=rep(t,[('Nota Técnica SEI-GDF n.º 20/2018 - SES/SAIS/COASIS/DASIS Brasília-DF, 29 de novembro de 2018','Nota Técnica SEI-GDF n.º 20/2018 - SES/SAIS/COASIS/DASIS\n\nBrasília-DF, 29 de novembro de 2018'),
 ('síndrome de sobreposição Condições clínicas','síndrome de sobreposição\n\nCondições clínicas'),
 ('an1-centrômero, an1-SCL 70, an1-RNP, an1-Jo1','anti-centrômero, anti-SCL 70, anti-RNP, anti-Jo1')])
TR['0438'][('an1-','anti-')]+=4
t=heads(t,[(r'^(DO OBJETIVO|DOS MOTIVOS DE ENCAMINHAMENTO|DA CONCLUSÃO)$','###'),(r'^([3-9]|10)\. [A-ZÁÚ]','####')])
open('0438-s4.md','w').write(t+'\n')
# ---------- 0443 (Chrome)
t='\n\n'.join(P('0443-sei.md'))
s=t.index('PATOLOGIAS\n\nVERMELHO'); e=t.index('3. CONCLUSÃO')
tab='''| PATOLOGIAS | VERMELHO | AMARELO | VERDE |
|---|---|---|---|
| Lactente (até 24 meses de vida) com displasia broncopulmonar | Dependente de oxigênio ou ventilação assistida domiciliar | Não dependente de O2 e apresenta esforço respiratório |  |
| Lactente (até 24 meses de vida) sibilante/ sibilância recorrente | Lactente com 3 episódios de sibilância no decorrer de 6 meses, que apresenta esforço expiratório e necessita de tratamento medicamentoso |  |  |
| Crianças e lactentes consideradas de risco para reinternações devido a causas respiratórias ou cardiovasculares. | 2 ou mais internações nos últimos 6 meses | 2 ou mais internações no último ano. |  |
| Pós alta de internação em unidade de terapia intensiva, com necessidade de ventilação mecânica e com comprometimento da capacidade funcional. | Até 60 dias após a alta |  |  |
| Asma | 1 ou mais internações com necessidade de intubação nos últimos 6 meses. | 2 ou mais internações no último ano | Uso contínuo inaladores/nebulização com broncodilatador |
| Transplantados cardíaco e pulmonar | Até 60 dias após a alta <br> Perda funcional devido à dispnéia, dificuldade de realizar atividades do dia a dia | Dispnéia aos médios e grandes esforços. |  |

'''
t=t[:s]+tab+t[e:]
t=rep(t,[('1- CONTEXTO 1.1 ASSUNTO: Critérios de Encaminhamento para CONSULTA EM FISIOTERAPIA RESPIRATÓRIA PEDIÁTRICA CÓDIGO SISREG 1804127','1- CONTEXTO\n\n1.1 ASSUNTO: Critérios de Encaminhamento para CONSULTA EM FISIOTERAPIA RESPIRATÓRIA PEDIÁTRICA CÓDIGO SISREG 1804127'),
 ('1.2. INTRODUÇÃO A fisioterapia','1.2. INTRODUÇÃO\n\nA fisioterapia'),('1.4. JUSTIFICATIVA As pneumopatias','1.4. JUSTIFICATIVA\n\nAs pneumopatias'),
 ('- CID - Sinais e sintomas;','- CID\n\n- Sinais e sintomas;'),
 ('3.2. CONSIDERAÇÕES FINAIS Recomendações aos centros executores:','3.2. CONSIDERAÇÕES FINAIS\n\nRecomendações aos centros executores:'),
 ('será a seguinte: 4 vagas','será a seguinte:\n\n4 vagas'),('Ações complementares - Após a alta','Ações complementares\n\n- Após a alta')])
t=heads(t,[(r'^(1- CONTEXTO|2\. RELATO|3\. CONCLUSÃO)$','###'),(r'^(1\.1 ASSUNTO|1\.[2-4]\. |2\.1\. |2\.1\.\d\.|2\.2 |3\.[12]\. )','####')])
open('0443-s4.md','w').write(t+'\n')
# ---------- 0511
p=P('0511-wk.md'); p=juntar(p,{5,7,29},log=False); t='\n\n'.join(p)
t,TR['0511']=corrigir(t,{'5':'ti','2':'tí','\t':'ti'})
n=len(re.findall(r'eMul5\b',t)); t=re.sub(r'eMul5\b','eMulti',t); TR['0511'][('eMul5','eMulti')]+=n
t=force(t,{10})
t=heads(t,[(r'^[1-7]\. [A-ZÁÇÕ]+','###'),(r'^Quadro 1:','####')])
open('0511-s4.md','w').write(t+'\n')
# ---------- 0512
p=P('0512-wk.md'); p=juntar(p,{4,5,87,88,89,90,91,92,93,94,95,96},log=False); t='\n\n'.join(p)
t,TR['0512']=corrigir(t,{'D':'ti'})
t=heads(t,[(r'^[1-6]\. [A-ZÀ-Ú ]+:?$','###')])
t=force(t,{12,28,37,47,48,50,51,53,55})
t=heads(t,[(r'^[1-6]\. [A-ZÀ-Ú ]+:?$','###'),(r'^(UTILIZAÇÃO DE ANTIPSICÓTICOS|HALOPERIDOL \(DECANOATO\)|ZUCLOPENTIXOL)$','####')])
t=force(t,{49})
open('0512-s4.md','w').write(t+'\n')
# ---------- 0515
p=[x.replace('\u200b','') for x in P('0515-wk.md') if x not in ('- g (p p p p','g p')]
p=juntar(p,{4,5,39,57,58,61,65,77,78,79,80,81,82,83,84},{69,71},log=False); t='\n\n'.join(p)
t,TR['0515']=corrigir(t,{'?':'ti','K':'tí','O':'fí','.':('ti',True)})
n=t.count('an?-'); t=t.replace('an?-','anti-'); TR['0515'][('an?-','anti-')]+=n
t=heads(t,[(r'^[1-6]\. [A-ZÁÇÕ ]+','###'),(r'^(I|II) - [A-Z]+$','####')])
t=force(t,{28,52,54,58,59,61,65})
t=rep(t,[('12(39):1-8 McCormack PL.','12(39):1-8\n\nMcCormack PL.')])
t=heads(t,[(r'^[1-6]\. [A-ZÁÇÕ ]+','###'),(r'^(I|II) - [A-Z]+$','####')])
open('0515-s4.md','w').write(t+'\n')
import json
json.dump({k:sum(v.values()) for k,v in TR.items()},open('trocas.json','w'))
print({k:sum(v.values()) for k,v in TR.items()})
