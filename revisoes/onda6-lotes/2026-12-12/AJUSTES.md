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

---

## Segunda execução de 12/12/2026 (grupos 6 a 10, v1.80.0)

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

### grupo10 — `R6-0677-trocas.json`

- Ajuste: Tabela de trocas de ligadura do R6-0677 (':' entre letras e U+0015 = 'ti'), aplicada ao corpo e ao texto do PDF na conferência; não é extrator.
- Base: `—`
- Cópia: `extratores/grupo10/R6-0677-trocas.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0677

### grupo10 — `R6-0678-trocas.json`

- Ajuste: Tabela de trocas de ligadura do R6-0678 ('?' e ';' entre letras = 'ti', fora do endereço php?acao), aplicada ao corpo e ao texto do PDF na conferência; não é extrator.
- Base: `—`
- Cópia: `extratores/grupo10/R6-0678-trocas.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0678

### grupo10 — `g10_conferir.py`

- Ajuste: Conferência palavra a palavra do .md pronto contra o PDF (cópia sem mudança da rotina g4_conferir.py do grupo 4, lote 2026-12-09); não é extrator.
- Base: `revisoes/onda6-lotes/2026-12-09/extratores/grupo4/g4_conferir.py`
- Cópia: `extratores/grupo10/g10_conferir.py`
- Diff: `extratores/grupo10/g10_conferir.py.diff`
- Obras: R6-0642, R6-0662, R6-0665, R6-0666, R6-0672, R6-0676, R6-0677, R6-0678, R6-0682, R6-0683, R6-0684, R6-0685, R6-0695, R6-0696, R6-0697

### grupo10 — `g10_montar.py`

- Ajuste: Montagem do .md (cabeçalho escrito à mão + corpo revisado + Controle de Integridade, em NFC, com validação do YAML); não é extrator.
- Base: `—`
- Cópia: `extratores/grupo10/g10_montar.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0642, R6-0662, R6-0665, R6-0666, R6-0672, R6-0676, R6-0677, R6-0678, R6-0682, R6-0683, R6-0684, R6-0685, R6-0695, R6-0696, R6-0697

### grupo10 — `g10_suspeitos.py`

- Ajuste: Varredura de palavras suspeitas de ligadura trocada (cópia sem mudança da rotina g4_suspeitos.py do grupo 4, lote 2026-12-09); não é extrator.
- Base: `revisoes/onda6-lotes/2026-12-09/extratores/grupo4/g4_suspeitos.py`
- Cópia: `extratores/grupo10/g10_suspeitos.py`
- Diff: `extratores/grupo10/g10_suspeitos.py.diff`
- Obras: R6-0642, R6-0662, R6-0677, R6-0678, R6-0683, R6-0684, R6-0695, R6-0697

### grupo10 — `onda6_sei_g10_wk.py`

- Ajuste: Extrator dos PDFs exportados pelo SEI com wkhtmltopdf: cópia sem mudança de onda6_sei_g5_wk.py (grupo 5, mesmo lote), que retira o rodapé do SEI em cada página, lê o texto além da margem direita e as tabelas pela grade desenhada.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo10/onda6_sei_g10_wk.py`
- Diff: `extratores/grupo10/onda6_sei_g10_wk.py.diff`
- Obras: R6-0642, R6-0662, R6-0677, R6-0678, R6-0683, R6-0684, R6-0695, R6-0697

### grupo6 — `R6-0559-capa-oculta.txt`

- Ajuste: R6-0559-capa-oculta.txt: lista das linhas da camada de texto escondida da capa do R6-0559 (texto preto sob as molduras e branco sob os logotipos), descontadas do PDF na conferência palavra a palavra (--descontar)
- Base: `—`
- Cópia: `extratores/grupo6/R6-0559-capa-oculta.txt`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0559

### grupo6 — `g6_conferir.py`

- Ajuste: g6_conferir.py: cópia do g5_conferir.py do grupo 5 (rotina de revisão, não extrator) com duas opções novas: --mapa aplica ao texto do PDF a troca de ligaduras do g6_ligaduras.py, e --hifen-condicional retira do PDF o U+00AD e junta as partes da palavra, como no .md
- Base: `—`
- Cópia: `extratores/grupo6/g6_conferir.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0559, R6-0680, R6-0693, R6-0694

### grupo6 — `g6_guia_mip.py`

- Ajuste: g6_guia_mip.py: extrator novo para o PDF do InDesign do Guia de MIPs: texto na ordem do conteúdo dentro da linha (desfaz as letras deslocadas nas células), hífen condicional retirado, tabelas pela grade de traços escuros com células mescladas (inclusive as de uma linha só que o find_tables não acha), parágrafos pelo espaço típico da página, níveis de lista pelo recuo, títulos pelo corpo de 30 pt e pela numeração em maiúsculas, tabela continuada entre páginas unida e tabelas empilhadas de três colunas voltando a duas
- Base: `—`
- Cópia: `extratores/grupo6/g6_guia_mip.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0559

