# Ajustes de extrator do lote de 2026-12-17

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo2 — `g1_juntar.py`

- Ajuste: Rotina g1_juntar.py do grupo 1 (lote 2026-12-09), sem mudança: une as linhas que o wkhtmltopdf grava como parágrafos separados.
- Base: `—`
- Cópia: `extratores/grupo2/g1_juntar.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0674

## grupo2 — `g2_conferir_r0674.py`

- Ajuste: Conferência palavra a palavra do R6-0674 (só a seção Conteúdo; PDF sem rodapé, cabeçalho repetido, números de página, e-mails e círculos 'Ο'; ligaduras trocadas nos dois lados).
- Base: `—`
- Cópia: `extratores/grupo2/g2_conferir_r0674.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0674

## grupo2 — `g2_editar_r0674.py`

- Ajuste: Edição final do R6-0674: títulos, Sumário D3, cronogramas e tabelas 'Ações e Atividades' refeitos, quadros dos informativos (com g2_quadros_r0674.py), figuras e leituras visuais, e-mails omitidos, títulos de anexo e cabeçalhos dos despachos.
- Base: `—`
- Cópia: `extratores/grupo2/g2_editar_r0674.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0674

## grupo2 — `g2_montar_r0674.py`

- Ajuste: Primeira passada do R6-0674: desfaz a ligadura 'ti' gravada como algarismo entre minúsculas (1, 4, 7, 6, 5, 2 conforme o documento), 'OTcio' -> 'Ofício', 'Execu'+U+0018+'va' -> 'Executiva'; tira o rodapé dos despachos, o cabeçalho repetido do relatório e os números de página; junta marcador vazio; une parágrafos com o g1_juntar e uma lista de começos de linha que abrem parágrafo.
- Base: `—`
- Cópia: `extratores/grupo2/g2_montar_r0674.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0674

## grupo2 — `g2_quadros_r0674.py`

- Ajuste: Monta os quadros (informativos) das páginas 19 a 26 a partir das linhas do PDF (círculo 'Ο' e '●' viram '- ', 'OU'/'E' em linha própria, item partido na quebra de página reunido).
- Base: `—`
- Cópia: `extratores/grupo2/g2_quadros_r0674.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0674

## grupo2 — `onda6_sei_g2_wk.py`

- Ajuste: Cópia do extrator do SEI para PDFs exportados pelo wkhtmltopdf (é a cópia onda6_sei_g8_wk.py do grupo 8, lote 2026-12-12, sem mudança de código): tira o rodapé do SEI e lê as tabelas pela grade desenhada.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo2/onda6_sei_g2_wk.py`
- Diff: `extratores/grupo2/onda6_sei_g2_wk.py.diff`
- Obras: R6-0674

## grupo4 — `g1_juntar.py`

- Ajuste: Rotina g1_juntar.py do grupo 1 (lote 2026-12-09), sem mudança: une as linhas que o wkhtmltopdf grava como parágrafos separados.
- Base: `—`
- Cópia: `extratores/grupo4/g1_juntar.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0724

## grupo4 — `g4_conferir_r0724.py`

- Ajuste: Conferência palavra a palavra do Conteúdo Integral contra o PDF, com ligaduras e NFC nos dois lados e sem o cabeçalho editorial do Sumário.
- Base: `—`
- Cópia: `extratores/grupo4/g4_conferir_r0724.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0724

## grupo4 — `g4_editar_r0724.py`

- Ajuste: Edição final do R6-0724: títulos D11, Sumário em tabela D3 com âncoras, junções conferidas na imagem (título, 2.3, 7.2, 7.3.2, 7.5.1, 7.5.4, referências) e níveis de lista.
- Base: `—`
- Cópia: `extratores/grupo4/g4_editar_r0724.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0724

## grupo4 — `g4_ligaduras.py`

- Ajuste: Desfaz as ligaduras da Calibri exportadas como caracteres comuns: E e ; = ti, > e [ = tí, ? = fí (fora de endereços), hlps = https, Admiled = Admitted, Carlof = Carlotti, Eragem = tiragem; usada nos dois lados da conferência.
- Base: `—`
- Cópia: `extratores/grupo4/g4_ligaduras.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0724

## grupo4 — `g4_montar_r0724.py`

- Ajuste: Primeira passada do R6-0724: tira U+200B, desfaz os '###' postos por engano em itens numerados (Sumário, 7.4.2, 7.4.4 item 4, referências) e junta as linhas com g1_juntar, sem juntar o que o original separa (nomes e cargos, 'E' dos critérios da SIM-P, '·').
- Base: `—`
- Cópia: `extratores/grupo4/g4_montar_r0724.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0724

## grupo4 — `onda6_sei_g4_wk.py`

- Ajuste: Cópia do extrator do SEI para PDFs do wkhtmltopdf (é a cópia onda6_sei_g2_wk.py do grupo 2, mesmo lote, sem mudança de código; só o cabeçalho de rastro): rodapé do SEI, tabelas pela grade e junção de tabela entre páginas.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/onda6_sei_g4_wk.py`
- Diff: `extratores/grupo4/onda6_sei_g4_wk.py.diff`
- Obras: R6-0724

