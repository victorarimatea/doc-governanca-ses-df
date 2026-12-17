# Edição final do R6-0674 (grupo 2, lote 2026-12-17) sobre a saída do g2_montar_r0674.py: títulos, Sumário (D3), tabelas refeitas, quadros dos informativos, figuras e leituras visuais, e-mails omitidos, títulos de anexo e cabeçalhos dos despachos.
import re, json, sys
sys.path.insert(0, '/home/claude/onda6/extratores/grupo2')
ID = 'NOTA-INFORMATIVA-SESDF-2-2021-GAFAE-HEPATITES-VIRAIS-CEAF-PARA-CESAF'
A = f'../assets/{ID}/'
s = open('/tmp/g2w/p1.md').read()
P = [p for p in s.strip('\n').split('\n\n')]
def idx(start, frm=0):
    for i in range(frm, len(P)):
        if P[i].startswith(start): return i
    raise KeyError(start)
def rep(old, new, count=1):
    global P
    t = '\n\n'.join(P)
    n = t.count(old)
    assert n == count, (old[:60], n)
    t = t.replace(old, new)
    P = t.split('\n\n')
def rng(a, b, new, frm=0):
    """troca os parágrafos de P[a..b] (inclusive), achados pelo começo do texto"""
    global P
    i = idx(a, frm); j = idx(b, i)
    P = P[:i] + new + P[j+1:]

# ---------- Nota Informativa ----------
rep('Brasília-DF, 14 de julho de 2021. Nota Informativa n.º 2/2021 - SES/SAIS/CATES/DIASF/GAFAE',
    'Nota Informativa n.º 2/2021 - SES/SAIS/CATES/DIASF/GAFAE\n\nBrasília-DF, 14 de julho de 2021.')
rep('\n\n1. ASSUNTO:\n\n', '\n\n### 1. ASSUNTO:\n\n')
rep('\n\n2. CONTEXTUALIZAÇÃO\n\n', '\n\n### 2. CONTEXTUALIZAÇÃO\n\n')
rep('\n\n3. HISTÓRICO DA TRANSIÇÃO\n\n', '\n\n### 3. HISTÓRICO DA TRANSIÇÃO\n\n')
rep('\n\n3.1. Dados de pacientes cadastrados por UDM\n\n', '\n\n#### 3.1. Dados de pacientes cadastrados por UDM\n\n')
rep('nº7319/2020- CGAHV', 'nº7319/2020-CGAHV')
rep('Nº 319/2020- CGAHV', 'Nº 319/2020-CGAHV', 2)

# ---------- Relatório UNIVILLE ----------
rep('Doc. SEI/GDF 65849868\n\nPROJETO HEPATITES VIRAIS - MS/OPAS/UNIVILLE\n\nDISTRITO FEDERAL\n\nRELATÓRIO DE ATIVIDADES',
    'Doc. SEI/GDF 65849868\n\n### Anexo — Relatório de atividades do Projeto Hepatites Virais - MS/OPAS/UNIVILLE (65886135)\n\n'
    'PROJETO HEPATITES VIRAIS - MS/OPAS/UNIVILLE\n\nDISTRITO FEDERAL\n\n'
    'RELATÓRIO DE ATIVIDADES')
rep('Coordenadora do programa: Beatriz Maciel Luz (vigilanciaist.df@gmail.com)', 'Coordenadora do programa: Beatriz Maciel Luz ([dado pessoal omitido])')
rep('Ponto focal/tutora: Júlia Moreira de Souza Dantas (juliamsdantas@gmail.com)', 'Ponto focal/tutora: Júlia Moreira de Souza Dantas ([dado pessoal omitido])')
rep('Apoiadora: Dafny Oliveira de Matos (dafnyomatos@gmail.com)', 'Apoiadora: Dafny Oliveira de Matos ([dado pessoal omitido])\n\n> [Imagem identificada na página 5 — ilustração da capa (fígado e vírus da hepatite); elemento ilustrativo, não guardado]')
rng('1. PRODUTO 01: MAPEAMENTO ....', '3. PRODURO 03: MONITORAMENTO ....', [
 '| Item | Página (PDF) |\n|---|---|\n'
 '| [1. PRODUTO 01: MAPEAMENTO](#1-produto-01-mapeamento) | 3 |\n'
 '| [2. PRODUTO 02: AÇÕES, ESTRATÉGIAS E CRONOGRAMA](#2-produto-02-ações-estratégias-e-cronograma) | 4 |\n'
 '| [3. PRODURO 03: MONITORAMENTO](#3-produro-03-monitoramento) | 8 |'])
