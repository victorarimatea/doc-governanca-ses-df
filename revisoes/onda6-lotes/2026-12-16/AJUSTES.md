# Ajustes de extrator do lote de 2026-12-16

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo1 — `onda6_word_g1_zwsp.py`

- Ajuste: U+200B (espaço de largura zero que o Google Docs põe em cada troca de estilo, inclusive no meio da palavra) passa a ser apagado em vez de virar espaço (linha 152 da cópia)
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo1/onda6_word_g1_zwsp.py`
- Diff: `extratores/grupo1/onda6_word_g1_zwsp.py.diff`
- Obras: R6-0616

## grupo2 — `R6-0728-trocas.json`

- Ajuste: Tabela de trocas aplicada ao corpo e ao texto do PDF na conferência: 'anti nflamatórios' → 'antiinflamatórios' (letra perdida na ligadura da camada de texto).
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo2/R6-0728-trocas.json`
- Diff: `extratores/grupo2/R6-0728-trocas.json.diff`
- Obras: R6-0728

## grupo2 — `R6-0731-trocas.json`

- Ajuste: Tabela de trocas da ligadura 'tí' gravada como 'ơ' no R6-0731 ('cienơﬁcos' = científicos), aplicada ao corpo e ao texto do PDF na conferência.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo2/R6-0731-trocas.json`
- Diff: `extratores/grupo2/R6-0731-trocas.json.diff`
- Obras: R6-0731

## grupo2 — `R6-0737-trocas.json`

- Ajuste: Tabela de trocas das ligaduras do wkhtmltopdf no R6-0737 ('2' entre letras = ti; 'beneFcio' = benefício), aplicada ao corpo e ao texto do PDF na conferência.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo2/R6-0737-trocas.json`
- Diff: `extratores/grupo2/R6-0737-trocas.json.diff`
- Obras: R6-0737

## grupo2 — `g2_conferir.py`

- Ajuste: Rotina de revisão (não é extrator): conferência palavra a palavra do Conteúdo contra o PDF, cópia sem mudança da g4_conferir.py do grupo 4 (lote 2026-12-09).
- Base: `revisoes/onda6-lotes/2026-12-09/extratores/grupo4/g4_conferir.py`
- Cópia: `extratores/grupo2/g2_conferir.py`
- Diff: `extratores/grupo2/g2_conferir.py.diff`
- Obras: R6-0710, R6-0712, R6-0715, R6-0718, R6-0728, R6-0731, R6-0735, R6-0737, R6-0745, R6-0755, R6-0758

## grupo2 — `g2_montar.py`

- Ajuste: Rotina de montagem (não é extrator): cópia da g10_montar.py do grupo 10 (lote 2026-12-12) com a opção --ocr; junta cabeçalho, corpo revisado e Controle de Integridade em NFC e valida o YAML.
- Base: `revisoes/onda6-lotes/2026-12-12/extratores/grupo10/g10_montar.py`
- Cópia: `extratores/grupo2/g2_montar.py`
- Diff: `extratores/grupo2/g2_montar.py.diff`
- Obras: R6-0710, R6-0712, R6-0715, R6-0718, R6-0728, R6-0731, R6-0735, R6-0737, R6-0738, R6-0745, R6-0755, R6-0758

## grupo3 — `g3_negrito_niveis.py`

- Ajuste: Script auxiliar aplicado depois do extrator: alinha caractere a caractere o corpo com o PDF para marcar com ** o negrito do original, dar o nível dos itens de lista pela posição horizontal no PDF e escapar o asterisco literal, sem mudar palavras.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/g3_negrito_niveis.py`
- Diff: `extratores/grupo3/g3_negrito_niveis.py.diff`
- Obras: R6-0730, R6-0736

## grupo3 — `onda6_sei_g3_lig_ti.py`

- Ajuste: Desfaz a ligadura 'tí' que a fonte Calibri de alguns PDFs do SEI grava como 'ơ' (U+01A1), no corpo e no texto do PDF usado na conferência.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo3/onda6_sei_g3_lig_ti.py`
- Diff: `extratores/grupo3/onda6_sei_g3_lig_ti.py.diff`
- Obras: R6-0730

## grupo4 — `g4_conferir.py`

- Ajuste: Rotina de revisão aplicada depois do extrator (não altera extração): conferência palavra a palavra entre o texto do PDF (sem as linhas que casam com padrões dados, como o rodapé '/ pg. N' do SEI e o cabeçalho e rodapé de impressão do navegador) e o Conteúdo Integral do Markdown, com ligaduras desfeitas e marcação Markdown descontada.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_conferir.py`
- Diff: `extratores/grupo4/g4_conferir.py.diff`
- Obras: R6-0698, R6-0709, R6-0720, R6-0721, R6-0723, R6-0726, R6-0727, R6-0742, R6-0744, R6-0753

## grupo4 — `g4_negrito.py`

- Ajuste: Rotina de revisão aplicada depois do extrator: alinha palavra a palavra o corpo extraído com os trechos do PDF e marca com ** as sequências em negrito do original (§SEI, regra 3), sem mudar palavras.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_negrito.py`
- Diff: `extratores/grupo4/g4_negrito.py.diff`
- Obras: R6-0698, R6-0709, R6-0720, R6-0721, R6-0723, R6-0726, R6-0727, R6-0742, R6-0744, R6-0753

## grupo4 — `g4_refs_0727.py`

- Ajuste: Rotina de revisão só da R6-0727: remonta a lista de referências bibliográficas pela linha de base dos trechos do PDF (número da referência na margem esquerda), desfazendo a ligadura 'ƫ' (tti), porque o extrator misturava referências vizinhas.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo4/g4_refs_0727.py`
- Diff: `extratores/grupo4/g4_refs_0727.py.diff`
- Obras: R6-0727

## grupo5 — `g5_conferir.py`

- Ajuste: Rotina de conferência palavra a palavra do grupo 5 (não é extrator): Conteúdo Integral sem marcação Markdown, imagens e texto de figura contra o texto do PDF sem as linhas retiradas, com ligaduras desfeitas, NFC/NFKC e, com --ti, troca por 'ti' dos caracteres que o wkhtmltopdf/Calibri grava no lugar da ligadura.
- Base: `—`
- Cópia: `extratores/grupo5/g5_conferir.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0699, R6-0701, R6-0703, R6-0708, R6-0711, R6-0713, R6-0714, R6-0722, R6-0729, R6-0739, R6-0743, R6-0746, R6-0750
