# Busca de leis federais da saúde pública — 24/12/2026

**Tipo:** Relatório de busca (origem da Onda 9 do `ROADMAP-ACERVO.md`)
**Pedido:** Victor, na conversa de 24/12/2026: "uma ampla pesquisa identificando normativas de leis federais relacionadas com saúde pública que precisam entrar no nosso repositório […] Faça uma lista completa, elenque por prioridade e nós vamos preparar agora uma nova onda para entrar todas as noites."
**Resultado:** 149 leis federais em três prioridades (35 alta, 64 média, 50 baixa), no manifesto `revisoes/ONDA-9-MANIFESTO.tsv`. Todas com a página do Planalto aberta e conferida em 24/12/2026; nenhuma revogada por inteiro.
**Próximo passo pedido:** a mesma busca nas leis distritais do DF (Onda 10).

---

## 1. Método

1. **Universo.** Lista completa de normas federais do portal de dados abertos do Senado (`legis.senado.leg.br/dadosabertos/legislacao/lista`), por ano: leis ordinárias de 1940 a 2026, leis complementares, decretos-leis e emendas constitucionais de 1937 a 2026. Total: **28.531 normas**.
2. **Filtro por ementa.** Termos de saúde na ementa (saúde, SUS, sanitário, medicamento, hospital, enfermagem, vacina, epidemia, doença, transplante, sangue, câncer, HIV, transtorno mental, drogas, gestante, parto, profissões de saúde, planos de saúde, deficiência, pessoa idosa, violência contra a mulher e outros): **3.801 normas**.
3. **Fora por regra** (2.135 restavam depois de tirar as revogadas no todo, segundo o Senado, e as de assunto só tangencial):
   - créditos e orçamentos (772), cargos, carreiras e gratificações federais (194), autorizações, doações, denominações e transformações de escolas (102), campanhas, dias, semanas e meses temáticos (41), decretos-leis da era do Ministério da Educação e Saúde (152);
   - **atos alteradores** (474): ficam de fora porque o texto compilado da lei-base, no acervo ou nesta lista, já traz a alteração com a nota "(Redação dada pela …)". Exemplos: Leis nº 12.401/2011 (incorporação de tecnologias e CONITEC), 12.466/2011 (CIB, CIT, CONASS e CONASEMS), 11.108/2005 e 14.737/2023 (acompanhante), 9.836/1999 (saúde indígena), 10.424/2002 (atenção domiciliar) e 13.427/2017, todas na Lei nº 8.080/1990; 14.434/2022 (piso da enfermagem), na Lei nº 7.498/1986; 13.840/2019 (internação involuntária), na Lei nº 11.343/2006; 14.443/2022 (laqueadura), na Lei nº 9.263/1996; 13.977/2020 (CIPTEA), na Lei nº 12.764/2012. Exceções, por terem dispositivos próprios: Lei nº 9.787/1999 (genéricos) e Lei nº 14.534/2023 (CPF);
   - emendas constitucionais da saúde (EC 29/2000, 86/2015, 120/2022, 124/2022, 127/2022): o recorte dos arts. 196 a 200 do acervo é texto compilado e já as traz no art. 198. Os dispositivos do ADCT ligados a elas ficam como decisão (item 5).
4. **Leitura das ~400 restantes** e escolha pelo critério do roteiro (camada vazia de um tema, norma citada por obras do acervo, obrigação direta da SES-DF ou do SUS no DF).
5. **Leis transversais** que a ementa não liga à saúde, mas que regem o SUS no DF: ECA, Estatuto da Igualdade Racial, Fundo Constitucional do DF, RIDE, direito financeiro, LRF, organizações sociais, MROSC, EBSERH, processo administrativo, LINDB, arquivos, documentos eletrônicos, Governo Digital, residência multiprofissional (Lei nº 11.129/2005), recortes da CLT, do Código Penal, da Lei de Execução Penal, do Sinase e da Lei nº 8.213/1991.
6. **Conferência no Planalto.** Cada lei foi aberta no Planalto pelo Chromium sem interface (o `curl` da nuvem não chega ao Planalto; o Chromium chega). O endereço ficou no manifesto, com a contagem de palavras da página. Nenhuma página traz a revogação da lei inteira no topo.
7. **Já no acervo** (fora da lista): as 25 normas de `01-legislacao-federal/` (CF, arts. 32 e 196 a 200; Leis 3.268/1957, 6.259/1975, 6.932/1981, 7.498/1986, 8.080/1990, 8.142/1990, 10.216/2001, 11.788/2008, 12.527/2011, 12.842/2013, 12.965/2014, 13.460/2017, 13.709/2018, 13.787/2018, 13.853/2019, 13.989/2020, 14.063/2020, 14.133/2021, 14.510/2022; LC 141/2012; Decretos 44.045/1958, 94.406/1987 e 7.508/2011).

## 2. Critério de prioridade

- **Prioridade 1 (alta):** lei-base de um sistema ou de uma obrigação que a SES-DF cumpre todo dia (vigilância sanitária, transplantes, sangue, drogas, notificação de violência, prazos do câncer, vinculação da gestante, ACS e ACE, residências), estatutos de direitos com capítulo de saúde, o FCDF e as leis de 2026 que mudam a rede (Força Nacional do SUS, controle e avaliação da rede privada). Inclui as sete leis já aprovadas nas Ondas 5 e 7 e ainda não transcritas, que passam para a fila noturna.
- **Prioridade 2 (média):** leis das profissões de saúde da rede sem lei no acervo, gestão pública transversal, linhas de cuidado específicas, sistemas de informação (DNV, DO) e leis novas de 2024 a 2026.
- **Prioridade 3 (baixa):** leis de alcance pontual, históricas ou exauridas (COVID-19), e as de interesse indireto para a SES-DF.

## 3. Lista por prioridade

O manifesto tem também a ementa oficial, o arquivo previsto e a contagem de palavras de cada página. "Temas" usa os slugs de `taxonomia-temas.yml` (v2.4).

