# Ramo `entrada` — arquivos-fonte aguardando transcrição

Ramo sem histórico comum com o `main`. Guarda os PDFs e DOCX baixados das fontes oficiais que ainda serão transcritos para o acervo, para que as tarefas agendadas na nuvem os leiam sem depender do computador do Victor.

- `onda-6-ses-df/R6-NNNN.<ext>`: obras e anexos da Onda 6 (protocolos, manuais e notas técnicas da SES-DF), com o mesmo nome e o mesmo SHA-256 registrados em `revisoes/ONDA-6-MANIFESTO.tsv` do `main`.

Leitura numa tarefa: `git clone --depth 1 -b entrada --filter=blob:none --sparse https://github.com/victorarimatea/doc-governanca-ses-df /home/claude/entrada` e `git -C /home/claude/entrada sparse-checkout set onda-6-ses-df` (ou clone raso simples do ramo).
