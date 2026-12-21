src=open('R6-0805-corpo.raw.md',encoding='utf-8').read()
cut=src.index('Nota Informativa 4 (201887561) SEI 00060-00219909/2026-63 / pg. 6 Quadro 1')
t=src[:cut]
A='../assets/MEMORANDO-CIRCULAR-SESDF-14-2026-GIASS-NOTIFICACAO-ANOMALIAS-CONGENITAS/'
F1=("\n\n> [Figura identificada na página 4 — Figura 1, imagem]\n\n![Figura 1: Bloco I da Declaração de Nascido Vivo (DNV)]("+A+"p004-figura-1.jpeg)\n\n_Texto da figura:_\n\n"
"- I — Identificação do Recém-nascido\n"
"- 1 Nome do Recém-nascido (RN) · Número do Cartão Nacional de Saúde do RN\n"
"- Data e hora do nascimento: 2 Data · Hora\n"
"- 3 Sexo: M - Masculino · I - Ignorado · F - Feminino\n"
"- a Raça / cor do Recém-nascido: 1 Branca · 3 Amarela · 5 Indígena · 2 Preta · 4 Parda\n"
"- 4 Peso ao nascer (em gramas)\n"
"- 5 Índice de Apgar - 1º e 5º minutos: 1º · 5º\n"
"- b Comprimento (Em cm, 1 casa decimal)\n"
"- c Perímetro cefálico (Em cm, 1 casa decimal)\n"
"- 6 Detectada alguma anomalia congênita? Usar o bloco anomalia congênita para descrevê-las: 1 Sim · 2 Não · 9 Ignorado\n"
"- Legenda: **Figura 1:** Bloco I da Declaração de Nascido Vivo (DNV)")
F2=("\n\n> [Figura identificada na página 4 — Figura 2, imagem]\n\n![Figura 2: Bloco IV da Declaração de Nascido Vivo (DNV)]("+A+"p004-figura-2.png)\n\n_Texto da figura:_\n\n"
"- VI — Anomalia congênita\n"
"- 41 Descrever todas as anomalias congênitas observadas (três linhas em branco)\n"
"- Legenda: **Figura 2:** Bloco IV da Declaração de Nascido Vivo (DNV)")
FOOT_M="\n\n\"Brasília - Patrimônio Cultural da Humanidade\"\n\nSEPS 712/912 - Edifício CEREST - Bairro Asa Sul - CEP 70390125 - DF\n\nTelefone(s):\n\nSítio - www.saude.df.gov.br\n\n00060-00219909/2026-63\n\nDoc. SEI/GDF "
reps=[
("Memorando Circular Nº 14/2026 - SES/SEAS/SVS/DIVEP/GIASS Brasília, 14 de novembro de 2026.","Memorando Circular Nº 14/2026 - SES/SEAS/SVS/DIVEP/GIASS\n\nBrasília, 14 de novembro de 2026."),
("A autenticidade do documento pode ser conferida no site:\n\nhttps://sei.df.gov.br/sei/controlador_externo.php?acao=documento_conferir&id_orgao_acesso_externo=0 Código Verificador: 219933328 Código CRC: F2C57633.","A autenticidade do documento pode ser conferida no site: https://sei.df.gov.br/sei/controlador_externo.php?acao=documento_conferir&id_orgao_acesso_externo=0 Código Verificador: **219933328** Código CRC: **F2C57633**."),
("\n\nMemorando Circular 14 (219933328) SEI 00060-00219909/2026-63 / pg. 1"+FOOT_M+"219933328\n\nMemorando Circular 14 (219933328) SEI 00060-00219909/2026-63 / pg. 2\n\n","\n\n---\n\n### Anexo — Nota Informativa n.º 4/2026 - SES/SEAS/SVS/DIVEP/GIASS (documento SEI nº 201887561)\n\n"),
("Nota Informativa n.º 4/2026 - SES/SEAS/SVS/DIVEP/GIASS Brasília-DF, 04 de maio de 2026.","Nota Informativa n.º 4/2026 - SES/SEAS/SVS/DIVEP/GIASS\n\nBrasília-DF, 04 de maio de 2026."),
("conforme disposto no quadro no ANEXO 1\n\nNota Informativa 4 (201887561) SEI 00060-00219909/2026-63 / pg. 3 (219935901). Este escopo refere-se ao sistema atual, estando sujeito a atualizações em versões futuras do SINASC.","conforme disposto no quadro no ANEXO 1 (219935901). **Este escopo refere-se ao sistema atual, estando sujeito a atualizações em versões futuras do SINASC.**"),
("confirmação ou descarte do caso (Figura 1).","confirmação ou descarte do caso (Figura 1)."+F1),
("5.3.6. ATENÇÃO: O diagnóstico","5.3.6. **ATENÇÃO:** O diagnóstico"),
("sem hierarquizá-las ou agrupá-las (Figura 2).","sem hierarquizá-las ou agrupá-las (Figura 2)."+F2),
("#### 5.3.7. Considerando o período até o 1º ano de vida, a identificação de anomalias congênitas pode ocorrer\n\nem diferentes momentos:","5.3.7. **Considerando o período até o 1º ano de vida, a identificação de anomalias congênitas pode ocorrer em diferentes momentos:**"),
("#### 5.3.8. Se a anomalia congênita for identificada após o preenchimento da DNV (NOTIFICAÇÃO\n\nTARDIA), até o primeiro ano de vida, recomenda-se:","5.3.8. **Se a anomalia congênita for identificada após o preenchimento da DNV (NOTIFICAÇÃO TARDIA), até o primeiro ano de vida, recomenda-se:**"),
("\n\nNota Informativa 4 (201887561) SEI 00060-00219909/2026-63 / pg. 4 II. Se a DNV","\n\nII. Se a DNV"),
("atualização no Sinasc. III. Quando","atualização no Sinasc.\n\nIII. Quando"),
("\n\nNota Informativa 4 (201887561) SEI 00060-00219909/2026-63 / pg. 5\n\n","\n\n"),
("A autenticidade do documento pode ser conferida no site:\n\nhttps://sei.df.gov.br/sei/controlador_externo.php?acao=documento_conferir&id_orgao_acesso_externo=0 Código Verificador: 201887561 Código CRC: 1B84D9B4.","A autenticidade do documento pode ser conferida no site: https://sei.df.gov.br/sei/controlador_externo.php?acao=documento_conferir&id_orgao_acesso_externo=0 Código Verificador: **201887561** Código CRC: **1B84D9B4**."),
(FOOT_M+"201887561\n\n","\n\n"),
]
for a,b in reps:
    assert t.count(a)==1,(a[:70],t.count(a))
    t=t.replace(a,b)
open('R6-0805-parte1.md','w',encoding='utf-8').write(t.rstrip()+"\n")
print(t[-400:])