### Prioridade 1 — alta (lote 1): 35 leis

**Direitos e populações**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-001 | [Lei nº 13.146/2015](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm) | Lei Brasileira de Inclusão (Estatuto da Pessoa com Deficiência) | saude-da-pessoa-com-deficiencia · direitos-dos-usuarios-e-equidade | Camada 1 de B27/B13 vazia | Transferida da Onda 7 (R7-16) |
| R9-002 | [Lei nº 13.257/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/lei/l13257.htm) | Marco Legal da Primeira Infância | saude-da-crianca-e-do-adolescente · atencao-materna-e-infantil | B12 sem lei como tema principal | Transferida da Onda 7 (R7-15) |
| R9-005 | [Lei nº 15.378/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15378.htm) | Estatuto dos Direitos do Paciente | direitos-dos-usuarios-e-equidade · seguranca-do-paciente · prontuario | Direitos do paciente no SUS | Transferida da Onda 7 (R7-01) |
| R9-026 | [Lei nº 8.069/1990](https://www.planalto.gov.br/ccivil_03/leis/l8069.htm) | Estatuto da Criança e do Adolescente | saude-da-crianca-e-do-adolescente · direitos-dos-usuarios-e-equidade | Direito à saúde, notificação de maus-tratos, teste do pezinho |  |
| R9-027 | [Lei nº 10.741/2003](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.741.htm) | Estatuto da Pessoa Idosa | saude-da-pessoa-idosa · direitos-dos-usuarios-e-equidade | Camada 1 de B23 vazia |  |
| R9-028 | [Lei nº 11.340/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11340.htm) | Lei Maria da Penha | saude-da-mulher · direitos-dos-usuarios-e-equidade | Atendimento e notificação na rede de saúde |  |
| R9-029 | [Lei nº 10.778/2003](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.778.htm) | Notificação compulsória da violência contra a mulher | vigilancia-em-saude · saude-da-mulher | Obrigação de notificar nos serviços de saúde |  |
| R9-030 | [Lei nº 12.845/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12845.htm) | Atendimento obrigatório às pessoas em situação de violência sexual | saude-da-mulher · urgencia-e-emergencia · atencao-hospitalar | Obrigação direta dos hospitais |  |
| R9-031 | [Lei nº 12.764/2012](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12764.htm) | Política Nacional dos Direitos da Pessoa com Transtorno do Espectro Autista | saude-da-pessoa-com-deficiencia · saude-mental | Inclui a CIPTEA (Lei 13.977/2020) |  |

**Atenção e linhas de cuidado**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-003 | [Lei nº 14.758/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14758.htm) | Política Nacional de Prevenção e Controle do Câncer | atencao-oncologica · organizacao-do-sus | B10 sem lei como tema principal | Transferida da Onda 7 (R7-04) |
| R9-004 | [Lei nº 14.572/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14572.htm) | Política Nacional de Saúde Bucal | saude-bucal · organizacao-do-sus | Camada 1 de B11 vazia | Transferida da Onda 7 (R7-05) |
| R9-012 | [Lei nº 15.589/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15589.htm) | Força Nacional do SUS (FN-SUS) | urgencia-e-emergencia · vigilancia-em-saude · organizacao-do-sus | Lei nova de 2026; resposta a emergências e desastres |  |
| R9-019 | [Lei nº 9.434/1997](https://www.planalto.gov.br/ccivil_03/leis/l9434.htm) | Transplantes de órgãos e tecidos | atencao-hospitalar · terapia-intensiva | Morte encefálica e captação nos hospitais |  |
| R9-020 | [Lei nº 10.205/2001](https://www.planalto.gov.br/ccivil_03/leis/leis_2001/l10205.htm) | Sangue, componentes e derivados (Lei do Sangue) | hematologia-e-hemoterapia | Camada 1 de B24 vazia |  |
| R9-021 | [Lei nº 11.343/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11343.htm) | Sisnad — políticas sobre drogas, atenção e reinserção | saude-mental | Inclui a internação involuntária (Lei 13.840/2019) |  |
| R9-022 | [Lei nº 13.819/2019](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13819.htm) | Política Nacional de Prevenção da Automutilação e do Suicídio | saude-mental · vigilancia-em-saude | Notificação compulsória e rede de atenção |  |
| R9-023 | [Lei nº 12.732/2012](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12732.htm) | Prazo de 60 dias para o primeiro tratamento do câncer | atencao-oncologica · regulacao-do-acesso | Prazo legal acompanhado pela regulação |  |
| R9-024 | [Lei nº 11.634/2007](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/lei/l11634.htm) | Vinculação da gestante à maternidade | atencao-materna-e-infantil · regulacao-do-acesso | Base da vinculação regulada pela Portaria SES-DF 1.321/2018 |  |
| R9-025 | [Lei nº 9.263/1996](https://www.planalto.gov.br/ccivil_03/leis/l9263.htm) | Planejamento familiar | saude-da-mulher · direitos-dos-usuarios-e-equidade | Inclui as regras de laqueadura e vasectomia (Lei 14.443/2022) |  |

**Organização e financiamento do SUS**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-006 | [Lei nº 15.233/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15233.htm) | Programa Agora Tem Especialistas | atencao-ambulatorial-especializada · regulacao-do-acesso · financiamento-e-descentralizacao | Base legal do programa (Onda 8) | Transferida da Onda 5 (R5-04) |
| R9-008 | [Lei nº 8.689/1993](https://www.planalto.gov.br/ccivil_03/leis/l8689.htm) | Extinção do INAMPS, Sistema Nacional de Auditoria e prestação de contas | organizacao-do-sus · financiamento-e-descentralizacao · planejamento-em-saude | Art. 12 (relatório quadrimestral) e SNA, citados nos instrumentos de planejamento |  |
| R9-009 | [Lei nº 10.633/2002](https://www.planalto.gov.br/ccivil_03/leis/2002/l10633.htm) | Fundo Constitucional do Distrito Federal (FCDF) | financiamento-e-descentralizacao · estrutura-da-ses-df | Paga parte da saúde pública do DF |  |
| R9-010 | [Lei Complementar nº 187/2021](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp187.htm) | Certificação das entidades beneficentes (CEBAS), inclusive na saúde | contratualizacao-e-parcerias · financiamento-e-descentralizacao | Base da contratação de filantrópicas pelo SUS |  |
| R9-011 | [Lei nº 15.524/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15524.htm) | Estratégia Nacional de Controle e Avaliação da Qualidade da Assistência prestada pela iniciativa privada | contratualizacao-e-parcerias · seguranca-do-paciente | Lei nova de 2026 sobre a rede contratada |  |

**Dados e informação**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-007 | [Lei nº 15.352/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15352.htm) | ANPD como agência reguladora | protecao-de-dados-e-acesso-a-informacao | Arranjo institucional da LGPD | Transferida da Onda 5 (R5-09) |

**Vigilância sanitária e produtos**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-013 | [Lei nº 9.782/1999](https://www.planalto.gov.br/ccivil_03/leis/l9782.htm) | Sistema Nacional de Vigilância Sanitária e ANVISA | vigilancia-em-saude · funcionamento-e-infraestrutura-de-servicos | Base de todas as RDCs do acervo |  |
| R9-014 | [Lei nº 6.360/1976](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm) | Vigilância sanitária de medicamentos, insumos, cosméticos e correlatos | assistencia-farmaceutica · vigilancia-em-saude | Base do registro de medicamentos e dispositivos; inclui os genéricos (Lei 9.787/1999) |  |
| R9-015 | [Lei nº 5.991/1973](https://www.planalto.gov.br/ccivil_03/leis/l5991.htm) | Controle sanitário do comércio de drogas e medicamentos | assistencia-farmaceutica · prescricao-e-receituario | Dispensação e farmácias; citada por notas da Onda 6 |  |
| R9-016 | [Lei nº 6.437/1977](https://www.planalto.gov.br/ccivil_03/leis/l6437.htm) | Infrações à legislação sanitária e sanções | vigilancia-em-saude · funcionamento-e-infraestrutura-de-servicos | Processo administrativo sanitário |  |
| R9-017 | [Lei nº 9.431/1997](https://www.planalto.gov.br/ccivil_03/leis/l9431.htm) | Programa de controle de infecções hospitalares obrigatório | seguranca-do-paciente · doencas-infecciosas-e-transmissiveis · atencao-hospitalar | Obrigação direta dos hospitais da SES-DF |  |

**Vigilância epidemiológica e doenças**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-018 | [Lei nº 13.301/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/lei/l13301.htm) | Medidas de vigilância contra o Aedes (dengue, chikungunya e zika) | vigilancia-em-saude · doencas-infecciosas-e-transmissiveis | Base legal das ações de campo contra a dengue no DF |  |

**Força de trabalho e profissões**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-032 | [Lei nº 11.350/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11350.htm) | Agentes comunitários de saúde e de combate às endemias | atencao-primaria-a-saude · vigilancia-em-saude · jornada-e-escalas | Regime e atribuições de ACS e ACE da SES-DF |  |

**Ensino e provimento**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-033 | [Lei nº 11.129/2005](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11129.htm) | Residência em área profissional da saúde (multiprofissional) e CNRMS | ensino-em-servico | Base das residências multiprofissionais da SES-DF (arts. 13 a 15) |  |
| R9-034 | [Lei nº 12.871/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12871.htm) | Programa Mais Médicos | atencao-primaria-a-saude · ensino-em-servico | Provimento na APS e formação médica |  |

**Pesquisa**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-035 | [Lei nº 14.874/2024](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14874.htm) | Pesquisa com seres humanos e Sistema Nacional de Ética em Pesquisa | etica-e-exercicio-profissional | Comitês de ética em pesquisa da rede |  |

### Prioridade 2 — média (lote 2): 64 leis

**Organização e financiamento do SUS**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-036 | [Lei nº 9.656/1998](https://www.planalto.gov.br/ccivil_03/leis/l9656.htm) | Planos e seguros privados de assistência à saúde | contratualizacao-e-parcerias · financiamento-e-descentralizacao | Ressarcimento ao SUS (art. 32) |  |
| R9-037 | [Lei nº 9.961/2000](https://www.planalto.gov.br/ccivil_03/leis/l9961.htm) | Agência Nacional de Saúde Suplementar (ANS) | contratualizacao-e-parcerias | Par da Lei 9.656/1998 |  |
| R9-038 | [Lei Complementar nº 172/2020](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp172.htm) | Transposição e transferência de saldos dos fundos de saúde | financiamento-e-descentralizacao | Execução de saldos do fundo de saúde |  |
| R9-039 | [Lei Complementar nº 94/1998](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp94.htm) | Região Integrada de Desenvolvimento do DF e Entorno (RIDE) | organizacao-do-sus · regulacao-do-acesso | Atendimento do Entorno na rede do DF |  |
| R9-099 | [Lei nº 5.027/1966](https://www.planalto.gov.br/ccivil_03/leis/l5027.htm) | Código Sanitário do Distrito Federal (lei federal de 1966) | vigilancia-em-saude · estrutura-da-ses-df | Antecede o Código de Saúde do DF (Lei distrital 5.321/2014) | Conferir vigência |

**Gestão pública transversal**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-040 | [Lei nº 4.320/1964](https://www.planalto.gov.br/ccivil_03/leis/l4320.htm) | Normas gerais de direito financeiro (orçamentos e balanços) | planejamento-em-saude · financiamento-e-descentralizacao | Base do orçamento e da execução financeira |  |
| R9-041 | [Lei Complementar nº 101/2000](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm) | Lei de Responsabilidade Fiscal | planejamento-em-saude · financiamento-e-descentralizacao | Limites de pessoal e transparência |  |
| R9-042 | [Lei nº 9.637/1998](https://www.planalto.gov.br/ccivil_03/leis/l9637.htm) | Organizações sociais | contratualizacao-e-parcerias | Modelo de contrato de gestão |  |
| R9-043 | [Lei nº 13.019/2014](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l13019.htm) | Marco Regulatório das Organizações da Sociedade Civil (MROSC) | contratualizacao-e-parcerias | Parcerias com entidades sem fins lucrativos |  |
| R9-044 | [Lei nº 12.550/2011](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12550.htm) | Empresa Brasileira de Serviços Hospitalares (EBSERH) | atencao-hospitalar · contratualizacao-e-parcerias | O HUB, da EBSERH, integra a rede do DF |  |
| R9-045 | [Lei nº 9.784/1999](https://www.planalto.gov.br/ccivil_03/leis/l9784.htm) | Processo administrativo federal | organizacao-do-sus | Aplicada no DF pela Lei distrital 2.834/2001 |  |
| R9-046 | [Decreto-Lei nº 4.657/1942](https://www.planalto.gov.br/ccivil_03/decreto-lei/del4657compilado.htm) | Lei de Introdução às Normas do Direito Brasileiro (LINDB) | organizacao-do-sus | Arts. 20 a 30 (Lei 13.655/2018) orientam a decisão do gestor | aguarda decisão ESPECIE-DECRETO-LEI-ONDA9 |
| R9-098 | [Decreto-Lei nº 2.848/1940](https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm) | Código Penal — crimes ligados à saúde (arts. 128, 135, 135-A, 154, 267 a 285) | etica-e-exercicio-profissional · vigilancia-em-saude | Omissão de socorro, cheque-caução, sigilo, notificação de doença | Recorte; Recorte: Título VIII, Capítulo III — Dos crimes contra a saúde pública (arts. 267 a 285), mais os arts. 128, 135, 135-A e 154; aguarda decisão ESPECIE-DECRETO-LEI-ONDA9 |

**Vigilância sanitária e produtos**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-047 | [Lei nº 15.471/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15471.htm) | Estratégia Nacional do Complexo Econômico-Industrial da Saúde | assistencia-farmaceutica · organizacao-do-sus | Lei nova de 2026 |  |
| R9-048 | [Lei nº 10.742/2003](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.742.htm) | Regulação do setor farmacêutico e CMED | assistencia-farmaceutica | Preços máximos nas compras de medicamentos |  |
| R9-049 | [Lei nº 9.787/1999](https://www.planalto.gov.br/ccivil_03/leis/l9787.htm) | Medicamentos genéricos | assistencia-farmaceutica · prescricao-e-receituario | Art. 3º: denominação genérica nas compras e prescrições do SUS | Ato alterador com dispositivos próprios |
| R9-050 | [Lei nº 9.294/1996](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm) | Restrições ao fumo e à propaganda de tabaco, álcool e medicamentos | vigilancia-em-saude · doencas-cronicas-nao-transmissiveis | Ambientes livres de fumo |  |
| R9-051 | [Lei nº 12.305/2010](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2010/lei/l12305.htm) | Política Nacional de Resíduos Sólidos | funcionamento-e-infraestrutura-de-servicos | Resíduos de serviços de saúde |  |
| R9-052 | [Lei nº 6.050/1974](https://www.planalto.gov.br/ccivil_03/leis/l6050.htm) | Fluoretação da água | saude-bucal · vigilancia-em-saude | Camada 1 de B11 |  |
| R9-053 | [Lei nº 11.265/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11265.htm) | Comercialização de alimentos para lactentes (NBCAL) | atencao-materna-e-infantil | Aleitamento e bancos de leite |  |
| R9-054 | [Lei nº 14.675/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14675.htm) | Serviços privados de vacinação humana | imunizacao-e-vacinacao · funcionamento-e-infraestrutura-de-servicos | Camada 1 de B30 |  |
| R9-055 | [Lei nº 15.572/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15572.htm) | Implantes cirúrgicos e notificação compulsória de falhas | seguranca-do-paciente · cuidado-perioperatorio | Lei nova de 2026 |  |
| R9-056 | [Decreto-Lei nº 986/1969](https://www.planalto.gov.br/ccivil_03/decreto-lei/del0986.htm) | Normas básicas sobre alimentos | vigilancia-em-saude | Base da vigilância de alimentos | aguarda decisão ESPECIE-DECRETO-LEI-ONDA9 |

**Vigilância epidemiológica e doenças**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-057 | [Lei nº 14.886/2024](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14886.htm) | Programa Nacional de Vacinação em Escolas Públicas | imunizacao-e-vacinacao · saude-da-crianca-e-do-adolescente | Camada 1 de B30 |  |
| R9-058 | [Lei nº 14.289/2022](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14289.htm) | Sigilo sobre HIV, hepatites, hanseníase e tuberculose | ist-hiv-e-hepatites-virais · protecao-de-dados-e-acesso-a-informacao · prontuario | Sigilo no atendimento e nos registros |  |
| R9-059 | [Lei nº 9.313/1996](https://www.planalto.gov.br/ccivil_03/leis/l9313.htm) | Distribuição gratuita de antirretrovirais | ist-hiv-e-hepatites-virais · assistencia-farmaceutica | Camada 1 de B20 |  |
| R9-060 | [Lei nº 11.255/2005](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11255.htm) | Política de atenção às pessoas com hepatite | ist-hiv-e-hepatites-virais | Camada 1 de B20 |  |

**Atenção e linhas de cuidado**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-061 | [Lei nº 14.722/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14722.htm) | Política Nacional de Incentivo à Doação e ao Transplante | atencao-hospitalar | Par da Lei 9.434/1997 |  |
| R9-062 | [Lei nº 10.708/2003](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.708.htm) | Programa De Volta para Casa (auxílio-reabilitação psicossocial) | saude-mental | Desinstitucionalização |  |
| R9-063 | [Lei nº 14.238/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14238.htm) | Estatuto da Pessoa com Câncer | atencao-oncologica · direitos-dos-usuarios-e-equidade | Direitos na linha de cuidado oncológica |  |
| R9-064 | [Lei nº 14.450/2022](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14450.htm) | Navegação de pacientes com câncer de mama | atencao-oncologica · saude-da-mulher | Programa nacional de navegação |  |
| R9-065 | [Lei nº 11.664/2008](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/lei/l11664.htm) | Prevenção e detecção dos cânceres de colo e de mama | atencao-oncologica · saude-da-mulher | Rastreamento e mamografia |  |
| R9-066 | [Lei nº 11.347/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11347.htm) | Medicamentos e insumos para pessoas com diabetes | doencas-cronicas-nao-transmissiveis · assistencia-farmaceutica | Camada 1 de B21 |  |
| R9-067 | [Lei nº 14.878/2024](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14878.htm) | Política Nacional de Cuidado Integral às Pessoas com Alzheimer e outras demências | saude-da-pessoa-idosa · neurologia | Camada 1 de B23 e B28 |  |
| R9-068 | [Lei nº 14.598/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14598.htm) | Exames em gestantes | atencao-materna-e-infantil · apoio-diagnostico | Pré-natal |  |
| R9-069 | [Lei nº 15.493/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15493.htm) | Avaliação médica periódica da saúde da mulher no SUS | saude-da-mulher · atencao-primaria-a-saude | Lei nova de 2026 |  |

**Dados e informação**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-070 | [Lei nº 12.662/2012](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12662.htm) | Declaração de Nascido Vivo (DNV) | documentos-medicos · cadastros-e-sistemas-de-informacao | SINASC; citada por notas da GIASS |  |
| R9-071 | [Lei nº 11.976/2009](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/lei/l11976.htm) | Declaração de Óbito e estatísticas de óbitos nos hospitais | documentos-medicos · cadastros-e-sistemas-de-informacao | SIM; citada por notas da GIASS |  |
| R9-072 | [Lei nº 14.129/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14129.htm) | Governo Digital | estrategia-de-saude-digital · protecao-de-dados-e-acesso-a-informacao | Serviços digitais e interoperabilidade |  |
| R9-073 | [Lei nº 8.159/1991](https://www.planalto.gov.br/ccivil_03/leis/l8159.htm) | Política nacional de arquivos | prontuario | Guarda de documentos e prontuários |  |
| R9-074 | [Lei nº 12.682/2012](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12682.htm) | Documentos em meio eletromagnético | prontuario · documentos-medicos | Par da Lei 13.787/2018 |  |

**Direitos e populações**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-075 | [Lei nº 12.288/2010](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2010/lei/l12288.htm) | Estatuto da Igualdade Racial | direitos-dos-usuarios-e-equidade | Capítulo da saúde da população negra |  |

**Força de trabalho e profissões**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-076 | [Lei nº 8.662/1993](https://www.planalto.gov.br/ccivil_03/leis/l8662.htm) | Profissão de assistente social | etica-e-exercicio-profissional | Profissão da rede sem lei no acervo |  |
| R9-077 | [Lei nº 5.905/1973](https://www.planalto.gov.br/ccivil_03/leis/l5905.htm) | Conselhos Federal e Regionais de Enfermagem | etica-e-exercicio-profissional | Par da Lei 7.498/1986 |  |
| R9-078 | [Lei nº 3.820/1960](https://www.planalto.gov.br/ccivil_03/leis/l3820.htm) | Conselhos Federal e Regionais de Farmácia | etica-e-exercicio-profissional · assistencia-farmaceutica | Profissão da rede sem lei no acervo |  |
| R9-079 | [Lei nº 13.021/2014](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l13021.htm) | Exercício e fiscalização das atividades farmacêuticas | assistencia-farmaceutica · etica-e-exercicio-profissional | Farmácia como estabelecimento de saúde |  |
| R9-080 | [Decreto-Lei nº 938/1969](https://www.planalto.gov.br/ccivil_03/decreto-lei/1965-1988/del0938.htm) | Profissões de fisioterapeuta e terapeuta ocupacional | reabilitacao-e-fisioterapia · etica-e-exercicio-profissional | Profissão da rede sem lei no acervo | aguarda decisão ESPECIE-DECRETO-LEI-ONDA9 |
| R9-081 | [Lei nº 6.316/1975](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6316.htm) | Conselhos de Fisioterapia e Terapia Ocupacional | reabilitacao-e-fisioterapia · etica-e-exercicio-profissional | Par do DL 938/1969 |  |
| R9-082 | [Lei nº 8.856/1994](https://www.planalto.gov.br/ccivil_03/leis/l8856.htm) | Jornada de fisioterapeutas e terapeutas ocupacionais | jornada-e-escalas · reabilitacao-e-fisioterapia | Escalas |  |
| R9-083 | [Lei nº 6.965/1981](https://www.planalto.gov.br/ccivil_03/leis/l6965.htm) | Profissão de fonoaudiólogo | reabilitacao-e-fisioterapia · etica-e-exercicio-profissional | Profissão da rede sem lei no acervo |  |
| R9-084 | [Lei nº 8.234/1991](https://www.planalto.gov.br/ccivil_03/leis/1989_1994/l8234.htm) | Profissão de nutricionista | nutricao-clinica · etica-e-exercicio-profissional | Profissão da rede sem lei no acervo |  |
| R9-085 | [Lei nº 6.583/1978](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6583.htm) | Conselhos de Nutricionistas | nutricao-clinica · etica-e-exercicio-profissional | Par da Lei 8.234/1991 |  |
| R9-086 | [Lei nº 4.119/1962](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l4119.htm) | Profissão de psicólogo | saude-mental · etica-e-exercicio-profissional | Profissão da rede sem lei no acervo |  |
| R9-087 | [Lei nº 5.766/1971](https://www.planalto.gov.br/ccivil_03/leis/l5766.htm) | Conselhos de Psicologia | saude-mental · etica-e-exercicio-profissional | Par da Lei 4.119/1962 |  |
| R9-088 | [Lei nº 5.081/1966](https://www.planalto.gov.br/ccivil_03/leis/l5081.htm) | Exercício da odontologia | saude-bucal · etica-e-exercicio-profissional | Profissão da rede sem lei no acervo |  |
| R9-089 | [Lei nº 4.324/1964](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l4324.htm) | Conselhos de Odontologia | saude-bucal · etica-e-exercicio-profissional | Par da Lei 5.081/1966 |  |
| R9-090 | [Lei nº 11.889/2008](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/lei/l11889.htm) | Técnico e auxiliar em saúde bucal | saude-bucal · etica-e-exercicio-profissional | Equipes de saúde bucal |  |
| R9-091 | [Lei nº 6.684/1979](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6684.htm) | Profissões de biólogo e biomédico | apoio-diagnostico · etica-e-exercicio-profissional | Laboratórios da rede |  |
| R9-092 | [Lei nº 7.394/1985](https://www.planalto.gov.br/ccivil_03/leis/l7394.htm) | Técnico em radiologia | apoio-diagnostico · jornada-e-escalas | Jornada de 24 horas semanais |  |
| R9-093 | [Lei nº 14.725/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14725.htm) | Profissão de sanitarista | vigilancia-em-saude · etica-e-exercicio-profissional | Profissão nova |  |
| R9-097 | [Decreto-Lei nº 5.452/1943](https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm) | CLT — Segurança e Medicina do Trabalho (Título II, Capítulo V) | saude-do-trabalhador | Camada 1 de B31; recorte dos arts. 154 a 201 | Recorte; Recorte: Título II, Capítulo V — Da Segurança e da Medicina do Trabalho (arts. 154 a 201); aguarda decisão ESPECIE-DECRETO-LEI-ONDA9 |

**Ensino e provimento**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-094 | [Lei nº 13.958/2019](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13958.htm) | Programa Médicos pelo Brasil (AgSUS) | atencao-primaria-a-saude · ensino-em-servico | Provimento na APS |  |
| R9-095 | [Lei nº 14.621/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14621.htm) | Estratégia Nacional de Formação de Especialistas (Mais Médicos) | ensino-em-servico · atencao-ambulatorial-especializada | Formação de especialistas na rede |  |
| R9-096 | [Lei nº 15.527/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15527.htm) | Exame Nacional de Avaliação da Formação Médica | ensino-em-servico · etica-e-exercicio-profissional | Lei nova de 2026; altera a Lei 3.268/1957 do acervo |  |

### Prioridade 3 — baixa (lote 3): 50 leis

**Organização e financiamento do SUS**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-100 | [Lei nº 13.650/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13650.htm) | Certificação de entidades beneficentes na área da saúde | contratualizacao-e-parcerias | Histórico do CEBAS saúde | Conferir vigência após a LC 187/2021 |
| R9-101 | [Lei nº 13.479/2017](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13479.htm) | Pró-Santas Casas | contratualizacao-e-parcerias · financiamento-e-descentralizacao | Financiamento de filantrópicas |  |
| R9-102 | [Lei nº 14.334/2022](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14334.htm) | Impenhorabilidade de bens de hospitais filantrópicos | contratualizacao-e-parcerias | Filantrópicas |  |

**Gestão pública transversal**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-103 | [Lei nº 11.107/2005](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11107.htm) | Consórcios públicos | contratualizacao-e-parcerias · organizacao-do-sus | Consórcios de saúde |  |
| R9-104 | [Lei nº 8.429/1992](https://www.planalto.gov.br/ccivil_03/leis/l8429.htm) | Improbidade administrativa | organizacao-do-sus | Responsabilidade do gestor |  |
| R9-105 | [Lei nº 12.846/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12846.htm) | Lei Anticorrupção | contratualizacao-e-parcerias | Responsabilização de contratados |  |
| R9-106 | [Lei nº 8.078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078.htm) | Código de Defesa do Consumidor | direitos-dos-usuarios-e-equidade | Serviços de saúde privados |  |

**Dados e informação**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-107 | [Lei nº 14.534/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14534.htm) | CPF como número único de identificação | cadastros-e-sistemas-de-informacao | Identificação do usuário na RNDS | Ato alterador |
| R9-108 | [Lei nº 14.198/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14198.htm) | Videochamadas de pacientes internados com familiares | atencao-hospitalar · direitos-dos-usuarios-e-equidade | Hospitais |  |

**Vigilância sanitária e produtos**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-109 | [Lei nº 11.903/2009](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/lei/l11903.htm) | Rastreamento de medicamentos | assistencia-farmaceutica | Rastreabilidade |  |
| R9-110 | [Lei nº 6.150/1974](https://www.planalto.gov.br/ccivil_03/leis/l6150.htm) | Iodação do sal | vigilancia-em-saude | Vigilância de alimentos |  |
| R9-111 | [Lei nº 13.454/2017](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13454.htm) | Anorexígenos sob prescrição | prescricao-e-receituario | Prescrição controlada | STF: ADI 5.779 (conferir na página o registro do julgamento) |
| R9-112 | [Lei nº 11.105/2005](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11105.htm) | Lei de Biossegurança | vigilancia-em-saude | Células-tronco e organismos modificados |  |
| R9-113 | [Lei nº 10.651/2003](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.651.htm) | Controle do uso da talidomida | assistencia-farmaceutica · prescricao-e-receituario | Prescrição controlada |  |
| R9-114 | [Decreto-Lei nº 212/1967](https://www.planalto.gov.br/ccivil_03/decreto-lei/1965-1988/del0212.htm) | Medidas de segurança sanitária do país | vigilancia-em-saude | Histórico | Conferir vigência; aguarda decisão ESPECIE-DECRETO-LEI-ONDA9 |
| R9-115 | [Lei nº 14.785/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14785.htm) | Agrotóxicos | vigilancia-em-saude | Vigilância de populações expostas |  |

**Atenção e linhas de cuidado**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-116 | [Lei nº 7.649/1988](https://www.planalto.gov.br/ccivil_03/leis/1980-1988/l7649.htm) | Cadastro de doadores e exames do sangue coletado | hematologia-e-hemoterapia | Histórico da hemoterapia | Conferir vigência |
| R9-117 | [Lei nº 8.501/1992](https://www.planalto.gov.br/ccivil_03/leis/l8501.htm) | Cadáver não reclamado para estudo | ensino-em-servico | Ensino |  |
| R9-118 | [Lei nº 9.797/1999](https://www.planalto.gov.br/ccivil_03/leis/l9797.htm) | Cirurgia plástica reparadora da mama no SUS | atencao-oncologica · saude-da-mulher | Linha de cuidado do câncer de mama |  |
| R9-119 | [Lei nº 13.239/2015](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13239.htm) | Cirurgia reparadora de sequelas de violência contra a mulher | saude-da-mulher | Rede de atenção |  |
| R9-120 | [Lei nº 15.133/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15133.htm) | Cirurgia de lábio leporino e fenda palatina no SUS | saude-da-crianca-e-do-adolescente · cuidado-perioperatorio | Lei nova |  |
| R9-121 | [Lei nº 15.116/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15116.htm) | Reconstrução dentária para mulheres vítimas de violência | saude-bucal · saude-da-mulher | Lei nova |  |
| R9-122 | [Lei nº 14.705/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14705.htm) | Atendimento a pessoas com fibromialgia e dor crônica | doencas-cronicas-nao-transmissiveis | Linha de cuidado |  |
| R9-123 | [Lei nº 15.422/2026](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15422.htm) | Diretrizes para a saúde das pessoas com dor crônica | doencas-cronicas-nao-transmissiveis | Lei nova |  |
| R9-124 | [Lei nº 15.138/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15138.htm) | Política Nacional sobre Doenças Inflamatórias Intestinais | doencas-cronicas-nao-transmissiveis | Lei nova |  |
| R9-125 | [Lei nº 15.094/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15094.htm) | Exame para fibrodisplasia ossificante progressiva em recém-nascidos | atencao-materna-e-infantil | Triagem neonatal |  |
| R9-126 | [Lei nº 15.198/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15198.htm) | Enfrentamento do parto prematuro | atencao-materna-e-infantil | Prematuridade |  |
| R9-127 | [Lei nº 11.104/2005](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11104.htm) | Brinquedotecas nas unidades pediátricas | saude-da-crianca-e-do-adolescente · atencao-hospitalar | Hospitais |  |
| R9-128 | [Lei nº 14.214/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14214.htm) | Programa de Proteção e Promoção da Saúde Menstrual | saude-da-mulher | Distribuição de absorventes |  |
| R9-129 | [Lei nº 10.289/2001](https://www.planalto.gov.br/ccivil_03/leis/leis_2001/l10289.htm) | Programa Nacional de Controle do Câncer de Próstata | saude-do-homem · atencao-oncologica | Camada 1 de B25 |  |

**Vigilância epidemiológica e doenças**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-130 | [Lei nº 9.010/1995](https://www.planalto.gov.br/ccivil_03/leis/l9010.htm) | Terminologia oficial da hanseníase | doencas-infecciosas-e-transmissiveis | Linguagem dos documentos |  |
| R9-131 | [Lei nº 12.984/2014](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12984.htm) | Crime de discriminação de pessoas com HIV | ist-hiv-e-hepatites-virais · direitos-dos-usuarios-e-equidade | Direitos |  |
| R9-132 | [Lei nº 13.979/2020](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l13979.htm) | Medidas de enfrentamento da COVID-19 | vigilancia-em-saude · doencas-infecciosas-e-transmissiveis | Histórico; citada pelas notas da COVID-19 da Onda 6 | Exaurida |
| R9-133 | [Lei nº 14.124/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14124.htm) | Aquisição de vacinas contra a COVID-19 | imunizacao-e-vacinacao | Histórico | Exaurida |

**Direitos e populações**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-134 | [Lei nº 14.344/2022](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14344.htm) | Lei Henry Borel — violência doméstica contra criança e adolescente | saude-da-crianca-e-do-adolescente | Notificação e atendimento |  |
| R9-135 | [Lei nº 7.853/1989](https://www.planalto.gov.br/ccivil_03/leis/l7853.htm) | Apoio às pessoas com deficiência | saude-da-pessoa-com-deficiencia | Antecede a LBI |  |
| R9-136 | [Lei nº 10.098/2000](https://www.planalto.gov.br/ccivil_03/leis/l10098.htm) | Acessibilidade | saude-da-pessoa-com-deficiencia · funcionamento-e-infraestrutura-de-servicos | Acessibilidade das unidades |  |
| R9-137 | [Lei nº 10.048/2000](https://www.planalto.gov.br/ccivil_03/leis/l10048.htm) | Prioridade de atendimento | direitos-dos-usuarios-e-equidade | Atendimento prioritário |  |
| R9-138 | [Lei nº 14.126/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14126.htm) | Visão monocular como deficiência | saude-da-pessoa-com-deficiencia | Laudos |  |
| R9-139 | [Lei nº 14.768/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14768.htm) | Definição de deficiência auditiva | saude-da-pessoa-com-deficiencia | Laudos |  |
| R9-140 | [Lei nº 7.210/1984](https://www.planalto.gov.br/ccivil_03/leis/l7210.htm) | Lei de Execução Penal (assistência à saúde do preso) | saude-prisional | Camada 1 de B19 | Recorte: Título II, Capítulo II — Da Assistência (arts. 10 a 27) |
| R9-141 | [Lei nº 12.594/2012](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12594.htm) | Sinase (atenção à saúde do adolescente em medida socioeducativa) | saude-da-crianca-e-do-adolescente · saude-prisional | Atenção integral | Recorte: Título II, Capítulo V — Da atenção integral à saúde do adolescente (arts. 60 a 65) |
| R9-142 | [Lei nº 9.982/2000](https://www.planalto.gov.br/ccivil_03/leis/l9982.htm) | Assistência religiosa nos hospitais | atencao-hospitalar · direitos-dos-usuarios-e-equidade | Hospitais |  |

**Força de trabalho e profissões**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-143 | [Lei nº 8.213/1991](https://www.planalto.gov.br/ccivil_03/leis/l8213compilado.htm) | Planos de Benefícios da Previdência Social (acidente de trabalho e CAT) | saude-do-trabalhador | Notificação de acidente de trabalho | Recorte; Recorte: Arts. 19 a 23 (acidente do trabalho e comunicação de acidente) |
| R9-144 | [Lei nº 3.999/1961](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l3999.htm) | Salário mínimo de médicos e cirurgiões-dentistas | remuneracao-e-incentivos · jornada-e-escalas | Jornada médica |  |
| R9-145 | [Lei nº 6.686/1979](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6686.htm) | Exercício da análise clínico-laboratorial | apoio-diagnostico | Laboratórios |  |
| R9-146 | [Lei nº 14.924/2024](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14924.htm) | Técnico em nutrição e dietética | nutricao-clinica | Profissão nova |  |
| R9-147 | [Lei nº 6.710/1979](https://www.planalto.gov.br/ccivil_03/leis/l6710.htm) | Técnico em prótese dentária | saude-bucal | Laboratórios de prótese |  |
| R9-149 | [Lei nº 10.029/2000](https://www.planalto.gov.br/ccivil_03/leis/l10029.htm) | Voluntariado em serviços auxiliares de saúde | jornada-e-escalas | Voluntários |  |

**Ensino e provimento**

| ID | Norma | Assunto | Temas | Por que entra | Nota |
|---|---|---|---|---|---|
| R9-148 | [Lei nº 13.959/2019](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13959.htm) | Revalida | ensino-em-servico | Diplomas estrangeiros |  |

## 4. Como a onda roda

- **Fila:** `ferramentas/onda9_fila.py`, na ordem do lote (= prioridade) e do id, até 40 leis ou 150 mil palavras por noite; pula a lei que já estiver no acervo (código R9, nome do arquivo ou arquivo previsto).
- **Extração:** `ferramentas/onda9_planalto.py` (§HTML da skill): baixa a página pelo Chromium, gera o PDF pelo WeasyPrint, converte o HTML em Markdown (riscados D9, títulos D11, tabelas) e confere palavra a palavra. Validado em 24/12/2026 nas Leis 6.259/1975, 10.216/2001 e 14.510/2022, já no acervo (diferença zero, com o mesmo texto da transcrição publicada, salvo dois títulos que o conversor reúne pela D11 e as aspas da Lei 14.510, que a transcrição antiga tinha perdido), e nas Leis 8.069/1990 (45.967 palavras) e LC 101/2000 (16.273) e no DL 938/1969 (diferença zero), e na Lei 9.782/1999 (as mesmas 14.224 palavras, 28 em outra ordem nas tabelas do anexo).
- **Agentes:** `ferramentas/ONDA9-INSTRUCOES-AGENTE.md`.
- **Consolidação:** `ferramentas/onda9_consolidar.py` (checagens da Onda 6 e as próprias da pasta 01); rastro em `revisoes/onda9-lotes/<data>/`.
- **PDFs gerados:** ramo `entrada` do repositório, pasta `onda-9-leis-federais/`, com o nome-base do Markdown.
- **Ritmo estimado:** cerca de 554 mil palavras ponderadas (o recorte conta um quinto da página); a 150 mil por noite, **4 a 5 noites** para as 143 leis liberadas, mais as 6 que esperam a decisão do item 5.

## 5. Decisões para o Victor

- **ESPECIE-DECRETO-LEI-ONDA9 (reservada, regra da skill):** a lista controlada de `especie` (skill, ETAPA 4) não tem `decreto-lei`, e o `hierarquia.yml` não o põe na camada B. Seis itens dependem disso: LINDB (DL 4.657/1942), alimentos (DL 986/1969), fisioterapia e terapia ocupacional (DL 938/1969), CLT (DL 5.452/1943, recorte), Código Penal (DL 2.848/1940, recorte) e segurança sanitária (DL 212/1967). Recomendação: acrescentar `decreto-lei` à lista da skill e à regra da camada B (lei, por força de lei). Até lá, esses seis ficam com `aguarda-decisao` no manifesto e a fila não os pega.
- **Constituição Federal (sem item próprio):** o acervo tem dois recortes (art. 32 e arts. 196 a 200). Outros dispositivos de saúde (arts. 6º, 23, II, 24, XII, 30, VII, 34, VII, "e", 35, III, 167, IV, 208, VII, 227 e 230, e os do ADCT das ECs 29, 95, 120, 124 e 127) podem entrar como um terceiro recorte ou com a Constituição inteira (dividida em partes). Fica para a próxima busca temática.
- **Decretos regulamentadores** das leis da lista (ex.: Decreto 8.077/2013, registro de produtos; 9.175/2017, transplantes; 3.990/2001, sangue; 7.827/2012, LC 141; 1.651/1995, SNA; 7.646/2011, CONITEC): proposta de onda própria depois da Onda 10.

## 6. Achados laterais

- `01-legislacao-federal/LEI-FEDERAL-14133-2021-LICITACOES-E-CONTRATOS.md`, linha 1659: ligadura "ﬁ" ("sem ﬁns lucrativos"), reprovada pelo `--auditar`. Corrigir na próxima revisão semanal.
- A base do Senado não marca como revogadas várias leis antigas; a situação foi conferida pela página do Planalto, que é a fonte do acervo.

## 7. Fontes

- Senado Federal, dados abertos da legislação: https://legis.senado.leg.br/dadosabertos/legislacao/lista
- Presidência da República, Planalto, legislação: https://www.planalto.gov.br/ccivil_03/ (endereço de cada lei no manifesto)
