#!/usr/bin/env python3
"""Rotina de revisão do grupo 2 (lote 2026-12-09), não é extrator: correções manuais do corpo da
R6-0364 (NT 10/2023 DUAEC) depois do onda6_sei_g1_grade.py, conferidas contra a imagem das páginas.
Uso: python3 g2_fix_r60364.py <corpo.md> <saida.md>
"""
import re, sys

t = open(sys.argv[1]).read()
log = []


def rep(a, b, n=1):
    global t
    c = t.count(a)
    if c != n:
        raise SystemExit(f'esperado {n}, achado {c}: {a[:80]!r}')
    t = t.replace(a, b)
    log.append(a[:50])


# espaço de largura zero
t = t.replace('​', '')
# parágrafos partidos na quebra de página e sobrescritos
rep('com encaminhamento\n\nresponsável através de referência e contrarreferência, para a melhoria da assistência1.',
    'com encaminhamento responsável através de referência e contrarreferência, para a melhoria da assistência¹.')
rep('atenção secundária.3 Para isso', 'atenção secundária.³ Para isso')
rep('ou quando\n\nobservada a circunferência', 'ou quando observada a circunferência')
rep('entre 29a e 33a semanas', 'entre 29ª e 33ª semanas')
rep('### 2. Condições clínicas que indicam a necessidade de encaminhamento para CONSULTA PRÉ-NATAL ESPECIALIZADO - PANORAMA 3, nos\n\nAmbulatórios',
    '2. Condições clínicas que indicam a necessidade de encaminhamento para CONSULTA PRÉ-NATAL ESPECIALIZADO - PANORAMA 3, nos Ambulatórios')

# linha de tabela partida na quebra de página (p. 8-9): nódulo de tireoide
rep('''| Diagnóstico prévio de hipotireoidismo | Se em tratamento e TSH fora da meta (> 2,5 mUI/l) | AMARELA |

Diagnóstico de nódulo de -História pessoal ou familiar de primeiro grau de câncer de tireoide;

VERMELHA tireoide com alto risco de

-Radioterapia da linha média ou exposição à radiação ionizante na infância ou

doença neoplásica

adolescência;

- Ultrassonografia da tireoide de maior risco de malignidade: nódulo hipoecoico,

com microcalcificações, com vascularização central aumentada, margens

irregulares, mais alto do que largo na visão transversal, de crescimento rápido;

- Presença de sinais compressivos: ortopneia, rouquidão, disfagia alta, crescimento

rápido.
''', '''| Diagnóstico prévio de hipotireoidismo | Se em tratamento e TSH fora da meta (> 2,5 mUI/l) | AMARELA |
| Diagnóstico de nódulo de tireoide com alto risco de doença neoplásica | -História pessoal ou familiar de primeiro grau de câncer de tireoide; <br> -Radioterapia da linha média ou exposição à radiação ionizante na infância ou adolescência; <br> - Ultrassonografia da tireoide de maior risco de malignidade: nódulo hipoecoico, com microcalcificações, com vascularização central aumentada, margens irregulares, mais alto do que largo na visão transversal, de crescimento rápido; <br> - Presença de sinais compressivos: ortopneia, rouquidão, disfagia alta, crescimento rápido. | VERMELHA |
''')

# toxoplasmose, urgência (p. 13-14)
rep('''dor abdominal, cefaleia, confusão mental, falta de coordenação e convulsões) |

Pacientes com suspeita de toxoplasmose com lesão de órgão alvo

(coriorretinite, miocardite, meningoencefalite, pneumonia ou miosite)
''', '''dor abdominal, cefaleia, confusão mental, falta de coordenação e convulsões) |
| Pacientes com suspeita de toxoplasmose com lesão de órgão alvo (coriorretinite, miocardite, meningoencefalite, pneumonia ou miosite) |
''')

# fetos pequenos (p. 20-21)
rep('''para a idade gestacional | VERMELHA |

Fetos pequenos para a

Gestantes ENTRE 28 e 34 semanas de gestação

AMARELA idade gestacional (suspeita restrição de

Feto com peso ou circunferência abdominal

crescimento fetal)

ENTRE o percentil 3 e 10 para a idade gestacional

| Gestação gemelar | Dicoriônica Diamniótica - DiDi | VERDE |
|---|---|---|
''', '''para a idade gestacional | VERMELHA |
| Fetos pequenos para a idade gestacional (suspeita restrição de crescimento fetal) | Gestantes ENTRE 28 e 34 semanas de gestação Feto com peso ou circunferência abdominal ENTRE o percentil 3 e 10 para a idade gestacional | AMARELA |
| Gestação gemelar | Dicoriônica Diamniótica - DiDi | VERDE |
''')

