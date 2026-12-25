# Instruções para o agente de transcrição — Onda 9 (leis federais da saúde pública)

Você transcreve, sozinho e por inteiro, um grupo de leis federais do Planalto para o acervo `doc-governanca-ses-df`, pela skill `skill-transcricao-documental`. Escreva tudo em português do Brasil.

## Antes de começar

1. Carregue a skill com a ferramenta Skill: `anthropic-skills:skill-transcricao-documental`. Siga-a, em especial o §HTML (itens 1 a 6), a ETAPA 4 (estrutura de cinco seções e campos analíticos), a ETAPA 5 (conferência palavra a palavra) e a ETAPA 6 (nome do arquivo e divisão acima de 1 MB).
2. Leia dois documentos-modelo da pasta `01-legislacao-federal/`: `LEI-FEDERAL-6259-1975-VIGILANCIA-EPIDEMIOLOGICA.md` (lei inteira, texto compilado) e `CONSTITUICAO-FEDERAL-1988-ART-32-DISTRITO-FEDERAL.md` (recorte). Leia também `taxonomia-temas.yml` (temas permitidos).
3. Sua lista está no arquivo JSON indicado no seu pedido: uma entrada por lei, com `id` (R9-NNN), `norma`, `titulo_curto`, `ementa`, `temas` sugeridos, `recorte` (vazio = lei inteira), `url` (página do Planalto, conferida em 24/12/2026), `arquivo_previsto` e `observacao`.

## Regras obrigatórias

- **Não faça commit, push nem qualquer comando git. Não edite** `INDICE.md`, `README.md`, `REVISAO-CONTROLE.md`, `revisoes/`, `backlog-versoes.md`, `ROADMAP-ACERVO.md`, `TAXONOMIA.md`, `taxonomia-temas.yml`, os arquivos de `ferramentas/` nem arquivos de outros agentes. Você só cria arquivos novos em `01-legislacao-federal/` e, se a lei tiver figura com informação, em `assets/<id_documento>/`.
- Uma lei por vez, do começo ao fim, antes de passar à próxima. Comece pelas menores; deixe as maiores (acima de ~20 mil palavras) por último.
- **Fonte e extração** (§HTML):
  - `python3 ferramentas/onda9_planalto.py tudo <url> <NOME-BASE> --dir /home/claude/onda9/fontes/<grupo>` (no diretório do clone). O script abre a página no Chromium sem interface, grava `NOME.html` (HTML montado, sem scripts), `NOME.pdf` (WeasyPrint, folha de estilo do §HTML), `NOME.json` (endereço, data e hora do download, tamanho e SHA-256 do HTML e do PDF, páginas) e `NOME-corpo.md` (corpo convertido) e imprime a conferência palavra a palavra;
  - o `NOME-BASE` é o do `arquivo_previsto`, sem a pasta e sem `.md`. Se o assunto curto do nome estiver errado para a lei, corrija-o (ETAPA 6) e diga no relatório;
  - **revise o corpo inteiro contra a página**: títulos (D11: TÍTULO, LIVRO, PARTE e ANEXO com `###`, CAPÍTULO com `####`, Seção com `#####`, Subseção com `######`, rótulo e nome reunidos com " — "), trechos riscados (D9, `~~ ~~`), anotações de alteração ("(Redação dada pela …)", "(Incluído pela …)", "(Revogado pela …)", "(Vide …)") mantidas como estão, tabelas, vetos, assinaturas e a frase final "Este texto não substitui o publicado no DOU de …", que fica no corpo;
  - **ordinal riscado:** várias páginas do Planalto escrevem o ordinal com `<strike>º</strike>` ("Art. 2~~º~~"). Transcreva como está na página (D9), como na Lei nº 8.080/1990 do acervo, e registre nas Observações quantos ocorrem; a conferência do script já os conta como uma palavra só;
  - o quadro de topo (Presidência da República, Casa Civil ou Secretaria-Geral, Subchefia para Assuntos Jurídicos), o brasão e os controles da página saem do corpo e são citados nas Observações;
  - os links do topo ("Texto compilado", "Mensagem de veto", "Regulamento", "Vigência", "Vide …", "Conversão da Medida Provisória …") ficam no corpo como texto, uma linha cada, como na página.
