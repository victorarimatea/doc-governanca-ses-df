# Conceitos de classificação do acervo — governanca-ses-df

**Versão:** v1.1 — 2026-12-06
**Aprovado por:** victorarimatea (conversa de 04/12/2026, item VIG-ONDA6-L2 da caixa de decisões; v1.1 na conversa de 06/12/2026, item SKILL-RELACAO-EDICAO-L5)
**Mantenedor:** victorarimatea

Este arquivo explica, em poucas palavras, os termos que o acervo usa para classificar os documentos. **São decisões de classificação do acervo, não categorias de uma norma oficial.** A lei e os atos da SES-DF falam em revogação, vigência e publicação; termos como "exaurida", "não verificada" ou "vigente com o vencimento anotado" são a forma que este acervo adotou para registrar o que encontrou ao conferir cada documento, e dizem o que precisa de ação.

A Biblioteca SES-DF usa este arquivo como fonte das explicações curtas que o leitor abre quando tem dúvida sobre um termo, e dos relatórios de documentos que pedem ação administrativa. Ao mudar um conceito aqui, a explicação da Biblioteca muda junto.

A situação de um documento vale na data de `vigencia.verificada_em`. Confira a fonte oficial antes de afirmar que uma norma está vigente hoje.

---

## 1. Situação de vigência (`vigencia.situacao`)

| Termo | O que quer dizer no acervo | Como o acervo decide | O que pede |
|---|---|---|---|
| **Vigente** | O documento está em vigor e não há ato que o revogue. | Pela fonte oficial compilada (Planalto, Saúde Legis, DFLegis, DODF) ou, para protocolos, pela lista da CPPAS. | Nada. |
| **Vigente em atualização** | Protocolo que a Comissão Permanente de Protocolos de Atenção à Saúde (CPPAS) lista como "vigente em atualização": o prazo de vigência declarado passou, mas a SES-DF o mantém em uso enquanto prepara a nova versão. | `situacao: vigente`; o `status_documental` diz a data em que o prazo venceu e que a CPPAS o lista assim. | Acompanhar a publicação da nova versão. |
| **Vigente com o vencimento anotado** | Documento com prazo de vigência declarado que já passou, mas que continua publicado e não foi revogado nem substituído. | `situacao: vigente`; o `status_documental` anota o vencimento. O acervo não presume que o documento caiu só porque o prazo passou. | Perguntar à área técnica se o documento deve ser renovado, substituído ou revogado. |
| **Parcialmente revogada** | Parte do documento foi revogada ou alterada por ato posterior; o resto continua em vigor. | Por ato expresso. A redação revogada aparece tachada no texto e o ato fica em `relacoes` (`revogada-por`, `alterada-por`). | Nada, além de manter o texto compilado. |
| **Revogada** | Um ato posterior revogou o documento de forma expressa. | Por ato expresso, registrado em `relacoes` (`revogada-por`), com a data em `vigencia.fim`. | Nada. Fica no acervo como histórico. |
| **Exaurida** | O documento cumpriu o seu objeto ou o seu prazo e perdeu o efeito sem que nenhum ato o revogasse. Exemplos: uma nota que valia "até a publicação do protocolo", já publicado; um piloto de 30 dias, já encerrado. | Pelo próprio texto do documento (prazo ou condição que já se cumpriu), com a razão no `status_documental`. | Levar à área técnica, se for o caso, a proposta de um ato formal de revogação, para limpar o estoque de normas. |
| **Não verificada** | O acervo ainda não conseguiu confirmar a situação do documento. Inclui o caso de provável **revogação tácita**: um documento posterior trata do mesmo assunto e parece substituí-lo, mas não o revoga de forma expressa. | `situacao: nao-verificada`, com a razão no `status_documental`. A revogação tácita só é registrada quando a área técnica ou a CPPAS confirmar. | Pedir manifestação à área técnica: confirmar a vigência, revogar ou dizer por que o documento continua valendo. |
| **Sem vigência normativa** | Documento que não tem força de norma: plano, relatório, artigo, referência internacional. | Pela natureza do documento. | Nada. |

Os documentos **exauridos**, **não verificados** e **vigentes com o vencimento anotado** formam o relatório de documentos que pedem ação: são normas legadas que o processo comum de elaboração e revisão de documentos costuma esquecer. O relatório serve para levar as observações a processos no SEI e provocar as áreas técnicas a revisar, complementar ou revogar esses atos, ou a dizer por que eles continuam valendo.

## 2. Natureza (`natureza`)

| Termo | O que quer dizer |
|---|---|
| **Normativa** | Ato publicado com força de norma: obriga. |
| **Assistencial** | Orienta a prática clínica: protocolos, diretrizes, manuais e notas técnicas. |
| **Gestão** | Planos, relatórios e outros instrumentos de gestão. |
| **Ordinatória** | Ato interno de circulação ampla (memorando circular, circular) que orienta a rotina das unidades. |
| **Referência externa** | Orientação de outra instituição ou de outro país. |
| **Artigo** | Texto técnico ou acadêmico. |

## 3. Publicação oficial (`publicacao_oficial`)

- **Publicado:** o documento saiu num veículo oficial (DOU, DODF ou o veículo da própria instituição), registrado em `veiculo`.
- **Não publicado:** rascunho, documento interno ou publicação só institucional, sem portaria nem diário oficial citados. **Documento não publicado nunca vale como norma vigente** numa análise.
- **Aprovado por:** quando um protocolo ou manual cita a portaria que o aprovou, essa portaria fica em `relacoes` com o tipo `aprovado-por`: o documento empresta dela a força normativa.

## 4. Edições do mesmo protocolo (`edicao-anterior-de` / `edicao-posterior-de`)

Quando o acervo tem duas edições do mesmo protocolo (mesmo assunto, outra portaria de aprovação ou outro ano) e nenhuma revoga a outra de forma expressa, as duas ficam ligadas em `relacoes` por um par de tipos: a edição antiga leva `edicao-anterior-de` apontando para a nova, e a nova leva `edicao-posterior-de` apontando para a antiga. A ligação pode vir do texto ou só da ficha da CPPAS, que muitas vezes lista as duas edições ao mesmo tempo.

O par **não afirma revogação**. Sem ato expresso, a edição antiga fica com `situacao: nao-verificada` (provável revogação tácita, §1) até a área técnica ou a CPPAS confirmar. Exemplos: Câncer Colorretal, edições de 2021 e de 2025; Câncer de Mama, edições de 2023 e de 2026.

## 5. Onde estão os outros conceitos

- **Força normativa, camadas (A a H) e ramos:** `HIERARQUIA.md`.
- **Temas e subtemas:** `TAXONOMIA.md`. Uma norma pode ter mais de um tema quando trata de assuntos relacionados.
- **Documentos divididos em partes:** `AGENTS.md`, §3.

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v1.0 | 2026-12-04 | Primeira versão, a partir da decisão do Victor sobre o item VIG-ONDA6-L2: classificação em exaurida, não verificada e vigente com o vencimento anotado mantida, com explicação na Biblioteca e relatório para ações administrativas |
| v1.1 | 2026-12-06 | §4, edições do mesmo protocolo: par de tipos `edicao-anterior-de` / `edicao-posterior-de` em `relacoes`, aceito também pela ficha da CPPAS, sem afirmar revogação (decisão do Victor sobre o item SKILL-RELACAO-EDICAO-L5). Gravado nos dois pares do acervo (câncer colorretal 2021 × 2025 e câncer de mama 2023 × 2026) |