for h in ['1. PRODUTO 01: MAPEAMENTO', '2. PRODUTO 02: AÇÕES, ESTRATÉGIAS E CRONOGRAMA', '3. PRODURO 03: MONITORAMENTO', '4. PRODUTO 04: RELATÓRIO FINAL']:
    rep('### ' + h, '#### ' + h)
rep('durante os cinco dias úteis da semana.\n\nNas policlínicas', 'durante os cinco dias úteis da semana. Nas policlínicas')
rep('antivirais para Hepatites B e C.\n\nHavia 768', 'antivirais para Hepatites B e C. Havia 768')
rep('no DF é de\n\n35 usuários.', 'no DF é de 35 usuários.')
# cronograma 1
rng('Período', '15 a 30/06 Plano de melhorias', [
 '| Período | Atividade |\n|---|---|\n'
 '| 09/04 | Envio do relatório de diagnóstico situacional para a Univille – MS – OPAS. |\n'
 '| 12/04 | Reunião para discussão de atividades (apoiadora + SES/DF). |\n'
 '| 13 a 26/4 | Elaboração dos formulários de avaliação: <br> - para a população <br> - para os prescritores <br> - para farmacêuticos, técnicos e auxiliares <br> Elaboração de cartaz com QR code para divulgação do formulário de avaliação para a população; <br> Elaboração da versão para imprimir do formulário de avaliação para a população. |\n'
 '| 03 a 12/05 | Divulgação e preenchimento dos formulários para prescritores e para farmacêuticos, técnicos e auxiliares. |\n'
 '| 13/05 às 10h | Reunião para discussão de atividades (apoiadora + SES/DF). |\n'
 '| 15/05 | Envio do relatório de ações, estratégias e cronograma para a Univille. |\n'
 '| 03 a 31/05 | Divulgação e preenchimento dos formulários para a população pela versão virtual ou impressa. |\n'
 '| 27/04 a 31/05 | Solicitação do número de pacientes previamente cadastrados na CEAF com os CIDs de Hepatites, para comparação. |\n'
 '| Até 31/05 | Elaboração de carta-modelo a ser enviada ao prescritor pelos farmacêuticos. |\n'
 '| Até 31/05 | Solicitação ao MS quanto a treinamento sobre formulário e críticas do sistema. |\n'
 '| 17 a 28/05 | Visita às UDMs e conversa com os gestores sobre o cuidado farmacêutico. |\n'
 '| 01 a 15/06 | Pactuação em CIB – levar ao colegiado e conselho de saúde. |\n'
 '| 15 a 30/06 | Plano de melhorias para cada UDM, com cronograma de implementação das ações. |'])
# imagem p9
i = idx('Havia 768 pessoas') if False else idx('De forma a avaliar o número de pacientes migrados')
P.insert(i + 1, f'> [Tabela em imagem na página 9 do PDF — transcrita por leitura visual]\n\n'
 f'![Total de pacientes autorizados por mês, Hepatite B e Hepatite C, agosto a dezembro de 2020]({A}p009-tabela-1.png)\n\n'
 '_Texto da figura:_\n\n'
 'UF Estab. Autorizador: DISTRITO FEDERAL — 3. Total de Pacientes Autorizados\n\n'
 '| Mês Ano da Autorização | AGO 2020 | SET 2020 | OUT 2020 | NOV 2020 | DEZ 2020 | Total |\n|---|---|---|---|---|---|---|\n'
 '| PCDT | Total Pacientes | Total Pacientes | Total Pacientes | Total Pacientes | Total Pacientes | Total Pacientes |\n'
 '| HEPATITE B | 107 | 136 | 204 | 159 | 162 | 768 |\n'
 '| HEPATITE C | 2 | 16 | 33 | 8 | 9 | 68 |\n'
 '| Total | 109 | 152 | 237 | 167 | 171 | 836 |')
