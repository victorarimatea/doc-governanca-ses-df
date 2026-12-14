# Rastro da revisão semanal de 14/12/2026

Ferramentas usadas nesta revisão (AUTONOMIA.md §2; rastro dos extratores, item RASTRO-ONDA6-L3). Os caminhos absolutos da pasta de trabalho foram trocados por `<pasta de trabalho>` e `<acervo>`.

| Arquivo | Para quê |
|---|---|
| `cfm_linhas.py` | Linhas dos PDFs do CFM caractere a caractere (`rawdict`), com o risco detectado pelo traço preto no meio das letras (o sublinhado azul dos links não conta) |
| `cfm_paragrafos.py` | Monta os parágrafos: espaço entre linhas acima de 1,8 vez a mediana do documento, recuo de primeira linha, marcadores jurídicos e linhas de assinatura |
| `montar_cfm.py` | Monta os Markdown das Res. CFM 2.460, 2.462 e 2.475/2026 (front matter, ficha, observações); assinaturas lado a lado postas em sequência à mão |
| `conferir.py` | Conferência palavra a palavra: PDF do CFM sem cabeçalho e rodapé × Seção 4 do Markdown |
| `montar_dodf.py`, `gerar_dodf.py` | IN SES-DF 01/2023 e Portaria SES-DF 513/2022 (v2.0): Markdown e PDF (WeasyPrint) a partir do texto da matéria do DODF |
| `DODF-*-materia.txt` | Texto das duas matérias, um parágrafo por linha (`[C] ` = centralizado), como lido no navegador. SHA-256 do texto sem as marcas, unido por quebra de linha: IN `adec9d94…65f9c`, Portaria `6891c8c4…08603`, iguais aos calculados na página |
