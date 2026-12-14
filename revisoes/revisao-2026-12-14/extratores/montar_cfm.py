import re, os
S = '<pasta de trabalho>/cfm/'
R = '<acervo>/03-resolucoes-cfm/'
ASS_CFM_OLD = 'JOSÉ HIRAN DA SILVA GALLO ALEXANDRE DE MENEZES RODRIGUES\n\nPresidente do CFM Secretário-Geral do CFM'
ASS_CFM_NEW = 'JOSÉ HIRAN DA SILVA GALLO\n\nPresidente do CFM\n\nALEXANDRE DE MENEZES RODRIGUES\n\nSecretário-Geral do CFM'
def corpo(n, extra):
    t = open(S + n + '.txt', encoding='utf-8').read().strip()
    assert ASS_CFM_OLD in t; t = t.replace(ASS_CFM_OLD, ASS_CFM_NEW)
    for a, b in extra:
        assert a in t, a[:60]; t = t.replace(a, b)
    t = re.sub(r'^(EXPOSIÇÃO DE MOTIVOS.*)$', r'### \1', t, flags=re.M)
    t = re.sub(r'^(REFERÊNCIAS BIBLIOGRÁFICAS:)$', r'#### \1', t, flags=re.M)
    return t
DOCS = {
 '2475_2026': dict(
  nome='RESOLUCAO-CFM-2475-2026-REVOGA-RES-2418-2024-ALTERA-ART-3-RES-2381-2024', ano='2026', num='2475',
  titulo='Resolução CFM nº 2.475, de 25 de novembro de 2026 — Revoga a Resolução CFM nº 2.418/2024, de 2 de outubro de 2024 (e dá nova redação ao art. 3º da Resolução CFM nº 2.381/2024)',
  autor='Conselho Federal de Medicina (José Hiran da Silva Gallo, Presidente; Alexandre de Menezes Rodrigues, Secretário-Geral; Alcindo Cerci Neto, Conselheiro Relator; Rosylane das Mercês Rocha, Conselheira Relatora)',
  criacao='2026-11-25', pub='2026-12-11', pubtxt='2026-12-11 (DOU, Edição 233, Seção 1, p. 215)',
  status='Vigente desde a publicação, em 11/12/2026 (art. 3º); em vigor segundo a busca de normas do CFM (14/12/2026). Revoga a Resolução CFM nº 2.418/2024 e devolve ao art. 3º da Resolução CFM nº 2.381/2024 a redação original; as duas mudanças já constam dos PDFs compilados do CFM dessas resoluções',
  temas='[documentos-medicos, etica-e-exercicio-profissional]', inicio='2026-12-11', situacao='vigente',
  fonte_verif='Busca de normas do portal do CFM (situação da norma) e texto da própria resolução (art. 3º)',
  rel=['  - {tipo: fundamenta-se-em, referencia: "Lei nº 3.268/1957", alvo: "LEI-FEDERAL-3268-1957-CONSELHOS-DE-MEDICINA", dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Decreto nº 44.045/1958", alvo: "DECRETO-FEDERAL-44045-1958-REGULAMENTA-LEI-3268-1957", dispositivo: null}',
       '  - {tipo: revoga, referencia: "Resolução CFM nº 2.418/2024", alvo: "RESOLUCAO-CFM-2418-2024-ALTERA-ART-3-RES-2381-2024", dispositivo: null}',
       '  - {tipo: altera, referencia: "Resolução CFM nº 2.381/2024", alvo: "RESOLUCAO-CFM-2381-2024-DOCUMENTOS-MEDICOS", dispositivo: "art. 3º"}'],
  pags=3, gerado='11/12/2026', sha='4bea98129206d65d1abae76414727f31da0cd024249d8ef24864c65df9e564e7',
  extra=[('Art. 3º É obrigatória a identificação dos interessados na obtenção de documento médico, tanto', '> Art. 3º É obrigatória a identificação dos interessados na obtenção de documento médico, tanto'),
         ('Alcindo Cerci Neto Rosylane das Mercês Rocha\n\nConselheiro Relator Conselheira Relatora', 'Alcindo Cerci Neto\n\nConselheiro Relator\n\nRosylane das Mercês Rocha\n\nConselheira Relatora')],
  obs_extra=['- **Nova redação citada:** o art. 3º dado à Resolução CFM nº 2.381/2024, recuado no original e sem aspas, foi transcrito em bloco de citação (`>`), como na transcrição da Resolução CFM nº 2.418/2024.',
             '- **Normas atingidas:** a Resolução CFM nº 2.418/2024, revogada (`RESOLUCAO-CFM-2418-2024-ALTERA-ART-3-RES-2381-2024.md`, versão 1.2), e o art. 3º da Resolução CFM nº 2.381/2024 (`RESOLUCAO-CFM-2381-2024-DOCUMENTOS-MEDICOS.md`, versão 1.2, com o texto compilado do CFM de 11/12/2026).',
             '- **Grafia do original preservada:** dois artigos numerados "Art. 3°" seguidos (o da nova redação citada e o da vigência, que seria o terceiro artigo da resolução); "publicada 09/10/2024" sem "em"; os nomes dos relatores em caixa baixa, ao contrário das assinaturas da resolução.',
             '- **Assinaturas:** lado a lado no original (Presidente e Secretário-Geral; os dois relatores), transcritas em sequência, nome e cargo.'],
  entrada='Entrada no acervo pela vigilância de vigência (Trilha M, M-03) na revisão semanal de 14/12/2026: a busca de normas do CFM mostrou esta resolução, que revoga a Resolução CFM nº 2.418/2024 e altera a nº 2.381/2024, ambas no acervo (ato alterador transcrito à parte, §HTML, item 9, da skill).'),
 '2460': dict(
  nome='RESOLUCAO-CFM-2460-2026-VANTAGEM-ECONOMICA-CONTRATACAO', ano='2026', num='2460',
  titulo='Resolução CFM nº 2.460, de 21 de maio de 2026 — Veda o pagamento, recebimento ou concessão de vantagem econômica vinculada à contratação de médicos ou à indicação de serviços assistenciais',
  autor='Conselho Federal de Medicina (José Hiran da Silva Gallo, Presidente; Alexandre de Menezes Rodrigues, Secretário-Geral; Francisco Eduardo Cardoso Alves, Conselheiro Relator)',
  criacao='2026-05-21', pub='2026-06-15', pubtxt='2026-06-15 (DOU, Edição 109, Seção 1, p. 200)',
  status='Vigente desde a publicação, em 15/06/2026 (art. 7º); em vigor segundo a busca de normas do CFM (14/12/2026)',
  temas='[etica-e-exercicio-profissional, contratualizacao-e-parcerias]', inicio='2026-06-15', situacao='vigente',
  fonte_verif='Busca de normas do portal do CFM (situação da norma) e texto da própria resolução (art. 7º)',
  rel=['  - {tipo: fundamenta-se-em, referencia: "Lei nº 3.268/1957", alvo: "LEI-FEDERAL-3268-1957-CONSELHOS-DE-MEDICINA", dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Decreto nº 44.045/1958", alvo: "DECRETO-FEDERAL-44045-1958-REGULAMENTA-LEI-3268-1957", dispositivo: null}'],
  pags=4, gerado='15/06/2026', sha='c6924c601cd0a9eb6e977a96a54e398d29c684d2ec7b8462df0331e857e29458', extra=[],
  obs_extra=['- **Grafia do original preservada:** "aliada a ausência" e "a apreciação plenária" sem crase; aspas curvas em “cashback”.',
             '- **Assinaturas:** lado a lado no original (Presidente e Secretário-Geral), transcritas em sequência, nome e cargo.'],
  entrada='Entrada no acervo: Onda 7 do `ROADMAP-ACERVO.md`, item R7-18 (aprovado pelo Victor em 04/12/2026, BT2612-M7), transcrito na revisão semanal de 14/12/2026.'),
 '2462': dict(
  nome='RESOLUCAO-CFM-2462-2026-ATRASO-DE-PAGAMENTO-INTERMEDIADORAS', ano='2026', num='2462',
  titulo='Resolução CFM nº 2.462, de 22 de maio de 2026 — Dispõe sobre medidas administrativas aplicáveis a pessoas jurídicas prestadoras de serviços médicos em caso de inadimplemento remuneratório',
  autor='Conselho Federal de Medicina (José Hiran da Silva Gallo, Presidente; Alexandre de Menezes Rodrigues, Secretário-Geral; Maíra Pereira Dantas, Conselheira Relatora; Raphael Câmara Medeiros Parente, Conselheiro Relator)',
  criacao='2026-05-22', pub='2026-06-02', pubtxt='2026-06-02 (DOU, Edição 102, Seção 1, p. 121)',
  status='Suspensa integralmente por decisão judicial proferida nos autos do Processo nº 1025417-59.2026.4.01.0000, segundo a nota no alto do PDF do CFM (gerado em 11/08/2026) e a marca \\"[RESOLUÇÃO SUSPENSA]\\" na ementa da busca de normas do CFM (14/12/2026), cujo campo Situação, porém, ainda diz \\"Em vigor\\". Entraria em vigor 30 dias após a publicação (art. 8º), em 02/07/2026',
  temas='[contratualizacao-e-parcerias, etica-e-exercicio-profissional]', inicio='2026-07-02', situacao='suspensa',
  fonte_verif='Nota de suspensão no PDF do CFM e busca de normas do portal do CFM (ementa marcada \\"[RESOLUÇÃO SUSPENSA]\\"; campo Situação \\"Em vigor\\")',
  rel=['  - {tipo: fundamenta-se-em, referencia: "Lei nº 3.268/1957", alvo: "LEI-FEDERAL-3268-1957-CONSELHOS-DE-MEDICINA", dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Decreto nº 44.045/1958", alvo: "DECRETO-FEDERAL-44045-1958-REGULAMENTA-LEI-3268-1957", dispositivo: null}'],
  pags=6, gerado='11/08/2026', sha='64ef908f378a254260f6d4cdaf1fc2de76711b3df5b83c113c8fa72d256b24b4',
  extra=[('RAPHAEL CÂMARA MEDEIROS\n\nMAÍRA PEREIRA DANTAS\n\nPARENTE\n\nConselheira relatora\n\nConselheiro relator', 'MAÍRA PEREIRA DANTAS\n\nConselheira relatora\n\nRAPHAEL CÂMARA MEDEIROS PARENTE\n\nConselheiro relator')],
  obs_extra=['- **Suspensão:** a linha "*RESOLUÇÃO SUSPENSA integralmente por decisão judicial proferida nos autos do Processo n° 1025417-59.2026.4.01.0000." está no PDF do CFM entre a nota de publicação e a ementa e foi mantida no corpo, com o asterisco. Pela regra da skill (situação `suspensa` para norma inteira suspensa por decisão judicial), `vigencia.situacao` é `suspensa`, embora o campo Situação da busca de normas do CFM diga "Em vigor"; a divergência fica registrada. O teor da decisão não foi consultado.',
             '- **Grafia do original preservada:** "Lei n° 9.637 de 15 de maio de 1988" nas referências (a lei é de 1998, como diz a exposição de motivos); "Resolução CFM n° 2.062/2013" na exposição de motivos e "Resolução CFM nº 2.056/2013" nas referências; aspas curvas em “amortecedor”.',
             '- **Assinaturas:** lado a lado no original (Presidente e Secretário-Geral; os dois relatores, com o sobrenome "PARENTE" quebrado em segunda linha), transcritas em sequência, nome e cargo.'],
  entrada='Entrada no acervo: Onda 7 do `ROADMAP-ACERVO.md`, item R7-17 (aprovado pelo Victor em 04/12/2026, BT2612-M7), transcrito na revisão semanal de 14/12/2026.'),
}
for k, d in DOCS.items():
    body = corpo(k, d['extra'])
    url = f"https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/{d['ano']}/{d['num']}_{d['ano']}.pdf"
    fm = f'''---
id_documento: "{d['nome']}"
titulo: "{d['titulo']}"
tipo_documental: "Resolução"
instituicao_origem: "Conselho Federal de Medicina (CFM)"
autor: "{d['autor']}"
data_criacao: "{d['criacao']}"
data_publicacao: "{d['pub']}"
idioma: "Português (Brasil)"
status_documental: "{d['status']}"
arquivo_original: "{d['nome']}.pdf"
fonte_externa: "{url}"
data_transcricao: "2026-12-14"
versao_transcricao: "1.0"
temas: {d['temas']}
subtemas: []
esfera: federal
orgao_emissor: cfm
especie: resolucao
natureza: normativa
vigencia:
  situacao: {d['situacao']}
  inicio: "{d['inicio']}"
  fim: null
  verificada_em: "2026-12-14"
  fonte_verificacao: "{d['fonte_verif']}"
relacoes:
''' + '\n'.join(d['rel']) + f'''
publicacao_oficial:
  publicado: true
  veiculo: "{d['pubtxt']}"
acesso: publico
---
'''
    ficha = f'''# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | {d['titulo']} |
| Tipo Documental | Resolução |
| Instituição de Origem | Conselho Federal de Medicina (CFM) |
| Autor(es) | {d['autor']} |
| Data de Criação | {d['criacao']} |
| Data de Publicação | {d['pubtxt']} |
| Data de Transcrição | 2026-12-14 |
| Idioma | Português (Brasil) |
| Número de Páginas | {d['pags']} |
| Nome do Arquivo Original | {d['nome']}.pdf |
| Link Externo de Acesso | {url} |
| Versão da Transcrição | 1.0 |

---

'''
    obs = [f"- **Fonte:** PDF publicado pelo Conselho Federal de Medicina no sistema de normas ({url}), baixado em 14/12/2026, às 04h09 (horário de Brasília); {d['pags']} páginas, gerado no Microsoft Word em {d['gerado']} (metadados do arquivo); SHA-256 `{d['sha']}`. É a versão diagramada pelo CFM, não o fac-símile do DOU. O PDF foi guardado na pasta `00-entrada` com o nome-base deste Markdown.",
           '- **Retirado do corpo:** o rodapé de endereço do CFM ("SGAS, Qd. 616, …" e "CEP 70.200-760 | Brasília/DF - https://portal.cfm.org.br"), o logotipo do cabeçalho e, quando há, o número da página no alto, repetidos em todas as páginas.',
           '- **Publicação:** linha "Publicado em: … | Edição: … | Seção: 1 | Página: …" abaixo do título, mantida no corpo.',
           ] + d['obs_extra'] + [
           '- **Método (§HTML, item 10, da skill v1.20):** extração caractere a caractere com PyMuPDF (`get_text("rawdict")`), com detecção de risco pelo traço preto no meio das letras (nenhum texto riscado neste PDF); trechos da mesma linha reunidos; parágrafo novo pelo espaço entre linhas (acima de 1,8 vez o espaço comum do documento), pelo recuo de primeira linha, pelos marcadores jurídicos e pelas linhas de assinatura; na troca de página, a linha que começa na margem continua o parágrafo anterior; hífen no fim da linha mantido (hífen real do Word). "EXPOSIÇÃO DE MOTIVOS" com `###` e "REFERÊNCIAS BIBLIOGRÁFICAS" com `####` (D11). Sem marcadores de página. Os extratores usados estão em `revisoes/revisao-2026-12-14/extratores/`.',
           '- **Links do PDF (não transcritos como link):** a nota de publicação (DOU) e as remissões a leis (Planalto) e a resoluções do CFM.',
           '- **Conferência de vigência:** busca de normas do portal do CFM (https://portal.cfm.org.br/buscar-normas-cfm-e-crm/), consultada em 14/12/2026, às 04h10 (horário de Brasília).',
           '- **' + d['entrada'].split(':')[0] + ':**' + d['entrada'].split(':', 1)[1],
           '- **Conferência:** palavra a palavra, o PDF (sem o rodapé e o cabeçalho do CFM) e a transcrição têm NNN palavras cada, sem nenhuma faltando ou sobrando.']
    md = fm + ficha + '# Observações da Conversão\n\n' + '\n'.join(obs) + '\n\n---\n\n# Conteúdo Integral Transcrito\n\n' + body + f'''

---

# Controle de Integridade

## Resultado da Conversão

- Total de páginas identificadas: {d['pags']}
- Total de páginas processadas: {d['pags']}
- OCR utilizado: Não
- Falhas de leitura: Não
- Conteúdo parcialmente recuperado: Não
- Conferência palavra a palavra (PDF sem o rodapé e o cabeçalho do CFM × Conteúdo Integral Transcrito): PDF NNN · MD NNN · faltando 0 · sobrando 0

## Status da Conversão

**Conversão Completa**
'''
    open(R + d['nome'] + '.md', 'w', encoding='utf-8').write(md)
    print(R + d['nome'] + '.md')
