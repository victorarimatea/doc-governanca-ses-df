# Ajustes de extrator do lote de 2026-12-09

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo1 — `g1_0363_montar.py`

- Ajuste: g1_0363_juntar.py, g1_0363_pos.py, g1_0363_anexo2.py e g1_0363_montar.py: rotinas próprias da R6-0363 (78 junções revistas, títulos, títulos de tabela em negrito, recuperação do texto fora da página na p. 3, Anexo 2, montagem final)
- Base: `—`
- Cópia: `extratores/grupo1/g1_0363_montar.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0363

## grupo1 — `g1_anexo_md.py`

- Ajuste: g1_anexo_md.py: monta o Markdown do Anexo 1 (tabela por grupo com cabeçalho editorial, faixas azuis em negrito, critérios por letra, descritivo da coluna 6) e retira as 14 linhas repetidas pelo wkhtmltopdf na quebra de página
- Base: `—`
- Cópia: `extratores/grupo1/g1_anexo_md.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0363

## grupo1 — `g1_anexo_planilha.py`

- Ajuste: g1_anexo_planilha.py: lê o Anexo 1 (planilha paisagem do wkhtmltopdf) caractere a caractere, separa as seis colunas fixas, grupos, níveis e linhas pelos traços horizontais e a prioridade pela cor de preenchimento
- Base: `—`
- Cópia: `extratores/grupo1/g1_anexo_planilha.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0363

## grupo1 — `g1_conferir.py`

- Ajuste: g1_conferir.py: conferência palavra a palavra com a normalização dos extratores, tirando o rodapé do SEI só quando é a última linha da página e linhas de impressão por expressão regular
- Base: `—`
- Cópia: `extratores/grupo1/g1_conferir.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0363

## grupo1 — `g1_curtas_pos.py`

- Ajuste: g1_curtas_pos.py: rotina de montagem das seis notas curtas do grupo 1 (ordem de linhas, títulos D11, junções forçadas, quadro sem grade da R6-0443 montado à mão, trocas de ligadura)
- Base: `—`
- Cópia: `extratores/grupo1/g1_curtas_pos.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0430, R6-0438, R6-0443, R6-0511, R6-0512, R6-0515

## grupo1 — `g1_juntar.py`

- Ajuste: g1_juntar.py: une os parágrafos que o wkhtmltopdf grava linha a linha (anterior sem pontuação final e seguinte que não abre item), com lista de exceções e de junções forçadas revistas uma a uma
- Base: `—`
- Cópia: `extratores/grupo1/g1_juntar.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0438, R6-0511, R6-0512, R6-0515

## grupo1 — `g1_ligaduras_wk.py`

- Ajuste: g1_ligaduras_wk.py: tabela de troca por arquivo para as ligaduras da Calibri que o wkhtmltopdf grava como outro caractere ('ti' como '1', ';', '5', 'D', '?', '.', tabulação; 'tí' como '2', 'K'; 'tt' como 'T'; 'fí' como 'O'), só entre minúsculas (ou com o resultado no dicionário pyspellchecker pt), nunca em endereços
- Base: `—`
- Cópia: `extratores/grupo1/g1_ligaduras_wk.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0438, R6-0511, R6-0512, R6-0515

## grupo1 — `onda6_sei_g1_wk.py`

- Ajuste: onda6_sei_g1_wk.py: cópia derivada da onda6_sei_g1_grade.py do grupo 1 de 08/12/2026 (tabelas do SEI pela grade desenhada) que, para os PDFs exportados pelo wkhtmltopdf, tira o rodapé do SEI '(nº) SEI processo / pg. N', tira U+202C/U+202D, desfaz a ligadura 'ti' gravada como '=' (fora de endereços), junta a tabela que continua na página seguinte e, com --quebra-autor, abre parágrafo quando a primeira palavra da linha caberia na anterior; --paginas limita as páginas lidas
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo1/onda6_sei_g1_wk.py`
- Diff: `extratores/grupo1/onda6_sei_g1_wk.py.diff`
- Obras: R6-0363, R6-0511, R6-0515

## grupo2 — `R6-0364-removidos.txt`

- Ajuste: Insumo da conferência: linhas de cabeçalho e rodapé de impressão retiradas da nota (Chrome), do Anexo 1 (Firefox) e rodapés 'Página N' das planilhas.
- Base: `—`
- Cópia: `extratores/grupo2/R6-0364-removidos.txt`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0364

## grupo2 — `R6-0365-trocas.json`

