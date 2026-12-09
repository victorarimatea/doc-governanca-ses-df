# Ajustes de extrator do lote de 2026-12-08

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo1 — `onda6_sei_g1_grade.py`

- Ajuste: Lê as tabelas do SEI impresso pelo Chrome pela grade desenhada (segmentos finos de get_drawings, inclusive bordas traçadas como contorno de preenchimento), com células mescladas quando falta o traço, retira essas linhas do fluxo de texto e põe a tabela Markdown no lugar (uma por página); testada na R6-0364 (60 tabelas, conferência zero) e em 5 obras publicadas deste lote (R6-0415, R6-0416, R6-0418, R6-0420, R6-0421: conferência igual à do extrator do repositório, zero; recupera as tabelas refeitas à mão nas três primeiras e na R6-0420; na R6-0418 junta as linhas da coluna "Condição clínica" porque as bordas internas coloridas não são traçadas).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo1/onda6_sei_g1_grade.py`
- Diff: `extratores/grupo1/onda6_sei_g1_grade.py.diff`
- Obras: R6-0364

## grupo2 — `R6-0362-trocas.json`

- Ajuste: Insumo da conferência e da extração: trocas de ligadura do wkhtmltopdf no R6-0362 ("@", "*" e "A" = ti; "^" = tí; "X" = tt; "P" = fí, inclusive "Psica/Psico/Psicos" = física/físico/físicos).
- Base: `—`
- Cópia: `extratores/grupo2/R6-0362-trocas.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0362

## grupo2 — `R6-0393-trocas.json`

- Ajuste: Insumo da conferência e da extração: trocas de ligadura do wkhtmltopdf no R6-0393 ("3" e "9" e U+0006 = ti; "U" = tí; "W" = fí).
- Base: `—`
- Cópia: `extratores/grupo2/R6-0393-trocas.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0393

## grupo2 — `g2_conf.py`

- Ajuste: Rotina de revisão (não é extrator): conferência palavra a palavra do Conteúdo Integral Transcrito contra um ou mais PDFs (NFC, ligaduras e trocas dos dois lados, sobrescritos e º/ª normalizados, cabeçalho/rodapé retirados, texto de figura, títulos editoriais de anexo e comentários fora).
- Base: `—`
- Cópia: `extratores/grupo2/g2_conf.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0356, R6-0362, R6-0390, R6-0391, R6-0393

## grupo2 — `g2_contar_trocas.py`

- Ajuste: Rotina de revisão (não é extrator): conta quantas vezes cada troca (regex) do JSON casa no texto do PDF.
- Base: `—`
- Cópia: `extratores/grupo2/g2_contar_trocas.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0362, R6-0393

## grupo2 — `g2_excel.py`

- Ajuste: Extrator próprio para as planilhas do Excel (anexos da NT 12/2023 DUAEC): parte as linhas nos vãos entre colunas, lê as células de prioridade pela cor, põe os critérios da coluna do meio sob o rótulo da cor, solta os blocos da coluna da direita depois da faixa (sem atravessar borda de célula) e trata o texto vertical como "_Rótulo vertical:_".
- Base: `—`
- Cópia: `extratores/grupo2/g2_excel.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0356

## grupo2 — `g2_pos.py`

- Ajuste: Rotina de revisão (não é extrator): reúne as assinaturas eletrônicas e o endereço de conferência do SEI partidos pela margem do bloco de assinaturas.
- Base: `—`
- Cópia: `extratores/grupo2/g2_pos.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0356, R6-0362, R6-0390, R6-0391, R6-0393

## grupo2 — `g2_sobrescritos.py`

- Ajuste: Rotina de revisão (não é extrator): lista os trechos sobrescritos (flag 1) do PDF com o contexto, para escrever ¹ ² ³ ou º.
- Base: `—`
- Cópia: `extratores/grupo2/g2_sobrescritos.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0356, R6-0390

## grupo2 — `g2_suspeitas.py`