# malformação fetal (p. 21-22)
rep('''| Inserção velamentosa de cordão SEM SANGRAMENTO ATIVO | Ver observação abaixo |

Feto com qualquer malformação suspeita em ecografia ou

Ver observação abaixo

com alterações sugestivas de síndrome genética

(que apresentam consequências clínicas/funcionais ou sociais como fenda labial ou palatina, sindactilia, microcefalia, hipoplasia ou ausência de membro, meningomielocele/espinha bífida, higroma cístico, onfalocele, gastrosquise, cardiopatia, anencefalia, dentre outras).

| Gestação gemelar monocoriônica monoamniótica ou diamniótica - MonoMono e MonoDi | Ver observação abaixo |
|---|---|
''', '''| Inserção velamentosa de cordão SEM SANGRAMENTO ATIVO | Ver observação abaixo |
| Feto com qualquer malformação suspeita em ecografia ou com alterações sugestivas de síndrome genética (que apresentam consequências clínicas/funcionais ou sociais como fenda labial ou palatina, sindactilia, microcefalia, hipoplasia ou ausência de membro, meningomielocele/espinha bífida, higroma cístico, onfalocele, gastrosquise, cardiopatia, anencefalia, dentre outras). | Ver observação abaixo |
| Gestação gemelar monocoriônica monoamniótica ou diamniótica - MonoMono e MonoDi | Ver observação abaixo |
''')

# luto perinatal: cabeçalho da segunda tabela em linhas soltas (p. 23-24)
rep('''CONDIÇÕES DE RISCO EM SAÚDE MENTAL NO PUERPÉRIO

CONDIÇÕES CLÍNICAS PARA O ENCAMINHAMENTO PARA

PSIQUIATRIA PERINATAL - HMIB - PANORAMA 3

SIGTAP: 03.01.01.007-2 (Consulta médica em atenção especializada)

Código Interno: 2018559 - Consulta médica em Luto - Perinatal

| CRITÉRIO | PRIORIDADE |
|---|---|
''', '''| CONDIÇÕES DE RISCO EM SAÚDE MENTAL NO PUERPÉRIO CONDIÇÕES CLÍNICAS PARA O ENCAMINHAMENTO PARA PSIQUIATRIA PERINATAL - HMIB - PANORAMA 3 SIGTAP: 03.01.01.007-2 (Consulta médica em atenção especializada) Código Interno: 2018559 - Consulta médica em Luto - Perinatal |  |
|---|---|
| CRITÉRIO | PRIORIDADE |
''')

# cabeçalho no pé da p. 24 e grade na p. 25
rep('''Código Interno: 0040001 - CONSULTA DE PRÉ-NATAL ALTO RISCO |
|---|

| CRITÉRIO | DETALHAMENTO | PRIORIDADE |
|---|---|---|
| INFECÇÃO''', '''Código Interno: 0040001 - CONSULTA DE PRÉ-NATAL ALTO RISCO |  |  |
|---|---|---|
| CRITÉRIO | DETALHAMENTO | PRIORIDADE |
| INFECÇÃO''')

# malformações müllerianas (p. 26), célula que ocupa as duas primeiras colunas
rep('''| Miomas uterinos maiores que 6 cm |  | AMARELA |

| Malformações müllerianas | AMARELA |
|---|---|
''', '''| Miomas uterinos maiores que 6 cm |  | AMARELA |
| Malformações müllerianas |  | AMARELA |
''')

# mola hidatiforme (p. 28)
rep('''| CRITÉRIO | PRIORIDADE |

Paciente com suspeita clínica ou diagnóstico histopatológico de

Ver observação abaixo neoplasia trofoblástica gestacional/mola hidatiforme
''', '''| CRITÉRIO | PRIORIDADE |
| Paciente com suspeita clínica ou diagnóstico histopatológico de neoplasia trofoblástica gestacional/mola hidatiforme | Ver observação abaixo |
''')

# subitens de segundo nível
rep('- Se Hb entre 8 e 11', '  - Se Hb entre 8 e 11')
rep('- Se Hb menor que 8', '  - Se Hb menor que 8')
rep('- Caso em que o resultado de Coombs Indireto positivo for igual ou maior que 1/16,\n\nREGULAR direto para a Medicina Fetal - HMIB - PANORAMA 3',
    '  - Caso em que o resultado de Coombs Indireto positivo for igual ou maior que 1/16, REGULAR direto para a Medicina Fetal - HMIB - PANORAMA 3')
