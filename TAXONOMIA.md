# Taxonomia de Gestão em Saúde — governanca-ses-df

**Versão:** v1.0 — 2026-11-29 (aprovada por victorarimatea)
**Arquivo de dados:** `taxonomia-temas.yml`
**Mantenedor:** victorarimatea

---

## Temas e distribuição do acervo

6 eixos e 27 temas. Contagem em 29/11/2026 sobre os 168 arquivos do acervo (pares EN/PT e as duas redações da Portaria SAS/MS 118/2014 contam separados).

| Código | Tema | Slug | O que reúne | Tema principal | Total |
|---|---|---|---|---|---|
| A1 | Organização do SUS | `organizacao-do-sus` | Regras gerais do SUS, articulação interfederativa e normas consolidadas | 15 | 16 |
| A2 | Estrutura da SES-DF | `estrutura-da-ses-df` | Regimento, colegiados, redes e órgãos instituídos na SES-DF | 5 | 12 |
| A3 | Planejamento em saúde | `planejamento-em-saude` | PDS, PAS e demais instrumentos de planejamento e seus colegiados | 8 | 16 |
| A4 | Financiamento e descentralização | `financiamento-e-descentralizacao` | Repasse e execução descentralizada de recursos, incentivos financeiros e tabela SUS | 4 | 11 |
| A5 | Carteira de serviços | `carteira-de-servicos` | RENASES e definição das ações e serviços ofertados | 3 | 4 |
| A6 | Contratualização e parcerias | `contratualizacao-e-parcerias` | Contratos de gestão, convênios e parceiros que executam serviços | 7 | 8 |
| B1 | Atenção hospitalar | `atencao-hospitalar` | Organização dos hospitais, da atenção especializada e da alta | 15 | 26 |
| B2 | Urgência e emergência | `urgencia-e-emergencia` | Portas de urgência, componente hospitalar da RUE e funcionamento dos prontos-socorros | 8 | 11 |
| B3 | Saúde mental | `saude-mental` | Fluxos e serviços da atenção psicossocial | 5 | 7 |
| B4 | Assistência farmacêutica | `assistencia-farmaceutica` | Fornecimento, dispensação e controle de medicamentos | 2 | 4 |
| B5 | Vigilância em saúde | `vigilancia-em-saude` | Notificação compulsória e vigilância epidemiológica e sanitária | 4 | 6 |
| C1 | Regulação do acesso | `regulacao-do-acesso` | Política e operação da regulação de consultas, exames e leitos | 4 | 14 |
| C2 | Classificação de risco | `classificacao-de-risco` | Acolhimento e classificação de risco nas portas de entrada | 2 | 2 |
| C3 | Transferências e capacidade | `transferencias-e-capacidade` | Transferências inter-hospitalares, giro de leitos, escalonamento operacional e centros de comando | 16 | 22 |
| D1 | Jornada e escalas | `jornada-e-escalas` | Horários, escalas de serviço, frequência e dimensionamento de equipes | 3 | 7 |
| D2 | Remuneração e incentivos | `remuneracao-e-incentivos` | TPD e demais formas de remuneração vinculadas à assistência | 3 | 4 |
| D3 | Ensino em serviço | `ensino-em-servico` | Estágios, práticas curriculares e residências na rede | 3 | 3 |
| D4 | Ética e exercício profissional | `etica-e-exercicio-profissional` | Deveres profissionais, código de ética e limites da atuação | 9 | 11 |
| E1 | Prontuário | `prontuario` | Conteúdo, guarda, digitalização e revisão do prontuário | 4 | 4 |
| E2 | Documentos médicos | `documentos-medicos` | Atestados, declarações de óbito e demais documentos emitidos pelo médico | 5 | 5 |
| E3 | Prescrição e receituário | `prescricao-e-receituario` | Regras de prescrição, receitas de controle especial e receituário eletrônico | 3 | 4 |
| E4 | Segurança do paciente | `seguranca-do-paciente` | Núcleos de segurança do paciente, notificação de eventos e qualidade | 3 | 4 |
| F1 | Telessaúde | `telessaude` | Telemedicina, teleconsulta e procedimentos de telessaúde | 9 | 10 |
| F2 | Estratégia de saúde digital | `estrategia-de-saude-digital` | Estratégias, programas e índices de maturidade em saúde digital | 6 | 6 |
| F3 | Proteção de dados e acesso à informação | `protecao-de-dados-e-acesso-a-informacao` | LGPD, ANPD, governança de dados de saúde e transparência | 8 | 12 |
| F4 | IA e software médico | `ia-e-software-medico` | Inteligência artificial e software como dispositivo médico | 8 | 8 |
| F5 | Cadastros e sistemas de informação | `cadastros-e-sistemas-de-informacao` | CNES, cadastros nacionais e sistemas de informação da rede | 6 | 8 |

## Regras de classificação

1. Cada documento tem no front matter o campo `temas`, com os slugs; o primeiro é o tema principal, seguido de até três outros.
2. O tema vem do objeto da norma (ementa e artigos), não das normas que ela cita.
3. A norma que altera, revoga ou regulamenta outra recebe o tema principal da norma-alvo; quando altera só uma parte da norma-alvo, recebe o tema dessa parte (ex.: Lei 14.510/2022, que acrescenta a telessaúde à Lei 8.080/1990).
4. Pares EN/PT e redações da mesma norma recebem os mesmos temas.
5. O front matter guarda o slug; o código (A1 a F5) só ordena a exibição e pode mudar.

## Regras de evolução

