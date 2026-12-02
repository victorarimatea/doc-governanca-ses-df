# Proposta de taxonomia 2.0 — subtemas

**Versão da proposta:** 0.1 — 2026-12-01
**Situação:** aguardando aprovação do Victor (pendência B027 do painel da Biblioteca). No GitHub, a aprovação é a mesclagem do PR que traz este arquivo.
**Base:** taxonomia v1.2 (6 eixos, 40 temas, 225 documentos em 01/12/2026); decisão D027 do painel da Biblioteca (temas aninhados).

---

## 1. O que muda

A taxonomia ganha um terceiro nível, opcional: **eixo → tema → subtema**. O subtema existe só dentro de um tema e só onde o acervo já tem documentos que o justifiquem.

Nesta versão, três temas recebem subtemas: **C1 Regulação do acesso** (53 documentos), **B2 Urgência e emergência** (24) e **C3 Transferências e capacidade** (25). Os outros 37 temas continuam como estão.

## 2. Regras novas (entram em TAXONOMIA.md com a aprovação)

11. Um tema só recebe subtemas quando tem **20 documentos ou mais**, dos quais **10 ou mais como tema principal**. Cada subtema nasce com pelo menos **3 documentos**.
12. Quando uma norma do acervo define a estrutura do próprio tema (componentes de uma rede, dimensões de uma política), os subtemas seguem essa estrutura e usam os nomes dela. A norma fica registrada no campo `base` do subtema.
13. O subtema não substitui os temas transversais. Financiamento, força de trabalho, regulação ou vigilância de um assunto continuam indicados pelo 2º ao 4º tema do documento. Exemplo: o financiamento do SAMU é um documento com os temas `urgencia-e-emergencia` e `financiamento-e-descentralizacao` e o subtema `samu-192`. Na página do tema, "Urgência e emergência → SAMU 192", filtrada por Financiamento, mostra esse documento.
14. O campo `subtemas` do documento é opcional e pode ter mais de um slug. Cada subtema tem de pertencer a um dos temas listados em `temas`. O documento de um tema com subtemas que não se encaixa em nenhum aparece em "Outros documentos do tema".
15. Criar, dividir, fundir ou renomear subtema segue as regras 6 a 9 (justificativa pelo acervo, aprovação, revisão da classificação). Numeração: a introdução do nível de subtema leva à **v2.0**; depois, subtema novo ou alterado sobe a segunda parte (2.0 → 2.1).

**Formato no documento:**

```yaml
temas: [urgencia-e-emergencia, financiamento-e-descentralizacao]
subtemas: [samu-192]
```

**Formato em `taxonomia-temas.yml`:** lista `subtemas` dentro do tema, com `codigo` (ex.: B2.2), `slug`, `nome`, `descricao` e, quando houver, `base`.

## 3. Subtemas propostos

As contagens são estimativas pelo título e pela ementa. A classificação definitiva vem na revisão aberta pela aprovação (regra 9).

### C1 Regulação do acesso

Base: Portaria GM/MS nº 9.262/2025 (Política Nacional de Regulação em Saúde, PNR-SUS). O art. 9º, V, organiza os fluxos de acesso "especialmente para a atenção ambulatorial, pré-hospitalar e hospitalar, tanto eletivos quanto de urgência", e o art. 10 distingue eventos agudos de condições crônicas.

| Código | Subtema | O que abrange | Documentos (estimativa) |
|---|---|---|---|
| C1.1 | Política e organização da regulação | Políticas nacional e distrital de regulação, complexos e centrais de regulação, qualificação do processo regulatório | 3: PNR-SUS (Portaria GM/MS 9.262/2025), Política Distrital de Regulação (Portaria SES-DF 1.388/2018), Deliberação CGSES 33/2021 |
| C1.2 | Acesso ambulatorial eletivo | Protocolos de acesso a consultas, exames e terapias ambulatoriais eletivos | cerca de 18: oftalmologia, urologia, coloproctologia, otorrinolaringologia, PET/CT, cintilografia, colonoscopia, olfatometria, vídeo-EEG, fisioterapia, pé diabético, cuidados paliativos oncológicos, acupuntura, crianças e adolescentes, infecções congênitas |
| C1.3 | Acesso cirúrgico eletivo | Protocolos de acesso a cirurgias eletivas | cerca de 16: catarata, glaucoma, retina, pterígio, plástica ocular, urologia, bariátrica, metabólica, cabeça e pescoço (2), torácica, coloproctologia, coluna, cirurgia geral, oncológica pós-neoadjuvância, acesso vascular para hemodiálise |
| C1.4 | Acesso em urgência e internação | Regulação de eventos agudos e de leitos de internação | cerca de 5: Nota Técnica 1/2026 (internados no SISREG), cirurgia vascular de urgência, vinculação do parto (Portarias SES-DF 1.321/2018 e 269/2024) |

