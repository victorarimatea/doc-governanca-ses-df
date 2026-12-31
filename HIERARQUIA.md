# Árvore da força normativa — governanca-ses-df

**Versão:** v1.0 — 2026-12-03 (aprovada por victorarimatea pela mesclagem do PR que cria este arquivo)
**Arquivo de dados:** `hierarquia.yml` · **Cálculo:** `ferramentas/hierarquia.py`
**Decisões:** D050 a D056 (painel da Biblioteca, sessão S010)
**Mantenedor:** victorarimatea

---

## 1. A ideia

A pirâmide clássica tem um eixo só, de cima para baixo. No SUS ela precisa de dois eixos, porque cada esfera de governo tem direção própria (CF, art. 198, I; Lei 8.080/1990, art. 9º). Por isso todo documento do acervo responde a duas perguntas:

1. **Que força tem?** A resposta é a **camada**, de A a F, e os dois ramos laterais G e H. O ato de uma camada não pode contrariar o de uma camada acima.
2. **Quem emitiu?** A resposta é o **ramo**: federal, distrital, conselhos de classe ou internacional. Na camada D, o ramo se abre em sub-ramos por órgão. Ramos lado a lado não se subordinam um ao outro.

A camada e o ramo **não são gravados** nos documentos. São calculados do cabeçalho (`natureza`, `especie`, `esfera` e `orgao_emissor`) pelas regras de `hierarquia.yml`. Assim, quando uma regra muda, nenhum documento precisa ser reescrito. A ferramenta Biblioteca e os agentes leem este contrato. Não mantêm uma cópia própria da regra.

## 2. A árvore

**Com força normativa (a pirâmide)**

- **A — Normas constitucionais**
  - Federal: Constituição Federal e emendas constitucionais
  - Distrital: Lei Orgânica do DF e suas emendas
- **B — Leis**
  - Federal: leis complementares, leis ordinárias, decretos-leis (atos com força de lei de 1937–1946 e 1965–1988, recebidos como lei ordinária), medidas provisórias e decretos legislativos
  - Distrital: leis complementares e leis distritais
- **C — Decretos regulamentares**
  - Federal: decretos do Presidente da República
  - Distrital: decretos do Governador
- **D — Atos normativos setoriais**
  - Federal, SUS federal: Ministério da Saúde, CIT e CNS
  - Federal, regulação sanitária: ANVISA
  - Conselhos de classe (ramo próprio): CFM, Cofen e demais conselhos
  - Distrital, SUS no DF: Secretário de Saúde, Colegiado de Gestão e Conselho de Saúde do DF
  - Distrital, unidades da SES-DF: subsecretarias, superintendências e diretorias (por exemplo, as ordens de serviço)
- **E — Documentos técnico-assistenciais**
  - Federal: PCDT, diretrizes e cadernos
  - Conselhos de classe: pareceres e recomendações
  - Distrital: Protocolos de Atenção à Saúde, notas técnicas, manuais, linhas de cuidado e POP
- **F — Atos ordinatórios e comunicações internas**
  - Distrital: memorandos circulares, circulares, ofícios circulares e comunicados

**Sem força normativa (ramos laterais)**

- **G — Planejamento e gestão:** PDS, PAS, planos de ação, relatórios de gestão e informes
- **H — Referências externas e literatura:** organismos internacionais, órgãos estrangeiros e artigos científicos

## 3. Regras de leitura

1. **Competência antes de hierarquia.** Lei distrital não está abaixo de lei federal. Em saúde, a União edita as normas gerais e o DF as suplementa (CF, art. 24, XII e §§ 1º a 4º; art. 32, § 1º). Diante de um conflito entre ramos, a pergunta é de quem é a competência sobre a matéria.
2. **Lei complementar e lei ordinária ficam na mesma camada.** O que as separa é a matéria reservada, não o grau (STF, RE 377.457).
3. **Força emprestada (D052).** Protocolo, nota técnica, manual e POP valem com a força do ato que os aprova. A relação `aprovado-por` registra esse ato. Sem ele, o documento é orientação técnica.
4. **Atos ordinatórios (D053).** Memorandos circulares e circulares organizam o serviço e orientam condutas. Muitas vezes vêm antes de existir portaria, decreto ou lei sobre o assunto. Não criam obrigação para terceiros. Só entram no acervo os de circulação ampla e sem caráter restrito.
5. **Dentro do mesmo galho valem os critérios clássicos:** a norma posterior prevalece sobre a anterior e a especial sobre a geral (LINDB, art. 2º). A árvore não resolve conflitos: mostra a camada, o ramo e a data de cada ato.