- Ajuste: Insumo da conferência: trocas de ligadura do Anexo 1 (R6-0365, Firefox): '(' = ti ('Diagnós(co', 'descri(vo').
- Base: `—`
- Cópia: `extratores/grupo2/R6-0365-trocas.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0364

## grupo2 — `g2_conf.py`

- Ajuste: Rotina de revisão do lote de 08/12/2026 (grupo 2), reutilizada sem alteração: conferência palavra a palavra do Conteúdo Integral Transcrito contra vários PDFs.
- Base: `—`
- Cópia: `extratores/grupo2/g2_conf.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0364

## grupo2 — `g2_fix_r60364.py`

- Ajuste: Rotina de revisão (não é extrator): correções manuais da nota R6-0364 depois do extrator de grade (linhas de tabela partidas na quebra de página, continuações de tabela juntadas, subitens #### dos grupos, CID-10 um por linha, sobrescritos, segundo nível de lista, formulário em parágrafos, asteriscos escapados).
- Base: `—`
- Cópia: `extratores/grupo2/g2_fix_r60364.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0364

## grupo2 — `g2_fix_r60444.py`

- Ajuste: Rotina de revisão (não é extrator): correções manuais da R6-0444 depois do onda6_word.py (quadro de classificação de risco montado contra a imagem, títulos 4.1/6.1/6.2, segundo nível de lista, número e data separados, endereço de conferência reunido).
- Base: `—`
- Cópia: `extratores/grupo2/g2_fix_r60444.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0444

## grupo2 — `g2_fix_r60445.py`

- Ajuste: Rotina de revisão (não é extrator): retira o rodapé do wkhtmltopdf colado ao texto, reúne os parágrafos partidos, marca os títulos e acrescenta os dois fluxogramas (R6-0446, R6-0447) com o texto lido na imagem.
- Base: `—`
- Cópia: `extratores/grupo2/g2_fix_r60445.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0445

## grupo2 — `g2_montar_r60364.py`

- Ajuste: Rotina de revisão (não é extrator): monta a nota com os Anexos 1 a 7, insere o marcador e a imagem do fluxo do Anexo 2 e corrige a ordem de leitura da psiquiatria perinatal no Anexo 6.
- Base: `—`
- Cópia: `extratores/grupo2/g2_montar_r60364.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0364

## grupo2 — `g2_planilha_nt10.py`

- Ajuste: Extrator próprio para as planilhas do Excel dos Anexos 2 a 7 da NT 10/2023 DUAEC: colunas fixas por perfil, faixas pelas bordas da coluna da condição, blocos de serviço, linhas de critério pelas bordas, preenchimentos e células coloridas de prioridade, rótulos girados como '_Rótulo vertical:_', rótulos de prioridade em negrito, coluna do descritivo/CID depois da última linha de critério que acompanha, tabelas de códigos em Markdown, continuação de linha larga na coluna da linha anterior; conferência zero nos seis anexos.
- Base: `—`
- Cópia: `extratores/grupo2/g2_planilha_nt10.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0364

## grupo2 — `onda6_sei_g1_grade.py`

- Ajuste: Cópia do grupo 1 do lote de 08/12/2026, usada sem alteração na nota: tabelas do SEI impresso pelo Chrome lidas pela grade desenhada (60 grades, conferência zero).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo2/onda6_sei_g1_grade.py`
- Diff: `extratores/grupo2/onda6_sei_g1_grade.py.diff`
- Obras: R6-0364

## grupo3 — `onda6_montar_g3.py`

- Ajuste: Montagem das cinco seções do .md e validação do YAML (rotina do grupo 3).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/onda6_montar_g3.py`
- Diff: `extratores/grupo3/onda6_montar_g3.py.diff`
- Obras: R6-0424, R6-0426, R6-0427, R6-0428, R6-0433, R6-0448, R6-0449, R6-0450, R6-0451, R6-0452, R6-0453, R6-0454, R6-0455, R6-0456, R6-0457, R6-0458, R6-0459

## grupo3 — `onda6_tabelas_g3.py`

- Ajuste: Rotinas do grupo 3 depois do extrator: tabelas sem grade pelas posições das palavras, células de tabelas com grade pelas palavras e marcadores, conferência palavra a palavra do .md final contra o PDF.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/onda6_tabelas_g3.py`
- Diff: `extratores/grupo3/onda6_tabelas_g3.py.diff`
- Obras: R6-0424, R6-0426, R6-0427, R6-0428, R6-0433, R6-0448, R6-0449, R6-0450, R6-0451, R6-0452, R6-0453, R6-0454, R6-0455, R6-0456, R6-0457, R6-0458, R6-0459

## grupo3 — `onda6_wk_g3.py`

- Ajuste: wkhtmltopdf: trocas de ligadura por arquivo aplicadas aos dois lados da conferência, junção dos parágrafos partidos pela margem esquerda da linha no PDF, separação dos CIDs e títulos numerados (rotina do grupo 3).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/onda6_wk_g3.py`
- Diff: `extratores/grupo3/onda6_wk_g3.py.diff`
- Obras: R6-0433, R6-0454, R6-0455

## grupo4 — `g4_conferir.py`

- Ajuste: Rotina de revisão (não é extrator), reutilizada sem mudança do lote de 08/12/2026: conferência palavra a palavra do .md pronto (Conteúdo Integral sem marcação, imagens e texto de figuras) contra o texto do PDF sem as linhas retiradas (--removidos: cabeçalho e rodapé de impressão e o rodapé '… / pg. N' do SEI exportado), com ligaduras desfeitas, NFKC e lista opcional de trocas (--trocas) aplicada ao PDF.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_conferir.py`
- Diff: `extratores/grupo4/g4_conferir.py.diff`
- Obras: R6-0460, R6-0461, R6-0462, R6-0465, R6-0469, R6-0496, R6-0499, R6-0500, R6-0501

## grupo4 — `g4_suspeitos.py`

- Ajuste: Rotina de revisão (não é extrator), reutilizada sem mudança do lote de 08/12/2026: lista palavras suspeitas de ligadura trocada do wkhtmltopdf (caractere de controle, 'ơ', maiúscula ou algarismo no meio de palavra minúscula, palavra fora do dicionário pyspellchecker).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_suspeitos.py`
- Diff: `extratores/grupo4/g4_suspeitos.py.diff`
- Obras: R6-0460, R6-0461, R6-0462, R6-0465, R6-0469, R6-0496, R6-0499, R6-0500, R6-0501

## grupo4 — `g4_trocas_R6-0465.json`

- Ajuste: Lista de trocas de ligadura do PDF R6-0465 (wkhtmltopdf/Calibri: 'E' = ti entre minúsculas, 'compaMvel', 'Psicas', 'Sche_no', 'Polí-cas', 'ar-go', 'ins-tuído'), aplicada ao corpo extraído pelo onda6_sei.py e ao texto do PDF na conferência (g4_conferir.py --trocas); 69 trocas.
- Base: `—`
- Cópia: `extratores/grupo4/g4_trocas_R6-0465.json`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0465

## grupo5 — `R6-0516-trocas.json`

- Ajuste: Tabela de trocas de ligadura do wkhtmltopdf para o R6-0516 ('=' e '0' = ti, 'F' = tí, '\\' = fí), aplicada ao corpo e ao texto do PDF na conferência
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/R6-0516-trocas.json`
- Diff: `extratores/grupo5/R6-0516-trocas.json.diff`
- Obras: R6-0516

## grupo5 — `g5_aplicar_quebras.py`

- Ajuste: Candidatos a quebra de parágrafo (linha terminada em . ; : seguida de linha que começa por maiúscula ou número, colada pelo extrator) e aplicação das quebras confirmadas
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/g5_aplicar_quebras.py`
- Diff: `extratores/grupo5/g5_aplicar_quebras.py.diff`
- Obras: R6-0531

## grupo5 — `g5_juntar_sobrescritos.py`

- Ajuste: Junção de parágrafos partidos por chamada de referência sobrescrita solta, recolocada como <sup>
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/g5_juntar_sobrescritos.py`
- Diff: `extratores/grupo5/g5_juntar_sobrescritos.py.diff`
- Obras: R6-0531

## grupo5 — `g5_quebras.py`

- Ajuste: Listagem dos candidatos a quebra usada pela rotina de aplicação
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/g5_quebras.py`
- Diff: `extratores/grupo5/g5_quebras.py.diff`
- Obras: R6-0531

## grupo5 — `g5_tabelas_r0524.py`

- Ajuste: Rotina própria das tabelas do R6-0524: grade lida dos traços desenhados, palavras de get_text('words') atribuídas pelo centro, linhas partidas entre páginas reunidas e células de CID mescladas na primeira linha (find_tables perdia a última linha de cada página e a coluna CID da p. 9)
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/g5_tabelas_r0524.py`
- Diff: `extratores/grupo5/g5_tabelas_r0524.py.diff`
- Obras: R6-0524

## grupo5 — `g5_wk.py`

- Ajuste: Rotina g2_wk.py do grupo 2 do lote de 08/12/2026 (notas exportadas pelo SEI com wkhtmltopdf: parágrafo pela margem direita, rodapé '/ pg. N' retirado, tabela de trocas por arquivo), usada sem mudança numa cópia do grupo 5
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo5/g5_wk.py`
- Diff: `extratores/grupo5/g5_wk.py.diff`
- Obras: R6-0516
