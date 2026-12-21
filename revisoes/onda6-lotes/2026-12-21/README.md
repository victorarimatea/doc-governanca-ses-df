# Onda 6 — obras finais (21/12/2026, sessão S020)

Transcrição numa conversa, fora do lote noturno, das 13 obras finais da Onda 6 (decisão D074, item PASTA-PX-ONDA6 da caixa de decisões): as 12 referências da CPPAS do grupo PX menos o R6-0011 (em decisão) e os memorandos circulares R6-0664 e R6-0805. Entrada no `backlog-versoes.md` v1.88.0.

Rotinas de trabalho guardadas como rastro (não são extratores do repositório):

- `linhas.py` e `dodf.py`: linhas visuais e reflow das colunas do DODF (R6-0001, R6-0002), usados por `mk0001.py` e `mk0002.py`.
- `conferir.py`: conferência palavra a palavra (PDF × Markdown, sem marcadores e sem o texto das figuras).
- `docxtxt.py`: texto dos elementos `w:t` de um .docx, para conferir os modelos.
- `montar_r6_0805.py`: limpeza do corpo do R6-0805 pela §SEI.
- `gerar.py` e `specs.py`: montagem dos arquivos finais (front matter, Ficha, Observações e Controle de Integridade).

Os modelos .docx (R6-0010, R6-0014, R6-0015) foram convertidos em PDF com o LibreOffice 24.2 (`soffice --headless --convert-to pdf`); os PDFs gerados vão para a `00-entrada` com o nome-base de cada Markdown.
