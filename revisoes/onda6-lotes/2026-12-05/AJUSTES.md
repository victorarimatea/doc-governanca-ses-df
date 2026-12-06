# Ajustes de extrator do lote de 2026-12-05

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo10 — `onda6_word_g10.py`

- Ajuste: Opção --lead-fator (fator do espaço entre linhas que abre parágrafo; o repositório usa 1,6, aqui 1,12) e chamada de nota sobrescrita no fim do parágrafo ignorada ao ver se ele fechou (".¹⁰" fecha o parágrafo).
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo10/onda6_word_g10.py`
- Diff: `extratores/grupo10/onda6_word_g10.py.diff`
- Obras: R6-0215, R6-0224

## grupo3 — `onda6_word_g3_continuacao_lista.py`

- Ajuste: Cópia do onda6_word.py com três ajustes: continuação de item de lista com recuo pendente fica no item; margem direita calculada por página (não o maior fim de linha do documento) para decidir fim de parágrafo; linha em negrito logo abaixo de título que chegou à margem direita continua o título.
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo3/onda6_word_g3_continuacao_lista.py`
- Diff: `extratores/grupo3/onda6_word_g3_continuacao_lista.py.diff`
- Obras: R6-0185, R6-0188, R6-0200, R6-0201, R6-0210

## grupo6 — `onda6_sei_g6_wk.py`

- Ajuste: Cópia do onda6_sei.py para PDF exportado pelo SEI com wkhtmltopdf em escala reduzida: conta o espaço gravado como trecho só de espaço (palavras se colavam), desfaz as ligaduras que a fonte Calibri exportou como '0' (ti), 'N' (tí), 'W' (fí) e ';' (ti) entre letras, também na conferência, limita a numeração de item a até 3 dígitos por nível ('2020.' não abre item) e mede as margens em cada página.
- Base: `ferramentas/onda6_sei.py`
- Cópia: `extratores/grupo6/onda6_sei_g6_wk.py`
- Diff: `extratores/grupo6/onda6_sei_g6_wk.py.diff`
- Obras: R6-0273

## grupo9 — `g9_conferencia.py`

- Ajuste: Rotina de revisão (não é extrator): conferência palavra a palavra de um .md contra um ou mais PDFs (documento-mãe e anexos), com as normalizações do onda6_word.py, tirando marcadores, linhas de imagem, texto de figura e títulos editoriais de anexo, e, do PDF, as linhas retiradas e o texto das caixas de fluxograma lidas como texto da figura (--fora).
- Base: `—`
- Cópia: `extratores/grupo9/g9_conferencia.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0214, R6-0223, R6-0225, R6-0227, R6-0264, R6-0265

## grupo9 — `g9_grade_bprs.py`

- Ajuste: Rotina de revisão (não é extrator): monta em Markdown a tabela da escala BPRS-A (páginas 14 a 22 do R6-0227) pela grade de traços (regra 11 do §WORD), uma linha da grade por linha da tabela, notas 0-6 e níveis de descrição separados por ' <br> ' e 'Pergunta-guia' (células mescladas) na primeira coluna.
- Base: `—`
- Cópia: `extratores/grupo9/g9_grade_bprs.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0227
