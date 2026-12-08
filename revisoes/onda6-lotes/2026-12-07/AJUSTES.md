# Ajustes de extrator do lote de 2026-12-07

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo1 — `R6-0289-trocas.json`

- Ajuste: Insumo da conferência: trocas de ligadura do wkhtmltopdf aplicadas ao PDF do R6-0289 ('8' = ti; anMgeno/AnGgenos = antígeno(s); AnHcorpos = Anticorpos; Wsica = física).
- Base: `—`
- Cópia: `extratores/grupo1/R6-0289-trocas.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0289

## grupo1 — `R6-0290-trocas.json`

- Ajuste: Insumo da conferência: trocas de ligadura do wkhtmltopdf aplicadas ao PDF do R6-0290 (';' = ti; hIps = https; conOnua = contínua; csico = físico).
- Base: `—`
- Cópia: `extratores/grupo1/R6-0290-trocas.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0290

## grupo1 — `R6-0291-anexo7.md`

- Ajuste: Insumo: Anexo 7 (ficha de referência para seguimento da PEP) do R6-0291 transcrito à mão na ordem de leitura da ficha.
- Base: `—`
- Cópia: `extratores/grupo1/R6-0291-anexo7.md`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0290

## grupo1 — `g1_celulas_googledocs_r0291.py`

- Ajuste: Rotina de revisão (não é extrator): junta as linhas de cada célula (espaço; <br> antes de item, rótulo e bloco em caixa alta; sem espaço em palavra partida pela coluna — dicionário pt, e-mail/URL, hífen — e nos pares conferidos na imagem, lista JUNTA).
- Base: `—`
- Cópia: `extratores/grupo1/g1_celulas_googledocs_r0291.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0290

## grupo1 — `g1_conferencia.py`

- Ajuste: Rotina de revisão (não é extrator): conferência palavra a palavra de um .md (Conteúdo Integral Transcrito, sem marcadores, linhas de imagem e blocos de texto de figura) contra o PDF, com ligaduras desfeitas e NFC dos dois lados, linhas retiradas (--removidos) e trocas de caracteres por regex aplicadas ao texto do PDF (--pdftrans, lista JSON).
- Base: `—`
- Cópia: `extratores/grupo1/g1_conferencia.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0289, R6-0290

## grupo1 — `g1_grade_googledocs_r0291.py`

- Ajuste: Rotina de revisão (não é extrator): lê as tabelas de PDF do Google Docs (R6-0291) pela geometria de find_tables(), dá à coluna sem borda direita o x da linha mais completa e põe cada linha de texto na célula que contém o seu centro (com o negrito do primeiro trecho).
- Base: `—`
- Cópia: `extratores/grupo1/g1_grade_googledocs_r0291.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0290

## grupo1 — `g1_monta_anexos_r0291.py`

- Ajuste: Rotina de revisão (não é extrator): monta os Anexos 1 a 8 do R6-0291 em Markdown, unindo as tabelas que continuam na página seguinte, juntando as linhas de continuação dos CEPAV e inserindo o Anexo 7 escrito à mão.
- Base: `—`
- Cópia: `extratores/grupo1/g1_monta_anexos_r0291.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0290

## grupo5 — `onda6_sei_g5_alineas.py`

- Ajuste: Alínea "a. ", "b. "… no começo da linha abre parágrafo novo, também na quebra de página (listas do SEI com entrelinha simples, que o extrator juntava num parágrafo só).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/onda6_sei_g5_alineas.py`
- Diff: `extratores/grupo5/onda6_sei_g5_alineas.py.diff`
- Obras: R6-0331, R6-0332, R6-0333, R6-0334, R6-0335, R6-0344

## grupo5 — `onda6_sei_g5_wk.py`

- Ajuste: PDF exportado pelo SEI com wkhtmltopdf: além da regra das alíneas, desfaz as ligaduras "ti" gravadas como "1" entre letras, "J" entre minúsculas e U+0007, e "tt" em "h_ps" (também no PDF da conferência), e passa a contar o espaço gravado como trecho só de espaço.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/onda6_sei_g5_wk.py`
- Diff: `extratores/grupo5/onda6_sei_g5_wk.py.diff`
- Obras: R6-0330, R6-0345
