"""Versão 1.1 das Portarias SES-DF 117/2026, 252/2024 e 434/2024 (revisão semanal de 27/12/2026):
conferência de vigência pelo DODF e conferência palavra a palavra com a matéria (§SINJ, regra 8-A).
A comparação foi feita no navegador do aplicativo Claude no computador do Victor, sem copiar o texto:
total de palavras e SHA-256 da lista ordenada "palavra:contagem" (assinatura_palavras.py) dos dois lados,
e, havendo diferença, o mesmo cálculo por balde de primeira letra para achar as palavras.
Uso: python3 -I vigencia_sesdf.py <acervo>
"""
import re, sys, os
A = os.path.join(sys.argv[1], '02-legislacao-distrital')
HOJE = '2026-12-27'
FONTE = 'Portal do Diário Oficial do DF (matéria da norma e busca exata por atos posteriores que a citam), 27/12/2026'
CASOS = {
 'PORTARIA-SESDF-117-2026-PRESCRICAO-E-DISPENSACAO-FARMACIAS-AMBULATORIAIS': dict(
   status='Vigente (texto republicado no DODF nº 177, de 23/09/2026, por incorreção no original do DODF nº 61, de 01/04/2026). Busca exata no portal do Diário Oficial do DF em 27/12/2026: nenhum ato que a altere ou revogue; o art. 58 revoga a Portaria nº 250, de 17 de dezembro de 2014',
   obs='- **Conferência de vigência e de texto (versão 1.1, 27/12/2026):** busca exata no portal do Diário Oficial do DF por "Portaria nº 117, de 20 de fevereiro de 2026" e "Portaria nº 117/2026": as duas matérias da própria portaria (original, https://dodf.df.gov.br/dodf/materia/visualizar?co_data=585722&p=portaria-n-117-de-20-de-fevereiro-de-2026, DODF nº 61, de 01/04/2026; republicação, https://dodf.df.gov.br/dodf/materia/visualizar?co_data=630249&p=portaria-n-117-de-20-de-fevereiro-de-2026-, DODF nº 177, de 23/09/2026) e atos de outros órgãos com o mesmo número (Portaria nº 117/2026 da Secretaria de Atendimento à Comunidade, retificada pela Portaria nº 120/2026) e ordens de serviço que só a citam; nenhum ato que a altere ou revogue. Comparação palavra a palavra (§SINJ, regra 8-A) da matéria republicada, lida no navegador do aplicativo Claude no computador do Victor (título do ato e parágrafos da matéria), com esta transcrição: 7.684 palavras na matéria e 7.683 na versão 1.0; a única diferença é uma linha de 23 sublinhados que a matéria traz entre "Matrícula e assinatura do responsável pelo atendimento." (Anexo II) e a nota "(*) Republicado…", ausente da página do SINJ-DF. A linha foi acrescentada; depois disso, a lista de palavras da transcrição é igual à da matéria (7.684 palavras, mesmo SHA-256 da lista ordenada `563a5692a7fa1780…`). O texto da republicação continua sendo o desta transcrição.'),
 'PORTARIA-SESDF-252-2024-ALTERA-PORTARIA-321-2023': dict(
   status='Vigente (sem revogação indicada no texto compilado do SINJ-DF, página impressa em 13/10/2026). Busca exata no portal do Diário Oficial do DF em 27/12/2026: nenhum ato que a altere ou revogue',
   obs='- **Conferência de vigência e de texto (versão 1.1, 27/12/2026):** busca exata no portal do Diário Oficial do DF por "Portaria nº 252, de 24 de maio de 2024" e "Portaria nº 252/2024": a matéria da própria portaria (https://dodf.df.gov.br/dodf/materia/visualizar?co_data=398785&p=portaria-n-252-de-24-de-maio-de-2024; DODF nº 101, de 28/05/2024) e atos de outros órgãos com o mesmo número (Portaria nº 252/2024 da Secretaria da Família, alterada pelas Portarias nº 303 e 350/2025; da Polícia Civil, revogada pela Portaria nº 302/2025; da SEAPE, citada pela Portaria nº 237/2025) e ordens de serviço que só a citam; nenhum ato que altere ou revogue esta portaria. Comparação palavra a palavra (§SINJ, regra 8-A) da matéria, lida no navegador do aplicativo Claude no computador do Victor, com esta transcrição: 4.270 palavras na matéria e 4.263 na versão 1.0. A diferença estava nas tabelas "Folga Compensatória de Feriado (FF)" e "Cedido (CE)" da página 15 do PDF, que a versão 1.0 tinha achatado em texto corrido, com as células coladas ("08:00 às 12:00FF4") e a linha do Serviço de 3 horas do CE fora de ordem. As duas tabelas foram refeitas em Markdown pela grade da matéria do DODF (mesma forma das tabelas vizinhas: FF com Manhã e Tarde, a linha de 7 horas só na Noite; CE com a segunda linha de 3 horas), sem mudar palavra; depois disso, a lista de palavras da transcrição é igual à da matéria (4.270 palavras, mesmo SHA-256 da lista ordenada `8deb667a865097eb…`).'),
 'PORTARIA-SESDF-434-2024-ACOLHIMENTO-E-CLASSIFICACAO-DE-RISCO': dict(
   status='Vigente (texto do DODF nº 180, de 19/09/2024, igual ao da página da norma no SINJ-DF salva em 08/11/2026, sem alterações anotadas). Busca exata no portal do Diário Oficial do DF em 27/12/2026: nenhum ato que a altere ou revogue; o art. 9º revoga a Portaria SES-DF nº 55/2024',
   obs='- **Conferência de vigência e de texto (versão 1.1, 27/12/2026):** busca exata no portal do Diário Oficial do DF por "Portaria nº 434, de 17 de setembro de 2024" e "Portaria nº 434/2024": a matéria da própria portaria (https://dodf.df.gov.br/dodf/materia/visualizar?co_data=429188&p=portaria-n-434-de-17-de-setembro-de-2024; DODF nº 180, de 19/09/2024), oito ordens de serviço de 2025 que a citam e atos de outros órgãos com o mesmo número (SEJUS, Defensoria Pública e designação de tutoria da SES-DF de 2026); nenhum ato que a altere ou revogue. Comparação palavra a palavra (§SINJ, regra 8-A) da matéria, lida no navegador do aplicativo Claude no computador do Victor, com esta transcrição: 878 palavras dos dois lados, a mesma lista de palavras (SHA-256 da lista ordenada `dc2744dacfb87842…`).'),
}
for nome, c in CASOS.items():
    p = os.path.join(A, nome + '.md'); t = open(p, encoding='utf-8').read()
    fm, resto = t.split('\n---\n', 1)
    fm = re.sub(r'^versao_transcricao: .*$', 'versao_transcricao: "1.1"', fm, count=1, flags=re.M)
    fm = re.sub(r'^status_documental: .*$', 'status_documental: "' + c['status'].replace('"', '\\"') + '"', fm, count=1, flags=re.M)
    fm = re.sub(r'^  verificada_em: .*$', f'  verificada_em: "{HOJE}"', fm, count=1, flags=re.M)
    fm = re.sub(r'^  fonte_verificacao: .*$', f'  fonte_verificacao: "{FONTE}"', fm, count=1, flags=re.M)
    resto = re.sub(r'\| Versão da Transcrição \| 1\.0 \|', '| Versão da Transcrição | 1.1 |', resto, count=1)
    i = resto.index('\n---\n\n# Conteúdo Integral Transcrito')
    resto = resto[:i].rstrip('\n') + '\n' + c['obs'] + '\n' + resto[i:]
    open(p, 'w', encoding='utf-8').write(fm + '\n---\n' + resto)
    print(nome, 'ok')
