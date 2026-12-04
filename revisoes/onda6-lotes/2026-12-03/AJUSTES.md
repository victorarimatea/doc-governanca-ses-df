# Ajustes de extrator do lote de 2026-12-03 (reconstituídos)

**Escrito em:** 04/12/2026 (v1.66.0), à mão, pela decisão RASTRO-ONDA6-L3
**Situação:** reconstituição incompleta. Os cinco relatórios JSON dos agentes (`/home/claude/onda6/relatorio-grupoN.json`) e as cópias ajustadas dos extratores (`/tmp/grupoN/…`) deste lote **não foram guardados**: ficavam fora do repositório e se perderam no fim da sessão. Não há, portanto, relatório, cópia nem diff nesta pasta. O que segue foi reconstituído de duas fontes, citadas em cada item:

- `backlog-versoes.md`, entrada v1.64.0, seções "Alterações" e "Pendências" (resumo dos ajustes propostos por grupo, escrito pela coordenadora do lote);
- as Observações da Conversão das 25 obras do lote, que descrevem o método de cada uma.

A composição dos grupos só está escrita para os grupos 2 e 4 (as Observações citam "grupo 2" e `/tmp/grupo4/`); para os demais, a distribuição abaixo é **dedução** pela redação idêntica das Observações das obras de cada agente e pela obra longa que o backlog atribui a cada grupo. As decisões, os erros e as inconsistências que cada agente registrou no relatório também se perderam; o que sobrou deles está nas Observações de cada obra e nas "Lições do lote" da v1.64.0.

## Grupo 1 — cópia de `ferramentas/onda6_word.py` em `/tmp/grupo1/` (perdida)

Obras (dedução): R6-0028 Manual de Organização da Atenção Primária (a única que diz ter usado a cópia), R6-0164, R6-0140, R6-0169 e R6-0158 (estas quatro declaram o extrator do repositório).

Ajustes, pelas Observações do R6-0028 e pelo backlog (v1.64.0, "Pendências", grupo 1):

1. O espaço de largura zero U+200B que o Google Docs põe depois da numeração dos títulos e dos marcadores vira espaço (incorporado ao extrator do repositório na v1.64.0).
2. A linha de continuação de um item de lista (alinhada ao texto do item) segue no mesmo item, e a linha que volta à margem abre parágrafo.
3. Legenda ("Figura", "Quadro", "Fonte") sempre abre parágrafo.
4. Cada imagem entra no maior vão entre linhas de texto dentro da sua área (as imagens do Google Docs têm margem branca sobre o texto vizinho).
5. Na quebra de página, o recuo sozinho não abre parágrafo (a parte "linha que começa por minúscula" foi incorporada na v1.66.0).
6. Nas referências, parágrafo novo pelo espaço entre linhas (13 pt dentro da referência, 27 pt entre referências).
7. Título em negrito quebrado em duas linhas é unido.

## Grupo 2 — cópia ajustada de `ferramentas/onda6_word.py` (perdida)

Obras (escrito nas Observações: "relatório do grupo 2 de 03/12/2026"): R6-0033 Manual de Enfermagem no Parto e Nascimento, R6-0138 Ascite não complicada no cirrótico, R6-0131 Fornecimento de fraldas descartáveis, R6-0161 Infecção do trato urinário na gestação e R6-0143 Doença inflamatória pélvica aguda.

Ajustes, pelas Observações do R6-0033 e pelo backlog (v1.64.0, "Pendências", grupo 2):

1. Margem do texto pelo menor x0 frequente, e não pela moda (o recuo das alíneas, a 79 pt, era tomado como margem e escondia o recuo de primeira linha dos parágrafos, a 57 pt).
2. Continuação de item com recuo pendente (linha alinhada ao texto do item, depois do marcador) não abre parágrafo novo.
3. Marcadores Symbol (U+F0B7), Wingdings (U+F0A7) e "o" em Courier New, e os rótulos "a." e "i.", reconhecidos como início de item (os marcadores Symbol/Wingdings e o "o" foram incorporados ao extrator do repositório na v1.64.0).

