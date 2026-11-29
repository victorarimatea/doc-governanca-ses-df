# governanca-ses-df

**Tipo:** D — Documento
**ID:** D01
**Versão:** v1.32.0 — 2026-11-29
**Visibilidade:** Público
**Mantenedor:** victorarimatea

---

## Descrição

Repositório de governança documental do ecossistema DTD/SETIS/SES-DF.
Contém transcrições estruturadas em Markdown de legislações, portarias,
resoluções e referências internacionais relevantes para a transformação
digital em saúde e para a gestão da rede assistencial no Distrito Federal.

Todos os documentos seguem o padrão oficial de transcrição documental
definido pela skill `skl-transcricao-documental` (S05), garantindo
fidelidade, rastreabilidade e reprodutibilidade.

---

## Estrutura

```
governanca-ses-df/
├── WORKFLOW-ESPECIFICACAO.md          Especificação técnica do pipeline de transcrição (v1.1)
├── ROADMAP-ACERVO.md                  Objetivo do acervo, definição de completo, fila de normas por onda e trilhas permanentes (v0.6)
├── assets/                            Imagens recortadas dos documentos, uma pasta por id_documento (piloto da Trilha I)
├── 01-legislacao-federal/             Leis e decretos federais (12 documentos)
├── 02-legislacao-distrital/           Legislação e portarias distritais (50 documentos)
├── 03-portarias-ministeriais/         Portarias GM/MS e SAES/MS, portarias de consolidação e resoluções da CIT (23 documentos)
├── 03-resolucoes-cfm/                 Resoluções CFM (13 documentos)
├── 04-resolucoes-anvisa/              Resoluções ANVISA/RDC (6 documentos)
├── 05-referencias-internacionais/     Referências internacionais bilíngues EN+PT (12 documentos)
├── 07-instrumentos-planejamento/      Instrumentos de planejamento estratégico-orçamentário (3 documentos + 1 nota comparativa)
├── 08-documentos-tecnicos/            Documentos técnicos e de pauta, não normativos (3 documentos)
└── 09-artigos/                        Artigos e literatura técnica por tema; transcrição integral EN+PT ou ficha de leitura, conforme a licença
    └── metodologias-de-gestao/        Huddles escalonados, centros de comando e coordenação de capacidade (0 documentos)
```

> **Nota sobre a numeração de pastas:** há uma inconsistência histórica — duas
> pastas usam o prefixo `03` (`03-portarias-ministeriais` e `03-resolucoes-cfm`),
> o que desloca a numeração subsequente. A nova categoria foi criada já com o
> número `07` (e não `06`) para reservar a posição correta na sequência que
> resultará da futura correção da numeração. A correção das pastas existentes
> está registrada como pendência SEV4 no `backlog-versoes.md`, para sessão
> dedicada.

**Total:** 90 documentos transcritos + 1 nota comparativa | Fase 1 (17 nacionais) + Fase 2 Tier 1 (10 internacionais) + Referências do projeto Huddle em Rede (10: marco OPEL 2026-2028 do NHS England e quatro artigos de acesso aberto sobre coordenação de transferências e balanceamento de carga, todos EN+PT) + Instrumentos de planejamento (3: PAS 2026; PDS 2024-2027 Revisão 2/2025, vigente; PDS 2024-2027 rascunho de mar/2025, substituído) + Base normativa da RENASES (5, com a Resolução de Consolidação CIT 1/2021) + Portaria de Consolidação nº 1/2017 (1) + Normas distritais do guia "Rotina que Gera Resultado" (18) + Normas do guia "Cuidar, Decidir, Conduzir" (20, em andamento) + Base normativa do CNES (6: Portaria SAS/MS 118/2014, redações original e republicada; Portaria de Consolidação SAES/MS 1/2022; Portarias de origem GM/MS 1.646/2015, GM/MS 2.022/2017 e SAS/MS 511/2000)

**PDFs originais:** ficam na pasta compartilhada de normas do Google Drive (preservação para auditoria), com o mesmo nome-base de cada Markdown deste repositório. PDFs recém-baixados entram na subpasta `00-entrada` dessa pasta; ao serem transcritos, recebem o nome-base do Markdown e vão para a subpasta da categoria.

---

## Skill de Transcrição

Os documentos deste repositório foram produzidos com a skill S05:
→ [skl-transcricao-documental](https://github.com/victorarimatea/skl-transcricao-documental)

---

## Navegação rápida

→ **[INDICE.md](./INDICE.md)** — mapa completo de todos os documentos

---

*Repositório mantido pela DTD/SETIS/SES-DF — github.com/victorarimatea*
