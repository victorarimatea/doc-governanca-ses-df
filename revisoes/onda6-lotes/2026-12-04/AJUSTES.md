# Ajustes de extrator do lote de 2026-12-04

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo2 — `onda6_g2_conferencia.py`

- Ajuste: Conferência palavra a palavra de vários PDFs (documento-mãe e anexos) contra o corpo, tirando marcadores, imagens, texto de figura e títulos editoriais de anexo, e tratando '\_' como linha de preenchimento.
- Base: `—`
- Cópia: `extratores/grupo2/onda6_g2_conferencia.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0029, R6-0144

## grupo2 — `onda6_g2_continuacao_item.py`

- Ajuste: Rotina de revisão (não é extrator): une ao item de lista a linha de continuação com recuo pendente que o extrator abriu como parágrafo novo, conferida na imagem da página.
- Base: `—`
- Cópia: `extratores/grupo2/onda6_g2_continuacao_item.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0029, R6-0144

## grupo2 — `onda6_g2_paragrafos_partidos.py`

- Ajuste: Rotina de revisão (não é extrator): lista e une parágrafos partidos (anterior sem pontuação final e seguinte em minúscula, '(' ou número com ';').
- Base: `—`
- Cópia: `extratores/grupo2/onda6_g2_paragrafos_partidos.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0029, R6-0144

## grupo2 — `onda6_g2_rotulos_negrito.py`

- Ajuste: Rotina de revisão (não é extrator): separa em parágrafo próprio o rótulo em negrito de linha inteira ("1A) …", "a) …") que o extrator colou ao texto seguinte; sem mudar palavra.
- Base: `—`
- Cópia: `extratores/grupo2/onda6_g2_rotulos_negrito.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0029, R6-0144

## grupo2 — `onda6_word_g2_sombra.py`

- Ajuste: Cópia do onda6_word.py com a opção --sombra: acrescenta " ■" à célula de tabela com preenchimento colorido claro (regra 6 do §WORD), usada no anexo XIII (tabela-resumo da OMS, "Não use o método").
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo2/onda6_word_g2_sombra.py`
- Diff: `extratores/grupo2/onda6_word_g2_sombra.py.diff`
- Obras: R6-0144

## grupo5 — `onda6_word_g5_linha_base.py`

- Ajuste: Agrupa na mesma linha visual os trechos com até 4 pt de diferença de linha de base (antes 2 pt) e junta à linha de baixo o sobrescrito com base até 8 pt acima do topo dela.
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo5/onda6_word_g5_linha_base.py`
- Diff: `extratores/grupo5/onda6_word_g5_linha_base.py.diff`
- Obras: R6-0042