TAB1 = ('| Ações e Atividades | Status |\n|---|---|\n'
 '| 1. Oficina Operacionalização | Não se aplica. |\n'
 '| 2. Nota Técnica - CIT | Não se aplica. |\n'
 '| 3. Definição do Sistema de Informação pelas UF (até 120 dias após a publicação da Portaria de migração); | Finalizado. Definido o sistema Siclom Hepatites. |\n'
 '| 4. Definição da rede de farmácias e fluxos nas UF (até 120 dias após a publicação da Portaria de migração); | Finalizado. |\n'
 '| 5. Adequação de Sistemas de Informação; | Finalizado. |\n')
rng('| Ações e Atividades Status |', '| Ações e Atividades Status |', [TAB1 +
 '| 6. Treinamento para o uso do Siclom, mediante necessidade. | Em andamento. Houve um treinamento em outubro de 2020, porém está sendo estudada a necessidade de outro evento para dirimir dúvidas decorrentes do uso do sistema. |\n'
 '| 7. Migração gradativa dos pacientes | Em andamento. Os pacientes cadastrados para o tratamento de Hepatite B foram migrados para as UDMs e os pacientes cadastrados para o tratamento de Hepatite C estão em migração para a Farmácia Escola do HUB. |\n'
 '| 8. Ajustes dos fluxos de programação e distribuição (estabelecer monitoramento constante para ajuste nos fluxos) | Em andamento. Está sendo monitorado e avaliado. |'])
k = idx('| Ações e Atividades | Status |') + 1
rng('| Ações e Atividades Status |', '| Ações e Atividades Status |', [TAB1 +
 '| 6. Treinamento para o uso do Siclom, mediante necessidade. | Finalizado.* |\n'
 '| 7. Migração gradativa dos pacientes | Finalizado. |\n'
 '| 8. Ajustes dos fluxos de programação e distribuição (estabelecer monitoramento constante para ajuste nos fluxos) | Finalizado. |'], k)
rep('\n\n* Houve um treinamento', '\n\n\\* Houve um treinamento')
# cronograma 2
rng('Período', 'Julho 2021 Apresentar', [
 '| Período | Atividade |\n|---|---|\n'
 '| 15/06 | Compilado de respostas dos formulários de avaliação: <br> - para os prescritores <br> - para farmacêuticos, técnicos e auxiliares |\n'
 '| 25/06 | Otimizar as estratégias de divulgação do formulário de avaliação do usuário. |\n'
 '| 25/06 | Definir as UDMs para dispensação de antivirais contra Hepatite D |\n'
 '| Até 30/06 | Elaboração de carta-modelo a ser enviada ao prescritor pelos farmacêuticos. |\n'
 '| 21 a 30/06 | Conversa com os gestores sobre o cuidado farmacêutico. |\n'
 '| 23/06 | Reunião para discussão dos resultados de avaliação do novo modelo implantado. |\n'
 '| 21 a 30/06 | Plano de melhorias para cada UDM, com cronograma de implementação das ações. |\n'
 '| Julho 2021 | Apresentar o novo modelo ao colegiado e conselho de saúde (equivalente à pactuação em CIB no DF) |'])
def graf(pg, n, arq, leg, linhas):
    return (f'> [Gráfico em imagem na página {pg} do PDF — Google Forms; texto transcrito por leitura visual]\n\n'
            f'![{leg}]({A}{arq})\n\n_Texto da figura:_\n\n' + linhas)
G1 = graf(12, 1, 'p012-grafico-1.png', 'Em qual unidade da SES você mais atende pessoas com Hepatite C ou B?',
 '"Em qual unidade da SES você mais atende pessoas com Hepatite C ou B?" — 6 respostas\n\n'
 '| Resposta | Percentual |\n|---|---|\n| Hospital de Base | — |\n| Hospital Dia | 16,7% |\n| Serviço privado | 33,3% |\n| Policlinica 2 HRc | 33,3% |\n| HRT | 16,7% |')
OPC = ('| De forma geral, sim, o acesso ficou facilitado | {a} |\n| De forma geral, sim, porém ainda há algumas dificuldades | {b} |\n'
       '| Não está nem melhor nem pior. O acesso permanece semelhante | — |\n'
       '| De forma geral, não. A dispensação era melhor quando aconteciam na farmáci… | {c} |\n'
       '| De forma geral, não. O acesso aos medicamentos deveria ser mantido na… | {d} |')
