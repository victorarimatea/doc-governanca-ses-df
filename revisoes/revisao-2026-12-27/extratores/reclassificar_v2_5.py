"""Taxonomia v2.5 (itens TEMAS-ONDA6-L9, L10 e L11, aprovados pelo Victor em 21/12/2026): temas novos nos documentos
(regra 9 de TAXONOMIA.md). Só a linha `temas:` muda; nenhum documento ganha versão nova (classificação).
Uso: python3 -I reclassificar_v2_5.py <acervo>
"""
import os, re, sys
A = sys.argv[1]
V, P, O = 'atencao-as-pessoas-em-situacao-de-violencia', 'promocao-da-saude', 'ortopedia-traumatologia-e-reumatologia'
NOVO = {
 # violência
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-2-2020-NEPAV-NEGLIGENCIA-ABANDONO-PREVENCAO-ACIDENTES-APS.md': [V, 'vigilancia-em-saude', 'saude-da-crianca-e-do-adolescente', 'saude-da-pessoa-idosa'],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-3-2019-NEPAV-PREVENCAO-GRAVIDEZ-ADOLESCENCIA.md': ['saude-da-crianca-e-do-adolescente', 'saude-da-mulher', V, 'vigilancia-em-saude'],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-1-2018-NEPAV-ATENDIMENTO-MEDICO-APOS-VIOLENCIA-SEXUAL-PEP.md': [V, 'ist-hiv-e-hepatites-virais', 'urgencia-e-emergencia', 'saude-da-mulher'],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-3-2024-NEPAV-NOTIFICACAO-IMEDIATA-VIOLENCIA-SEXUAL-TENTATIVA-SUICIDIO.md': [V, 'vigilancia-em-saude', 'saude-mental', 'ist-hiv-e-hepatites-virais'],
 '10-protocolos-e-notas-tecnicas/PROTOCOLO-SESDF-2023-QUEIXAS-GINECOLOGICAS-PLANEJAMENTO-REPRODUTIVO-DIU-APS.md': ['saude-da-mulher', 'atencao-primaria-a-saude', 'ist-hiv-e-hepatites-virais', V],
 '01-legislacao-federal/LEI-FEDERAL-10778-2003-NOTIFICACAO-DA-VIOLENCIA-CONTRA-A-MULHER.md': [V, 'vigilancia-em-saude', 'saude-da-mulher'],
 '01-legislacao-federal/LEI-FEDERAL-12845-2013-ATENDIMENTO-A-VITIMAS-DE-VIOLENCIA-SEXUAL.md': [V, 'saude-da-mulher', 'urgencia-e-emergencia', 'atencao-hospitalar'],
 # promoção da saúde
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-1-2024-CCPS-PROMOCAO-DA-SAUDE-EMENDAS-PARLAMENTARES.md': [P, 'contratualizacao-e-parcerias', 'financiamento-e-descentralizacao', 'planejamento-em-saude'],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-2-2022-GVDANT-DUVIDAS-DISPOSITIVOS-ELETRONICOS-PARA-FUMAR.md': ['doencas-cronicas-nao-transmissiveis', 'vigilancia-em-saude', P],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-4-2020-GASF-RETOMADA-ATIVIDADES-COLETIVAS-APS-COVID-19.md': ['atencao-primaria-a-saude', 'doencas-infecciosas-e-transmissiveis', P],
 # ortopedia, traumatologia e reumatologia
 '10-protocolos-e-notas-tecnicas/CARTEIRA-DE-SERVICOS-SESDF-2023-ORTOPEDIA.md': ['carteira-de-servicos', O, 'regulacao-do-acesso', 'atencao-ambulatorial-especializada'],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-20-2018-DASIS-ENCAMINHAMENTO-REUMATOLOGIA-ADULTO.md': ['regulacao-do-acesso', 'atencao-ambulatorial-especializada', O],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-8-2021-GESSF-ENCAMINHAMENTO-FISIOTERAPIA-ORTOPEDIA-TRAUMATOLOGIA-REUMATOLOGIA.md': ['regulacao-do-acesso', 'atencao-ambulatorial-especializada', 'reabilitacao-e-fisioterapia', O],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-12-2023-GESSF-ENCAMINHAMENTO-TERAPIA-OCUPACIONAL-ORTOPEDIA-MMSS.md': ['regulacao-do-acesso', 'atencao-ambulatorial-especializada', 'reabilitacao-e-fisioterapia', O],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-17-2020-GESCIR-REGULACAO-CIRURGIAS-ELETIVAS-ORTOPEDIA.md': ['regulacao-do-acesso', 'atencao-hospitalar', O],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-21-2023-GESCIR-ENCAMINHAMENTO-ORTOPEDIA-TRAUMATOLOGIA.md': ['regulacao-do-acesso', 'atencao-ambulatorial-especializada', 'atencao-hospitalar', O],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-23-2023-GESCIR-REGULACAO-CIRURGIAS-ELETIVAS-ORTOPEDIA.md': ['regulacao-do-acesso', 'atencao-hospitalar', O],
 '10-protocolos-e-notas-tecnicas/NOTA-TECNICA-SESDF-24-2023-GESCIR-RETAGUARDA-URGENCIA-ORTOPEDIA-TRAUMATOLOGIA.md': ['urgencia-e-emergencia', 'transferencias-e-capacidade', 'regulacao-do-acesso', O],
}
for rel, temas in NOVO.items():
    p = os.path.join(A, rel); t = open(p, encoding='utf-8').read()
    antes = re.search(r'^temas: .*$', t, flags=re.M).group()
    t = t.replace(antes, 'temas: [' + ', '.join(temas) + ']', 1)
    open(p, 'w', encoding='utf-8').write(t)
    print(rel.split('/')[-1][:70], '|', antes[7:], '->', temas)