6. A taxonomia é sustentada pelo próprio acervo: um tema só é criado quando há documentos do acervo que o justifiquem.
7. Toda entrada nova é classificada na transcrição. Se nenhum tema couber bem, o documento recebe o tema mais próximo e é registrada uma proposta nesta página, com nome, descrição e documentos que a sustentam.
8. Um tema novo ou alterado entra primeiro na taxonomia, com nova versão aprovada, e só depois nos documentos.
9. Cada nova versão abre uma revisão da classificação dos documentos afetados: os que sustentam o tema novo e os dos temas cujo escopo mudou. A revisão fica registrada no histórico, inclusive quando não muda nenhum documento.
10. Numeração: a segunda parte sobe com inclusão de tema ou ajuste de descrição (1.0 → 1.1); a primeira sobe quando um tema é dividido, fundido, renomeado ou removido (1.x → 2.0), e aí a revisão cobre todos os documentos do tema.

## Propostas para a versão 1.1

Surgidas na classificação dos documentos que entraram depois do esboço v0.1 (Ondas 1 a 4 e transcrições avulsas). Aguardam aprovação; enquanto isso, os documentos estão no tema mais próximo da v1.0.

| Código proposto | Tema | Slug | O que reúne | Documentos que o sustentam |
|---|---|---|---|---|
| A7 | Direitos dos usuários e equidade | `direitos-dos-usuarios-e-equidade` | Direitos e deveres dos usuários, ouvidoria, populações em situação de vulnerabilidade e decisões de direitos humanos aplicadas ao SUS | 4 |
| B6 | Atenção materna e infantil | `atencao-materna-e-infantil` | Parto e nascimento, atenção obstétrica e neonatal e bancos de leite humano | 3 |
| E5 | Funcionamento e infraestrutura de serviços | `funcionamento-e-infraestrutura-de-servicos` | Requisitos sanitários de funcionamento, boas práticas e projetos físicos de estabelecimentos e unidades de saúde | 10 |

- **A7:**
  - `LEI-FEDERAL-13460-2017-DIREITOS-DO-USUARIO-DE-SERVICOS-PUBLICOS`
  - `LEI-DISTRITAL-7923-2026-POPULACAO-EM-SITUACAO-DE-RUA`
  - `DECRETO-DISTRITAL-49089-2026-REGULAMENTA-LEI-7923-2026`
  - `RESOLUCAO-CIT-3-2025-DECISOES-DE-DIREITOS-HUMANOS-NO-SUS`
- **B6:**
  - `PORTARIA-SESDF-1321-2018-VINCULACAO-PARTO-E-NASCIMENTO`
  - `RDC-ANVISA-920-2024-ATENCAO-OBSTETRICA-E-NEONATAL`
  - `RDC-ANVISA-918-2024-BANCOS-DE-LEITE-HUMANO`
- **E5:**
  - `RDC-ANVISA-50-2002-INFRAESTRUTURA-FISICA-DE-EAS`
  - `RDC-ANVISA-307-2002-ALTERA-RDC-50-2002`
  - `RDC-ANVISA-51-2011-ANALISE-DE-PROJETOS-FISICOS`
  - `RDC-ANVISA-63-2011-BOAS-PRATICAS-DE-FUNCIONAMENTO`
  - `RDC-ANVISA-7-2010-UNIDADES-DE-TERAPIA-INTENSIVA`
  - `RDC-ANVISA-26-2012-ALTERA-RDC-7-2010-UTI`
  - `RDC-ANVISA-137-2017-ALTERA-ART-13-RDC-7-2010`
  - `RDC-ANVISA-38-2008-MEDICINA-NUCLEAR-IN-VIVO`
  - `RDC-ANVISA-920-2024-ATENCAO-OBSTETRICA-E-NEONATAL`
  - `RDC-ANVISA-918-2024-BANCOS-DE-LEITE-HUMANO`

Ajustes de descrição propostos junto (sem mudar o tema):

| Tema | Acréscimo |
|---|---|
| A1 Organização do SUS | participação social (Lei 8.142/1990, Lei distrital 4.604/2011) |
| A3 Planejamento em saúde | PPA (Lei distrital 7.378/2023 e revisões) |
| A6 Contratualização e parcerias | licitações e contratos (Lei 14.133/2021) |
| B2 Urgência e emergência | atendimento pré-hospitalar e unidades de pronto atendimento (Res. CFM 2.110/2014 e 2.079/2014) |
| D1 Jornada e escalas | regime jurídico dos servidores (LC distrital 840/2011) |
| D4 Ética e exercício profissional | conselhos profissionais e exercício de outras profissões (Leis 3.268/1957 e 7.498/1986, Res. Cofen 564/2017) |
| E2 Documentos médicos | assinaturas eletrônicas (Lei 14.063/2020) |
| E4 Segurança do paciente | boas práticas de funcionamento (RDC 63/2011), caso E5 não seja aprovado |

Lacuna sem proposta: atenção primária. Nenhum documento do acervo tem a atenção primária como objeto principal (ela aparece na Portaria de Consolidação 2/2017 e no Programa 6202 do PPA); o tema fica para quando entrar a primeira norma própria (ex.: Política Nacional de Atenção Básica).

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 2026-11-28 | Esboço com 6 eixos e 27 temas, a partir das 80 obras então no acervo |
| v1.0 | 2026-11-29 | Esboço aprovado sem correções por victorarimatea; regras de evolução (6 a 10) incluídas a partir da observação dele de que a taxonomia deve continuar aberta a revisões a cada entrada; campo `temas` gravado nos 168 arquivos do acervo |
