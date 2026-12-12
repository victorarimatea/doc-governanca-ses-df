# Ajustes de extrator do lote de 2026-12-12

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo1 — `onda6_celulas_sei_g1.py`

- Ajuste: Script auxiliar novo (não é cópia de extrator do repositório) que lê o texto de uma célula de tabela do SEI em linhas pela altura e em parágrafos pelo espaço entre linhas, linha curta com pontuação e marcador desenhado; usado para montar as tabelas e as fichas de indicadores.
- Base: `—`
- Cópia: `extratores/grupo1/onda6_celulas_sei_g1.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0544, R6-0546

## grupo1 — `onda6_fluxo_wkhtml_g1.py`

- Ajuste: Script auxiliar novo (não é cópia de extrator do repositório) que refaz o fluxo de texto do PDF exportado pelo wkhtmltopdf: linhas pela linha de base, parágrafo pelo espaço entre linhas maior que 6 pt e chamadas de nota sobrescritas como ¹ ² ³.
- Base: `—`
- Cópia: `extratores/grupo1/onda6_fluxo_wkhtml_g1.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0573

## grupo1 — `onda6_grade_xlsx_g1.py`

- Ajuste: Script novo (não é cópia de extrator do repositório) que lê a planilha do Excel impressa pelo Microsoft Print to PDF pela grade desenhada (19 colunas, 636 linhas) e põe cada palavra na célula que contém o seu centro; usado no Anexo 4 (R6-0557).
- Base: `—`
- Cópia: `extratores/grupo1/onda6_grade_xlsx_g1.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0556

## grupo1 — `onda6_ligadura_wkhtml_g1.py`

- Ajuste: Script auxiliar novo (não é cópia de extrator do repositório) que desfaz a ligadura "ti" gravada como "E" ou "." pela fonte Calibri do SEI no wkhtmltopdf, só dentro de palavras e fora de endereços eletrônicos.
- Base: `—`
- Cópia: `extratores/grupo1/onda6_ligadura_wkhtml_g1.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0573

## grupo2 — `onda6_sei_g2_glifos_firefox.py`

- Ajuste: Cópia do onda6_sei.py que retira o cabeçalho e o rodapé de impressão do Firefox (título e endereço no alto; 'n of N' e data e hora no pé) e resolve, palavra a palavra pelo dicionário português e pelas palavras do documento, as ligaduras do Calibri gravadas como caracteres de controle U+0001 a U+001F (também no texto do PDF da conferência), com registro das escolhas em <saida>.glifos.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo2/onda6_sei_g2_glifos_firefox.py`
- Diff: `extratores/grupo2/onda6_sei_g2_glifos_firefox.py.diff`
- Obras: R6-0560, R6-0561, R6-0562

## grupo2 — `onda6_word_g2_glifos.py`

- Ajuste: Cópia do onda6_word.py que resolve, palavra a palavra pelo dicionário português e pelas palavras do documento, as ligaduras do Calibri que o wkhtmltopdf do SEI gravou como ':' entre letras, U+FFFD, '\r' ou caractere de controle (também no texto do PDF da conferência), com registro das escolhas em <saida>.glifos.
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo2/onda6_word_g2_glifos.py`
- Diff: `extratores/grupo2/onda6_word_g2_glifos.py.diff`
- Obras: R6-0586

## grupo3 — `R6-0564-trocas.json`

- Ajuste: Tabela de trocas das ligaduras do wkhtmltopdf no R6-0564 ("?" e U+0018 = ti; "compaVv" = compatív; "Vtulos" = títulos), aplicada ao corpo e ao texto do PDF na conferência.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/R6-0564-trocas.json`
- Diff: `extratores/grupo3/R6-0564-trocas.json.diff`
- Obras: R6-0564

## grupo3 — `g3_conferir.py`

- Ajuste: Rotina de revisão (não é extrator): conferência palavra a palavra do Conteúdo contra o PDF, cópia da g4_conferir.py do lote de 09/12/2026 com um ajuste — o bloco do texto de figura continua quando a linha seguinte começa outra tabela ou lista.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/g3_conferir.py`
- Diff: `extratores/grupo3/g3_conferir.py.diff`
- Obras: R6-0553, R6-0564, R6-0588, R6-0598, R6-0605, R6-0610

## grupo3 — `g3_conferir_ocr.py`

- Ajuste: Rotina de revisão (não é extrator): conferência do texto final contra o OCR bruto do Tesseract, para PDFs sem camada de texto utilizável.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/g3_conferir_ocr.py`
- Diff: `extratores/grupo3/g3_conferir_ocr.py.diff`
- Obras: R6-0587, R6-0607, R6-0608

## grupo3 — `g3_conferir_ocr_filtro.py`

- Ajuste: Rotina de revisão (não é extrator): separa, na conferência contra o OCR bruto, o ruído do OCR das palavras reais a explicar.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/g3_conferir_ocr_filtro.py`
- Diff: `extratores/grupo3/g3_conferir_ocr_filtro.py.diff`
- Obras: R6-0587

