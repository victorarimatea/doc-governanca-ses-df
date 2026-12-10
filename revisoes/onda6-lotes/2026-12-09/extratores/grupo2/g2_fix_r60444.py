#!/usr/bin/env python3
"""Rotina de revisão do grupo 2 (lote 2026-12-09), não é extrator: correções manuais do corpo da R6-0444
(NT 9/2023 GESSF, reabilitação cardiovascular) depois do onda6_word.py, conferidas contra a imagem das páginas.
Uso: python3 g2_fix_r60444.py <corpo.md> <saida.md>
"""
import re, sys

t = open(sys.argv[1]).read()


def rep(a, b):
    global t
    if t.count(a) != 1:
        raise SystemExit(f'achado {t.count(a)} vezes: {a[:70]!r}')
    t = t.replace(a, b)


rep('Nota Técnica N.º 9/2023 - SES/SAIS/COASIS/DASIS/GESSF Brasília-DF, 11 de maio de 2023.',
    'Nota Técnica N.º 9/2023 - SES/SAIS/COASIS/DASIS/GESSF\n\nBrasília-DF, 11 de maio de 2023.')
rep('\n4.1: Encaminhadores:\n', '\n#### 4.1: Encaminhadores:\n')
rep('\n6.1: Orientação aos serviços executores:\n', '\n#### 6.1: Orientação aos serviços executores:\n')
rep('\n6.2: Ações complementares:\n', '\n#### 6.2: Ações complementares:\n')
for a in ['- Promoção de saúde e prevenção', '- Acolhimento e acompanhamento de pacientes', '- Realizar o acompanhamento conjunto']:
    rep('\n' + a, '\n  ' + a)
rep('http://sei.df.gov.br/sei/controlador_externo.php?\n\nacao=documento_conferir',
    'http://sei.df.gov.br/sei/controlador_externo.php?acao=documento_conferir')
# quadro da classificação de risco (p. 3): células coloridas lidas contra a imagem
i = t.index('Condições clínicas VERMELHO AMARELO VERDE')
j = t.index('### 5- VIGÊNCIA:')
quadro = '''| Condições clínicas | VERMELHO | AMARELO | VERDE |
|---|---|---|---|
| - Infarto agudo do miocárdio (IAM)/Síndrome coronariana aguda (SCA) <br> - Cirurgia de revascularização miocárdica <br> - Angioplastia coronária <br> - Angina estável <br> - Reparação ou troca valvular <br> - Transplante cardíaco ou cardiopulmonar <br> - Insuficiência cardíaca crônica <br> - Doença vascular periférica <br> - Doença coronária assintomática <br> - Pacientes com alto risco de doença cardiovascular | Internação recente por descompensação cardiovascular (Imediatamente após a alta hospitalar a 12 semanas) | Internação ocorrida entre 3 meses a 6 meses <br> Evento cardiovascular ou intervenções com alterações na capacidade funcional | Evento cardiovascular ou intervenções com intervalo superior a 6 meses, com estabilidade do quadro clínico |
|  | - Baixa capacidade funcional no TE (menor que 5 MET) ou no TCPE (classificação de Weber C e D) ou consumo de oxigênio VO2 (abaixo de 60% do predito para idade e sexo) <br> -Sinais e sintomas de isquemia miocárdica em baixa carga (abaixo de 6 MET ou de VO2 de 15 ml.kg-1.min-1); <br> - Sintomatologia exacerbada (IC com classe funcional III e IV ou angina classe funcional III e IV). | Moderada capacidade funcional no TE (entre 5 e 7 MET) ou no TCPE (classificação de Weber B) ou VO2 entre 60 e 85% do predito para idade e sexo) <br> - Sinais e sintomas de isquemia em carga acima de 6 MET ou com VO2 acima de 15 ml.kg-1.min-1 <br> - Sintomatologia de menor magnitude (IC com classe funcional I e II ou angina classe funcional I e II). |  |

'''
t = t[:i] + quadro + t[j:]
open(sys.argv[2], 'w').write(t)