## grupo6 — `g6_tabelas_grade_R6-0791.py`

- Ajuste: Rotina escrita para montar as duas tabelas do capítulo IV da NT 10/2020 GEVIST pela grade dos traços desenhados (limites das linhas pelos traços horizontais, divisa das colunas fixa por tabela, células continuadas na página seguinte reunidas); o extrator onda6_sei.py não foi alterado e foi usado para o texto corrido.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo6/g6_tabelas_grade_R6-0791.py`
- Diff: `extratores/grupo6/g6_tabelas_grade_R6-0791.py.diff`
- Obras: R6-0791

## grupo7 — `g7_tabela_cid_r0803.py`

- Ajuste: Script auxiliar g7_tabela_cid_r0803.py (não substitui o extrator): lê as listas da CID-10 das pp. 6-15 e 17-18 caractere a caractere (rawdict), separa as colunas pela linha vertical da grade, junta a descrição em duas linhas à linha do código e marca em negrito os trechos em fonte negrita (o negrito indica código novo ou alterado).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo7/g7_tabela_cid_r0803.py`
- Diff: `extratores/grupo7/g7_tabela_cid_r0803.py.diff`
- Obras: R6-0803

## grupo7 — `g7_tabelas_colunas_r0818.py`

- Ajuste: Script auxiliar g7_tabelas_colunas_r0818.py (não substitui o extrator): monta as células das Tabelas 1 a 3, que não têm grade desenhada, pelas posições das palavras (coluna pela posição horizontal, linha pela faixa vertical definida à mão e conferida na imagem), parágrafos da célula separados por <br>.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo7/g7_tabelas_colunas_r0818.py`
- Diff: `extratores/grupo7/g7_tabelas_colunas_r0818.py.diff`
- Obras: R6-0818

## grupo7 — `onda6_sei_g7_wk.py`

- Ajuste: Cópia do extrator do SEI para PDFs exportados pelo wkhtmltopdf (é a cópia onda6_sei_g2_wk.py do grupo 2 deste lote, que vem das cópias dos grupos 8 e 1, sem mudança de código): tira o rodapé do SEI '<documento> (<nº SEI>) SEI <processo> / pg. N', lê as tabelas pela grade desenhada e junta a tabela que continua na página seguinte.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo7/onda6_sei_g7_wk.py`
- Diff: `extratores/grupo7/onda6_sei_g7_wk.py.diff`
- Obras: R6-0766, R6-0801, R6-0803, R6-0808, R6-0815, R6-0818

## grupo9 — `g9_conferir.py`

- Ajuste: Script auxiliar (não é extrator): conferência palavra a palavra PDF × Markdown, com linhas removidas, regex de cabeçalho/rodapé de impressão, ligaduras extras e exclusão dos marcadores e do texto das figuras.
- Base: `—`
- Cópia: `extratores/grupo9/g9_conferir.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0767, R6-0772, R6-0778, R6-0780, R6-0781, R6-0790, R6-0792, R6-0794, R6-0806

## grupo9 — `g9_montar.py`

- Ajuste: Script auxiliar (não é extrator): monta o .md final (cabeçalho + corpo + Controle de Integridade), normaliza em NFC e valida o YAML e o id no nome do arquivo.
- Base: `—`
- Cópia: `extratores/grupo9/g9_montar.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0767, R6-0772, R6-0778, R6-0780, R6-0781, R6-0790, R6-0792, R6-0794, R6-0806

## grupo9 — `onda6_sei_g9_ctl.py`

- Ajuste: Cópia de ferramentas/onda6_sei.py com a tabela LIGADURAS ampliada para os caracteres de controle que o Firefox/cairo grava no lugar das ligaduras (\x01 e \x02 = "ti", \x03 = "tt"), e a conferência lendo o PDF pelo rawdict.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo9/onda6_sei_g9_ctl.py`
- Diff: `extratores/grupo9/onda6_sei_g9_ctl.py.diff`
- Obras: R6-0778

## grupo9 — `onda6_sei_g9_wk.py`

- Ajuste: Cópia do onda6_sei_g2_wk.py do grupo 2 (mesmo lote), sem mudança de código: retira o rodapé do SEI ("<Tipo> N (doc) SEI <processo> / pg. N") dos PDFs exportados pelo SEI (wkhtmltopdf) e lê as tabelas pela grade desenhada.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo9/onda6_sei_g9_wk.py`
- Diff: `extratores/grupo9/onda6_sei_g9_wk.py.diff`
- Obras: R6-0772, R6-0780, R6-0781, R6-0794, R6-0806
