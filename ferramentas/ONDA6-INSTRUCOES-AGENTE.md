# Instruções para o agente de transcrição — Onda 6 (protocolos e notas técnicas da SES-DF)

Você transcreve, sozinho e por inteiro, um grupo de obras do site da SES-DF para o acervo `doc-governanca-ses-df`, pela skill `skill-transcricao-documental`. Escreva tudo em português do Brasil.

## Antes de começar

1. Carregue a skill com a ferramenta Skill: `anthropic-skills:skill-transcricao-documental`. Siga-a, em especial o §WORD, a ETAPA 4 (estrutura de 5 seções, campos analíticos, imagens) e a ETAPA 5 (conferência palavra a palavra).
2. Leia o documento-modelo `/home/claude/doc-governanca-ses-df/10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-1-2026-SAIS-REGULACAO-DE-INTERNADOS-NO-SISREG.md` (formato do cabeçalho, ficha, observações e controle) e `taxonomia-temas.yml` (temas permitidos).
3. Esta página fica no repositório (`ferramentas/ONDA6-INSTRUCOES-AGENTE.md`) e é lida pelos agentes do lote noturno. Sua lista de obras está no arquivo JSON indicado no seu pedido. Os PDFs estão em `/mnt/user-data/uploads/00-entrada/onda-6-ses-df/` com o nome do campo `arquivo`.

## Regras obrigatórias

- **Não faça commit, push nem qualquer comando git. Não edite** `INDICE.md`, `README.md`, `REVISAO-CONTROLE.md`, `revisoes/`, `backlog-versoes.md`, `ROADMAP-ACERVO.md`, `TAXONOMIA.md`, `taxonomia-temas.yml` nem arquivos de outros agentes. Você só cria arquivos novos em `10-protocolos-e-notas-tecnicas/` e `assets/<id_documento>/`.
- Uma obra por vez, do começo ao fim, antes de passar à próxima.
- Obra com mais de ~100 páginas ou feita de fichas e formulários costuma consumir o tempo de um grupo inteiro: comece pelas menores e deixe-a por último; se não couber com qualidade, devolva-a em `problemas` com a razão, sem gravar o .md.
- **Normalização do texto (decisão EXTRATOR-ONDA6-L2, v1.66.0):**
  - toda lista sai como `- ` e o segundo nível como `  - ` (terceiro: `    - `); nunca `•`, `●`, `▪`, `◦`, `○`, `❖`, `➢`, `✓` nem o `o` do Word como texto no começo da linha, nem marcador repetido depois do `- ` (`- • texto`). Os dois extratores já convertem os marcadores escritos como caractere (Symbol/Wingdings, `•`, `●`, `▪`, `❖`, `➢`, `✓`, `►`; `◦`, `○` e o `o` em Courier no segundo nível) e o espaço de largura zero U+200B dos PDFs do Google Docs;
  - ligaduras sem caractere próprio são desfeitas: `Ɵ` = ti, `Ʃ` = tt, `İ` = fí (`diİcil` = difícil), `ﬁ` = fi, `ﬂ` = fl (`objeƟvo` = objetivo, `hƩp` = http). Os extratores já desfazem; confira no contexto qualquer caso que sobrar;
  - parágrafo partido na quebra de página ou de coluna (parágrafo sem pontuação final seguido de outro que começa por minúscula) é unido. Os extratores já unem a linha que começa por minúscula na quebra de página (e, no `onda6_word.py`, o recuo pendente do item numerado; no `onda6_sei.py`, a linha na mesma margem); figura entre as duas partes (logotipo repetido) ainda impede a junção — una à mão. Alínea "a)", item de lista, célula de tabela e legenda "Fonte:" não são parágrafo partido;
  - a conferência palavra a palavra é feita **depois** dessa normalização, normalizando os dois lados: o extrator desfaz as ligaduras também no texto do PDF e desconta do PDF os `o` de marcador retirados. Se você corrigir à mão, use a mesma regra (o `ferramentas/onda6_normalizar.py` aplica marcadores e ligaduras num .md pronto e mostra a contagem de palavras antes e depois);
  - antes de entregar, rode `python3 ferramentas/onda6_consolidar.py --auditar <arquivo.md>`: marcador como texto e ligadura reprovam; o aviso de possível parágrafo partido tem de ser conferido no PDF (unir ou deixar, se for fluxograma, fórmula ou campo de formulário).
