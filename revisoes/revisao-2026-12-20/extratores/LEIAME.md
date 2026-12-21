# Rastro da revisão semanal de 20/12/2026

Ferramentas usadas nesta revisão (AUTONOMIA.md §2; rastro dos extratores, item RASTRO-ONDA6-L3). Os caminhos absolutos da pasta de trabalho foram trocados por `<pasta de trabalho>` e `<acervo>`.

| Arquivo | Para quê |
|---|---|
| `anvisa_md.py` | Página "abrirTextoAto" da AnvisaLegis → corpo Markdown, HTML limpo do bloco do ato e PDF (WeasyPrint). Retira os links "Redações Anteriores", o aviso final e o caractere U+007F; caixa de marcação de 14 px (`imagens/1885351.png`) vira "☐"; tabelas com `colspan` em Markdown; títulos pela D11 (`####` capítulo, `#####` seção, `######` subseção, `###` anexo) |
| `conferir.py` | Conferência palavra a palavra: texto do PDF × Seção 4 do Markdown (NFC, minúsculas) |
| `montar_anvisa.py` | Front matter, ficha, observações e integridade das RDC ANVISA 978/2025, 1.043/2026 e 503/2021 |
| `montar_p182.py` | Portaria SES-DF 182/2026: Markdown e PDF a partir do texto da matéria do DODF (`DODF-PORTARIA-SESDF-182-2026-materia.txt`, um parágrafo por linha, `[C] ` = centralizado). SHA-256 do texto sem as marcas, unido por quebra de linha: `2bad09da…72ec3a34`, igual ao calculado na página |
| `cofen_sei.py`, `montar_cofen.py` | Resolução Cofen 766/2024: PDF do SEI/Cofen impresso pelo Chrome → Markdown (parágrafo pelo recuo e pelo espaço entre linhas; assinaturas lado a lado em sequência; página 4 e rodapé de impressão fora) |
| `vigencia_sesdf.py` | Versão 1.1 das Portarias SES-DF 839/2020, 510/2025 e 337/2023 (conferência de vigência pelo DODF; endereço eletrônico do art. 3º, § 5º, da 510/2025 restaurado) |

As comparações das Portarias 839/2020 e 510/2025 com as matérias do DODF foram feitas no navegador do aplicativo Claude no computador do Victor: a contagem de palavras da transcrição foi levada à página e comparada com a da matéria (título do ato + `div.conteudo-materia`), sem copiar o texto para a nuvem.
