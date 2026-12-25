# Ajustes de extrator do lote de 2026-12-24

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo3 — `onda9_planalto.py`

- Ajuste: Cópia de ferramentas/onda9_planalto.py com quatro ajustes: (1) texto com estilo CSS text-decoration:line-through também vai entre ~~ ~~ (D9), além de <strike>, <s> e <del> — o Planalto risca assim dispositivos das Leis 13.301/2016, 11.340/2006 e 10.741/2003, que o extrator do repositório transcrevia como texto comum; (2) células com rowspan ocupam a coluna nas linhas seguintes, que ficam com a célula vazia (regra 4 do §SINJ), em vez de as células se deslocarem para a esquerda (tabelas dos Anexos I e II da Lei 15.352/2026); (3) rótulo e nome de TÍTULO/CAPÍTULO/Seção no mesmo parágrafo, separados por <br>, são separados antes da D11 para serem reunidos com ' — ' (Lei 10.741/2003); (4) no título com nota entre o rótulo e o nome, a linha que vem depois do nome no mesmo parágrafo (rubrica do artigo) fica em parágrafo próprio (Seção IV da Lei 11.340/2006). Proposta: incorporar os quatro ajustes ao ferramentas/onda9_planalto.py.
- Base: `ferramentas/onda9_planalto.py`
- Cópia: `extratores/grupo3/onda9_planalto.py`
- Diff: `extratores/grupo3/onda9_planalto.py.diff`
- Obras: R9-006, R9-007, R9-018, R9-027, R9-028

## grupo4 — `onda9_planalto.py`

- Ajuste: Riscado também por estilo CSS: elemento com `text-decoration: line-through` no atributo style vai entre ~~ ~~, como <strike>, <s> e <del> (o Planalto risca assim parte das redações anteriores; sem o ajuste, saíam como texto comum, e a conferência palavra a palavra não acusa a falta do risco).
- Base: `ferramentas/onda9_planalto.py`
- Cópia: `extratores/grupo4/onda9_planalto.py`
- Diff: `extratores/grupo4/onda9_planalto.py.diff`
- Obras: R9-003, R9-005, R9-013, R9-022, R9-032

## grupo5 — `onda9_planalto.py`

- Ajuste: O texto riscado por estilo CSS em linha (style="text-decoration:line-through", sem <strike>/<s>/<del>) também vai entre ~~ ~~, com o riscado valendo para os descendentes do elemento; sem o ajuste, dispositivos riscados na página saíam como texto comum (LC 187/2021: quatro "(VETADO)"; Lei 12.732/2012: art. 2º-A da MP 1.301/2025; Lei 12.764/2012: parágrafo único do art. 3º; Lei 6.360/1976: arts. 5º e 14). Proposta: incorporar ao ferramentas/onda9_planalto.py (o grupo 4 fez o mesmo ajuste).
- Base: `ferramentas/onda9_planalto.py`
- Cópia: `extratores/grupo5/onda9_planalto.py`
- Diff: `extratores/grupo5/onda9_planalto.py.diff`
- Obras: R9-002, R9-010, R9-014, R9-023, R9-024, R9-031, R9-055

## Coordenadora — riscado por estilo nos grupos 1 e 2

Os grupos 1 e 2 usaram o `ferramentas/onda9_planalto.py` sem ajuste. A coordenadora conferiu nas 33 leis, com
`coordenadora/conferir_riscado_por_estilo.py`, se todo trecho que a página risca por estilo
(`text-decoration: line-through`, sem `<strike>`) está entre `~~ ~~` no .md. Faltavam 10 trechos em 4 leis:
R9-001 (4), R9-015 (1), R9-021 (3) e R9-008 (2; o conferidor contou 1, porque o art. 12 na redação de 2011
começa com as mesmas palavras da redação original, que já estava riscada).
Foram riscados com `coordenadora/riscar_por_estilo.py` (o texto exato do elemento riscado, sem mudar palavra),
as Observações das quatro leis foram corrigidas e a conferência palavra a palavra foi refeita, sem diferença nova.
Depois do teste em 36 leis, a cópia do grupo 3 (que reúne os ajustes dos grupos 4 e 5) passou a ser o
`ferramentas/onda9_planalto.py`.