## 4. Fundamentos e grau de conferência

| Fundamento | Sustenta | Conferência |
|---|---|---|
| CF, art. 32, caput e § 1º | Lei Orgânica do DF (A) e competências do DF | Confirmado no acervo |
| CF, art. 198, I; Lei 8.080/1990, art. 9º | Direção única do SUS em cada esfera: ramos federal e distrital | Confirmado no acervo |
| Lei 8.080/1990, art. 14-A | Comissões intergestores (CIT na camada D) | Confirmado no acervo |
| Lei 8.080/1990, art. 19-Q | PCDT como atribuição do Ministério da Saúde (E, federal) | Confirmado no acervo |
| Lei 3.268/1957 | Conselhos de Medicina criados por lei (ramo dos conselhos) | No acervo |
| CF, arts. 24, 59, 84 e 87 | Competência concorrente, espécies legislativas, decreto regulamentar e instruções do Ministro | Não transcrito (pendência B080) |
| LC 95/1998, arts. 1º, 9º e 10 | Estrutura interna do texto (artigo, parágrafo, inciso, alínea, item) e revogação expressa; não ordena as normas entre si | Não transcrito (B080) |
| LINDB (Decreto-Lei 4.657/1942), art. 2º | Critérios cronológico e da especialidade | Não transcrito (B080) |
| STF, RE 377.457 | Lei complementar e ordinária sem hierarquia | Fonte secundária |
| Kelsen, *Teoria Pura do Direito*; Bobbio, *Teoria do Ordenamento Jurídico*; Hely Lopes Meirelles, *Direito Administrativo Brasileiro* | Escalonamento da ordem jurídica, critérios de antinomia e separação entre atos normativos e ordinatórios | Doutrina (edição a conferir) |

## 5. Campos do cabeçalho usados no cálculo

- `natureza`: `normativa`, `assistencial`, `ordinatoria` (valor novo), `gestao`, `referencia-externa`, `artigo`.
- `especie`: lista da skill de transcrição. Valores novos propostos para a v1.16: `emenda-constitucional`, `medida-provisoria`, `decreto-legislativo`, `pcdt`, `manual`, `linha-de-cuidado`, `pop`, `parecer`, `memorando-circular`, `circular`, `oficio-circular`, `comunicado`. Valor novo da v1.22.1 (decisão ESPECIE-DECRETO-LEI-ONDA9, 31/12/2026): `decreto-lei`, na camada B.
- `esfera`: dá o ramo quando o documento ainda não tem `orgao_emissor`.
- `orgao_emissor` (campo novo, valores em `hierarquia.yml`) e `unidade_emissora` (campo novo, texto livre com a sigla da unidade, como SES/SETIS). `orgao_emissor` está preenchido nos 307 documentos desde a v1.62.0 (etapa H3); `unidade_emissora` é opcional e vai sendo preenchido nas transcrições novas e nas revisões.

## 6. Como evolui

- Mudança de camada, de ramo ou de regra: só com o Victor (AUTONOMIA.md, seção 3), com nova versão deste arquivo e entrada em `backlog-versoes.md`.
- Órgão novo em `orgaos`: segue a mesma regra, porque muda o ramo de documentos.
- Checagem: `python3 ferramentas/hierarquia.py` mostra a contagem por camada e ramo e sai com erro se algum documento não casar com nenhuma regra.

## 7. Histórico

- **v1.0, acervo v1.62.0 (2026-12-03):** `orgao_emissor` nos 307 documentos, `aprovado-por` em 93 documentos da pasta 10, pasta `11-atos-ordinatorios`.
- **Acervo v1.63.0 (2026-12-03):** primeiro documento da camada F, o Memorando Circular nº 27/2026 - SES/SETIS.
- **v1.0 (2026-12-03):** criação, a partir da proposta discutida na sessão S010 (D050 a D056).