G2 = graf(13, 2, 'p013-grafico-2.png', 'Melhoria do acesso ao tratamento da Hepatite B',
 '"Você considera que houve melhoria do acesso ao tratamento das hepatites virais com a inclusão dos medicamentos no Componente Estratégico da Assistência Farmacêutica e consequente mudança dos locais de dispensação do tratamento da HEPATITE B para as Policlínicas, Farmácia Escola e Hospital Dia?" — 6 respostas\n\n'
 '| Resposta | Percentual |\n|---|---|\n' + OPC.format(a='16,7%', b='66,7%', c='—', d='16,7%'))
G3 = graf(13, 3, 'p013-grafico-3.png', 'Melhoria do acesso ao tratamento da Hepatite C',
 '"Você considera que houve melhoria do acesso ao tratamento das hepatites virais com a inclusão dos medicamentos no Componente Estratégico da Assistência Farmacêutica e consequente mudança dos locais de dispensação do tratamento para HEPATITE C para a Farmácia Escola do HUB?" — 6 respostas\n\n'
 '| Resposta | Percentual |\n|---|---|\n' + OPC.format(a='16,7%', b='50%', c='16,7%', d='16,7%'))
ASP = ['Formulários e documentação n…', 'Formulários e documentação n…', 'Qualidade nas informações so…', 'Clareza nas informações sobre…',
       'Relatos dos pacientes sobre os…', 'Facilidade de acesso por meio…', 'Facilidade de acesso por meio…', 'Tempo para cadastro dos usuá…']
def barras(vals):
    return '| Aspecto (rótulo truncado na imagem) | Respostas |\n|---|---|\n' + '\n'.join(f'| {a} | {v} |' for a, v in zip(ASP, vals))
G4 = graf(14, 4, 'p014-grafico-4.png', 'Quais aspectos você considera que pioraram?',
 '"Quais aspectos você considera que pioraram? Marque todos que se aplicam." — 6 respostas (eixo de 0 a 4)\n\n' +
 barras(['3 (50%)', '3 (50%)', '2 (33,3%)', '3 (50%)', '3 (50%)', '4 (66,7%)', '4 (66,7%)', '2 (33,3%)']))
G5 = graf(14, 5, 'p014-grafico-5.png', 'Quais aspectos você considera que melhoraram?',
 '"Quais aspectos você considera que melhoraram? Marque todos que se aplicam." — 6 respostas (eixo de 0 a 4)\n\n' +
 barras(['4 (66,7%)', '4 (66,7%)', '2 (33,3%)', '1 (16,7%)', '2 (33,3%)', '1 (16,7%)', '1 (16,7%)', '2 (33,3%)']))
G6 = graf(16, 6, 'p016-grafico-6.png', 'Em qual farmácia da atenção secundária você atua?',
 '"Em qual farmácia da atenção secundária você atua?" — 6 respostas\n\n'
 '| Resposta | Percentual |\n|---|---|\n| POLICLINICA DE TAGUATINGA | 33,3% |\n| FARMÁCIA AMBULATORIAL DE IST/AIDS - POLICLÍNICA II - CEILÂNDIA | — |\n'
 '| HOSPITAL DIA / ASA SUL | 33,3% |\n| POLICLINICA DO GAMA - FARMACIA DIP | — |\n| POLICLINICA PLANALTINA - GSAS 2 NORTE | 33,3% |\n| FARMÁCIA ESCOLA-HUB | — |')
G7 = graf(16, 7, 'p016-grafico-7.png', 'A farmácia em que você atua atende quais agravos?',
 '"A farmácia em que você atua atende quais agravos?" — 6 respostas\n\n'
 '| Resposta | Percentual |\n|---|---|\n| Hepatite B | 100% |\n| Hepatite C | — |\n| Ambos | — |\n| Não sei dizer, precisei consultar um colega | — |')
def depois(start, txt):
    i = idx(start); P.insert(i + 1, txt)
