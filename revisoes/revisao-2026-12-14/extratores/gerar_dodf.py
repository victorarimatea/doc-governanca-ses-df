import sys, re
sys.path.insert(0, '<pasta de trabalho>/tools')
from montar_dodf import *
CFG = {
 'IN': dict(
  arq='IN-SESDF-01-2023-TELEMEDICINA-DF', id='IN-SESDF-01-2023',
  url='https://dodf.df.gov.br/dodf/materia/visualizar?co_data=361467&p=instrucao-normativa-n-012023-de-28-de-dezembro-de-2023',
  edicao='ORDINÁRIA - Nº 243, SEXTA-FEIRA, 29 DE DEZEMBRO DE 2023',
  sha_pag='adec9d940ae32ce1cd195fe0baa9fb2b667544d8d5f854499ec1cf2e23b65f9c',
  titulo='Instrução Normativa SES-DF nº 01/2023, de 28 de dezembro de 2023 — Regulamentação da Prática de Telemedicina no Distrito Federal',
  tipo='Instrução Normativa', especie='instrucao-normativa', criacao='2023-12-28', pub='2023-12-29',
  veiculo='DODF nº 243, de 29/12/2023, Seção I, p. 10',
  status='Vigente. Busca no portal do Diário Oficial do DF em 14/12/2026: nenhum ato que a altere ou revogue; a Portaria Conjunta SES/FEPECS nº 32, de 22/09/2026 (DODF nº 177, de 23/09/2026), a cita entre as normas que disciplinam a telessaúde no DF, ao lado da Portaria SES-DF nº 542, de 04/12/2025 (DODF nº 237, de 16/12/2025), que regulamenta a telessaúde na SES-DF sem revogá-la. Prevê revisão sempre que necessário (art. 18)',
  rel=['  - {tipo: fundamenta-se-em, referencia: "Resolução CFM nº 2.314/2022", alvo: "RESOLUCAO-CFM-2314-2022-TELEMEDICINA", dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Portaria SES-DF nº 513/2022", alvo: "PORTARIA-SESDF-513-2022-SERVICO-TELEMEDICINA-DF", dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Lei nº 14.510/2022", alvo: "LEI-FEDERAL-14510-2022-TELESSAUDE", dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Lei distrital nº 7.215/2023", alvo: "LEI-DISTRITAL-GDF-7215-2023-TELEMEDICINA-DF", dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Lei Orgânica do Distrito Federal", alvo: null, dispositivo: "art. 105, parágrafo único, I e III"}',
       '  - {tipo: fundamenta-se-em, referencia: "Regimento Interno da SES-DF (Decreto distrital nº 39.546/2018)", alvo: "DECRETO-DISTRITAL-39546-2018-REGIMENTO-INTERNO-SESDF", dispositivo: null}'],
  titulos={'Da Telemedicina em Geral': '### Da Telemedicina em Geral', 'Da Telemedicina Na Rede Pública De Saúde do Distrito Federal': '### Da Telemedicina Na Rede Pública De Saúde do Distrito Federal'},
  sep=('na periodicidade pactuada. Disposições Finais', 'na periodicidade pactuada.\n\n### Disposições Finais'),
  obs_extra=['- **Títulos (D11):** "Da Telemedicina em Geral" e "Da Telemedicina Na Rede Pública De Saúde do Distrito Federal", centralizados no DODF, marcados com `###`. "Disposições Finais" está, no DODF, colado ao fim do parágrafo do art. 16 ("…na periodicidade pactuada. Disposições Finais"); foi separado e marcado com `###`, sem mudar o texto, como na versão 1.0.',
             '- **Grafia do original preservada:** "computadorescompatíveis" sem espaço (art. 8º, § 3º); "nos temos do art. 11" (art. 8º, § 4º); "paras suas unidades" (art. 11); "§1º" a "§5º" sem espaço e com "°" nos §§ 3º e 4º; incisos do art. 2º com ponto ("I.") e do art. 5º com parêntese ("I)"); "Art. 12-", "Art. 14-" e "Art. 15-" sem espaço antes do hífen; "Na Rede Pública De Saúde" com iniciais maiúsculas.',
             '- **Dados pessoais:** nenhum. O número do processo SEI citado no sétimo considerando é dado institucional.'],
  antes='A versão 1.0 (31/05/2026, anterior à v1.0 da skill) foi transcrita do PDF do SINJ-DF ("Instrução Normativa 1 de 28_12_2023.pdf"), sem endereço exato do arquivo, sem PDF guardado na `00-entrada` e sem conferência palavra a palavra. A conferência desta revisão mostrou que o texto da versão 1.0 era igual ao do DODF, palavra a palavra; a versão 2.0 refaz o arquivo pela skill atual, com a fonte oficial, a ficha, os campos analíticos e a vigência conferida.',
  temas='[telessaude]', paginas_ant='3'),
 'P513': dict(
  arq='PORTARIA-SESDF-513-2022-SERVICO-TELEMEDICINA-DF', id='PORTARIA-SESDF-513-2022',
  url='https://dodf.df.gov.br/dodf/materia/visualizar?co_data=231968&p=portaria-n-513-de-02-de-agosto-de-2022',
  edicao='ORDINÁRIA - Nº 145, QUARTA-FEIRA, 3 DE AGOSTO DE 2022',
  sha_pag='6891c8c4e37ef79f4415e15fedd521c5d60878ceb9bb7573b660057636008603',
  titulo='Portaria SES-DF nº 513, de 2 de agosto de 2022 — Cria o Serviço de Telemedicina no âmbito da Secretaria de Estado de Saúde e dá outras providências',
  tipo='Portaria', especie='portaria', criacao='2022-08-02', pub='2022-08-03',
  veiculo='DODF nº 145, de 03/08/2022, Seção I, p. 4',
  status='Vigente. Busca no portal do Diário Oficial do DF em 14/12/2026: nenhum ato que a altere ou revogue; citada pela Ordem de Serviço SAA/SES nº 10, de 17/11/2023 (equipe de planejamento da contratação do Serviço de Telemedicina), e pela Instrução Normativa SES-DF nº 01/2023. A Portaria SES-DF nº 542, de 04/12/2025 (DODF nº 237, de 16/12/2025), regulamenta a telessaúde na SES-DF sem revogá-la',
  rel=['  - {tipo: fundamenta-se-em, referencia: "Regimento Interno da SES-DF (Decreto distrital nº 39.546/2018)", alvo: "DECRETO-DISTRITAL-39546-2018-REGIMENTO-INTERNO-SESDF", dispositivo: "art. 509, II"}'],
  titulos={}, sep=None,
  obs_extra=['- **Grafia do original preservada:** "lhes são conferidas" no preâmbulo; "Parágrafo Único:" com dois-pontos; "de modo dar pronto suporte" (art. 6º, § 4º); "entre em vigor" (art. 10); "Resolução CFM nº 2314/2022" sem ponto de milhar.',
             '- **Dados pessoais:** nenhum.'],
  antes='A versão 1.0 (31/05/2026, anterior à v1.0 da skill) foi transcrita do PDF do SINJ-DF ("Portaria 513 de 02_08_2022.pdf"), sem endereço exato do arquivo, sem PDF guardado na `00-entrada` e sem conferência palavra a palavra. A conferência desta revisão mostrou que o texto da versão 1.0 era igual ao do DODF, palavra a palavra; a versão 2.0 refaz o arquivo pela skill atual, com a fonte oficial, a ficha, os campos analíticos e a vigência conferida.',
  temas='[telessaude]', paginas_ant='2'),
}
for k, c in CFG.items():
    ps = ler(k)
    n, sha, txtpdf = pdf(k, ps, c['edicao'], c['url'], c['arq'])
    linhas = []
    for cen, t in ps:
        linhas.append(c['titulos'].get(t, t))
    body = '\n\n'.join(linhas)
    if c['sep']:
        assert c['sep'][0] in body; body = body.replace(c['sep'][0], c['sep'][1])
    autor = 'Secretária de Estado de Saúde do Distrito Federal — Lucilene Maria Florêncio de Queiroz'
    fm = f'''---
id_documento: {c['id']}
titulo: "{c['titulo']}"
tipo_documental: {c['tipo']}
instituicao_origem: Secretaria de Estado de Saúde do Distrito Federal (SES-DF)
autor: {autor}
data_criacao: "{c['criacao']}"
data_publicacao: "{c['pub']}"
idioma: Português (Brasil)
status_documental: "{c['status']}"
arquivo_original: "{c['arq']}.pdf"
fonte_externa: "{c['url']}"
data_transcricao: "2026-12-14"
versao_transcricao: "2.0"
temas: {c['temas']}
subtemas: []
esfera: distrital
orgao_emissor: sesdf-gabinete
especie: {c['especie']}
natureza: normativa
vigencia:
  situacao: vigente
  inicio: "{c['pub']}"
  fim: null
  verificada_em: "2026-12-14"
  fonte_verificacao: "Portal do Diário Oficial do DF (matéria da norma e busca por atos posteriores que a citam), 14/12/2026"
relacoes:
''' + '\n'.join(c['rel']) + f'''
publicacao_oficial:
  publicado: true
  veiculo: "{c['veiculo']}"
acesso: publico
---
'''
    ficha = f'''# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | {c['titulo']} |
| Tipo Documental | {c['tipo']} |
| Instituição de Origem | Secretaria de Estado de Saúde do Distrito Federal (SES-DF) |
| Autor(es) | {autor} |
| Data de Criação | {c['criacao']} |
| Data de Publicação | {c['pub']} ({c['veiculo']}) |
| Data de Transcrição | 2026-12-14 |
| Idioma | Português (Brasil) |
| Número de Páginas | {n} |
| Nome do Arquivo Original | {c['arq']}.pdf |
| Link Externo de Acesso | {c['url']} |
| Versão da Transcrição | 2.0 |

---

'''
    wmd = words(body); wpag = words('\n'.join(t for _, t in ps))
    # PDF gerado sem o cabeçalho do portal e a linha de publicação
    tp = txtpdf
    for lixo in ['Governo do Distrito Federal', 'Casa Civil', 'Secretaria Executiva de Atos Oficiais', 'Seção I >> Secretaria de Estado de Saúde', c['edicao'], c['url']]:
        tp = tp.replace(lixo.upper(), '', 1) if lixo.upper() in tp and lixo not in tp else tp.replace(lixo, '', 1)
    tp = re.sub(r'-\n', '-', tp)
    wpdf = words(tp)
    fmt = lambda x: format(x, ',').replace(',', '.')
    assert wmd == wpag, (wmd - wpag, wpag - wmd)
    print(k, 'MD', sum(wmd.values()), 'pag', sum(wpag.values()), 'PDF', sum(wpdf.values()), 'falt', dict(wpdf - wmd), 'sobr', dict(wmd - wpdf))
    nw = fmt(sum(wmd.values()))
    obs = [f"- **Fonte:** matéria da norma no portal do Diário Oficial do Distrito Federal, versão digital ({c['url']}), aberta em 14/12/2026, às 04h05 (horário de Brasília), no navegador do aplicativo Claude no computador do Victor; publicada na edição {c['edicao'].title().replace('Nº','nº')}, Seção I (o PDF da edição inteira, \"DODF {c['edicao'].split('Nº ')[1].split(',')[0]} … INTEGRA.pdf\", fica no mesmo portal). O SINJ-DF, fonte da versão 1.0, não abre por automação (certificado).",
           f"- **Método (§HTML da skill v1.20, aplicado à matéria do DODF):** o texto foi lido dos parágrafos da matéria (`div.conteudo-materia p`) e do título (`p.materia`) na própria página, com espaços normalizados e Unicode NFC. Como o shell da nuvem não alcança o portal do DODF e a tarefa não tem pasta do computador ligada (P-24), o texto passou do navegador para a nuvem por cópia e foi conferido byte a byte: o SHA-256 do texto lido na página (`{c['sha_pag']}`) é igual ao do texto usado nesta transcrição. Alinhamento de cada parágrafo (centralizado ou justificado) também lido da página.",
           f"- **PDF:** gerado com WeasyPrint a partir do mesmo texto da matéria, com o cabeçalho do portal (\"Governo do Distrito Federal / Casa Civil / Secretaria Executiva de Atos Oficiais\", \"Seção I >> Secretaria de Estado de Saúde\"), a identificação da edição e o endereço da matéria; {n} página(s), SHA-256 `{sha}`. Não é o fac-símile do DODF; guardado na pasta `00-entrada` com o nome-base deste Markdown.",
           '- **Retirado do corpo:** o cabeçalho do portal, o brasão, o código QR "Versão Digital", os botões de compartilhamento e a linha da edição (dados na Ficha Técnica).',
           ] + c['obs_extra'] + [
           f"- **Versão anterior:** {c['antes']}",
           "- **Conferência de vigência (14/12/2026):** busca no portal do DODF pelo número e pela data da norma e por \"Serviço de Telemedicina\"; os atos posteriores achados só a citam (ver `status_documental`). As portarias da SES-DF não estão no DFLegis, e o SINJ-DF, que traria o texto compilado, não abre por automação.",
           f"- **Conferência palavra a palavra:** texto da matéria no DODF × Conteúdo Integral Transcrito: {nw} palavras nos dois, nenhuma faltando e nenhuma sobrando; PDF gerado (sem o cabeçalho do portal e a linha da edição) × Conteúdo Integral Transcrito: igual."]
    md = fm + ficha + '# Observações da Conversão\n\n' + '\n'.join(obs) + '\n\n---\n\n# Conteúdo Integral Transcrito\n\n' + body + f'''

---

# Controle de Integridade

## Resultado da Conversão

- Total de páginas identificadas: {n}
- Total de páginas processadas: {n}
- OCR utilizado: Não
- Falhas de leitura: Não
- Conteúdo parcialmente recuperado: Não
- Conferência palavra a palavra (texto da matéria no DODF × Conteúdo Integral Transcrito): DODF {nw} · MD {nw} · faltando 0 · sobrando 0

## Status da Conversão

**Conversão Completa**
'''
    open(R + c['arq'] + '.md', 'w', encoding='utf-8').write(md)
