# Rastro dos lotes da Onda 6

**Criado em:** 04/12/2026 (v1.66.0)
**Decisão:** RASTRO-ONDA6-L3, caixa de decisões, aprovada por victorarimatea em 04/12/2026
**Mantido por:** `ferramentas/onda6_consolidar.py --aplicar` (automático) e pela coordenadora do lote

Esta pasta guarda o processo que os agentes da Onda 6 seguiram em cada lote: o que cada agente relatou, as cópias dos extratores que ajustou e a diferença de cada cópia para o extrator do repositório. Serve para revisar depois, com exatidão, como uma transcrição foi feita, que decisões foram tomadas e que erros e inconsistências apareceram no caminho. As Observações de cada transcrição citam esta pasta, nunca só "o relatório do grupo" ou um caminho em `/tmp/`, que se perdem no fim da sessão.

## Convenção

Uma subpasta por lote, com a data do lote (`AAAA-MM-DD/`, a mesma do `--data` do consolidador):

```
revisoes/onda6-lotes/
  README.md                      esta página
  AAAA-MM-DD/
    relatorio-<grupo>.json       relatório de cada agente, copiado como chegou (aprovado ou não)
    AJUSTES.md                   lista dos ajustes de extrator do lote: descrição, base, cópia, diff, obras
    extratores/<grupo>/
      <extrator>.py              cópia ajustada usada pelo agente
      <extrator>.py.diff         diff unificado contra o arquivo `base` do repositório na data do lote
```

## Como a pasta é preenchida

1. O agente trabalha numa cópia do extrator em `/home/claude/onda6/extratores/<grupo>/` (nunca no arquivo do repositório nem em `/tmp/`) e, no relatório `/home/claude/onda6/relatorio-<grupo>.json`, preenche para cada obra:
   - `ajustes_extrator`: lista de `{"descricao": "<uma frase>", "arquivo_copia": "/home/claude/onda6/extratores/<grupo>/<nome>.py", "base": "ferramentas/<extrator>.py"}` (lista vazia se usou o extrator do repositório);
   - `decisoes`: decisões de transcrição tomadas (ex.: título editorial do anexo, nível de lista, junção de tabelas);
   - `erros`: erros encontrados no caminho (do extrator, do PDF, da própria revisão) e como foram resolvidos;
   - `inconsistencias`: divergências entre fontes (capa × manifesto, DODF × portaria, metadados × texto).
2. A coordenadora roda `python3 ferramentas/onda6_consolidar.py <relatórios> --data AAAA-MM-DD --aplicar`. Antes de atualizar índices e manifesto, o script copia os relatórios para `AAAA-MM-DD/`, copia cada `arquivo_copia` para `extratores/<grupo>/`, grava o diff contra `base` e escreve `AJUSTES.md`. Obra cujo `ajustes_extrator` aponte para cópia inexistente é reprovada.
3. Nas Observações, o método lista cada ajuste usado em uma frase e cita `revisoes/onda6-lotes/AAAA-MM-DD/`. O consolidador reprova Observações que digam "relatório do grupo", "relatório do lote" ou "/tmp/" sem citar esta pasta.

## Lotes anteriores à convenção

- `2026-12-03/`: os relatórios JSON e as cópias ajustadas desse lote não foram guardados (ficavam em `/home/claude/onda6/` e `/tmp/`, apagados no fim da sessão). `2026-12-03/AJUSTES.md` reconstitui os ajustes a partir do `backlog-versoes.md` (v1.64.0) e das Observações das obras; não há relatório nem diff.
- Lotes de 01/12 e 02/12/2026: sem pasta. As Observações de 14 obras de 01/12 ainda citam "relatório do grupo" ou `/tmp/` (pendência registrada na v1.66.0 do `backlog-versoes.md`).