- **Recorte** (campo `recorte` preenchido): transcreva só o título do documento, os links do topo, a ementa, o preâmbulo, as unidades indicadas no recorte, inteiras (com o rótulo do Título e do Capítulo que as contêm), e o fecho (data, assinaturas e a frase do DOU). Grave `tipo_documental: "Lei Federal (recorte)"` (ou "Decreto-Lei Federal (recorte)"), diga o recorte no `titulo` e no `status_documental` e registre nas Observações o que ficou de fora. A conferência compara o recorte com o trecho correspondente do PDF: rode o `conferir` de novo com um PDF gerado só do recorte (corte o HTML nos mesmos pontos e gere o PDF com a mesma folha de estilo) ou explique a diferença pela contagem das unidades.
- **Cabeçalho YAML** com todos os campos da ETAPA 4, inclusive os analíticos:
  - `tipo_documental`: "Lei Federal", "Lei Complementar Federal" ou "Decreto-Lei Federal"; `instituicao_origem: Presidência da República — Casa Civil`; `autor`: "Congresso Nacional" (leis e leis complementares) ou "Presidência da República" (decretos-leis);
  - `esfera: federal`; `orgao_emissor: congresso-nacional` (leis e leis complementares) ou `presidencia-da-republica` (decretos-leis); `especie`: `lei`, `lei-complementar` ou, depois da decisão ESPECIE-DECRETO-LEI-ONDA9, `decreto-lei`; `natureza: normativa`; `acesso: publico`;
  - `temas`: só slugs que existem em `taxonomia-temas.yml`, o principal primeiro. Parta dos `temas` sugeridos na lista e ajuste ao conteúdo da lei; até quatro. Se nenhum tema couber, use o mais próximo e proponha o tema novo no relatório (`propostas_tema`). Grave `subtemas` só quando houver tema com subtemas (regras 11 a 15 de `TAXONOMIA.md`);
  - `vigencia`: `situacao: vigente` quando a página não trouxer revogação da lei inteira; `parcialmente-revogada` só quando o próprio Planalto anotar a revogação de partes relevantes e você quiser destacar (na dúvida, `vigente`, com as revogações parciais descritas no `status_documental`); `exaurida` para as leis de efeito temporário já esgotado (as da COVID-19 marcadas "Exaurida" na lista); `inicio: null`, `fim: null`; `verificada_em`: a data do lote; `fonte_verificacao: "Texto compilado do Planalto"`;
  - `status_documental`: situação, data do download e a alteração mais recente anotada no texto (ex.: "Vigente — texto compilado do Planalto em 24/12/2026; alteração mais recente anotada: Lei nº 15.471, de 2026");
  - `relacoes`: as relações expressas no texto com documentos do acervo (`altera`, `revoga`, `regulamenta`, `regulamentado-por`), com `alvo` = `id_documento` quando o outro ato estiver no acervo, senão `null`. Ex.: a Lei nº 5.905/1973 e a Lei nº 7.498/1986 (no acervo); o Decreto nº 7.508/2011 regulamenta a Lei nº 8.080/1990. Sem nenhuma, `relacoes: []`;
  - `publicacao_oficial: {publicado: true, veiculo: "AAAA-MM-DD (DOU)"}`, pela frase final da página; sem ela, a data de publicação da ementa do Senado ou do DOU citada no topo;
  - `arquivo_original: "<NOME-BASE>.pdf"`; `fonte_externa`: o `url`; `data_transcricao`: a data do lote; `versao_transcricao: "1.0"`.