depois('- A maior parte dos prescritores que respondeu', G1)
depois('- A maior parte dos prescritores considera', G2)
depois('- Os prescritores consideram que as documentações', G3)
depois('- Considerando a implementação do novo modelo de dispensação dos antivirais para Hepatite B', G4 + '\n\n' + G5)
depois('- Apenas metade das UDMs', G6 + '\n\n' + G7) if False else None
depois('- Todos os respondentes do formulário', G6)
depois('- Apenas metade das UDMs', G7)
# citações
for st in ['“Para a Hepatite B chegamos', '“Respeitar a decisao', '“Na Hepatite C a situação', '“Depois que o formulário', 'Quando o paciente é transferido', 'Sugestão: utilizar como parâmetro']:
    i = idx(st); P[i] = '> ' + P[i]
# quadros (informativos)
import g2_quadros_r0674 as Q
T = Q.txt
def cut(a, b):
    i = T.index(a); j = T.index(b, i) + len(b); return T[i:j]
def bq(b):
    out = []
    items = Q.fmt(b)
    for k, x in enumerate(items):
        if out and not (x.startswith('- ') and items[k-1].startswith('- ')):
            out.append('>')
        out.append('> ' + x)
    return '\n'.join(out)
q1 = cut('A Farmácia Escola do Hospital', '(http://www.saude.df.gov.br/hepatite-c/)')
q2 = cut('Você sabia que os medicamentos', 'Escola do HUB.\n\n----------------------------')
q3 = cut('Não esqueça de levar:', '(http://www.saude.df.gov.br/hepatiteb/)')
rng('| A Farmácia Escola do Hospital', '| Não esqueça de levar:', [bq(q1), bq(q2), bq(q3)])
i = T.index('Senhor(a) usuário(a),'); j = T.rindex('______________________.') + len('______________________.')
blocks = ['Senhor(a) usuário(a),' + x for x in T[i:j].split('Senhor(a) usuário(a),')[1:]]
# cada bloco termina no "ligue para ___." (o resto entre blocos é texto do relatório, que já está no corpo)
qs = []
for b in blocks:
    e = b.index('______________________.') + len('______________________.')
    qs.append(bq(b[:e]))
first = idx('| Senhor(a) usuário(a), Todas as pessoas com o CID B16.0 e B18.1 (preenchidos no campo 10 do seu formulário) precisam')
last = idx('| OU Ο Paciente com hepatite delta (campo 16) sem ativação da doença ou elevação de ALT/AST após 48 semanas de tratamento com alfapeginterferona (campo 20), sem cirrose (campo 15) e com contraindicação')
assert all(P[x].startswith('|') for x in range(first, last + 1))
P = P[:first] + qs + P[last+1:]
rng('| Visão multiprofissional', '| Visão multiprofissional', ['> **Visão multiprofissional do PCDT da Hepatite B**\n>\n> Palestrantes: Bruno Pinheiro dos Santos e Karen Cristine Tonini\n>\n> Moderadora: Julia Moreira de Souza Dantas\n>\n> Data de Execução: 29/07/2021\n>\n> Horário: 10 horas\n>\n> Carga horária: 02 horas'])
rep('junto à\n\nSubsecretaria de Gestão de Pessoas', 'junto à Subsecretaria de Gestão de Pessoas')
# print do WhatsApp (p27)
depois('Apesar da dispensação de medicamentos para HCV',
 '> [Imagem identificada na página 27 — captura de tela de mensagem encaminhada no WhatsApp, sem identificação de pessoa; texto transcrito por leitura visual]\n\n'
 f'![Mensagem encaminhada sobre a satisfação dos usuários]({A}p027-figura-1.jpeg)\n\n_Texto da figura:_\n\n'
 '- Encaminhada\n- No geral, muitos usuários da HEPATITE manifestando satisfação e elogiando a transferência do elenco do CE para as UDMs, relatam melhorias no atendimento.\n'
 '- Então parabéns a nós das UDMs e aos demais envolvidos em nível central.\n- 16:48')
