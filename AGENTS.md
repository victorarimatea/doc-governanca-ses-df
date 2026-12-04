# Instruções para agentes — governanca-ses-df

> *English summary for automated agents:* this repository is a library of Brazilian public-health norms and documents transcribed verbatim into Markdown. Some large documents are **split into parts**; a part is never the whole document. To analyse the full text, read every part in order or rebuild it with `ferramentas/reintegrar.py`, which checks the SHA-256 of the original. Details below, in Portuguese.

**Versão:** v1.0 — 2026-12-01
**Mantenedor:** victorarimatea

Este repositório é um acervo de normas e documentos técnicos da saúde pública, com foco no Distrito Federal e no SUS, transcritos na íntegra para Markdown pela skill de transcrição documental. Ele serve a pessoas, a ferramentas e a agentes de outros projetos. Esta página diz como ler o acervo sem errar.

## 1. Como achar um documento

- `INDICE.md` lista os documentos por pasta, com uma linha de descrição.
- `REVISAO-CONTROLE.md` tem uma linha por documento: versão da transcrição, PDF-fonte com SHA-256 e conferência de vigência.
- `TAXONOMIA.md` e `taxonomia-temas.yml` definem os temas; o campo `temas` de cada documento usa os slugs de lá.
- `CONCEITOS.md` explica os termos de classificação do acervo (situação de vigência, natureza, publicação oficial). São decisões do acervo, não categorias de uma norma oficial.
- `HIERARQUIA.md` e `hierarquia.yml` definem a árvore da força normativa: a camada (A a H) e o ramo de cada documento são calculados do cabeçalho por `ferramentas/hierarquia.py`; entre ramos lado a lado vale a competência, não a hierarquia.
- As pastas `01-` a `09-` guardam os documentos por tipo; `assets/<id_documento>/` guarda as figuras de cada um.

## 2. Como é um documento

Cada documento é um arquivo `.md` com:

1. **Cabeçalho YAML** (front matter): identificação, publicação, situação (`status_documental`), temas e, nos documentos revistos a partir de 30/11/2026, os campos analíticos (`esfera`, `especie`, `natureza`, `vigencia`, `relacoes`, `publicacao_oficial`, `acesso`).
2. **Ficha Técnica Documental.**
3. **Observações da Conversão:** fonte usada, decisões de transcrição e diferenças conhecidas.
4. **Conteúdo Integral Transcrito:** o texto do documento, sem resumo nem omissão. Redação revogada aparece tachada (`~~texto~~`).
5. **Controle de Integridade:** páginas processadas e status da conversão.

A situação de vigência vale na data de `vigencia.verificada_em` (ou da última conferência em `REVISAO-CONTROLE.md`). Confira a fonte oficial antes de afirmar que uma norma está vigente hoje.

## 3. Documentos divididos

O GitHub não entrega pela leitura comum (API de conteúdo, conectores e ferramentas de agentes) arquivos acima de 1 MB. Por isso nenhum arquivo do acervo passa de 1 MB, e os documentos maiores são **divididos em partes**. A divisão não muda uma palavra do texto e **não é transcrição incompleta**.

### Como reconhecer

| Arquivo | Como se identifica | O que contém |
|---|---|---|
| **Índice** (o documento) | Nome normal, ex.: `PORTARIA-CONSOLIDACAO-GMMS-5-2017-ACOES-E-SERVICOS.md`; no cabeçalho YAML, o bloco `divisao:` com `dividido: true`; logo abaixo do cabeçalho, o aviso "Documento dividido em N partes" | Cabeçalho, ficha técnica, observações, a lista das partes no lugar do Conteúdo Integral Transcrito e o Controle de Integridade. **Não contém o texto da norma** |
| **Parte** | Nome terminado em `--PARTE-NN-DE-MM.md`; no cabeçalho YAML, `parte_de`, `parte`, `total_partes`, `abrangencia` e `aviso`; no topo, o aviso "PARTE k DE N — trecho de documento dividido" | Um trecho contínuo do Conteúdo Integral Transcrito, sempre começando numa unidade inteira (título, capítulo ou anexo), entre as linhas `<!-- >>> trecho -->` e `<!-- <<< trecho -->` |

As partes ficam na mesma pasta do índice, para que os caminhos das figuras (`../assets/...`) continuem válidos.

### Regras de leitura

1. **Uma parte nunca é o documento.** Não resuma, analise, cite como completo nem conclua que algo "não consta da norma" a partir de uma parte só.
2. **Para analisar a redação completa**, leia todas as partes, na ordem de `divisao.partes` no índice, ou reintegre o documento (abaixo). Antes de afirmar que um assunto não está no documento, procure em todas as partes.
3. **Para uma consulta pontual** (um artigo, um anexo), use `abrangencia` de cada parte, no índice, para ir direto à parte certa; diga na resposta que leu só aquela parte.
4. **Cite sempre o documento**, nunca a parte: "Portaria de Consolidação GM/MS nº 5/2017, Anexo LXXX". A numeração de artigos, anexos e páginas é a do original; a parte é só onde o trecho está guardado.
5. **Links internos** (âncoras `#...` de sumários) apontam para o documento integral; funcionam no texto reintegrado.
6. **Contagens**: uma parte não é documento. Totais de documentos contam só os índices.

### Como reintegrar

O original é: o índice sem o bloco `divisao:` do cabeçalho, sem o aviso (entre `<!-- >>> divisao-em-partes:aviso -->` e `<!-- <<< divisao-em-partes:aviso -->`) e com a lista de partes (entre `<!-- >>> divisao-em-partes:conteudo -->` e `<!-- <<< divisao-em-partes:conteudo -->`) trocada pela concatenação, na ordem, dos trechos de cada parte (o que está entre `<!-- >>> trecho -->` e `<!-- <<< trecho -->`, sem as linhas de marcação). O resultado tem o SHA-256 registrado em `divisao.sha256_integral`.

```
python3 ferramentas/reintegrar.py 03-portarias-ministeriais/PORTARIA-CONSOLIDACAO-GMMS-5-2017-ACOES-E-SERVICOS.md saida.md
python3 ferramentas/reintegrar.py --verificar-todos
```

O script só usa a biblioteca padrão do Python e encerra com erro se o SHA-256 não bater. Sem Python, faça a mesma operação: ler as partes com a leitura comum e juntar os trechos na ordem.

### Como dividir (manutenção)

`python3 ferramentas/dividir.py <arquivo.md>` divide um documento acima de 1 MB em partes de até cerca de 800 KB, cortando só antes de uma unidade estrutural inteira, e confere a reintegração antes de terminar. Toda transcrição nova ou refeita que passe de 1 MB é dividida antes do commit (skill de transcrição, ETAPA 6). Para corrigir o texto de um documento dividido, reintegre, corrija o original e divida de novo.

## 4. Limites e responsabilidades

- O acervo não substitui a publicação oficial; cada documento traz a fonte em `fonte_externa` e nas Observações.
- Documentos com `publicacao_oficial.publicado: false` (rascunhos, documentos internos) nunca valem como norma vigente.
- Quem mantém o acervo: tarefas agendadas e conversas do Claude, pelas regras de `AUTONOMIA.md`. Sugestões de documentos novos: abra uma issue ou um PR com a transcrição feita pela skill de transcrição documental.
