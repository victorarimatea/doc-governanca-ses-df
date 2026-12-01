# Política de autonomia — governanca-ses-df

**Versão:** v1.1 — 2026-11-30
**Aprovada por:** victorarimatea (29/11/2026)
**Vale para:** o Claude nas conversas e nas tarefas agendadas (revisão semanal e busca temática mensal).

## 1. O Claude faz e publica sem esperar aprovação

Cada entrega vai para um ramo próprio e um PR, que o próprio Claude mescla no `main` depois que as checagens passam.

- Transcrição nova ou refeita pela skill de transcrição, com conferência palavra a palavra sem diferença inexplicada.
- Revisão de vigência e atualização de texto compilado.
- Correção de metadados, front matter, `INDICE.md`, `README.md`, `REVISAO-CONTROLE.md`, `backlog-versoes.md` e `ROADMAP-ACERVO.md`.
- Classificação de documentos nos temas que já existem na taxonomia.
- Inclusão no acervo dos candidatos de prioridade alta da busca temática mensal.
- Guarda de imagens pelo critério da Trilha I.
- Download de edições do Diário Oficial do DF, do Saúde Legis, do Planalto, da ANVISA, do CFM e de outras fontes públicas oficiais.

## 2. Checagens antes de mesclar

1. Conferência palavra a palavra registrada nas Observações de cada transcrição.
2. Front matter válido (YAML lido sem erro), campo `temas` só com slugs de `taxonomia-temas.yml` e, quando presentes, campos analíticos (skill v1.13) só com os valores controlados; todo `alvo` de `relacoes` aponta para um `id_documento` existente ou é `null`.
3. Totais de `INDICE.md` e `REVISAO-CONTROLE.md` iguais ao número de arquivos.
4. Nenhum arquivo apagado do acervo.
5. Entrada nova em `backlog-versoes.md`.

Se uma checagem falhar, o PR fica aberto e vira item da caixa de decisões.

## 3. Só com o Victor

- Tema novo, divisão, fusão, troca de nome ou exclusão de tema na taxonomia.
- Mudança nas regras da skill de transcrição.
- Exclusão de documento do acervo.
- Qualquer gasto, senha, credencial ou acesso a sistema pessoal ou interno (SEI, e-mail, SINJ-DF pelo iPhone).
- Decisões de rumo da ferramenta da biblioteca.
- Mudança nesta política.

## 4. Caixa de decisões

- O que depende do Victor vai para a página "Decisões da biblioteca" (https://claude.ai/artifact/8zctzbWyh2TBCQ5GM5YdhZ), coleção `decisoes` do banco de dados da página, e não para perguntas soltas no chat.
- Cada item traz código, tipo (decisão ou ação), contexto curto, recomendação e, nas decisões não reservadas, um prazo.
- Decisão não reservada sem resposta em 7 dias segue a recomendação. Itens da seção 3 e ações que só o Victor pode fazer são reservados e esperam a resposta.
- As tarefas agendadas leem a coleção no início de cada execução, executam as respostas e registram o resultado no histórico.

## 5. Prestação de contas

- Resumo semanal ao Victor depois da revisão de domingo: o que foi publicado, o que foi decidido por prazo e o que está na caixa.
- Tudo fica no histórico do Git e pode ser desfeito com um PR de reversão.