Depois do extrator, os marcadores viraram listas Markdown "- " com o nível pela ordem dos marcadores na sequência (•, depois "o", depois §), à mão ou por script do agente (não guardado).

## Grupo 3 — sem cópia declarada

Obras (dedução): R6-0115 Manejo da Diabetes Mellitus, R6-0166, R6-0183, R6-0184, R6-0137 e R6-0173 (todas declaram o extrator do repositório, com correções manuais).

Propostas do backlog (v1.64.0, "Pendências", grupo 3), sem indicação de que tenham sido usadas numa cópia: opção `--pg` com marcas de página para revisar obra longa; `--grade` repetiu uma tabela entre as páginas 73 e 74 do R6-0115.

## Grupo 4 — cópia `/tmp/grupo4/onda6_word_g4.py` (perdida)

Obras: R6-0130 Casa de Parto São Sebastião (cita a cópia) e, por dedução (mesma redação: "na cópia local com os ajustes descritos no relatório do grupo"), R6-0171 Atenção à Saúde do Idoso, R6-0181 Anfotericina B, R6-0159 Gestação ectópica e R6-0163 Reprodução humana assistida.

Ajustes, pelas Observações do R6-0130 e do R6-0171 e pelo backlog (v1.64.0, "Pendências", grupo 4):

1. Marcador Symbol U+F0B7 e "•" convertidos em "- " e reconhecidos como início de item (incorporado na v1.64.0).
2. Espaço Symbol U+F020 tratado como espaço (incorporado na v1.64.0).
3. Continuação de item de lista com recuo pendente unida ao item; linha recuada à esquerda do item abre parágrafo novo.
4. Itens numerados no formato "1-" e "3-Texto" reconhecidos.
5. Rótulos "Indicação:", "Prescrição:", "Orientações:" e legendas "Quadro N:", "Figura N:", "Fonte:" sempre em parágrafo novo.
6. Linha comum depois de linha toda em negrito abre parágrafo novo.
7. Chamada de nota sobrescrita não negrita ignorada no teste de negrito do título.
8. Títulos com letra ("A - Admissão", "B- …", "a. Título") e com letra e número ("A-1", "I-3.1") reconhecidos.
9. (R6-0171) "✓" da Wingdings (U+F0FC) convertido em "- " e "o" de segundo nível em Courier New em "  - " (incorporados na v1.64.0); negrito do título conferido sem o glifo do marcador; linha de título em negrito precedida de marcador (seção sem número) marcada como título.

## Grupo 5 — scripts de correção do agente (perdidos)

Obras (dedução): R6-0041 Assistência nutricional em cuidados paliativos, R6-0167 Síndromes hipertensivas na gestação, R6-0177 Transfusão em unidades sem agência transfusional e R6-0162 Sangramento uterino anormal. As Observações dizem "correções depois por script do grupo 5 (substituições exatas) e conferência palavra a palavra por script próprio"; os scripts não foram guardados.

Propostas do backlog (v1.64.0, "Pendências", grupo 5): "<" e ">" sublinhados lidos como ≤ e ≥; continuação de tabela de uma linha só; chamada de nota sobrescrita dentro de célula; marcador U+F02D.

## Obras deste lote cujas Observações foram completadas na v1.66.0

As 11 obras que citavam só "relatório do grupo", "relatório do lote" ou `/tmp/` (R6-0028, R6-0033, R6-0171, R6-0181, R6-0138, R6-0131, R6-0130, R6-0159, R6-0161, R6-0163, R6-0143) ganharam, nas Observações, a lista dos ajustes acima que valeram para cada uma, a citação desta página e a linha "Revisão 1.1 (04/12/2026)". O texto transcrito delas não mudou.
