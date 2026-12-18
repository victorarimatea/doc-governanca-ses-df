# Ajustes de extrator do lote de 2026-12-18

Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia
usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.

## grupo1 — `onda6_word_g1_marca_dagua.py`

- Ajuste: Linhas de texto giradas (direção diagonal) com fonte de 40 pt ou mais — o carimbo 'REVOGADO' dos PDFs 'marcados' da página de revogados — saem do corpo e são descontadas do PDF na conferência.
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo1/onda6_word_g1_marca_dagua.py`
- Diff: `extratores/grupo1/onda6_word_g1_marca_dagua.py.diff`
- Obras: R6-0259

## grupo2 — `g2_fluxogramas_anexo.py`

- Ajuste: Script próprio para o anexo de fluxogramas R6-0242: nas páginas com 5 ou mais caixas preenchidas, recorta o fluxograma em 200 dpi, escreve o marcador e lista o texto de cada caixa em ordem de leitura; nas páginas de notas, o número sobrescrito abre nota nova. Usado porque o onda6_word.py tomava os números de nota do topo da página como número de página (13 removidos).
- Base: `—`
- Cópia: `extratores/grupo2/g2_fluxogramas_anexo.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0241

## grupo2 — `g2_tirar_marca_revogado.py`

- Ajuste: Retira do PDF, antes da extração, o último fluxo de conteúdo de cada página quando ele é só a marca d'água 'REVOGADO' (Calibri-Bold 100 pt girada 45°, laranja, acrescentada pelo iLovePDF nos PDFs 'marcados' da página de revogados da CPPAS); a extração com ferramentas/onda6_word.py, sem alteração, é feita sobre a cópia limpa. A diferença de texto entre original e cópia é só a palavra 'revogado' uma vez por página.
- Base: `—`
- Cópia: `extratores/grupo2/g2_tirar_marca_revogado.py`
- Diff: `(base não informada ou inexistente: sem diff)`
- Obras: R6-0239, R6-0241, R6-0245, R6-0256

## grupo3 — `onda6_word_g3_carimbo.py`

- Ajuste: Tira do conteúdo de cada página o carimbo diagonal 'REVOGADO' (texto de 100 pt girado 45°) antes da extração e o desconta na conferência.
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo3/onda6_word_g3_carimbo.py`
- Diff: `extratores/grupo3/onda6_word_g3_carimbo.py.diff`
- Obras: R6-0237, R6-0246, R6-0249, R6-0258

## grupo4 — `onda6_word_g4_sem_marca_revogado.py`

- Ajuste: Retira da página, só na memória, o bloco de texto da marca diagonal "REVOGADO" (fonte de 100 pt com matriz girada 45°) antes da extração, para que as letras da marca não entrem no texto nem nas células das tabelas.
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo4/onda6_word_g4_sem_marca_revogado.py`
- Diff: `extratores/grupo4/onda6_word_g4_sem_marca_revogado.py.diff`
- Obras: R6-0250

## grupo5 — `onda6_word_g5_carimbo.py`

- Ajuste: Linhas de texto giradas (direção diagonal) com fonte de 40 pt ou mais — o carimbo "REVOGADO" das versões marcadas da CPPAS — saem do corpo e suas palavras são descontadas do PDF na conferência; sem o ajuste, o carimbo entrava colado a palavras do texto ("REVOGADO6").
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo5/onda6_word_g5_carimbo.py`
- Diff: `extratores/grupo5/onda6_word_g5_carimbo.py.diff`
- Obras: R6-0243, R6-0253, R6-0254

## grupo5 — `onda6_word_g5_carimbo_sobrescrito.py`

- Ajuste: Mesmo ajuste do carimbo e, além dele, trecho com fonte menor que 7,5 pt, pelo menos 3 pt menor que o trecho anterior e formado só por algarismos, vírgula ou hífen vira sobrescrito mesmo sem estar elevado (chamadas de nota e de referência na linha de base, como "MS1" e "equipe3").
- Base: `ferramentas/onda6_word.py`
- Cópia: `extratores/grupo5/onda6_word_g5_carimbo_sobrescrito.py`
- Diff: `extratores/grupo5/onda6_word_g5_carimbo_sobrescrito.py.diff`
- Obras: R6-0236