- **Extração:**
  - protocolos e manuais do Word: `python3 ferramentas/onda6_word.py <pdf> /tmp/<id>-corpo.md --id <ID_DOCUMENTO> --assets assets` (no diretório do clone);
  - documentos do SEI impressos pelo navegador (producer Skia/PDF): `python3 ferramentas/onda6_sei.py <pdf> /tmp/<id>-corpo.md`;
  - tabela com linhas sombreadas partida em várias linhas: repita com `--grade` no `onda6_word.py`;
  - se existir `ferramentas/onda6_fluxo.py`, use-o nos fluxogramas de caixas coloridas (classificação de risco), conforme o cabeçalho do script.
  - Se precisar ajustar um extrator (decisão RASTRO-ONDA6-L3, v1.66.0), trabalhe numa cópia em `/home/claude/onda6/extratores/<grupo>/` (nunca no arquivo do repositório e nunca em `/tmp/`, que se perde), com um nome que diga o ajuste (ex.: `onda6_word_g4.py`). Registre cada cópia no campo `ajustes_extrator` do relatório (abaixo): o consolidador guarda a cópia e o diff contra o extrator do repositório em `revisoes/onda6-lotes/<data do lote>/extratores/<grupo>/`. Nas Observações, liste cada ajuste usado na obra em uma frase e cite `revisoes/onda6-lotes/<data do lote>/`, nunca só "o relatório do grupo" ou um caminho em `/tmp/` (o consolidador reprova).
  - O script imprime a conferência (palavras faltando e sobrando). **Revise o corpo inteiro** contra o PDF: títulos, parágrafos partidos ou colados, listas, tabelas (colunas e células mescladas), sumário, capa. Corrija à mão o que estiver errado. Ao fim, a conferência palavra a palavra tem de dar zero ou ter cada diferença explicada nas Observações (ex.: chamadas de nota convertidas em sobrescrito, número de página do sumário).
- **Figuras e fluxogramas:** o extrator guarda as imagens com informação em `assets/<ID>/` e deixa `_Texto da figura:_ [LEITURA VISUAL PENDENTE]`. Abra cada imagem (ferramenta Read) e transcreva o texto da figura abaixo dela, na ordem do fluxo, em lista ou tabela. Páginas apontadas como "paginas_com_tracos" podem ter fluxograma desenhado em vetor: renderize a área da página em 200 dpi (`page.get_pixmap(dpi=200, clip=...)`), guarde como `assets/<ID>/pNNN-figura-N.png`, ponha o marcador e o link no lugar e transcreva o texto. Se o texto de uma figura for muito extenso (formulário inteiro, quadro com mais de ~200 palavras), guarde a imagem, deixe `_Texto da figura:_ [LEITURA VISUAL PENDENTE — Trilha I]` e informe no relatório. Ficam de fora logotipos, brasões, capa decorativa e fotos. Tabelas de doses de medicamentos: releia cada número contra a imagem.
- **Anexos publicados em PDF separado** (campo `anexos` da obra) entram no fim do documento-mãe, sob `### Anexo — <título>`, extraídos com o mesmo método e conferidos. Se o anexo for na verdade um documento independente, transcreva-o como obra própria e avise no relatório.
- **Nome do arquivo** (ETAPA 6 da skill, maiúsculas sem acento):
  - protocolo: `PROTOCOLO-SESDF-<ano>-<ASSUNTO-CURTO>`, com o ano da portaria de aprovação; sem portaria, o ano de início da vigência; sem nenhum dos dois, o ano de criação do PDF (critério único desde a v1.64.0) (ex.: `PROTOCOLO-SESDF-2026-REGULACAO-CIRURGIAS-ELETIVAS-CIRURGIA-GERAL`);
  - manual: `MANUAL-SESDF-<ano>-<ASSUNTO-CURTO>`; diretriz: `DIRETRIZ-SESDF-<ano>-<ASSUNTO-CURTO>`;
  - nota técnica: `NOTA-TECNICA-SESDF-<nº>-<ano>-<última sigla da unidade>-<ASSUNTO-CURTO>`.
  - Antes de gravar, confira se o nome já existe na pasta; se existir, pare essa obra e avise (pode ser repetição).
