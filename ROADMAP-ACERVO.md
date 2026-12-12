# Roadmap do Acervo — governanca-ses-df

**Tipo:** Planejamento do acervo
**Versão:** v1.21 — 2026-12-07
**Mantenedor:** victorarimatea

---

## Objetivo

Formar um domínio de normas amplo, completo e detalhado que sustente pesquisa, construção de documentos, respostas técnicas e estruturação de projetos de gestão em saúde, com cobertura especial da saúde pública do Distrito Federal.

## Definição de completo

Um tema está completo quando tem pelo menos uma norma vigente em cada camada que se aplica a ele. Os temas são os da taxonomia de gestão em saúde (`TAXONOMIA.md` e `taxonomia-temas.yml`; v1.0, 6 eixos e 27 temas), que evolui com o acervo.

| Camada | Conteúdo |
|---|---|
| 1 | Base legal: Constituição, leis federais e Lei Orgânica do DF |
| 2 | Regulamentação nacional do SUS: decretos, portarias do Ministério da Saúde, resoluções da CIT e do CNS |
| 3 | Normas do DF: leis distritais, decretos e portarias da SES-DF |
| 4 | Regulação profissional e sanitária: CFM, COFEN, ANVISA e demais conselhos |
| 5 | Referências de apoio: instrumentos de planejamento, documentos técnicos, artigos e marcos internacionais |

## Critérios de entrada e de ordem

1. Norma citada por obras do acervo, em ordem decrescente de citações.
2. Norma que preenche uma camada vazia de um tema.
3. Norma pedida por um projeto ativo (guias, CICS, Huddle em Rede).
4. Norma vigente antes da revogada; a revogada entra quando explica a evolução de um tema.

## Situações de cada norma

Identificada → Fonte localizada → Baixada (pasta `00-entrada` do Drive) → Transcrita → Classificada → Vigência conferida

A fonte oficial é a primeira que existir nesta ordem: Planalto ou DOU (federais), Saúde Legis (Ministério da Saúde), SINJ-DF ou DODF (DF), site do conselho ou da ANVISA (camada 4).

---

## Onda 1 — Alicerce

Fecha a camada 1 (base legal) de A1, A3 e A4 e traz para o acervo as seis Portarias de Consolidação de 2017, que reúnem quase todas as portarias vigentes do Ministério da Saúde.

| ID | Norma | Camada | Temas | Por que entra | Arquivo previsto | Situação |
|---|---|---|---|---|---|---|
| R1-01 | Constituição Federal de 1988, arts. 196 a 200 (Seção da Saúde) | 1 | A1 | Alicerce do SUS | `01-legislacao-federal/CONSTITUICAO-FEDERAL-1988-ARTS-196-200-SAUDE.md` | Transcrita |
| R1-02 | Lei nº 8.080/1990 — Lei Orgânica da Saúde, texto compilado integral | 1 | A1 | Citada por 12 obras; substitui o recorte do art. 19 previsto no item E2-14 | `01-legislacao-federal/LEI-FEDERAL-8080-1990-LEI-ORGANICA-DA-SAUDE.md` | Transcrita |
| R1-03 | Lei nº 8.142/1990 — Participação da comunidade e transferências | 1 | A1, A4 | Alicerce do SUS | `01-legislacao-federal/LEI-FEDERAL-8142-1990-PARTICIPACAO-E-TRANSFERENCIAS.md` | Transcrita |
| R1-04 | Lei Complementar nº 141/2012 — Financiamento do SUS | 1 | A4, A3 | Citada por 2 obras; base da PAS, do RAG e do PDS | `01-legislacao-federal/LEI-COMPLEMENTAR-FEDERAL-141-2012-FINANCIAMENTO-DO-SUS.md` | Transcrita |
| R1-05 | Lei Orgânica do Distrito Federal (1993), capítulo da Saúde | 1 | A2 | Camada 1 do DF vazia | `02-legislacao-distrital/LEI-ORGANICA-DF-1993-CAPITULO-DA-SAUDE.md` | Transcrita |
| R1-06 | Lei distrital nº 5.321/2014 — Código de Saúde do DF | 3 | A1, A2 | Camada 3 vazia em A1 | `02-legislacao-distrital/LEI-DISTRITAL-5321-2014-CODIGO-DE-SAUDE-DO-DF.md` | Transcrita |
| R1-07 | Portaria de Consolidação GM/MS nº 2/2017 — Políticas nacionais de saúde | 2 | B1, B4, C1 | Consolidação; o Anexo XXVI foi revogado pela Portaria GM/MS nº 9.262/2025 | `03-portarias-ministeriais/PORTARIA-CONSOLIDACAO-GMMS-2-2017-POLITICAS-NACIONAIS.md` | Transcrita |
| R1-08 | Portaria de Consolidação GM/MS nº 3/2017 — Redes do SUS | 2 | B2, B3 | Consolidação; o Anexo III (RUE) já está no item E2-09 | `03-portarias-ministeriais/PORTARIA-CONSOLIDACAO-GMMS-3-2017-REDES-DO-SUS.md` | Transcrita |
| R1-09 | Portaria de Consolidação GM/MS nº 4/2017 — Sistemas e subsistemas | 2 | B5, F5 | Consolidação; alterada pela Portaria GM/MS nº 11.211/2026, já no acervo | `03-portarias-ministeriais/PORTARIA-CONSOLIDACAO-GMMS-4-2017-SISTEMAS-E-SUBSISTEMAS.md` | Transcrita |
| R1-10 | Portaria de Consolidação GM/MS nº 5/2017 — Ações e serviços de saúde | 2 | B5, E4 | Consolidação; citada pela Portaria GM/MS nº 11.211/2026 | `03-portarias-ministeriais/PORTARIA-CONSOLIDACAO-GMMS-5-2017-ACOES-E-SERVICOS.md` | Transcrita |
| R1-11 | Portaria de Consolidação GM/MS nº 6/2017 — Financiamento e transferência de recursos | 2 | A4 | Consolidação | `03-portarias-ministeriais/PORTARIA-CONSOLIDACAO-GMMS-6-2017-FINANCIAMENTO.md` | Transcrita |
| R1-12 | Portaria GM/MS nº 9.262/2025 — Política Nacional de Regulação em Saúde (PNR-SUS) | 2 | C1 | C1 tem uma obra principal; norma nova | `03-portarias-ministeriais/PORTARIA-GMMS-9262-2025-POLITICA-NACIONAL-DE-REGULACAO.md` | Transcrita |
| R1-13 | Portaria GM/MS nº 1.604/2023 — Política Nacional de Atenção Especializada (PNAES) | 2 | B1 | Base da Portaria SES-DF nº 632/2025 (E2-05) | `03-portarias-ministeriais/PORTARIA-GMMS-1604-2023-PNAES.md` | Transcrita |
| R1-14 | Lei distrital nº 4.604/2011 — Conselho de Saúde do DF | 3 | A2 | Controle social no DF sem nenhuma norma | `02-legislacao-distrital/LEI-DISTRITAL-4604-2011-CONSELHO-DE-SAUDE-DO-DF.md` | Transcrita |
| R1-15 | Lei Complementar distrital nº 840/2011 — Regime jurídico dos servidores do DF | 3 | D1 | Citada por 4 obras | `02-legislacao-distrital/LEI-COMPLEMENTAR-DISTRITAL-840-2011-REGIME-JURIDICO-DOS-SERVIDORES.md` | Transcrita |

## Fontes da Onda 1

Conferidas em 28/11/2026. Páginas da web são salvas em PDF pelo navegador (WORKFLOW, P15), com o nome-base do arquivo previsto, na pasta `00-entrada` do Drive.