- Ajuste: Rotina de revisão (não é extrator): lista palavras com algarismo, maiúscula, símbolo ou caractere de controle no meio de minúsculas (candidatas a ligadura trocada do wkhtmltopdf).
- Base: `—`
- Cópia: `extratores/grupo2/g2_suspeitas.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0362, R6-0393

## grupo2 — `g2_tabela.py`

- Ajuste: Rotina de revisão (não é extrator): monta tabelas com grade do SEI pela geometria de find_tables() e pelas palavras de get_text("words") (o extract() embaralha letras dentro das palavras nos PDFs do Chrome).
- Base: `—`
- Cópia: `extratores/grupo2/g2_tabela.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0390

## grupo2 — `g2_wk.py`

- Ajuste: Extrator próprio para notas do SEI exportadas pelo wkhtmltopdf ("Gerar PDF"): linhas visuais pela altura, parágrafo quando a linha anterior termina antes da margem direita (fim de linha mais frequente da página), quando a entrelinha cresce ou em rótulo de item; retira o rodapé "… / pg. N"; aplica lista de trocas de ligadura por arquivo; confere palavra a palavra.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo2/g2_wk.py`
- Diff: `extratores/grupo2/g2_wk.py.diff`
- Obras: R6-0362, R6-0393

## grupo3 — `onda6_planilha_g3.py`

- Ajuste: Script novo (não é cópia ajustada) que lê as planilhas do Excel dos Anexos 3 a 5 como tabela: colunas por limites x, linhas pelas bordas das células coloridas de prioridade e de cabeçalho de consulta, texto girado das colunas da esquerda lido por linha e posto na primeira linha da seção.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/onda6_planilha_g3.py`
- Diff: `extratores/grupo3/onda6_planilha_g3.py.diff`
- Obras: R6-0350

## grupo4 — `g4_conferir.py`

- Ajuste: Rotina de revisão (não é extrator): conferência palavra a palavra do .md pronto contra o PDF, sem marcação Markdown, imagens e blocos de texto de figura, com linhas retiradas (--removidos) descontadas, ligaduras desfeitas, NFKC (sobrescrito ² = 2) e palavras separadas dos números nos dois lados.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_conferir.py`
- Diff: `extratores/grupo4/g4_conferir.py.diff`
- Obras: R6-0387, R6-0397, R6-0398, R6-0399, R6-0400, R6-0401, R6-0402, R6-0403, R6-0404, R6-0405, R6-0422

## grupo4 — `g4_geo_montar.py`

- Ajuste: Rotina de revisão (não é extrator) para as notas de critérios de encaminhamento da GEO: retira o rodapé que o SEI grava em cada página do PDF exportado pelo wkhtmltopdf, marca os títulos (faixas numeradas ###, subtítulos ####), troca o quadro de classificação de risco pelo refeito por g4_tabela_risco.py (conferindo as palavras do trecho) e une parágrafos partidos (nota de rodapé, ano da referência, '2015.' da assinatura, e-mail).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_geo_montar.py`
- Diff: `extratores/grupo4/g4_geo_montar.py.diff`
- Obras: R6-0398, R6-0399, R6-0400, R6-0401, R6-0402, R6-0403, R6-0404, R6-0405

## grupo4 — `g4_suspeitos.py`

- Ajuste: Rotina de revisão (não é extrator): lista palavras suspeitas de ligadura trocada do wkhtmltopdf (caractere de controle, 'ơ', maiúscula ou algarismo no meio de palavra minúscula, palavra fora do dicionário pyspellchecker).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_suspeitos.py`
- Diff: `extratores/grupo4/g4_suspeitos.py.diff`
- Obras: R6-0387, R6-0397, R6-0398, R6-0399, R6-0400, R6-0401, R6-0402, R6-0403, R6-0404, R6-0405

## grupo4 — `g4_tabela_risco.py`

- Ajuste: Rotina de revisão (não é extrator): refaz tabelas de duas colunas (cor | critérios) a partir de find_tables(), com as linhas de cada célula reunidas em parágrafos pelo espaço entre elas e o sobrescrito pequeno convertido em ¹ ² ³.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_tabela_risco.py`
- Diff: `extratores/grupo4/g4_tabela_risco.py.diff`
- Obras: R6-0387, R6-0398, R6-0399, R6-0400, R6-0401, R6-0402, R6-0403, R6-0404, R6-0405