### B2 Urgência e emergência

Base: Portaria de Consolidação GM/MS nº 3/2017, componentes da Rede de Atenção às Urgências (origem: Portaria GM/MS nº 1.600/2011, art. 4º). Dos componentes do art. 4º, entram como subtema só os que já têm 3 documentos. UPA 24h e o componente hospitalar ficam juntos até cada um ter documentos próprios suficientes.

| Código | Subtema | O que abrange | Documentos (estimativa) |
|---|---|---|---|
| B2.1 | Organização da Rede de Atenção às Urgências | A rede como um todo: componentes, plano de ação regional, grupo condutor | 3: Portaria de Consolidação 3/2017, Plano de Ação Regional da RUE, Portaria SES-DF 365/2024 |
| B2.2 | SAMU 192 | Serviço de Atendimento Móvel de Urgência e Centrais de Regulação Médica das Urgências (art. 4º, III) | 6: Res. CFM 2.110/2014, 2.132/2015 e 2.139/2016; protocolos do SAMU para urgências obstétricas e cardiológicas e ácido tranexâmico nas USA |
| B2.3 | UPA 24h e portas hospitalares de urgência | Unidades de pronto atendimento, serviços de urgência 24 horas e componente hospitalar (art. 4º, VI e VII) | 3: Res. CFM 2.077/2014 e 2.079/2014, Portaria SES-DF 386/2017 |
| B2.4 | Condutas assistenciais em urgência | Protocolos de conduta clínica nas urgências, em qualquer componente da rede | cerca de 7: Protocolos de Urgência e Emergência da SES-DF, sepse, fluxo do trauma (Anexo III.A), urgências odontológicas, urgências em saúde mental (Portaria SES-DF 536/2018), fisioterapia na urgência adulto e pediátrica |

### C3 Transferências e capacidade

Sem norma do acervo que estruture o tema. Os subtemas seguem os três assuntos que os documentos tratam.

| Código | Subtema | O que abrange | Documentos (estimativa) |
|---|---|---|---|
| C3.1 | Transferências inter-hospitalares | Coordenação e regulação de transferências entre hospitais | 8: Portarias SES-DF 570/2020 e 839/2020; artigos de Mitchell (2022, 2023), Richert (2025) e Sarzynski (2024), em inglês e português |
| C3.2 | Gestão de leitos e fluxo interno | Núcleos internos de regulação, giro de leitos, egressos de UTI, desospitalização | 5: Ordens de Serviço dos NIR (Sobradinho, Planaltina, Gama), Portaria SES-DF 510/2025, protocolo de desospitalização |
| C3.3 | Escalonamento operacional e centros de comando | Níveis de pressão operacional, bandeiras, centros de comando e inteligência | 4: OPEL do NHS England (inglês e português), Portaria SES-DF 386/2017 (bandeiras), Decreto distrital 48.924/2026 (Rede de Inteligência em Saúde) |

### Temas avaliados e deixados como estão

- **B1 Atenção hospitalar:** tem 48 documentos, mas só 5 como tema principal. Nos demais, ele é rótulo secundário de protocolos e RDCs. Subdividi-lo agora organizaria pouco. Volta a ser avaliado quando tiver 10 documentos como tema principal.
- **A1 Organização do SUS e A3 Planejamento em saúde:** 16 documentos cada, abaixo do limite da regra 11.

## 4. O que acontece depois da aprovação

1. Esta proposta vira a v2.0: regras 11 a 15 em `TAXONOMIA.md`, subtemas em `taxonomia-temas.yml` e linha no histórico.
2. Revisão da classificação dos documentos dos três temas (regra 9), com o campo `subtemas` gravado no cabeçalho, num PR conferido pelas checagens de `AUTONOMIA.md`.
3. O lote noturno da Onda 6 passa a preencher `subtemas` nas transcrições novas desses temas (`ferramentas/ONDA6-INSTRUCOES-AGENTE.md`), e `ferramentas/onda6_consolidar.py` passa a validar o campo.
4. A skill de transcrição ganha o campo `subtemas`. Essa mudança de regra da skill vai para a sua aprovação em separado.
5. Na ferramenta da Biblioteca, a página do tema (requisito RF12, etapa E3) agrupa os documentos por subtema.

## 5. Mudanças já incluídas no PR desta proposta

- `taxonomia-temas.yml`: v2.0, com os subtemas dos três temas. `TAXONOMIA.md` é atualizado no PR seguinte, o da revisão da classificação, porque o lote noturno reescreve a distribuição por tema nesse arquivo e os dois PRs entrariam em conflito.
- `ferramentas/onda6_consolidar.py`: a lista de temas válidos passa a ser lida do YAML só no nível de tema. Antes, uma busca por todo `slug:` do arquivo aceitaria um slug de subtema no campo `temas`. Os subtemas, quando presentes, são validados contra os temas do documento.