| ID | Fonte oficial | Observação |
|---|---|---|
| R1-01 | [Planalto — Constituição](https://www.planalto.gov.br/ccivil_03/Constituicao/Constituicao.htm) | Texto compilado; transcrever só os arts. 196 a 200 |
| R1-02 | [Planalto — Lei 8.080/1990](https://www.planalto.gov.br/ccivil_03/leis/l8080.htm) | Texto compilado, com alterações até 2026 |
| R1-03 | [Planalto — Lei 8.142/1990](https://www.planalto.gov.br/ccivil_03/leis/l8142.htm) | Sem revogação expressa |
| R1-04 | [Planalto — LC 141/2012](https://www.planalto.gov.br/ccivil_03/leis/LCP/Lcp141.htm) | Alterada pelas LC 209/2024 e 227/2026 |
| R1-05 | [CLDF — Lei Orgânica do DF](https://legislacao.cl.df.gov.br/Legislacao/buscarLei-1835!buscarLei.action) | Texto da CLDF atualizado até a ELO nº 133 (08/01/2025), em PDF baixado pelo Victor do portal do Senado; o SINJ-DF não abriu por erro de certificado. Transcrito o Capítulo II do Título VI (arts. 204 a 216, inclui o art. 215) |
| R1-06 | [Jusbrasil](https://www.jusbrasil.com.br/legislacao/2822277418/lei-5321-14-df) (reprodução do texto compilado do SINJ-DF), PDF enviado pelo Victor; conferido com a [cópia oficial da SEJUS-DF](https://sejus.df.gov.br/documents/8999020/10944255/Lei-5321-de-06_03_2014.pdf) (SINJ-DF, 2022) | Fonte não oficial: trocar pelo SINJ-DF quando o site abrir. Alterada pelas Leis distritais 5.547/2015 e 6.345/2019 |
| R1-07 | [Saúde Legis — PRC 2/2017](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2017/prc0002_03_10_2017.html) | Texto compilado e muito extenso; a página não traz nota de revogação do Anexo XXVI, revogado pela Portaria GM/MS 9.262/2025 |
| R1-08 | [Saúde Legis — PRC 3/2017](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2017/prc0003_03_10_2017.html) | Texto compilado; o Anexo III (RUE) atende também o E2-09 |
| R1-09 | [Saúde Legis — PRC 4/2017](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2017/prc0004_03_10_2017.html) | Texto compilado |
| R1-10 | [Saúde Legis — PRC 5/2017](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2017/prc0005_03_10_2017.html) | Endereço no padrão do Saúde Legis, não aberto na pesquisa; alterada pela Portaria GM/MS 10.244/2026 |
| R1-11 | [Saúde Legis — PRC 6/2017](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2017/prc0006_03_10_2017.html) | Texto compilado |
| R1-12 | [Saúde Legis — Portaria GM/MS 9.262/2025](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2025/prt9262_31_12_2025.html) | DOU de 31/12/2025, Seção 1. O endereço do DOU (in.gov.br) respondeu "página não encontrada" em 29/11/2026 |
| R1-13 | [Ministério da Saúde (SAES) — Portaria GM/MS 1.604/2023](https://www.gov.br/saude/pt-br/composicao/saes/legislacao/portaria-gm-ms-no-1-604-de-18-de-outubro-de-2023/view) | DOU de 20/10/2023, Seção 1, p. 87. O arquivo é a página do DOU impressa em PDF em 20/10/2023 (link "@@download/file" da mesma página) |
| R1-14 | [SINJ-DF — Lei 4.604/2011](https://www.sinj.df.gov.br/sinj/Norma/68849/Lei_4604_2011.html) | Texto compilado, alterado pela Lei distrital 7.121/2022; PDF salvo pelo Victor no iPhone |
| R1-15 | [DFLegis (Casa Civil do GDF) — LC 840/2011](https://dflegis.df.gov.br/ato.php?p=lei-complementar-840-de-23-de-dezembro-de-2011) | DODF nº 246, de 26/12/2011; texto compilado com alterações até a LC 1.039/2024; PDF salvo pelo Victor no iPhone |

## Onda 2 — DF operacional

Fecha a camada 3 (normas do DF) de A6, B3, C1, C3 e F3, os temas mais próximos do dia a dia da CICS e da RDHP.

| ID | Norma | Camada | Temas | Por que entra | Arquivo previsto | Situação |
|---|---|---|---|---|---|---|
| R2-01 | Fila E2 do guia "Cuidar, Decidir, Conduzir" (E2-01 a E2-17) | 3 | vários | Fila já aberta; inclui IGES-DF (Leis 5.899/2017 e 6.270/2019, contrato de gestão), Decreto 37.515/2016 e Leis 7.417 e 7.552/2024 | ver `WORKFLOW-ESPECIFICACAO.md`, §9, Fase 9 | Em andamento (E2-05 a E2-08, E2-10, E2-11, E2-12 leis, E2-13, E2-14 e E2-15 transcritos em 29/11/2026) |
| R2-02 | Decreto distrital nº 39.674/2019 — Regulamenta o IGES-DF | 3 | A6 | A6 sem nenhuma obra | `02-legislacao-distrital/DECRETO-DISTRITAL-39674-2019-REGULAMENTA-IGESDF.md` | Transcrita |
| R2-03 | Decreto distrital nº 46.833/2025 — Comitê Gestor de Saúde do DF | 3 | A2, A6 | Governança entre SES-DF, IGES-DF, HCB e ICT | `02-legislacao-distrital/DECRETO-DISTRITAL-46833-2025-COMITE-GESTOR-DE-SAUDE.md` | Transcrita (o Decreto 46.833/2025 foi revogado 5 dias depois pelo Decreto 46.855/2025, que criou o Comitê de Planejamento da Saúde; os dois estão no acervo) |
| R2-04 | Lei nº 12.527/2011 — Lei de Acesso à Informação | 1 | F3 | Citada por 5 obras | `01-legislacao-federal/LEI-FEDERAL-12527-2011-LEI-DE-ACESSO-A-INFORMACAO.md` | Transcrita |
| R2-05 | Lei distrital nº 4.990/2012 e Decreto distrital nº 34.276/2013 — Acesso à informação no DF | 3 | F3 | Camada 3 vazia em F3 | `02-legislacao-distrital/LEI-DISTRITAL-4990-2012-ACESSO-A-INFORMACAO-NO-DF.md` e `DECRETO-DISTRITAL-34276-2013-REGULAMENTA-LAI-DF.md` | Transcrita |
| R2-06 | Lei distrital nº 975/1995 — Diretrizes para a atenção à saúde mental no DF | 3 | B3 | B3 tem uma obra | `02-legislacao-distrital/LEI-DISTRITAL-975-1995-SAUDE-MENTAL.md` | Transcrita (vigente, sem revogação expressa) |
| R2-07 | Atos de instituição dos Núcleos Internos de Regulação (NIR) dos hospitais da SES-DF | 3 | C3, C1 | Gestão de leitos sem norma do DF no acervo; há atos publicados no DODF em 2020 (HRG, HRS, HRPL) | `02-legislacao-distrital/ORDEM-SERVICO-SRSSU-956-2020-NIR-HOSPITAL-REGIONAL-DO-GAMA.md`, `ORDEM-SERVICO-SRSNO-147-2020-…-SOBRADINHO.md` e `ORDEM-SERVICO-SRSNO-148-2020-…-PLANALTINA.md` | Transcrita (HRG, HRS e HRPL, do fac-símile do DODF; NIR dos demais hospitais não procurados) |

## Onda 3 — Exercício profissional e regulação sanitária

Fecha a camada 4 (regulação profissional e sanitária) de D3, D4, B1 e E4, antes restrita a resoluções do CFM e da ANVISA sobre prontuário, documentos e receitas. Concluída em 29/11/2026: os 15 itens transcritos, todos com conferência palavra a palavra sem palavra faltando ou sobrando.

| ID | Norma | Camada | Temas | Por que entra | Arquivo previsto | Situação |
|---|---|---|---|---|---|---|
| R3-01 | Lei nº 3.268/1957 — Conselhos de Medicina | 1 | D4 | Citada por 12 obras | `01-legislacao-federal/LEI-FEDERAL-3268-1957-CONSELHOS-DE-MEDICINA.md` | Transcrita (alterações até 2026, inclusive Lei nº 15.527/2026) |
| R3-02 | Decreto nº 44.045/1958 — Regulamenta a Lei nº 3.268/1957 | 2 | D4 | Citado por 12 obras | `01-legislacao-federal/DECRETO-FEDERAL-44045-1958-REGULAMENTA-LEI-3268-1957.md` | Transcrita (Regulamento reescrito em boa parte pelo Decreto nº 10.911/2021) |
| R3-03 | Lei nº 12.842/2013 — Ato Médico | 1 | D4 | Citada por 6 obras | `01-legislacao-federal/LEI-FEDERAL-12842-2013-ATO-MEDICO.md` | Transcrita |
| R3-04 | Lei nº 7.498/1986 — Exercício da enfermagem | 1 | D4 | Enfermagem sem nenhuma norma | `01-legislacao-federal/LEI-FEDERAL-7498-1986-EXERCICIO-DA-ENFERMAGEM.md` | Transcrita |
| R3-05 | Decreto nº 94.406/1987 — Regulamenta a Lei nº 7.498/1986 | 2 | D4 | Enfermagem sem nenhuma norma | `01-legislacao-federal/DECRETO-FEDERAL-94406-1987-REGULAMENTA-LEI-7498-1986.md` | Transcrita |
| R3-06 | Resolução COFEN nº 564/2017 — Código de Ética dos Profissionais de Enfermagem | 4 | D4 | Enfermagem sem nenhuma norma | `06-resolucoes-conselhos-profissionais/RESOLUCAO-COFEN-564-2017-CODIGO-DE-ETICA-DA-ENFERMAGEM.md` | Transcrita (pasta nova `06-resolucoes-conselhos-profissionais`) |
| R3-07 | Resolução CFM nº 2.147/2016 — Diretores técnicos, diretores clínicos e chefias de serviço | 4 | D4, B1 | Base do guia dos diretores hospitalares | `03-resolucoes-cfm/RESOLUCAO-CFM-2147-2016-DIRETORES-TECNICOS-E-CLINICOS.md` | Transcrita (modificada pela Res. CFM nº 2.448/2025, com dispositivos suspensos por decisão judicial de 2026) |
| R3-08 | Resolução CFM nº 2.156/2016 — Critérios de admissão e alta em UTI | 4 | C3, B1 | Giro de leitos de UTI; liga-se à Portaria SES-DF nº 510/2025 | `03-resolucoes-cfm/RESOLUCAO-CFM-2156-2016-ADMISSAO-E-ALTA-EM-UTI.md` | Transcrita |
| R3-09 | Resolução CFM nº 2.110/2014 — Serviços pré-hospitalares móveis de urgência | 4 | B2 | Componente móvel da RUE | `03-resolucoes-cfm/RESOLUCAO-CFM-2110-2014-ATENDIMENTO-PRE-HOSPITALAR-MOVEL.md` | Transcrita (modificada pelas Res. CFM nºs 2.132/2015 e 2.139/2016) |
| R3-10 | Resolução CFM nº 2.228/2019 — Revoga a Resolução CFM nº 2.227/2018 | 4 | F1 | Fecha a história da telemedicina no acervo | `03-resolucoes-cfm/RESOLUCAO-CFM-2228-2019-REVOGA-RES-2227-2018.md` | Transcrita |
| R3-11 | RDC ANVISA nº 50/2002 — Infraestrutura física de estabelecimentos de saúde | 4 | B1 | Camada 4 vazia em B1 | `04-resolucoes-anvisa/RDC-ANVISA-50-2002-INFRAESTRUTURA-FISICA-DE-EAS.md` | Transcrita (vigente; redação original do Saúde Legis, sem as alterações das RDC 307/2002, 51/2011 e 920/2024) |
| R3-12 | RDC ANVISA nº 63/2011 — Boas práticas de funcionamento de serviços de saúde | 4 | E4 | E4 tem duas obras | `04-resolucoes-anvisa/RDC-ANVISA-63-2011-BOAS-PRATICAS-DE-FUNCIONAMENTO.md` | Transcrita |
| R3-13 | RDC ANVISA nº 7/2010 — Unidades de terapia intensiva | 4 | B1, C3 | UTI sem norma sanitária no acervo | `04-resolucoes-anvisa/RDC-ANVISA-7-2010-UNIDADES-DE-TERAPIA-INTENSIVA.md` | Transcrita (redação original do Saúde Legis, sem as alterações das RDC 26/2012 e 137/2017) |
| R3-14 | Lei nº 6.932/1981 — Residência médica | 1 | D3 | D3 tem uma obra | `01-legislacao-federal/LEI-FEDERAL-6932-1981-RESIDENCIA-MEDICA.md` | Transcrita (alterações até 2026) |
| R3-15 | Lei nº 11.788/2008 — Estágios | 1 | D3 | Citada por 2 obras | `01-legislacao-federal/LEI-FEDERAL-11788-2008-ESTAGIOS.md` | Transcrita |

## Onda 4 — Complementos

Completa os temas com cobertura fraca e acrescenta normas transversais de gestão pública e os instrumentos de planejamento que faltam.

| ID | Norma | Camada | Temas | Por que entra | Arquivo previsto | Situação |
|---|---|---|---|---|---|---|
| R4-01 | Lei nº 14.510/2022 — Telessaúde na Lei nº 8.080/1990 | 1 | F1 | Base legal atual da telessaúde | `01-legislacao-federal/LEI-FEDERAL-14510-2022-TELESSAUDE.md` | Transcrita em 29/11/2026 (Planalto) |
| R4-02 | Lei nº 10.216/2001 — Proteção e direitos das pessoas com transtornos mentais | 1 | B3 | B3 tem uma obra | `01-legislacao-federal/LEI-FEDERAL-10216-2001-REFORMA-PSIQUIATRICA.md` | Transcrita em 29/11/2026 (Planalto) |
| R4-03 | Lei nº 6.259/1975 — Vigilância epidemiológica e notificação compulsória | 1 | B5 | B5 tem uma obra | `01-legislacao-federal/LEI-FEDERAL-6259-1975-VIGILANCIA-EPIDEMIOLOGICA.md` | Transcrita em 29/11/2026 (Planalto) |
| R4-04 | Portaria GM/MS nº 529/2013 — Programa Nacional de Segurança do Paciente | 2 | E4 | E4 tem duas obras | `03-portarias-ministeriais/PORTARIA-GMMS-529-2013-SEGURANCA-DO-PACIENTE.md` | Coberta, sem transcrição à parte: revogada por consolidação pela Portaria de Consolidação GM/MS nº 5/2017 (art. 864, XIX); o texto do PNSP está nos arts. 157 a 166 dela, já no acervo |
| R4-05 | Resolução CNS nº 338/2004 — Política Nacional de Assistência Farmacêutica | 2 | B4 | B4 tem uma obra | `03-portarias-ministeriais/RESOLUCAO-CNS-338-2004-POLITICA-DE-ASSISTENCIA-FARMACEUTICA.md` | Transcrita em 29/11/2026 (Saúde Legis) |
| R4-06 | Lei nº 14.063/2020 — Assinaturas eletrônicas | 1 | E2 | Citada por 3 obras | `01-legislacao-federal/LEI-FEDERAL-14063-2020-ASSINATURAS-ELETRONICAS.md` | Transcrita em 29/11/2026 (Planalto) |
| R4-07 | Lei nº 14.133/2021 — Licitações e contratos administrativos | 1 | A6 | Citada por 3 obras | `01-legislacao-federal/LEI-FEDERAL-14133-2021-LICITACOES-E-CONTRATOS.md` | Transcrita em 29/11/2026 (Planalto; texto compilado até a Lei 15.471/2026) |
| R4-08 | Lei nº 13.460/2017 — Direitos do usuário dos serviços públicos | 1 | F3 | Ouvidoria e participação do usuário | `01-legislacao-federal/LEI-FEDERAL-13460-2017-DIREITOS-DO-USUARIO-DE-SERVICOS-PUBLICOS.md` | Transcrita em 29/11/2026 (Planalto) |
| R4-09 | Plano Plurianual 2024-2027 do DF — programa da saúde | 5 | A3 | Liga o PDS e a PAS ao orçamento | `07-instrumentos-planejamento/PPA-DF-2024-2027-SAUDE.md` | Transcrita em 29/11/2026, como recorte da "Lei do PPA atualizada" da SEEC (lei e Programa Temático 6202); a revisão do Decreto nº 47.723/2025 transcrita à parte (recorte do Programa 6202) |
| R4-10 | Relatório Anual de Gestão da SES-DF mais recente | 5 | A3 | Fecha o ciclo PDS, PAS e RAG | `07-instrumentos-planejamento/RAG-SESDF-2025.md` | Adiada por decisão do Victor (29/11/2026): os RAGs vão compor uma série histórica (P-19), sem prioridade agora. O RAG 2024 (358 páginas) já está guardado na `00-entrada`; o RAG 2025 foi aprovado pelo CSDF (Resolução nº 678/2026) e aguarda publicação |
| R4-11 | Atos que alteram normas da Onda 3 e não estão incorporados ao texto: RDC ANVISA nº 307/2002, 51/2011 e 920/2024 (RDC 50/2002); RDC nº 26/2012 e 137/2017 (RDC 7/2010); Resolução CFM nº 2.448/2025 e a decisão do Processo nº 1017752-74.2026.4.01.3400 (Res. CFM 2.147/2016); Resoluções CFM nº 2.132/2015 e 2.139/2016 (Res. CFM 2.110/2014) | 4 | B1, C3, D4 | As fontes usadas trazem a redação original (Saúde Legis) ou só anotam a alteração | uma transcrição por ato, nas pastas `04-resolucoes-anvisa/` e `03-resolucoes-cfm/` | Concluída em 29/11/2026: RDC 7/2010 refeita do texto compilado da AnvisaLegis (v2.0); transcritas as RDC 26/2012, 137/2017, 307/2002, 51/2011 e 920/2024 e as Resoluções CFM 2.448/2025, 2.132/2015 e 2.139/2016. RDC 50/2002 refeita do texto compilado da AnvisaLegis (v2.0) no mesmo dia, depois que o Victor enviou a página impressa pelo iPhone e a busca do portal revelou o registro `seqAto=002`. Sem acesso: o texto da decisão judicial (consulta restrita às partes do processo); as RDC nº 918/2024 e nº 38/2008, que também alteram a RDC 50/2002, transcritas da AnvisaLegis em 29/11/2026 (pendência P-04) |
## Onda 5 — Busca temática de novembro de 2026

Candidatos do 1º ciclo da busca temática (`revisoes/BUSCA-TEMATICA-2026-11-29.md`) aprovados em bloco pelo Victor em 29/11/2026, mais o N81 do IMDRF (P-14) e as portarias da SES-DF da P-13.

| ID | Norma | Camada | Temas | Por que entra | Arquivo previsto | Situação |
|---|---|---|---|---|---|---|
| R5-01 | Portaria GM/MS nº 12.301/2026 — Política Nacional de Informação e Saúde Digital | 2 | F2, F5, F3 | Política nova; consolida RNDS e CPF | `03-portarias-ministeriais/PORTARIA-GMMS-12301-2026-POLITICA-NACIONAL-DE-INFORMACAO-E-SAUDE-DIGITAL.md` | Aprovada |
| R5-02 | Portaria GM/MS nº 11.527/2026 — Política Nacional de Qualidade e Segurança do Paciente | 2 | E4 | E4 só tem RDCs | `03-portarias-ministeriais/PORTARIA-GMMS-11527-2026-POLITICA-NACIONAL-DE-QUALIDADE-E-SEGURANCA-DO-PACIENTE.md` | Aprovada |
| R5-03 | Decreto federal nº 12.560/2025 — RNDS e Plataformas SUS Digital | 1 | F5, F2 | Base legal da RNDS | `01-legislacao-federal/DECRETO-FEDERAL-12560-2025-RNDS.md` | Aprovada |
| R5-04 | Lei nº 15.233/2025 — Programa Agora Tem Especialistas | 1 | B1, C1, A4 | Base legal do programa | `01-legislacao-federal/LEI-FEDERAL-15233-2025-AGORA-TEM-ESPECIALISTAS.md` | Aprovada |
| R5-05 | Portaria GM/MS nº 7.266/2025 — Programa Agora Tem Especialistas | 2 | B1, C1, A4 | Regulamento do programa | `03-portarias-ministeriais/PORTARIA-GMMS-7266-2025-AGORA-TEM-ESPECIALISTAS.md` | Aprovada |
| R5-06 | Portaria GM/MS nº 11.952/2026 — Modelo de Informação do Conjunto Mínimo de Dados | 2 | F5 | Modelo de dados da RNDS | `03-portarias-ministeriais/PORTARIA-GMMS-11952-2026-CONJUNTO-MINIMO-DE-DADOS.md` | Aprovada; conferir antes se a PRC 1 compilada já traz |
| R5-07 | Resolução CFM nº 2.471/2026 — sedação em regime ambulatorial | 3 | E5, E4 | Requisitos de infraestrutura e segurança | `03-resolucoes-cfm/RESOLUCAO-CFM-2471-2026-SEDACAO-AMBULATORIAL.md` | Aprovada |
| R5-08 | Resolução CFM nº 2.473/2026 — Comissões de Ética Médica | 3 | D4, A2 | Funcionamento das comissões nos hospitais | `03-resolucoes-cfm/RESOLUCAO-CFM-2473-2026-COMISSOES-DE-ETICA-MEDICA.md` | Aprovada |
| R5-09 | Lei nº 15.352/2026 — ANPD como agência reguladora | 1 | F3 | Arranjo institucional da LGPD | `01-legislacao-federal/LEI-FEDERAL-15352-2026-ANPD-AGENCIA-REGULADORA.md` | Aprovada |
| R5-10 | Resolução CFM nº 2.472/2026 — especialidades e áreas de atuação | 3 | D3, D4 | Base para escalas e residência | `03-resolucoes-cfm/RESOLUCAO-CFM-2472-2026-ESPECIALIDADES-MEDICAS.md` | Aprovada |
| R5-11 | IMDRF/SaMD WG/N90 FINAL:2026 — planos predeterminados de mudança (par EN/PT) | 4 | F4 | Complementa o N81 | `05-referencias-internacionais/IMDRF-SAMD-PCCP-2026-EN.md` e `-PT.md` | Transcrita em 29/11/2026, na revisão semanal (par EN/PT; PDF salvo pelo Victor, `IMDRF-SAMD-PCCP-2026.pdf`, 19 páginas) |
| R5-12 | IMDRF/SaMD WG/N81 FINAL:2025 — caracterização de software médico e risco específico (par EN/PT) | 4 | F4 | Complementa o N12 | `05-referencias-internacionais/IMDRF-SAMD-SOFTWARE-SPECIFIC-RISK-2025-EN.md` e `-PT.md` | PDF recebido do Victor em 29/11/2026 (47 páginas, 16.161 palavras), guardado na `00-entrada` |
| R5-13 | Portaria SES-DF nº 269/2024 — acrescenta o Anexo VII à Portaria 1.321/2018 | 3 | B6, C1 | Ato alterador de norma do acervo | `02-legislacao-distrital/PORTARIA-SESDF-269-2024-ALTERA-PORTARIA-1321-2018.md` | Transcrita em 29/11/2026, na revisão semanal (DODF nº 107/2024, pp. 7–8) |
| R5-14 | Portaria SES-DF nº 365/2024 — composição do Grupo Condutor Distrital da RUE | 3 | A2, B2 | Correlata ao Anexo II da Portaria 188/2026 | `02-legislacao-distrital/PORTARIA-SESDF-365-2024-GRUPO-CONDUTOR-RUE.md` | Transcrita em 29/11/2026, na revisão semanal (DODF nº 157/2024, pp. 6–7; tema principal A2, como a Portaria 188/2026) |
| R5-15 | Portaria SES-DF nº 47/2014 — vinculação de gestantes (revogada pela 1.321/2018) | 3 | B6 | Histórico | `02-legislacao-distrital/PORTARIA-SESDF-47-2014-VINCULACAO-GESTANTES.md` | DODF nº 53/2014, Seção I, baixado (pp. 16–18, com cinco anexos em tabela); fica para a próxima revisão semanal |
| R5-16 | Portaria SES-DF nº 773/2018 — atenção ambulatorial secundária (revogada pela 632/2025) | 3 | B1, C1 | Histórico | `02-legislacao-distrital/PORTARIA-SESDF-773-2018-ATENCAO-AMBULATORIAL-SECUNDARIA.md` | DODF nº 149/2018 baixado (p. 12) |
| R5-17 | Portaria SES-DF nº 132/2020 — atenção ambulatorial (revogada pela 632/2025) | 3 | B1, C1 | Histórico | `02-legislacao-distrital/PORTARIA-SESDF-132-2020-ATENCAO-AMBULATORIAL.md` | DODF nº 40/2020 baixado (p. 3) |
| R5-18 | IN SES-DF nº 01/2023 — telemedicina na SES-DF (refazer pelo Diário Oficial do DF) | 3 | F1 | Transcrição antiga sem endereço exato nem conferência (P-06, aprovada pelo Victor em 29/11/2026) | `02-legislacao-distrital/IN-SESDF-01-2023-TELEMEDICINA-DF.md` (versão nova) | Aprovada; não feita na revisão de 29/11/2026: o portal do DODF não abre da nuvem e a tarefa agendada não tem o computador ligado (P-24) |
| R5-19 | Portaria SES-DF nº 513/2022 — serviço de telemedicina (refazer pelo Diário Oficial do DF) | 3 | F1 | Idem | `02-legislacao-distrital/PORTARIA-SESDF-513-2022-SERVICO-TELEMEDICINA-DF.md` (versão nova) | Aprovada; idem (P-24) |

Achado para a revisão: o texto compilado da PRC 2 no acervo não traz os Anexos XLV e XLVI (R5-01 e R5-02); conferir de novo quando o Saúde Legis atualizar. Não conferido na revisão semanal de 29/11/2026: o Saúde Legis não abre da nuvem (P-24).

---

## Onda 6 — Notas técnicas e protocolos assistenciais da SES-DF

Braço assistencial do acervo, aprovado pelo Victor em 30/11/2026: notas técnicas e protocolos clínicos publicados no site da SES-DF (da ordem de poucas centenas), com `natureza: assistencial`. Permite afirmar o que a SES-DF tem e não tem e comparar com protocolos de outras instituições e com as normas federais (jornada J11 da Biblioteca). A comparação mostra diferenças; o julgamento clínico é dos médicos.

| ID | Entrega | Situação |
|---|---|---|
| R6-01 | Inventário: listar no site da SES-DF todas as notas técnicas e protocolos, com título, data, área e endereço, em `revisoes/INVENTARIO-ASSISTENCIAL.md` | v1.0 em 01/12/2026: site varrido por inteiro (1.601 páginas, 14.818 links de documentos); itemizados 259 documentos da CPPAS (protocolos vigentes, de acesso, em atualização, revogados, em consulta pública e referências) e 560 notas técnicas e informativas, todos fora do acervo. Ficaram contados, sem itemizar: normativas de imunização (125), manuais (48), outros documentos técnicos de páginas de programas (634), normas publicadas no site (598) e atos dos conselhos de saúde (1.432). O site recusa conexões da nuvem: só o navegador do computador do Victor alcança (P-25) |
| R6-02 | Transcrição em lotes pela skill, na ordem do campo `lote` de `revisoes/ONDA-6-MANIFESTO.tsv`: 1 regulação e urgência (recorte A-02), 2 protocolos assistenciais vigentes, 3 vigentes em atualização, 4 demais notas da SES-DF, 5 revogados, 6 referências da CPPAS. Decisões do Victor (01/12/2026): só documentos da SES-DF (as 62 notas do Ministério da Saúde e da ANVISA republicadas no site ficam fora por ora); fluxogramas e anexos publicados à parte entram no documento-mãe; lote diário à noite pela tarefa agendada | Em andamento. PDFs baixados em 01/12/2026 para `00-entrada/onda-6-ses-df/` (705 arquivos, 503 MB, com nome `R6-NNNN`; 45 duplicatas idênticas por SHA-256; 2 links mortos): 621 obras e 84 anexos. Ao transcrever, o PDF ganha cópia com o nome-base do Markdown na `00-entrada`. Em 01/12/2026: 51 transcritas (piloto R6-0545, lote-teste de 50 da v1.52.0 e R6-0191, devolvida no lote-teste e transcrita na v1.54.0). Lote noturno de 01/12/2026 (v1.56.0): 44 transcritas, lote 1 concluído; 6 obras longas devolvidas à fila (R6-0028, R6-0029, R6-0032, R6-0033, R6-0035, R6-0041). Lote noturno de 02/12/2026 (v1.60.0): 38 transcritas (resto do lote 2 e início do lote 3, com os protocolos de Segurança do Paciente e de saúde bucal); 12 obras longas devolvidas à fila (R6-0028, R6-0029, R6-0032, R6-0033, R6-0035, R6-0041, R6-0042, R6-0047, R6-0048, R6-0087, R6-0115, R6-0130). Lote noturno de 03/12/2026 (v1.64.0): 25 transcritas, com as cinco obras longas da fila (R6-0028, R6-0033, R6-0041, R6-0115, R6-0130) e o grosso de obstetrícia e ginecologia do lote 3; R6-0165 pulada por já estar no acervo; nenhuma devolvida. Lote noturno de 04/12/2026 (v1.69.0): 14 transcritas, com as sete obras devolvidas das noites anteriores (R6-0029, R6-0032, R6-0035, R6-0042, R6-0047, R6-0048, R6-0087), o pré-natal e puerpério (R6-0141, 105 p.), as queixas ginecológicas com os 13 fluxogramas (R6-0144) e a fisioterapia, odontologia e hemoterapia do lote 3; lote 2 concluído; 4 obras de reserva não começadas (R6-0175, R6-0176, R6-0182, R6-0185) seguem na fila; R6-0218 (versão anterior do câncer colorretal) deixou de ser dada como repetida (`onda6_fila.py` corrigido). Lote noturno de 05/12/2026 (v1.70.0): 46 transcritas em duas levas de cinco agentes (fila de 50): as 36 restantes do lote 3, com as quatro obras de reserva da noite anterior (R6-0175, R6-0176, R6-0182, R6-0185), odontologia, oncologia, nutrição, saúde mental e o R6-0218, e as 10 primeiras notas do lote 4 (atenção primária: HIV, dengue, e-SUS, população em situação de rua, migrantes); lote 3 concluído; 4 obras da fila tiradas da onda por metadado errado no manifesto: R6-0269, R6-0271 e R6-0272 são PCDT do Ministério da Saúde republicados (origem corrigida para MS) e o link do R6-0266 baixou uma página do DODF sem a nota (a NT 1/2024 DESF entrou pelo R6-0267, com os quadros R6-0268 e R6-0270). Lote noturno de 07/12/2026 (v1.74.0): 50 transcritas numa leva só de cinco agentes (lote 4: notas técnicas da APS e do e-SUS, cirurgia vascular, critérios de encaminhamento da DASIS e da GESAMB, enfermagem, vancocinemia e exames da GEDIAG e da DUAEC; três POPs do e-SUS APS como manuais); R6-0303 pulada por já estar no acervo; R6-0293 passou a anexo do R6-0292 e R6-0308, R6-0311 e R6-0326, listados como anexos, viraram obras próprias; R6-0299 (quadros de reabilitação) e R6-0343 (anexo da NT 9/2018 de pneumologia, a transcrever com o R6-0436) voltam à fila. Lote noturno de 08/12/2026 (v1.75.0): 47 transcritas numa leva só de cinco agentes (lote 4: notas de ginecologia da DUAEC com os anexos em planilha, hematologia da DSINT de 2019, infectologia, mastologia, nefrologia, neurologia, nutrição, as 18 notas de critérios de encaminhamento da GEO de 2024–2025, oncologia e radioterapia, R6-0299 dos CER e R6-0436 de pneumologia com os anexos R6-0437 e R6-0343); R6-0383 (mesma NT 1/2024 DESF do R6-0267) e R6-0392 puladas por já estarem no acervo; R6-0343 e R6-0374 passaram a anexos (do R6-0436 e do R6-0373); R6-0363 e R6-0364 (critérios de regulação em obstetrícia, notas longas com planilhas) voltam à fila, com recomendação de um grupo próprio cada. Lote noturno de 09/12/2026 (v1.76.0): 48 transcritas numa leva só de cinco agentes, com as duas notas de obstetrícia da DUAEC devolvidas na noite anterior (R6-0363, NT 3/2024, e R6-0364, NT 10/2023, com os sete anexos em planilha), cada uma num grupo próprio, e o lote 4 seguindo: critérios de encaminhamento da DASIS em pediatria (2018), as 18 notas de fisioterapia, fonoaudiologia e terapia ocupacional da GESSF, saúde mental, vigilância, assistência farmacêutica, exames da GEDIAG, ortopedia da GESCIR e a RUE no enfrentamento à dengue (R6-0503); 10 puladas por já estarem no acervo (R6-0423, R6-0431, R6-0434, R6-0435, R6-0518 e R6-0522 pela fila; R6-0510, R6-0529, R6-0464 e R6-0521 pelo número do documento SEI) e R6-0538, fora da fila, marcada também; nenhuma devolvida. Lote noturno de 12/12/2026 (v1.79.0): 42 transcritas numa leva só de cinco agentes (lote 4: notas da COAPS e da APS — índice de vulnerabilidade territorial, telediagnóstico de retina, Bolsa Família de 2018 e 2024, imigrantes, Mais Médicos, MIPs, implante de etonogestrel, cadastro de equidade —, as cinco da saúde prisional, assistência farmacêutica (hanseníase, brucelose, cólera, coqueluche, palivizumabe), vacinação da Rede de Frio, atenção domiciliar, cuidados paliativos na COVID-19, odontologia na COVID-19, RUE na dengue de 2023, Manual GSAP e Carteira de Serviços de Ortopedia); R6-0559 (Guia de MIPs, 81 páginas) devolvida à fila; 8 puladas por já estarem no acervo (R6-0550, R6-0563, R6-0567 e R6-0589 pela fila; R6-0569, R6-0574 e R6-0590 pelo número SEI; R6-0548, outra impressão do R6-0547); R6-0597 e R6-0599 são notas do Ministério da Saúde (fora); R6-0579 passou a anexo do R6-0580. Segunda execução de 12/12/2026 (v1.80.0), primeira com os arquivos do ramo `entrada` do repositório: 48 transcritas numa leva de cinco agentes, interrompida pelo limite de uso do plano e retomada a pedido do Victor (lote 4: doença de Chagas, febre maculosa e leptospirose da GVDT, hepatites, HTLV e mpox da GEVIST, coqueluche e síndrome gripal da GEVITHA, ebola e influenza aviária da GECAMP e do CEREST, acidente com material biológico, violência e tentativa de suicídio do NEPAV, assistência farmacêutica com o Guia de MIPs R6-0559, Rede de Frio, GASPVP e GRSS); R6-0629 passou de anexo a obra própria (parecer da SEE); R6-0618 e R6-0626 puladas por já estarem no acervo; R6-0616, R6-0674 (obras longas, um grupo próprio cada) e R6-0664 (memorando circular, para a pasta 11) devolvidas à fila. Total: 453 de 621 obras; 25 repetidas; 6 fora (5 federais, 1 link errado); 137 na fila (lote 4: 100, lote 5: 20, lote 6: 17) |

## Onda 7 — Busca temática de dezembro de 2026

Candidatos de prioridade alta do 2º ciclo da busca temática (`revisoes/BUSCA-TEMATICA-2026-12-01.md`), incluídos pela regra do §1 de `AUTONOMIA.md`. Quase todos preenchem camadas vazias dos dez temas criados na taxonomia v1.2. A revisão semanal transcreve; antes de transcrever as RDCs, conferir a vigência na AnvisaLegis.

| ID | Norma | Camada | Temas | Por que entra | Arquivo previsto | Situação |
|---|---|---|---|---|---|---|
| R7-01 | Lei nº 15.378/2026 — Estatuto dos Direitos do Paciente | 1 | A7, E4, E1 | Direitos do paciente no SUS e no setor privado; A7 só tem a Lei 13.460/2017 na camada 1 | `01-legislacao-federal/LEI-FEDERAL-15378-2026-ESTATUTO-DOS-DIREITOS-DO-PACIENTE.md` | Aprovada (AUTONOMIA.md) |
| R7-02 | Resolução CFM nº 2.171/2017 — Comissões de Revisão de Óbito | 4 | E4, B1, B2 | Norma-base da R7-03 | `03-resolucoes-cfm/RESOLUCAO-CFM-2171-2017-COMISSOES-DE-REVISAO-DE-OBITO.md` | Transcrita em 06/12/2026, na revisão semanal (texto compilado do CFM, com a redação anterior riscada) |
| R7-03 | Resolução CFM nº 2.469/2026 — altera a Res. 2.171/2017; comissão obrigatória em hospitais e UPAs | 4 | E4, B1, B2 | Obrigação nova para toda a rede hospitalar e de UPAs | `03-resolucoes-cfm/RESOLUCAO-CFM-2469-2026-ALTERA-RES-2171-2017-REVISAO-DE-OBITO.md` | Transcrita em 06/12/2026, na revisão semanal (em vigor desde 30/11/2026) |
| R7-04 | Lei nº 14.758/2023 — Política Nacional de Prevenção e Controle do Câncer | 1 | B10, A1 | B10 sem norma como tema principal | `01-legislacao-federal/LEI-FEDERAL-14758-2023-POLITICA-NACIONAL-DE-PREVENCAO-E-CONTROLE-DO-CANCER.md` | Aprovada (AUTONOMIA.md) |
| R7-05 | Lei nº 14.572/2023 — Política Nacional de Saúde Bucal | 1 | B11, A1 | Camada 1 de B11 vazia | `01-legislacao-federal/LEI-FEDERAL-14572-2023-POLITICA-NACIONAL-DE-SAUDE-BUCAL.md` | Aprovada (AUTONOMIA.md) |
| R7-06 | RDC ANVISA nº 1.002/2025 — boas práticas dos serviços odontológicos | 4 | B11, E5 | Camada 4 de B11 vazia; prazo de adequação vence por volta de 11/12/2026 | `04-resolucoes-anvisa/RDC-ANVISA-1002-2025-SERVICOS-ODONTOLOGICOS.md` | Transcrita em 06/12/2026, na revisão semanal (AnvisaLegis, "Vigente") |
| R7-07 | RDC ANVISA nº 978/2025 — serviços de exames de análises clínicas, e RDC nº 1.043/2026, que a altera | 4 | B14, E5 | B14 sem norma como tema principal | `04-resolucoes-anvisa/RDC-ANVISA-978-2025-ANALISES-CLINICAS.md` e `RDC-ANVISA-1043-2026-ALTERA-RDC-978-2025.md` | Aprovada (AUTONOMIA.md) |
| R7-08 | RDC ANVISA nº 503/2021 — terapia nutricional enteral | 4 | E6, E5 | Camada 4 de E6 vazia | `04-resolucoes-anvisa/RDC-ANVISA-503-2021-TERAPIA-NUTRICIONAL-ENTERAL.md` | Aprovada (AUTONOMIA.md) |
| R7-09 | Resoluções CFM nº 1.805/2006 (terminalidade) e nº 1.995/2012 (diretivas antecipadas de vontade) | 4 | B8, D4 | Camada 4 de B8 vazia; citadas por protocolos da Onda 6 | `03-resolucoes-cfm/RESOLUCAO-CFM-1805-2006-TERMINALIDADE.md` e `RESOLUCAO-CFM-1995-2012-DIRETIVAS-ANTECIPADAS-DE-VONTADE.md` | Transcritas em 06/12/2026, na revisão semanal |
| R7-10 | ~~RDC ANVISA nº 11/2006~~ RDC ANVISA nº 917/2024 — serviços de atenção domiciliar | 4 | B9, E5 | Camada 4 de B9 vazia | `04-resolucoes-anvisa/RDC-ANVISA-917-2024-ATENCAO-DOMICILIAR.md` | Transcrita em 06/12/2026, na revisão semanal. A conferência na AnvisaLegis mostrou a RDC nº 11/2006 revogada pela RDC nº 917/2024 (art. 46); entrou a vigente (critério 4) |

| R7-11 | IMDRF/AIML WG/N88 FINAL:2025 — Good Machine Learning Practice for Medical Device Development: Guiding Principles (par EN/PT) | 5 | F4 | Completa a série IMDRF do acervo | `05-referencias-internacionais/IMDRF-AIML-GMLP-2025-EN.md` e `-PT.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M1); depende do PDF na `00-entrada` (o portal do IMDRF recusa download automático; ação ONDA7-PDFS na caixa) |
| R7-12 | Portaria GM/MS nº 12.504/2026 — agendas regulatória e de avaliação de resultado do Ministério da Saúde | 2 | A1 | Orienta a vigilância temática | `03-portarias-ministeriais/PORTARIA-GMMS-12504-2026-AGENDA-REGULATORIA.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M2); conferir antes se a PRC compilada já traz |
| R7-13 | Portaria GM/MS nº 12.084/2026 — Coordenação Nacional dos Hospitais de Ensino | 2 | D3, B1 | D3 tem só três documentos | `03-portarias-ministeriais/PORTARIA-GMMS-12084-2026-HOSPITAIS-DE-ENSINO.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M3) |
| R7-14 | Resolução Cofen nº 766/2024 — enfermagem na atenção domiciliar | 4 | B9, D4 | Segunda norma de camada 4 de B9 | `06-resolucoes-conselhos-profissionais/RESOLUCAO-COFEN-766-2024-ATENCAO-DOMICILIAR.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M4) |
| R7-15 | Lei nº 13.257/2016 — Marco Legal da Primeira Infância (lei inteira, texto compilado do Planalto) | 1 | B12 | B12 sem norma como tema principal | `01-legislacao-federal/LEI-FEDERAL-13257-2016-MARCO-LEGAL-DA-PRIMEIRA-INFANCIA.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M5); o Planalto não abre da nuvem pelo shell |
| R7-16 | Lei nº 13.146/2015 — Lei Brasileira de Inclusão (lei inteira, texto compilado do Planalto) | 1 | B13, A7 | Camada 1 de B13 vazia | `01-legislacao-federal/LEI-FEDERAL-13146-2015-LEI-BRASILEIRA-DE-INCLUSAO.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M6); idem |
| R7-17 | Resolução CFM nº 2.462/2026 — atraso de pagamento por intermediadoras de serviços médicos | 4 | A6, D4 | Item médio do 1º ciclo | `03-resolucoes-cfm/RESOLUCAO-CFM-2462-2026-ATRASO-DE-PAGAMENTO-INTERMEDIADORAS.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M7); o PDF do CFM abre da nuvem |
| R7-18 | Resolução CFM nº 2.460/2026 — vantagem econômica na contratação de médicos | 4 | A6, D4 | Item médio do 1º ciclo | `03-resolucoes-cfm/RESOLUCAO-CFM-2460-2026-VANTAGEM-ECONOMICA-CONTRATACAO.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M7); o PDF do CFM abre da nuvem |
| R7-19 | Portaria SES-DF nº 182/2026 — Comitê Distrital de Controle da Tuberculose | 3 | B5, B26 | Item médio do 1º ciclo | `02-legislacao-distrital/PORTARIA-SESDF-182-2026-COMITE-DISTRITAL-TUBERCULOSE.md` | Aprovada pelo Victor em 04/12/2026 (BT2612-M7); depende do Diário Oficial do DF (computador do Victor, P-24) |

Achados do ciclo para a revisão: a PRC 2 do acervo já traz o Anexo XLV (Portaria 11.527/2026, R5-02), mas não o XLVI (R5-01) nem a Portaria GM/MS nº 12.555/2026 (Política Nacional de Atenção à Saúde dos Povos Indígenas, DOU 26/11/2026); detalhes no relatório. Na revisão semanal de 06/12/2026 a PRC 2 foi conferida no Saúde Legis (aberto no navegador do computador do Victor): o próprio Saúde Legis ainda não incorporou as duas portarias; o acervo está igual à página (versão 1.2). R7-11 a R7-19: itens de prioridade média aprovados pelo Victor em 04/12/2026 ("Os itens de prioridade média devem entrar"), incluídos em 06/12/2026.

## Trilhas permanentes

As ondas trazem normas novas. As trilhas cuidam do que já está no acervo e do que muda fora dele; não terminam, rodam em ciclos.

### Trilha M — Revisão e vigilância

Garante que cada documento continue fiel à fonte, transcrito pelo padrão atual da skill e com a vigência conferida, e que normas novas de cada tema sejam encontradas. Roda em lotes pequenos, em tarefa agendada fora do horário de uso, sempre num ramo próprio: a tarefa propõe, o Victor aprova pelo PR. Nada vai direto para o `main`.

| ID | Entrega | Situação |
|---|---|---|
| M-01 | Controle de revisão: `REVISAO-CONTROLE.md` com uma linha por documento (versão da skill usada, data da última revisão, PDF-fonte guardado e seu SHA-256, data da última conferência de vigência, próxima revisão) e os campos `skill_versao` e `vigencia_conferida_em` no front matter | Concluído em 29/11/2026: `REVISAO-CONTROLE.md`; SHA-256 calculado para os PDFs de 94 documentos guardados na `00-entrada` (166 linhas ao fim do dia) (72 documentos têm o PDF em outra pasta do Drive ou sem PDF guardado, pendência P-17). Os campos de front matter ficaram para quando a revisão for agendada (M-05) |
| M-02 | Revisão de conformidade: refazer a conferência palavra a palavra e os pontos da skill atual, começando pelos documentos transcritos antes da v1.4 (sem conferência) e pelos sem PDF-fonte guardado (ex.: PAS 2026). Saída: relatório do lote e correções em versão nova de cada arquivo | Piloto na PAS 2026 concluído em 29/11/2026 (v2.0). Primeiro ciclo completo nas pastas 01 a 05 em 29/11/2026: 6 leis federais, 3 resoluções CFM, 6 portarias ministeriais, a Resolução de Consolidação CIT 1/2021 e a Lei distrital 7.215/2023 refeitas; front matter dos 4 documentos IMDRF corrigido (ver backlog v1.37.0 e v1.38.0). 1ª revisão semanal (29/11/2026, `revisoes/REVISAO-2026-11-29.md`): RDC ANVISA 657/2022 refeita da AnvisaLegis (v2.0; a versão anterior tinha perdido o fim do inciso IV do art. 2º); pares OECD 2025 e OPAS 2021 conferidos palavra a palavra, sem perda de conteúdo (v1.1). Próximos da fila: pares IMDRF N10 e N12 (anteriores à v1.0, com títulos colados ao texto e Sumário sem tabela) e EU AI Act (sem PDF-fonte). 2ª revisão semanal (06/12/2026, `revisoes/REVISAO-2026-12-06.md`): oito resoluções do CFM de 08/11/2026 conferidas de novo palavra a palavra contra o PDF atual do CFM (sete com zero diferença; o Código de Ética tem no CFM outra edição, compilada) e a PRC 2 (versão 1.2) |
| M-03 | Vigilância de vigência: conferir na fonte compilada (Planalto, AnvisaLegis para atos da ANVISA, Saúde Legis, ficha do DFLegis) se cada norma foi alterada ou revogada desde a última conferência; as consolidações do Ministério da Saúde com mais frequência | Primeiro ciclo nas RDCs em 29/11/2026: todas as 14 RDCs do acervo conferidas na AnvisaLegis (situação e publicação); RDC 7/2010, 50/2002 e 36/2013 refeitas do texto compilado; RDC 657/2022 com retificação do art. 22 registrada. Leis e decretos federais conferidos no Planalto no mesmo dia: os 13 do acervo transcritos em 29/11 já estavam em dia; os 6 mais antigos foram refeitos (LGPD e Marco Civil não marcavam o texto riscado; Lei 13.989/2020 está revogada e a versão antiga tinha metade das palavras). Segundo lote no mesmo dia: portarias ministeriais e resoluções CIT no Saúde Legis (Portarias de Consolidação GM/MS 1/2017 e SAES/MS 1/2022 trocadas pelo texto compilado; Resolução de Consolidação CIT 1/2021 com quatro atos alteradores, todos transcritos; a CIT 5/2026 em 29/11/2026, pelo texto do Conass Informa); leis e decretos distritais na ficha do DFLegis (as alterações anotadas coincidem com as transcrições do SINJ-DF); IMDRF N10 e N12 seguem publicados. Em 06/12/2026 (revisão semanal): as 20 resoluções do CFM do acervo e as quatro novas conferidas na busca de normas do portal do CFM, que abre da nuvem e informa a situação ("Em vigor", "Revogada", "Suspensa"); cinco que estavam `nao-verificada` passaram a `vigente`; a Res. 2.382/2024 está "Suspensa" (item SUSPENSA-CFM); RDC nº 11/2006 achada revogada pela RDC nº 917/2024 antes de transcrever; PRC 2 igual ao Saúde Legis |
| M-04 | Vigilância temática: buscar atos novos por tema da taxonomia (DOU, DODF, portais da SES-DF, CFM e ANVISA) e propor entradas nas ondas | 1º ciclo manual em 29/11/2026 (`revisoes/BUSCA-TEMATICA-2026-11-29.md`): 8 candidatos de prioridade alta, 6 de média e 4 itens a monitorar. Daí em diante, tarefa agendada mensal (dia 1, 21h37, nuvem). 2º ciclo em 01/12/2026 (`revisoes/BUSCA-TEMATICA-2026-12-01.md`), o primeiro sob a `AUTONOMIA.md`: 9 candidatos de prioridade alta incluídos na Onda 7 (R7-01 a R7-10), 7 de média na caixa de decisões, 8 itens a monitorar, nenhum tema novo |
| M-05 | Agendamento: tarefa recorrente com lote pequeno por execução (5 a 10 documentos ou uma pasta), em horário noturno; relatório em `revisoes/REVISAO-AAAA-MM-DD.md` e PR para aprovação | Agendada em 29/11/2026 (opção C da P-09, aprovada pelo Victor): revisão semanal aos domingos, 22h47, lote de 5 a 10 documentos, relatório em `revisoes/` e PR; usa o computador do Victor para downloads |
| M-06 | Revisão de classificação: a cada nova versão da taxonomia, revisar os temas dos documentos afetados (regra 9 de `TAXONOMIA.md`) e registrar o resultado no histórico da taxonomia, mesmo sem mudança | Regra criada em 29/11/2026 a pedido do Victor. Primeira execução em 29/11/2026, com a v1.1: 18 documentos reclassificados, registro no histórico de `TAXONOMIA.md` |

Limites técnicos conhecidos: o SINJ-DF não abre por automação (certificado), e as normas que dependem dele geram aviso para o Victor salvar pelo iPhone; a tarefa que lê os PDFs da `00-entrada` precisa do computador ligado, e a que só consulta portais públicos roda na nuvem; o horário da tarefa evita o período de maior uso.

### Trilha I — Imagens dos documentos

Mapas, gráficos, fluxogramas e tabelas em imagem estão em quase todos os documentos. Hoje viram marcador com descrição, ou leitura visual quando têm dados. A trilha guarda a própria imagem junto da transcrição, para consulta na ferramenta da biblioteca.

| ID | Entrega | Situação |
|---|---|---|
| I-01 | Padrão de guarda: imagem embutida extraída na resolução original, gráfico vetorial recortado em 200 dpi, imagem de fonte HTML baixada do mesmo endereço, em `assets/<id_documento>/`, ligada ao marcador. Critério (opção 2, aprovado pelo Victor em 29/11/2026): guardar gráficos, mapas, fluxogramas, diagramas, quadros, formulários, telas e figuras com texto; deixar de fora fotos e ilustrações sem dado; texto da figura transcrito abaixo da imagem | Aprovado em 29/11/2026; regra proposta para a skill v1.12 |
| I-02 | Piloto: Plano de Ação Regional da RUE (2018, 9 figuras e 4 gráficos), depois o Relatório de Gestão do IgesDF (2º quadrimestre de 2025, 232 páginas, novo no acervo) | RUE concluído em 29/11/2026 (13 imagens, 0,7 MB, transcrição v1.1); PAS 2026 com as Figuras 1 a 3 (0,4 MB); Relatório de Gestão do IgesDF transcrito em 29/11/2026 com 205 recortes de gráfico e 151 imagens (9,2 MB) |
| I-03 | Avaliação do piloto e aplicação retroativa | Concluída em 29/11/2026: opção 2 aprovada; 120 fotos retiradas do Relatório do IgesDF (3,4 MB); 18 imagens das Portarias de Consolidação 2 a 5 guardadas, 8 com texto transcrito; texto da Figura 1 da PAS 2026 transcrito |
| I-04 | Leitura visual pendente do texto de figuras guardadas: 10 formulários e quadros extensos das Portarias de Consolidação 2 a 5 (entre eles os Calendários Nacionais de Vacinação do Anexo LVIII e LIX da PRC 5) e o texto das demais figuras do piloto (RUE, PAS, IgesDF) | Lote da Trilha I, sem prazo |

### Trilha A — Metadados analíticos

Prepara o acervo para as análises avançadas da ferramenta Biblioteca (coerência normativa, vazios normativos e evolução de um assunto, descritivo da P-20). Cada documento declara no front matter esfera, espécie, natureza, vigência, relações com outros atos, publicação oficial e acesso (skill v1.13, aprovada pelo Victor em 30/11/2026).

| ID | Entrega | Situação |
|---|---|---|
| A-01 | Preencher os campos analíticos nos 175 documentos, em lotes da revisão semanal: primeiro os campos de classificação (esfera, espécie, natureza, publicação, acesso), depois vigência e relações conferidas na fonte | Concluída em 02/12/2026: fase 1 (classificação, v1.57.0) e fase 2 (vigência transposta do registro de conferência e relações expressas, v1.59.0). Seguem nas revisões semanais: nova conferência dos 19 documentos `nao-verificada` e as datas de início e fim |
| A-02 | Certificado de cobertura do primeiro recorte, ligado à CICS: normas vigentes sobre regulação do acesso e urgência e emergência (federais e distritais). O certificado registra fontes consultadas, termos de busca, data e resultado; só depois dele uma ausência pode ser afirmada nesse recorte | Aprovado em 30/11/2026; depende de A-01 no recorte |
| A-03 | Checagem automática dos campos analíticos antes de mesclar (valores controlados; `alvo` das relações aponta para `id_documento` existente) | Proposta em PR separado para o Victor aprovar: muda a `AUTONOMIA.md`, que só ele altera |

---

## Pendências abertas

Lista única do que ficou aberto, de qualquer onda ou trilha. Cada item sai daqui quando for resolvido, com registro no `backlog-versoes.md`.

| ID | Pendência | Depende de | Origem |
|---|---|---|---|
| P-05 | Texto da decisão do Processo nº 1017752-74.2026.4.01.3400 (suspensão de itens da Res. CFM 2.448/2025); possível transcrição do despacho do CFM | Consulta restrita às partes; sem ação possível por ora | v1.36.0 |
| P-11 | Fila E2: Deliberação CGSES 33/2014, fluxo, E2-03, E2-04, E2-16, E2-12 (contrato) e E2-17 (protocolo) | Fontes indicadas pelo Victor | v1.21.0; Fase 9 do WORKFLOW |
| P-12 | Plano de Ação Regional da RUE 2023–2026, citado no PDS 2024-2027: não está publicado nos portais da SES-DF (busca de 29/11/2026). O endereço exato do PAR 2018 foi achado e registrado | Victor pedir o arquivo à área da RUE ou ao Grupo Condutor Distrital | v1.25.0 |
| P-13 | Portarias SES-DF 269/2024, 365/2024, 47/2014, 773/2018 e 132/2020: edições do Diário Oficial do DF baixadas em 29/11/2026 (download aprovado pelo Victor; DODF nº 107/2024 p. 7, nº 157/2024 p. 6, nº 53/2014 Seção I, nº 149/2018 p. 12 e nº 40/2020 p. 3), guardadas na `00-entrada`. Transcrição na Onda 5 (§DODF da skill) | Claude | v1.22.0 |
| P-15 | Abas do painel do guia (a linha desatualizada da Fase 3 do `WORKFLOW-ESPECIFICACAO.md` foi corrigida em 29/11/2026) | Victor dizer quais abas e de qual painel | sessões anteriores |
| P-17 | SHA-256 dos PDFs-fonte guardados fora da `00-entrada`: 63 de 71 calculados em 29/11/2026, depois de conectada a pasta da base normativa (10 PDFs que estavam em outras pastas do Drive foram copiados para a `00-entrada`). Faltam 8: IN SES-DF 01/2023 e Portaria SES-DF 513/2022 (refeitas pelo Diário Oficial do DF, R5-18 e R5-19), Portaria SES-DF 55/2024, Portaria SAES/MS 2.326/2024, EU AI Act (EN/PT) e as duas versões do PDS (comparativo e revisão 2), cujo PDF não foi achado no Drive | Revisão semanal | v1.40.0 |
| P-24 | A tarefa agendada da revisão semanal roda sem o computador do Victor (nenhuma pasta ligada; o pedido de acesso foi recusado pela política da tarefa). Sem ele, o DODF, o Saúde Legis e o Planalto não abrem: ficaram sem fazer, em 29/11/2026, as R5-18 e R5-19 (DODF nº 243/2023 e nº 145/2022) e a nova conferência da PRC 2 | Victor ligar o computador e a pasta da base normativa à tarefa agendada, ou salvar as duas edições do DODF na `00-entrada`. Em 06/12/2026 a tarefa alcançou o computador (Mac ligado, app aberto) mas sem pasta conectada; o navegador do app abriu o Saúde Legis e permitiu conferir a PRC 2 (leitura, sem gravar arquivo) | Revisão semanal de 29/11/2026 |
| ~~P-25~~ | **Resolvida em 01/12/2026: pasta `00-entrada` ligada; o computador baixa do site.** Canal de download do site da SES-DF: o site derruba conexões vindas da nuvem e o navegador interno não grava arquivos. Para a tarefa da Onda 6 baixar os PDFs sozinha, falta uma pasta do computador do Victor ligada à conversa ou à tarefa (de preferência a `00-entrada` sincronizada pelo Google Drive para computador) | Victor ligar a pasta no app Claude do computador | R6-01, 01/12/2026 |
| P-26 | Biblioteca SES-DF, pedidos do Victor de 04/12/2026: (1) campo **Relatórios** no menu, com o relatório das normas que entram no acervo em ordem cronológica (quando e por qual lote, também em gráfico) e o relatório dos documentos que pedem ação (exauridos, não verificados e vigentes com o vencimento anotado), para levar as observações a processos no SEI e provocar as áreas técnicas a revisar, complementar ou revogar; (2) explicação curta dos conceitos de classificação ao alcance do leitor (botão ou marcador de ajuda), tirada de `CONCEITOS.md`; (3) declarar `color-scheme` por tema na página leve, para os controles nativos acompanharem o tema escuro (item PUB-LEVE-2612-04, caminho b) | Sessão com acesso ao repositório `victorarimatea/biblioteca` (gerador e página) | v1.68.0; caixa de decisões, VIG-ONDA6-L2 e PUB-LEVE-2612-04 |
| P-19 | Série histórica dos Relatórios Anuais de Gestão da SES-DF (RAG 2024 em diante, depois os anteriores), para análise panorâmica ao longo dos anos | Sem prioridade agora (decisão do Victor, 29/11/2026) | v1.40.0 |
| P-20 | Ferramenta de consulta e análise da biblioteca técnica e normativa (repositório `victorarimatea/biblioteca`): leitura, destaques e anotações, navegação por temas e normas correlatas, planejamento da complementação do acervo | Plano da primeira versão. Decidido em 29/11/2026: taxonomia v1.1 como eixo de navegação; anotações feitas no celular e no computador, o que exige sincronização entre os dois. Anotações (opção A, aprovada pelo Victor em 29/11/2026): banco de dados da própria página no Claude, sincronizado entre aparelhos e consultável pelo Claude, com tarefa agendada que exporta as anotações para o repositório `biblioteca` (cópia de segurança versionada), criada junto com a primeira versão. Descritivo em elaboração com o Victor desde 29/11/2026 (página "Biblioteca SES-DF — Descritivo da ferramenta"): Fase 1 concluída em 30/11/2026 (finalidade principal: responder perguntas técnicas; jornadas J1 a J3 mais frequentes; leitores convidados só para leitura; análises avançadas J8 a J11 para estudo pessoal, que podem virar peça institucional depois de maduras) | v1.0 do roadmap |

---

## Autonomia e caixa de decisões

Desde 29/11/2026 vale `AUTONOMIA.md`: o Claude publica sozinho as entregas de rotina (transcrições conferidas, vigência, metadados, candidatos de prioridade alta), e o que depende do Victor vai para a página "Decisões da biblioteca" (https://claude.ai/artifact/8zctzbWyh2TBCQ5GM5YdhZ). Decisão não reservada sem resposta em 7 dias segue a recomendação. As pendências abaixo que dependem do Victor estão espelhadas lá.

---

## Manutenção

- Ao transcrever um item, atualizar a situação aqui, o `INDICE.md` e o `backlog-versoes.md`.
- Toda pendência nova entra em "Pendências abertas" com o próximo ID P-NN; IDs não são reaproveitados.
- Item novo recebe o próximo ID da onda em que entra; IDs não são reaproveitados.
- As trilhas M e I não têm fim; cada ciclo registra o que fez no `backlog-versoes.md`.
- A fila E2 continua controlada na Fase 9 do `WORKFLOW-ESPECIFICACAO.md`; este roadmap só a referencia.
