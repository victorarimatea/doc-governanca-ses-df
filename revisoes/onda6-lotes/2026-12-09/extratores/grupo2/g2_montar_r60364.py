#!/usr/bin/env python3
"""Rotina de revisão do grupo 2 (lote 2026-12-09), não é extrator: monta o Conteúdo Integral Transcrito da
R6-0364 (NT 10/2023 DUAEC) com a nota (saída do onda6_sei_g1_grade.py corrigida pelo g2_fix_r60364.py) e os
Anexos 1 a 7 (R6-0365 a R6-0371; Anexos 2 a 7 lidos pelo g2_planilha_nt10.py), com as correções manuais
conferidas contra a imagem das páginas.
Uso: python3 g2_montar_r60364.py <dir_trabalho> <saida_corpo.md>
"""
import re, sys, unicodedata

w, saida = sys.argv[1:3]
ID = 'NOTA-TECNICA-SESDF-10-2023-DUAEC-REGULACAO-CONSULTAS-OBSTETRICIA'
LAB = re.compile(r'^(VERMELHA|AMARELA|VERDE|EMERGÊNCIA)$')

nota = open(f'{w}/R6-0364-corpo2.md').read().strip()

anexo1 = '''Secretaria de Estado de Saúde do Distrito Federal

Formulário de Contrarreferência das Atenção Secundária e Terciária em OBSTETRÍCIA para a Atenção Secundária e Primária

Diagnóstico obstétrico:

Conteúdo descritivo (conforme os critérios de encaminhamento de cada patologia):

Tratamento proposto para o caso:

Frequência indicada das próximas consultas na ATENÇÃO PRIMÁRIA:

Orientações do especialista para seguimento na atenção primária:

Data: _____/_____/_____ Médico: ___________________________________________________________

Anexo 1. Formulário de referência e contrarreferência do atendimento especializado em Obstetrícia dos níveis terciário e secundário para o primário e/ou secundário.'''


def limpa(t, n, rid):
    t = t.replace('<!-- página ', f'<!-- anexo {n} ({rid}), página ')
    out = []
    for l in t.split('\n'):
        if re.fullmatch(r'\*\*(VERMELHA|AMARELA|VERDE|EMERGÊNCIA)\*\*', l):
            out.append(l); continue
        l = re.sub(r'(?<!\\)\*', r'\\*', l)
        if LAB.match(l.strip()):
            l = '**' + l.strip() + '**'
        out.append(l)
    return '\n'.join(out).strip()


def rep(t, a, b):
    if t.count(a) != 1:
        raise SystemExit(f'achado {t.count(a)} vezes: {a[:70]!r}')
    return t.replace(a, b)


an = {}
for n, rid, f in [(2, 'R6-0366', 'a2'), (3, 'R6-0367', 'a3'), (4, 'R6-0368', 'a4'), (5, 'R6-0369', 'a5'),
                  (6, 'R6-0370', 'a6'), (7, 'R6-0371', 'a7')]:
    an[n] = limpa(open(f'{w}/{f}.md').read(), n, rid)

# Anexo 2: fluxograma guardado como imagem; o texto das caixas é texto do PDF e segue abaixo da imagem
an[2] = rep(an[2], 'FLUXO DE ENCAMINHAMENTO DAS GESTANTES NA REDE SES/DF\n', '''FLUXO DE ENCAMINHAMENTO DAS GESTANTES NA REDE SES/DF

> [Fluxograma identificado na página 1 do Anexo 2 — oito caixas coloridas, de cima para baixo: consulta em pré-natal de risco habitual na APS (azul), pré-natal de alto risco (verde), alto risco – alta complexidade (amarela), consulta especializada em pré-natal de alto risco (laranja), avaliação de emergência na maternidade de vinculação (cinza-escura), medicina fetal, mola hidatiforme e puerpério de alto risco (cinza-claras). À direita, setas descem da caixa azul para a verde, a amarela e a laranja, da verde para a amarela e a laranja e da amarela para a laranja; à esquerda, setas sobem da verde para a azul, da amarela para a verde e da laranja para a amarela. As caixas de emergência, medicina fetal, mola e puerpério não têm setas. O texto das caixas, transcrito abaixo, é texto do PDF.]

![Fluxo de encaminhamento das gestantes na rede SES/DF (Anexo 2)](../assets/''' + ID + '''/anexo2-p001-figura-1.png)
''')

# Anexo 6: ordem de leitura corrigida contra a imagem (p. 2, psiquiatria perinatal)
a6 = an[6]
i = a6.index('**VERMELHA**\n\nPacientes com história de óbito intrauterino')
j = a6.index('VERDE: para quadros mentais')
j = a6.index('\n', j)
bloco = a6[i:j]
m = {k: re.search(re.escape(k) + r'[^\n]*', bloco).group(0) for k in
     ['Pacientes com história de óbito intrauterino', 'Transtornos mentais que necessitam', 'façam uso de álcool',
      'VERMELHA: para', 'AMARELA: para', 'VERDE: para']}
novo = '\n\n'.join(['**VERMELHA**', m['Pacientes com história de óbito intrauterino'],
                    m['Transtornos mentais que necessitam'] + ' ' + m['façam uso de álcool'],
                    '**VERMELHA**', m['VERMELHA: para'], '**AMARELA**', m['AMARELA: para'], '**VERDE**', m['VERDE: para']])
sobra = bloco
for v in m.values():
    sobra = sobra.replace(v, '', 1)
assert re.fullmatch(r'[\s*VERMELHAAMARELAVERDE]*', sobra.replace('VERMELHA', '').replace('AMARELA', '').replace('VERDE', '')), sobra
an[6] = a6[:i] + novo + a6[j:]

partes = [nota, '### Anexo — Anexo 1 (NT 10/2023)', anexo1]
for n in range(2, 8):
    partes += [f'### Anexo — Anexo {n} (NT 10/2023)', an[n]]
t = '\n\n'.join(partes) + '\n'
t = unicodedata.normalize('NFC', t.replace('​', ''))
t = re.sub(r'\n{3,}', '\n\n', t)
open(saida, 'w').write(t)
print(len(t), 'caracteres')