## grupo3 — `g3_montar.py`

- Ajuste: Rotina de montagem (não é extrator): junta cabeçalho, corpo revisado e Controle de Integridade, aplica NFC e retira o espaço de largura zero U+200B.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/g3_montar.py`
- Diff: `extratores/grupo3/g3_montar.py.diff`
- Obras: R6-0553, R6-0564, R6-0587, R6-0588, R6-0598, R6-0605, R6-0607, R6-0608, R6-0610

## grupo3 — `g3_rodape.py`

- Ajuste: Rotina de revisão (não é extrator): retira o rodapé de exportação do SEI "… / pg. N" por padrão de texto e une a frase partida por ele.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/g3_rodape.py`
- Diff: `extratores/grupo3/g3_rodape.py.diff`
- Obras: R6-0605

## grupo3 — `g3_suspeitos.py`

- Ajuste: Rotina de revisão (não é extrator): lista palavras suspeitas de ligadura trocada pelo wkhtmltopdf ou de erro de OCR, com o corretor pyspellchecker.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/g3_suspeitos.py`
- Diff: `extratores/grupo3/g3_suspeitos.py.diff`
- Obras: R6-0564, R6-0605

## grupo5 — `g5_ampliar_pdf.py`

- Ajuste: g5_ampliar_pdf.py: cópia do PDF com as páginas ampliadas 2 vezes (show_pdf_page), porque o wkhtmltopdf gravou o R6-0533 em escala 1:2 (corpo de 5,5 pt) e os limites em pontos do extrator não valiam
- Base: `—`
- Cópia: `extratores/grupo5/g5_ampliar_pdf.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0533

## grupo5 — `g5_conferir.py`

- Ajuste: g5_conferir.py: conferência palavra a palavra do .md final (só o Conteúdo Integral, sem marcadores de imagem nem texto das figuras) contra o texto do PDF sem as linhas retiradas pelo extrator, com opções para ler o PDF sem o corte na borda (--sem-corte), ler os sobrescritos do .md como algarismos (--sobrescritos) e aplicar ao PDF a tabela de ligaduras do arquivo (--fixar); rotina de revisão, não extrator
- Base: `—`
- Cópia: `extratores/grupo5/g5_conferir.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0533, R6-0547, R6-0549, R6-0554, R6-0565, R6-0572, R6-0585

## grupo5 — `g5_ligaduras_r0533.py`

- Ajuste: g5_ligaduras_r0533.py: tabela de troca das ligaduras do wkhtmltopdf deste arquivo ('8', '%' e U+0014 = ti; 'C' = fí; 'M' = tí; '<' e 'Cedom W' = tti; 'q' sem u = tt), fora dos endereços, aplicada ao .md e, na conferência, ao texto do PDF
- Base: `—`
- Cópia: `extratores/grupo5/g5_ligaduras_r0533.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0533

## grupo5 — `g5_ligaduras_wk.py`

- Ajuste: g5_ligaduras_wk.py: cópia sem mudança do g1_ligaduras_wk.py (grupo 1, lote 2026-12-09), usada só para listar as palavras fora do dicionário português (pyspellchecker) na busca de ligaduras trocadas
- Base: `—`
- Cópia: `extratores/grupo5/g5_ligaduras_wk.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0533, R6-0547

## grupo5 — `onda6_sei_g5_wk.py`

- Ajuste: onda6_sei_g5_wk.py: cópia do onda6_sei_g1_wk.py do grupo 1 (lote 2026-12-09, rodapé '/ pg. N' do wkhtmltopdf) que lê o texto sem o corte na borda da página (TEXT_MEDIABOX_CLIP desligado e clip infinito), para recuperar o fim das linhas que o wkhtmltopdf grava além da margem direita
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/onda6_sei_g5_wk.py`
- Diff: `extratores/grupo5/onda6_sei_g5_wk.py.diff`
- Obras: R6-0533, R6-0547

## grupo5 — `onda6_sei_g5_wk_sobrescrito.py`

- Ajuste: onda6_sei_g5_wk_sobrescrito.py: base onda6_sei_g5_wk.py; chamadas de referência em sobrescrito (letra menor que 85% do corpo, só algarismos, vírgulas e hífens, colada até 6 pt depois de um trecho do corpo) viram algarismos sobrescritos colados à palavra, na linha do corpo, e a opção --gap N muda o espaço entre linhas que abre parágrafo (usado --gap 6, porque as linhas com sobrescrito têm entrelinha maior)
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/onda6_sei_g5_wk_sobrescrito.py`
- Diff: `extratores/grupo5/onda6_sei_g5_wk_sobrescrito.py.diff`
- Obras: R6-0533