### grupo6 — `g6_ligaduras.py`

- Ajuste: g6_ligaduras.py: script auxiliar novo que troca as ligaduras da Calibri gravadas pelo SEI como algarismo ou letra (R6-0694: '3' = ti, 'F' = tí; R6-0680: '2' e '1' = ti), só entre letras minúsculas ou no começo da palavra quando o resultado está no dicionário português, nunca em endereços nem em códigos com maiúsculas; aplicado ao .md e, na conferência, ao texto do PDF
- Base: `—`
- Cópia: `extratores/grupo6/g6_ligaduras.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0680, R6-0694

### grupo6 — `onda6_sei_g6_wk.py`

- Ajuste: onda6_sei_g6_wk.py: cópia sem mudança do onda6_sei_g5_wk.py do grupo 5 (mesmo lote), que tira o rodapé do SEI '<documento> (<nº SEI>) SEI <processo> / pg. N' dos PDFs exportados pelo SEI (wkhtmltopdf, PDFium) e lê o texto sem o corte na borda da página
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo6/onda6_sei_g6_wk.py`
- Diff: `extratores/grupo6/onda6_sei_g6_wk.py.diff`
- Obras: R6-0680, R6-0693, R6-0694

### grupo7 — `onda6_sei_g7_ligaduras_wkhtml.py`

- Ajuste: Cópia de onda6_sei.py que lê o texto caractere a caractere (rawdict) e troca 'F', 'G', 'W' e '`' pelas ligaduras 'ti', 'tí', 'ft' e 'fí' quando a largura do glifo é a da ligadura (PDF do SEI exportado pelo wkhtmltopdf com Calibri), e o caractere de controle U+0015 da Calibri itálica por 'ti'; aplica a mesma troca ao texto do PDF na conferência.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo7/onda6_sei_g7_ligaduras_wkhtml.py`
- Diff: `extratores/grupo7/onda6_sei_g7_ligaduras_wkhtml.py.diff`
- Obras: R6-0615

### grupo8 — `g1_juntar.py`

- Ajuste: Rotina g1_juntar.py do grupo 1 (lote 2026-12-09), sem mudança: une as linhas que o wkhtmltopdf grava como parágrafos separados, com lista de exceções.
- Base: `—`
- Cópia: `extratores/grupo8/g1_juntar.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0646, R6-0679, R6-0681

### grupo8 — `g1_ligaduras_wk.py`

- Ajuste: Rotina g1_ligaduras_wk.py do grupo 1 (lote 2026-12-09), sem mudança: aplica a tabela de troca das ligaduras da Calibri por arquivo e lista palavras suspeitas com o pyspellchecker.
- Base: `—`
- Cópia: `extratores/grupo8/g1_ligaduras_wk.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0646, R6-0679, R6-0681

### grupo8 — `g8_conferir.py`

- Ajuste: Conferência palavra a palavra do Markdown pronto contra o PDF (só a seção Conteúdo, sem marcadores, imagens e texto de figura), com linhas retiradas, tabela de trocas de ligadura, páginas e recortes de página.
- Base: `—`
- Cópia: `extratores/grupo8/g8_conferir.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0623, R6-0645, R6-0646, R6-0654, R6-0655, R6-0667, R6-0679, R6-0681, R6-0692

### grupo8 — `onda6_sei_g8_wk.py`

- Ajuste: Cópia do extrator do SEI para PDFs exportados pelo wkhtmltopdf (é a cópia onda6_sei_g1_wk.py do grupo 1, lote 2026-12-09, sem mudança de código): tira o rodapé do SEI, lê tabelas pela grade desenhada e aceita --paginas.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo8/onda6_sei_g8_wk.py`
- Diff: `extratores/grupo8/onda6_sei_g8_wk.py.diff`
- Obras: R6-0623, R6-0646, R6-0654, R6-0655, R6-0679, R6-0681, R6-0692

### grupo9 — `onda6_sei_g9.py`

- Ajuste: Cópia do extrator SEI (a partir da cópia do grupo 6 do mesmo lote, que lê tabelas pela grade e retira o rodapé do wkhtmltopdf) que põe as figuras de conteúdo no fluxo do texto com marcador, link e espaço para leitura visual, continua o parágrafo quando a linha chega à margem direita (--linha-cheia, referências em corpo 10) e não transforma em tabela a moldura de uma célula só.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo9/onda6_sei_g9.py`
- Diff: `extratores/grupo9/onda6_sei_g9.py.diff`
- Obras: R6-0628, R6-0629, R6-0631, R6-0632, R6-0633, R6-0634, R6-0636, R6-0650, R6-0651, R6-0652, R6-0686