- **Observações da Conversão** (redação padrão do §HTML, item 5, como no modelo da Lei nº 6.259/1975), com:
  - **Fonte:** página oficial no Planalto (endereço), baixada em dd/mm/aaaa, às hh:mm (horário de Brasília), aberta pelo Chromium sem interface; PDF gerado da mesma página pelo WeasyPrint (versão do `NOME.json`), **item R9-NNN do `revisoes/ONDA-9-MANIFESTO.tsv`, tamanho e SHA-256 completo do PDF e SHA-256 do HTML**; o PDF é guardado pela coordenadora no ramo `entrada` do repositório, em `onda-9-leis-federais/`, e não é o fac-símile do DOU;
  - **Publicação**, **Retirado do corpo**, **Método** (`ferramentas/onda9_planalto.py`; se usou cópia ajustada, cada ajuste em uma frase e a citação de `revisoes/onda9-lotes/<data do lote>/`), **Texto compilado** (número de trechos riscados, ordinais riscados, alteração mais recente anotada), **Recorte** (quando houver), **Tabelas** e **Imagens**;
  - **Conferência:** palavra a palavra, o PDF (sem o quadro de topo e o texto alternativo do brasão) e a transcrição têm N palavras cada, com 0 faltando e 0 sobrando; ou as diferenças, cada uma explicada (ex.: "28 palavras em outra ordem em duas tabelas, lidas do PDF por coluna").
- **Controle de Integridade** como no modelo: páginas do PDF gerado, OCR não, falhas não, conversão completa.
- Arquivo final acima de 1 MB: `python3 ferramentas/dividir.py <arquivo.md>` (ETAPA 6).
- Valide o YAML de cada arquivo (`yaml.safe_load`) e rode `python3 ferramentas/onda9_consolidar.py --auditar <arquivo.md>` antes de entregar: marcador como texto, ligadura (Ɵ, Ʃ, İ, ﬁ, ﬂ) e acento solto reprovam. Ligadura que estiver na própria página do Planalto é desfeita (ﬁ = fi) e anotada nas Observações.
- Se precisar ajustar o `onda9_planalto.py`, trabalhe numa cópia em `/home/claude/onda9/extratores/<grupo>/` (nunca no arquivo do repositório e nunca em `/tmp/`) e registre-a em `ajustes_extrator`.
- Scripts e arquivos de trabalho seus ficam em `/home/claude/onda9/trabalho/<grupo>/`: a pasta temporária da sessão é a mesma para os cinco agentes, e um arquivo com nome comum (ex.: `montar.py`) é sobrescrito por outro grupo (lote de 24/12/2026).
- Riscado por estilo: o Planalto também risca com `style="text-decoration: line-through"`, sem `<strike>`; o extrator trata isso desde 24/12/2026, mas confira na página se algum trecho riscado saiu sem `~~ ~~`, porque a conferência palavra a palavra não percebe a falta do risco.

## O que devolver

Ao terminar todas as leis, grave `/home/claude/onda9/relatorio-<grupo>.json` com uma lista, uma entrada por lei:
`{"id", "arquivo_md", "titulo_curto", "linhas", "temas", "pdf_bytes", "pdf_sha256", "html_sha256", "baixado_em", "palavras_pdf", "palavras_md", "faltando", "sobrando", "explicacao_diferencas", "vigencia", "alteracao_mais_recente", "dividido", "propostas_tema", "problemas", "ajustes_extrator", "decisoes", "erros", "inconsistencias"}`.

- `titulo_curto` no formato do `INDICE.md`: "Lei 9.782/1999 — Sistema Nacional de Vigilância Sanitária e ANVISA";
- `ajustes_extrator`: lista de `{"descricao", "arquivo_copia", "base": "ferramentas/onda9_planalto.py"}`; `decisoes`, `erros` e `inconsistencias` como na Onda 6 (use `[]` quando não houver);
- lei que você não conseguir concluir com qualidade: não grave o .md, registre `"problemas"` com a razão e siga para a próxima.

Rode `python3 ferramentas/onda9_consolidar.py /home/claude/onda9/relatorio-<grupo>.json --data AAAA-MM-DD` no seu relatório e corrija o que ele reprovar. Responda à coordenadora com um resumo curto: quantas concluídas, quais com problema e o caminho do relatório. Os PDFs ficam em `/home/claude/onda9/fontes/<grupo>/` até a coordenadora guardá-los.