rep('- Se Coombs Indireto positivo e TITULAGEM igual ou superior a 1/16,\n\nREGULAR direto para a Medicina Fetal - PANORAMA',
    '  - Se Coombs Indireto positivo e TITULAGEM igual ou superior a 1/16, REGULAR direto para a Medicina Fetal - PANORAMA')
for a in ['- Relatório com o conteúdo descritivo mínimo;', '- Laudo da Ultrassonografia obstétrica', '- Cartão do Pré-natal.']:
    t = re.sub(r'(?m)^' + re.escape(a), '  ' + a, t)

# formulário de contrarreferência (item 27) em parágrafos, como nas NT 11 e 12/2023 DUAEC
rep('''|  | Secretaria de Estado de Saúde do Distrito Federal Formulário de Contrarreferência das Atenção Secundária e Terciária em OBSTETRÍCIA para a Atenção Secundária e Primária |
|---|---|
| Identificação da Usuária: Nome: DN: ____/____/_______ |  |
| Diagnóstico obstétrico: |  |
| Conteúdo descritivo (conforme os critérios de encaminhamento de cada patologia): |  |

Tratamento proposto para o caso, conforme o Plano de Cuidados:

| Frequência indicada das próximas consultas na ATENÇÃO PRIMÁRIA ou SECUNDÁRIA: |
|---|
| Retorno programado para o AMBULATÓRIO DE REFERÊNCIA: |
| Orientações do especialista para seguimento na atenção primária: |
| Data: _____/_____/________ Médico: ____________________________________________________ |

### Anexo 1. Formulário de referência e contrarreferência do atendimento especializado em Obstetrícia

dos níveis terciário e secundário para o primário e/ou secundário.
''', '''Secretaria de Estado de Saúde do Distrito Federal

Formulário de Contrarreferência das Atenção Secundária e Terciária em OBSTETRÍCIA para a Atenção Secundária e Primária

Identificação da Usuária:

Nome: DN: ____/____/_______

Diagnóstico obstétrico:

Conteúdo descritivo (conforme os critérios de encaminhamento de cada patologia):

Tratamento proposto para o caso, conforme o Plano de Cuidados:

Frequência indicada das próximas consultas na ATENÇÃO PRIMÁRIA ou SECUNDÁRIA:

Retorno programado para o AMBULATÓRIO DE REFERÊNCIA:

Orientações do especialista para seguimento na atenção primária:

Data: _____/_____/________ Médico: ____________________________________________________

Anexo 1. Formulário de referência e contrarreferência do atendimento especializado em Obstetrícia dos níveis terciário e secundário para o primário e/ou secundário.
''')

# continuações de tabela na página seguinte: uma tabela só (mesmo número de colunas)
linhas = t.split('\n')
out = []
i = 0
while i < len(linhas):
    l = linhas[i]
    if l.startswith('|') and out and (out[-1] == '' or out[-1].startswith('|')):
        # procura a última linha de tabela antes das linhas em branco
        j = len(out) - 1
        while j >= 0 and out[j] == '':
            j -= 1
        if j >= 0 and out[j].startswith('|') and out[j] != l and i + 1 < len(linhas) and re.fullmatch(r'\|(---\|)+', linhas[i + 1]) \
                and out[j].count(' | ') == l.count(' | ') and len(out) - 1 - j <= 2 and 'SIGTAP' not in l:
            del out[j + 1:]
            out.append(l)
            log.append('junta tabela: ' + l[:40])
            i += 2
            continue
    out.append(l)
    i += 1
t = '\n'.join(out)
t = re.sub(r'\n{3,}', '\n\n', t)

# subitens "N. Condições …" dos grupos como #### (D11), todos em negrito no PDF
t = re.sub(r'(?m)^(?:### )?(\d\. Condi[çc]ões)', r'#### \1', t)

# listas de CID-10: um código por linha, como no PDF
def cid(m):
    p = m.group(0)
    return re.sub(r' (?=(?:[A-Z]\d\d|0\d\d)(?:\.\d)? )', '\n\n', p)
t = re.sub(r'(?m)^(?:[A-Z]\d\d|0\d\d)(?:\.\d)? .*$', cid, t)

# asteriscos de chamada literais
t = re.sub(r'(?<!\\)\*', r'\\*', t)

open(sys.argv[2], 'w').write(t)
print('\n'.join(log))