# rede de farmácias
rep('Rede de Farmácias do DF', '**Rede de Farmácias do DF**')
rep('Hospital DIA Endereço: EQS 508/509 Asa Sul, Brasília-DF.', '**Hospital DIA**\n\nEndereço: EQS 508/509 Asa Sul, Brasília-DF.')
rep('Policlínica de Planaltina Endereço:', '**Policlínica de Planaltina**\n\nEndereço:')
rep('Policlínica de Taguatinga Endereço: C12, Área Especial nº 1, Taguatinga Centro/DF Telefone (61) 3353-8300 Horário de funcionamento:',
    '**Policlínica de Taguatinga**\n\nEndereço: C12, Área Especial nº 1, Taguatinga Centro/DF\n\nTelefone (61) 3353-8300\n\nHorário de funcionamento:')
rep('Policlínica do Gama Endereço:', '**Policlínica do Gama**\n\nEndereço:')
rep('Policlínica do Hospital Regional de Ceilândia Endereço:', '**Policlínica do Hospital Regional de Ceilândia**\n\nEndereço:')
rep('Farmácia Escola – Farmácia do Hospital Universitário de Brasília (HUB) Endereço: L-2 Norte, quadra 605, Asa Norte – Brasília/DF Telefone (61) 2028-5548 Acesse aqui o site da Farmácia Escola para',
    '**Farmácia Escola – Farmácia do Hospital Universitário de Brasília (HUB)**\n\nEndereço: L-2 Norte, quadra 605, Asa Norte – Brasília/DF\n\nTelefone (61) 2028-5548\n\n**Acesse aqui o site da Farmácia Escola** para')
# ---------- Memorando e despachos ----------
rep('Doc. SEI/GDF 65849868', 'Doc. SEI/GDF 65849868')  # noop
rep('nesse local\n\nGOVERNO DO DISTRITO FEDERAL', 'nesse local\n\n### Anexo — Memorando Nº 33/2021 - SES/SAIS/CATES/DIASF/GAFAE (65886988)\n\nGOVERNO DO DISTRITO FEDERAL')
rep('Brasília-DF, 14 de julho de 2021. Memorando Nº 33/2021 - SES/SAIS/CATES/DIASF/GAFAE', 'Memorando Nº 33/2021 - SES/SAIS/CATES/DIASF/GAFAE\n\nBrasília-DF, 14 de julho de 2021.')
DESP = [('65886988', '66209447', 'Despacho - SES/SAIS', 'Brasília-DF, 20 de julho de 2021.'),
        ('66209447', '66786039', 'Despacho - SES/GAB/ARINS/CGSES', 'Brasília-DF, 29 de julho de 2021.'),
        ('66786039', '66830484', 'Despacho - SES/SAIS', 'Brasília-DF, 29 de julho de 2021.'),
        ('66830484', '66890540', 'Despacho - SES/SAIS/CATES/DIASF/GAFAE', 'Brasília-DF, 30 de julho de 2021.'),
        ('66890540', '66981532', 'Despacho - SES/SAIS/CATES/DIASF', 'Brasília-DF, 02 de agosto de 2021.'),
        ('66981532', '67005501', 'Despacho - SES/SAIS', 'Brasília-DF, 02 de agosto de 2021.')]
for ant, num, tipo, data in DESP:
    rep(f'Doc. SEI/GDF {ant}\n\nGOVERNO DO DISTRITO FEDERAL', f'Doc. SEI/GDF {ant}\n\n### Anexo — {tipo} ({num})\n\nGOVERNO DO DISTRITO FEDERAL')
    if f'{data} {tipo}' in '\n\n'.join(P):
        rep(f'{data} {tipo}\n', f'{tipo}\n\n{data}\n') if False else rep(f'{data} {tipo}\n\n', f'{tipo}\n\n{data}\n\n')
    elif f'{tipo} {data}' in '\n\n'.join(P):
        rep(f'{tipo} {data}', f'{tipo}\n\n{data}')
rep('Secretaria Executiva do Colegiado de Gestão da Secretaria de Estado de Saúde do\n\nDistrito Federal', 'Secretaria Executiva do Colegiado de Gestão da Secretaria de Estado de Saúde do Distrito Federal')
rep('CEP 70719-040 - DF 00060-00319580/2021-25', 'CEP 70719-040 - DF\n\n00060-00319580/2021-25')
open('/tmp/g2w/corpo-final.md', 'w').write(('\n\n'.join(P).rstrip() + '\n').replace('ﬁ', 'fi').replace('ﬂ', 'fl'))
