#!/usr/bin/env python3
"""Rotina de revisão do grupo 1: monta o Markdown dos Anexos do R6-0291 a partir de r0291-cel.json
(anexo0291.py) e do Anexo 7 escrito à mão (R6-0291-anexo7.md). Uso: monta0291.py <saida.md>"""
import json, sys

C = json.load(open('/home/claude/onda6/g1/r0291-cel.json', encoding='utf-8'))
A7 = open('/home/claude/onda6/g1/R6-0291-anexo7.md', encoding='utf-8').read().strip()


def T(pg, i=0):
    return [list(r) for r in C[str(pg)]['tabelas'][i]]


def linha(r):
    return '| ' + ' | '.join((c or '') for c in r) + ' |'


def tabela(cab, rows, regiao=True):
    out = [linha(cab), '|' + '---|' * len(cab)]
    for r in rows:
        r = [(c or '') for c in r]
        if regiao and r[0] and not any(r[1:]):
            r[0] = f'**{r[0]}**'
        out.append(linha(r))
    return '\n'.join(out)


md = ["### Anexo — Anexos NT PEP (formulário)", '', 'ANEXOS', '']
# Anexo 1
a1 = T(1) + T(2) + T(3, 0)
md += ['#### Anexo 1 - Unidades Básicas de Saúde (UBS) com farmácias dispensadoras de PEP', '',
       tabela(a1[0], a1[1:]), '']
# Anexo 2
a2 = T(3, 1) + T(4) + T(5)
md += ['#### Anexo 2 - Unidades Dispensadoras de Medicamentos Antirretrovirais', '', tabela(a2[0], a2[1:]), '']
# Anexo 3
p6 = T(6)
tit = p6[0][0]
rows = p6[2:] + T(7) + T(8) + [[''] + r for r in T(9)] + T(10) + T(11)
for pg in (12, 15):
    t = T(pg)
    rows[-1][-1] = rows[-1][-1] + ' ' + t[0][-1]
    rows += t[1:]
    if pg == 12:
        rows += T(13) + T(14)
rows += T(16) + T(17)
md += ['#### Anexo 3 - Centros de Especialidades para a Atenção às Pessoas em Situação de Violência Sexual, Familiar e Doméstica - CEPAV', '',
       tit.replace('-CEPAV Atendimento', '-CEPAV\n\nAtendimento').replace('Rede de Centros de Atenção Integral a Pessoas em Situação de Violência – “Flores em Rede”', '**Rede de Centros de Atenção Integral a Pessoas em Situação de Violência – “Flores em Rede”**'), '',
       tabela(p6[1], rows, regiao=False), '']
# Anexo 4
a4 = T(18) + T(19, 0)
for r in a4:
    if r[0] == '' and r[1].startswith('Policlínica Taguatinga unidade I '):
        r[0] = 'Policlínica Taguatinga unidade I'
        r[1] = r[1][len('Policlínica Taguatinga unidade I '):].replace('72.010- 120', '72.010-120')
md += ['#### Anexo 4 - Ambulatórios de Infectologia', '', tabela(a4[0], a4[1:], regiao=False), '']
a5 = T(19, 1)
md += ['#### anexo 5 - Ambulatórios de hepatologia', '', tabela(a5[0], a5[1:], regiao=False), '']
a6 = T(20)
md += ['#### Anexo 6 – Centros de Referência de Imunobiológicos Especiais – CRIE SES/DF', '', tabela(a6[0], a6[1:], regiao=False), '']
md += [A7.replace('### Anexo 7', '#### Anexo 7'), '']
a8 = T(23)
md += ['#### Anexo 8 – Códigos do SisMateriais – Antirretrovirais utilizados para a PEP', '', tabela(a8[0], a8[1:], regiao=False), '']
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(md))
