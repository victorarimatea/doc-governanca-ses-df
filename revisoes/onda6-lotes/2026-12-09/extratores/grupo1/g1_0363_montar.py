import re
corpo=open('0363-pos2.md').read().strip('\n')
# chamadas de nota com asterisco no começo da linha ficam como texto
corpo=re.sub(r'^(\*+)(?= )', lambda m: '\\*'*len(m.group(1)), corpo, flags=re.M)
a1=open('anexo1.md').read().strip('\n')
a1=a1.replace('ENCAMINHAMEN TO','ENCAMINHAMENTO').replace('ENCAMINHAME NTO','ENCAMINHAMENTO')
a1=a1.replace('OBSERVAÇÃO 1 : nos','OBSERVAÇÃO 1: nos').replace('#### GESTANTES OLESCENTES','#### GESTANTES ADOLESCENTES')
a1=a1.replace('OBSERVAÇÕES TÓPICO 7:\n\n- Em quaisquer','OBSERVAÇÕES TÓPICO 7:\n\n\\* Em quaisquer')
corte=a1.index('- O agendamento é realizado no próprio Adolescentro')
fim_ad=a1.index('\n\n',corte)
a1=a1[:fim_ad]
cab1='''### Anexo 1

Governo do Distrito Federal

Secretaria de Estado de Saúde

Subsecretaria de Atenção Integral à Saúde

Coordenação de Atenção Especializada à Saúde

Diretoria de Serviços de Urgência, Apoio Diagnóstico e Cirurgias

Referência Técnica Distrital de Ginecologia e Obstetrícia

CONDIÇÕES CLÍNICAS PARA ENCAMINHAMENTO PARA OS AMBULATÓRIOS DE PRÉ-NATAL DE ALTO RISCO

**PRÉ-NATAL DE RISCO INTERMEDIÁRIO <br> PRÉ-NATAL DE ALTO RISCO <br> CONSULTA ESPECIALIZADA EM PRÉ-NATAL DE ALTO RISCO, OBSTETRÍCIA E MEDICINA FETAL <br> AVALIAÇÃO DE EMERGÊNCIA NA MATERNIDADE DE VINCULAÇÃO DA GESTANTE**

**A SES/DF reformula os ambulatórios para atendimento à gestante, definindo o fluxo de encaminhamento nos casos de gestações com intercorrências que necessitem de serviços com maior complexidade de atendimento.**

| Código Interno | Código Unificado | Grupo/Procedimento/Consulta |
|---|---|---|
| 2018101 | 03.01.01.036-6 | CONSULTA EM PRÉ-NATAL DE RISCO INTERMEDIÁRIO GERAL |
| 0040001 | 03.01.01.036-6 | CONSULTA EM PRÉ-NATAL DE ALTO RISCO |
| 0710110 | 03.01.01.007-2 | CONSULTA EM OBSTETRÍCIA – MEDICINA FETAL |
| 2018626 | 03.01.01.007-2 | CONSULTA EM GINECOLOGIA OBSTETRÍCIA – MOLA HIDATIFORME |

Como retaguarda de atendimento à gestante a SES/DF ainda dispõe de

| Código Interno | Código Unificado | Grupo/Procedimento/Consulta |
|---|---|---|
| 2018558 | 03.01.01.007-2 | CONSULTA EM PSIQUIATRIA – PERINATAL |
| 0201288 | 03.01.01.007-2 | CONSULTA EM LUTO PERINATAL |
| 0201288 | 03.01.01.007-2 | CONSULTA PARA ADOLESCENTE VÍTIMA DE VIOLÊNCIA SEXUAL |

| CONDIÇÃO OBSTÉTRICA e/ou COMORBIDADE PRINCIPAL | PRÉ-NATAL DE RISCO INTERMEDIÁRIO PRÉ-NATAL DE ALTO RISCO | CLASSIFICAÇÃO DE RISCO E PRIORIDADE | DESCRIÇÃO DA CLASSIFICAÇÃO DE RISCO E PRIORIDADE | DESCRITIVO MÍNIMO ESPECÍFICO |
|---|---|---|---|---|
|  |  |  | **JUSTIFICATIVA E OBJETIVO** <br> **A Nota Técnica N.º 1/2024 - SES/SAIS/CATES/DUAEC, trata-se da atualização da Nota Técnica Nº 10/2023 - SES/SAIS/CATES/DUAEC de 06 de julho de 2023 (116959086), elaborada para melhor entendimento ou compreensão dos fluxos e critérios de encaminhamento na REDE SES/DF, e tem como objetivo apresentar os principais elementos que serão observados para o encaminhamento das usuárias da atenção primária para atendimento na atenção secundária e terciária para a especialidade de Obstetrícia, na Secretaria de Estado de Saúde do Distrito Federal.** <br> **A uniformização e padronização de condutas para o encaminhamento de pacientes para outros níveis de atenção, permite o atendimento integral à saúde da mulher, aumenta a qualidade da assistência e organiza as demandas para que não haja sobrecarga, com melhoria do acesso e continuidade do cuidado.** |  |

DOS MOTIVOS DE ENCAMINHAMENTO PARA <br> CONSULTA EM PRÉ-NATAL DE RISCO INTERMEDIÁRIO <br> PRÉ-NATAL DE ALTO RISCO <br> CONSULTA EM OBSTETRÍCIA E MEDICINA FETAL'''
fim1='''RTD de Ginecologia e Obstetrícia da SES/DF <br> RTD Colaborador de Ginecologia e Obstetrícia da SES/DF <br> Câmara Técnica de Ginecologia e Obstetrícia da SES/DF <br> Diretoria de Regulação da Atenção Ambulatorial CRDF <br> Central de Regulação Ambulatorial do CRDF

Nota Técnica nº 01/2024 - SES/SAIS/CATES/DUAEC <br> Anexo 1 - Condições clínicas para encaminhamento para os Ambulatórios de Pré-Natal de Risco Intermediário, Pré-Natal de Alto Risco, Consulta Especializada em Obstetrícia e Medicina Fetal e Avaliação de Emergência na maternidade de vinculação da gestante.'''
a2=open('anexo2.md').read().strip('\n')
open('0363-secao4.md','w').write(corpo+'\n\n'+cab1+'\n\n'+a1+'\n\n'+fim1+'\n\n'+a2+'\n')