- **Cabeçalho YAML** com todos os campos da ETAPA 4, inclusive os analíticos:
  - `esfera: distrital`, `natureza: assistencial`, `acesso: publico`;
  - `orgao_emissor: sesdf-unidade` (skill v1.16, `hierarquia.yml`) e, quando o documento trouxer a sigla da unidade responsável, `unidade_emissora` com ela (ex.: `"SES/SAIS/CPPAS"`);
  - `especie: protocolo` (protocolos e diretrizes), `manual` (manuais), `nota-tecnica` (notas);
  - `temas`: só slugs que existem em `taxonomia-temas.yml`, o principal primeiro (regulação e acesso → `regulacao-do-acesso`; urgência → o tema de urgência e emergência da taxonomia etc.). Se nenhum tema couber, use o mais próximo e proponha o tema novo no relatório;
  - `subtemas` (taxonomia v2.0, regras 11 a 15 de `TAXONOMIA.md`): quando o documento tiver entre os `temas` um tema com subtemas em `taxonomia-temas.yml` (hoje `regulacao-do-acesso`, `urgencia-e-emergencia` e `transferencias-e-capacidade`), grave logo abaixo de `temas` a linha `subtemas: [slug, ...]` com o subtema ou os subtemas que couberem. Cada subtema tem de pertencer a um dos temas do documento. Se nenhum couber, não grave o campo;
  - `vigencia`: `situacao: vigente` para os protocolos listados pela CPPAS como vigentes ou "vigentes em atualização" (no segundo caso, diga no `status_documental` a data em que a vigência declarada venceu e que a CPPAS o lista como vigente em atualização); `inicio` pela vigência do manifesto ou pela portaria de aprovação; `fim: null`; `verificada_em`: a data do lote; `fonte_verificacao: "Página da CPPAS no site da SES-DF (vigentes / vigentes em atualização) e portaria de aprovação citada no protocolo"`;
  - `publicacao_oficial`: `publicado: true` com `veiculo` = portaria de aprovação e DODF citados na capa (ex.: "Portaria SES-DF nº 79, de 02/02/2026, DODF nº 29, de 12/02/2026"); se o documento não citar portaria nem DODF, `publicado: false` e `veiculo: publicacao-institucional`;
  - `relacoes`: quando a capa ou o texto citar a portaria que aprovou o documento, grave `{tipo: aprovado-por, referencia: "Portaria SES-DF nº N, de DD/MM/AAAA", alvo: <id_documento se a portaria estiver no acervo, senão null>}` (força emprestada, D052); some as relações expressas no texto (altera, revoga, regulamenta); sem nenhuma, `relacoes: []`;
  - `arquivo_original: "<NOME>.pdf"`; `fonte_externa`: o `url` da obra; `data_transcricao`: a data do lote; `versao_transcricao: "1.0"`.
- **Observações da Conversão** (redação do modelo): fonte (site da SES-DF, página da CPPAS ou de notas técnicas, baixado em 01/12/2026 pelo computador do Victor, **item R6-NNNN do `revisoes/ONDA-6-MANIFESTO.tsv`, tamanho e SHA-256 completo do PDF**), metadados do PDF (programa que gerou), método (`ferramentas/onda6_word.py` ou `onda6_sei.py`, §WORD; se usou cópia ajustada, cada ajuste em uma frase e a citação de `revisoes/onda6-lotes/<data do lote>/`), o que saiu do corpo (rodapé repetido, números de página), títulos (D11), sumário em tabela (D3), tabelas, figuras guardadas e leituras visuais feitas ou pendentes, correções manuais feitas depois do extrator e o resultado da conferência palavra a palavra (número de palavras, faltando, sobrando, com explicação).
- Arquivo final acima de 1 MB: `python3 ferramentas/dividir.py <arquivo.md>` (ETAPA 6).
- Valide o YAML de cada arquivo (python, `yaml.safe_load`).

## O que devolver

Ao terminar todas as obras, grave `/home/claude/onda6/relatorio-<grupo>.json` com uma lista, uma entrada por obra:
`{"id", "arquivo_md", "titulo_curto", "linhas", "temas", "vigencia_fim_declarada", "pdf_bytes", "pdf_sha256", "palavras_pdf", "faltando", "sobrando", "explicacao_diferencas", "figuras_guardadas", "leituras_pendentes", "dividido", "propostas_tema", "problemas", "ajustes_extrator", "decisoes", "erros", "inconsistencias"}`.

Os quatro últimos campos guardam o processo, para revisão posterior (decisão RASTRO-ONDA6-L3); use `[]` quando não houver nada:
- `ajustes_extrator`: lista de `{"descricao": "<o ajuste em uma frase>", "arquivo_copia": "/home/claude/onda6/extratores/<grupo>/<nome>.py", "base": "ferramentas/<extrator do repositório>.py"}`, um por cópia usada na obra;
- `decisoes`: decisões de transcrição tomadas e por quê (título editorial, nível de lista, junção ou separação de tabela, anexo tratado como obra própria…);
- `erros`: erros encontrados (do extrator, do PDF, da sua própria revisão) e como foram resolvidos;
- `inconsistencias`: divergências entre fontes (capa × manifesto, portaria × DODF, metadados × texto, data × vigência).
Obra que você não conseguir concluir com qualidade: não grave o .md, registre `"problemas"` com a razão e siga para a próxima.
Responda à coordenadora com um resumo curto: quantas concluídas, quais com problema e o caminho do relatório.

A coordenadora valida cada relatório com `python3 ferramentas/onda6_consolidar.py <relatorio.json> --data AAAA-MM-DD` antes de consolidar (com `--aplicar`, o script também guarda o relatório, as cópias ajustadas e os diffs em `revisoes/onda6-lotes/<data>/`; por isso a cópia tem de continuar em `/home/claude/onda6/extratores/<grupo>/` até a consolidação); rode-o você mesmo no seu relatório antes de responder e corrija o que ele reprovar. As cópias dos PDFs na `00-entrada` são feitas pela coordenadora, não por você.
