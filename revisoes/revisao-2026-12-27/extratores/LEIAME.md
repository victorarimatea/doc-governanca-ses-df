# Rastro da revisão semanal de 27/12/2026

Ferramentas usadas nesta revisão (AUTONOMIA.md §2; rastro dos extratores, item RASTRO-ONDA6-L3). Os caminhos da pasta de trabalho são passados como argumento; nenhum caminho absoluto fica gravado.

| Arquivo | Para quê |
|---|---|
| `anvisa_md.py`, `conferir.py` | Cópias sem mudança das ferramentas de 20/12/2026 (`revisoes/revisao-2026-12-20/extratores/`): página "abrirTextoAto" da AnvisaLegis → corpo Markdown e PDF; conferência palavra a palavra |
| `montar_rdc986.py` | Front matter, ficha, observações e integridade da RDC ANVISA nº 986/2025 (R7-21) |
| `imdrf_n88.py`, `imdrf_n88_ajustes.py` | IMDRF N88 (PDF do Word/Acrobat): corpo da versão EN pelas linhas visuais, títulos pelo tamanho da fonte, chamadas de nota como sobrescritos e notas em `<sub>`; ajustes de forma sem mudar palavra (título da capa, Sumário em tabela, princípio 9, parágrafo do princípio 7 que continua na página 8) |
| `conferir_notas.py` | Conferência palavra a palavra com chamadas de nota: separa os dígitos colados ao fim de uma palavra no PDF ("purpose1") e os sobrescritos do Markdown; retira o número de página pela posição (abaixo de y = 780) |
| `montar_n88.py` | Par EN/PT do IMDRF N88 (R7-11). A tradução PT foi escrita bloco a bloco sobre a versão EN e conferida pela mesma sequência de 58 blocos |
| `DODF-PORTARIA-SESDF-542-2025-materia.txt`, `montar_p542.py` | Portaria SES-DF nº 542/2025 (R7-20): texto da matéria do DODF (um parágrafo por linha, `[C] ` = centralizado), copiado do navegador do aplicativo Claude no computador do Victor; SHA-256 do texto sem as marcas, unido por quebra de linha: `65d45e4b…d657fc`, igual ao calculado na página |
| `assinatura_palavras.py` | Assinatura da Seção 4 (total de palavras e SHA-256 da lista ordenada "palavra:contagem") e hash por balde de primeira letra, para comparar com a matéria do DODF no navegador sem copiar o texto (§SINJ, regra 8-A) |
| `vigencia_sesdf.py` | Versão 1.1 das Portarias SES-DF 117/2026, 252/2024 e 434/2024 (linha de conferência, `status_documental`, `vigencia`). Depois dele, à mão: `vigencia.inicio` das três, a linha de sublinhados da 117/2026, as tabelas FF e CE da 252/2024, e nesta as ligaduras "ﬁ" e a nota partida "Legendas de 3 horas…" (ETAPA 2) |
| `reclassificar_v2_5.py` | Taxonomia v2.5: temas novos em 18 documentos (só a linha `temas`) |

Como a comparação com o DODF foi feita no navegador: o script da página leu o título do ato e os parágrafos de `div.conteudo-materia`, contou as palavras (`[\p{L}\p{N}\p{M}_]+`, minúsculas, NFC) e calculou o SHA-256 da lista ordenada "palavra:contagem"; o mesmo cálculo em `assinatura_palavras.py` sobre a Seção 4 deu o lado do acervo. Quando a lista diferiu, o script comparou o hash de cada balde de primeira letra com os hashes do acervo, levados à página, e mostrou só as palavras dos baldes diferentes.
