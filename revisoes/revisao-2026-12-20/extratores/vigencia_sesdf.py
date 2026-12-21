"""Revisão de vigência (ETAPA 9, regra 6) de três portarias da SES-DF pela matéria do DODF, 20/12/2026."""
import re
R = '<acervo>/02-legislacao-distrital/'
FV = 'Portal do Diário Oficial do DF (matéria da norma e busca exata por atos posteriores que a citam), 20/12/2026'

CFG = {
 'PORTARIA-SESDF-839-2020-REVOGA-PORTARIA-570-2020': dict(
  status='Vigente (ato revogador de efeito exaurido; nenhum ato posterior o altera ou revoga). Busca no portal do Diário Oficial do DF em 20/12/2026: só a própria matéria (DODF nº 208, de 04/11/2020) e a página da edição em PDF',
  inicio='"2020-11-04"',
  linha='- **Conferência de vigência e de texto (versão 1.1, 20/12/2026):** busca exata no portal do Diário Oficial do DF por "Portaria nº 839, de 27 de outubro de 2020": só a matéria da própria portaria (https://dodf.df.gov.br/dodf/materia/visualizar?co_data=46221&p=portaria-n-839-de-27-de-outubro-de-2020; DODF nº 208, edição ordinária de 04/11/2020) e a edição em PDF; nenhum ato que a altere ou revogue. O texto da matéria, lido no navegador do aplicativo Claude no computador do Victor, tem as mesmas 98 palavras desta transcrição, sem nenhuma faltando ou sobrando. `vigencia.inicio` preenchido com a data de publicação (art. 2º). Corpo sem mudança.',
  corpo=None),
 'PORTARIA-SESDF-510-2025-EGRESSOS-DE-UTI': dict(
  status='Vigente. Busca no portal do Diário Oficial do DF em 20/12/2026: só a própria matéria (DODF nº 220, de 19/11/2025); nenhum ato que a altere ou revogue. Em vigor 15 dias depois da publicação (art. 14)',
  inicio=None,
  linha='- **Conferência de vigência e de texto (versão 1.1, 20/12/2026):** busca exata no portal do Diário Oficial do DF por "Portaria nº 510, de 07 de novembro de 2025" (e pela grafia "de 7 de novembro"): só a matéria da própria portaria (https://dodf.df.gov.br/dodf/materia/visualizar?co_data=550147&p=portaria-n-510-de-07-de-novembro-de-2025; DODF nº 220, edição ordinária de 19/11/2025); nenhum ato que a altere ou revogue. A comparação palavra a palavra do texto da matéria (lido no navegador do aplicativo Claude no computador do Victor) com esta transcrição achou uma única diferença: no art. 3º, § 5º, o DODF traz o endereço eletrônico institucional "<cerih.crdf@saude.df.gov.br>", que falta na página do SINJ-DF impressa em 13/10/2026 (o PDF-fonte tem as mesmas 1.900 palavras da versão 1.0; o SINJ-DF provavelmente tomou o endereço entre os sinais `<` e `>` por marcação HTML). A versão 1.1 restaura o endereço, como está no DODF (dado institucional, não pessoal); com ele, a transcrição tem as 1.906 palavras da matéria.',
  corpo=('mediante solicitação para o endereço eletrônico .', 'mediante solicitação para o endereço eletrônico <cerih.crdf@saude.df.gov.br>.')),
 'PORTARIA-SESDF-337-2023-TPD': dict(
  status='Vigente. Busca no portal do Diário Oficial do DF em 20/12/2026: nenhum ato que a altere ou revogue; a Ordem de Serviço nº 1.495, de 24/12/2025, da Subsecretaria de Gestão de Pessoas da SES-DF (DODF nº 248, de 05/01/2026, retificada no DODF nº 11, de 19/01/2026), instituiu grupo de trabalho para propor a alteração da portaria (atualização de valores e redistribuição de recursos)',
  inicio=None,
  linha='- **Conferência de vigência (versão 1.1, 20/12/2026):** busca exata no portal do Diário Oficial do DF por "Portaria nº 337, de 8 de setembro de 2023" e "…de 08 de setembro de 2023": a matéria da própria portaria (https://dodf.df.gov.br/dodf/materia/visualizar?co_data=332631&p=portaria-n-337-de-08-de-setembro-de-2023; DODF nº 172, edição ordinária de 13/09/2023), com as mesmas 4.237 palavras do PDF-fonte desta transcrição, a Ordem de Serviço nº 1.495, de 24/12/2025, da Subsecretaria de Gestão de Pessoas (DODF nº 248, de 05/01/2026), que institui grupo de trabalho para elaborar proposta de alteração da portaria, e a retificação dessa ordem de serviço (DODF nº 11, de 19/01/2026, troca da coordenação do grupo). Nenhuma alteração da portaria publicada até 20/12/2026. Corpo sem mudança. Rever na próxima conferência se o grupo de trabalho gerou portaria nova.',
  corpo=None),
}

for nome, c in CFG.items():
    p = R + nome + '.md'; s = open(p, encoding='utf-8').read()
    s = s.replace('versao_transcricao: "1.0"', 'versao_transcricao: "1.1"', 1)
    s = s.replace('| Versão da Transcrição | 1.0 |', '| Versão da Transcrição | 1.1 |', 1)
    s = re.sub(r'^status_documental: ".*"$', 'status_documental: "' + c['status'] + '"', s, count=1, flags=re.M)
    s = s.replace('  verificada_em: "2026-10-13"\n  fonte_verificacao: "Página da norma no SINJ-DF"',
                  f'  verificada_em: "2026-12-20"\n  fonte_verificacao: "{FV}"', 1)
    if c['inicio']:
        s = s.replace('  inicio: null\n', f'  inicio: {c["inicio"]}\n', 1)
    if c['corpo']:
        assert s.count(c['corpo'][0]) == 1
        s = s.replace(c['corpo'][0], c['corpo'][1])
    # linha de conferência ao fim das Observações (antes do separador que abre o Conteúdo)
    marca = '\n\n---\n\n# Conteúdo Integral Transcrito'
    assert s.count(marca) == 1
    s = s.replace(marca, '\n' + c['linha'] + marca)
    if nome.startswith('PORTARIA-SESDF-510'):
        s = s.replace('- Conferência palavra a palavra (PDF sem rodapé', '- Versão 1.1: endereço eletrônico do art. 3º, § 5º, restaurado pelo DODF (texto da matéria 1.906 palavras × transcrição 1.906; faltando 0; sobrando 0).\n- Conferência palavra a palavra da versão 1.0 (PDF sem rodapé', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(nome, 'ok')
