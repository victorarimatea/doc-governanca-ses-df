#!/usr/bin/env python3
"""Rotina de revisão do grupo 2 (lote 2026-12-09), não é extrator: correções manuais do corpo da R6-0445
(NT 8/2021 GESSF, fisioterapia em ortopedia, traumatologia e reumatologia) depois do onda6_sei.py e
acréscimo dos dois fluxogramas publicados em imagem (R6-0446 e R6-0447), lidos na imagem.
Uso: python3 g2_fix_r60445.py <corpo.md> <saida.md> <id_documento>
"""
import re, sys

t = open(sys.argv[1]).read()
ID = sys.argv[3]


def rep(a, b):
    global t
    if t.count(a) != 1:
        raise SystemExit(f'achado {t.count(a)} vezes: {a[:70]!r}')
    t = t.replace(a, b)


# rodapé do wkhtmltopdf ("Nota Técnica 8 (58225376) SEI … / pg. N") fora do corpo; parágrafos reunidos
rep('entre outras\n\nNota Técnica 8 (58225376) SEI 00060-00132068/2021-76 / pg. 1 patologias', 'entre outras patologias')
rep('RTD Fisioterapia\n\nNota Técnica 8 (58225376) SEI 00060-00132068/2021-76 / pg. 2 De acordo.', 'RTD Fisioterapia\n\nDe acordo.')
rep('no Diário Oficial\n\nNota Técnica 8 (58225376) SEI 00060-00132068/2021-76 / pg. 3 do Distrito Federal', 'no Diário Oficial do Distrito Federal')
rep('\n\nNota Técnica 8 (58225376) SEI 00060-00132068/2021-76 / pg. 4', '')
# títulos (D11)
for a in ['DO OBJETIVO', 'DOS MOTIVOS DE ENCAMINHAMENTO', 'CRITÉRIOS PARA RESOLUÇÃO E MANUTENÇÃO DO PACIENTE NO NÍVEL DE ATENÇÃO PRIMÁRIA À SAÚDE:', 'DA CONCLUSÃO']:
    rep('\n' + a + '\n', '\n### ' + a + '\n')
for a in ['NÍVEL I – PRIORIDADE ALTA', 'NÍVEL II – PRIORIDADE MÉDIA', 'NÍVEL III – PRIORIDADE BAIXA']:
    rep('\n' + a + '\n', '\n#### ' + a + '\n')

t = t.rstrip() + '\n\n' + f'''### Anexo — Fluxograma (Saúde Funcional, 1)

> [Fluxograma publicado em imagem (JPEG) — fluxo de encaminhamento para consulta fisioterapêutica em ortopedia, traumatologia e reumatologia: Atenção Primária e Atenção Hospitalar ligadas por setas à Regulação; Atenção Especializada e Regulação ligadas por seta de duplo sentido; Regulação ligada por seta de duplo sentido ao descritivo mínimo, que leva por linha tracejada aos níveis de prioridade; à esquerda, os critérios de manutenção na atenção primária e as ações sugeridas; embaixo, as condições clínicas-funcionais que indicam o encaminhamento]

![Fluxo de encaminhamento para consulta fisioterapêutica em ortopedia, traumatologia e reumatologia - SES-DF](../assets/{ID}/anexo-fluxograma-1-figura-1.jpg)

_Texto da figura:_

- FLUXO DE ENCAMINHAMENTO PARA CONSULTA FISIOTERAPÊUTICA EM ORTOPEDIA, TRAUMATOLOGIA E REUMATOLOGIA- SES-DF
- ATENÇÃO PRIMÁRIA → REGULAÇÃO
- ATENÇÃO ESPECIALIZADA ↔ REGULAÇÃO
- ATENÇÃO HOSPITALAR → REGULAÇÃO
- REGULAÇÃO ↔ Descritivo mínimo para encaminhamento:
  - CID;
  - Sinais e sintomas;
  - Tempo de diagnóstico;
  - Limitação funcional
- Descritivo mínimo (linha tracejada) → níveis de prioridade:
  - NÍVEL I – PRIORIDADE ALTA
    - Pré-operatório com data da cirurgia em até 30 dias;
    - Pós-operatório de condições traumato-ortopédicas recentes (até 90 dias)
    - Fraturas e trauma com lesões osteomioarticulares em tratamento conservador (ocorridos até 90 dias a contar da data da solicitação da Fisioterapia).
    - Limitação funcional pós internação (Covid-19, Sepse, doenças autoimunes entre outras patologias que por motivo de hipoatividade no leito ou uso de sedação apresente limitação funcional)
    - Pacientes amputados pós recebimento da prótese para reabilitação.
  - NÍVEL II – PRIORIDADE MÉDIA
    - Condições traumato-ortopédicas e reumatológicas com sintomatologia associada a limitação funcional (dificuldade de locomoção, na realização atividades de vida diária e limitação na realização das atividades laborais), com diagnóstico inicial até 90 dias prévios à solicitação de fisioterapia.
  - NÍVEL III – PRIORIDADE BAIXA
    - Condições traumato-ortopédicas e reumatológicas crônicas com agudização de sintomatologia com limitação funcional (dificuldade de locomoção, na realização atividades de vida diária e das atividades laborais).
- Critérios para resolução e manutenção do paciente no nível de atenção primária à saúde:
  - Condições traumato-ortopédicas e reumatológicas crônicas sem limitação funcional;
  - Condições traumato-ortopédicas e reumatológicas que já tenha realizado tratamento de reabilitação ou que não tenham prognóstico funcional, definido pelo fisioterapeuta, independente do tempo de lesão. Entende-se sem prognóstico funcional aqueles pacientes que após a avaliação fisioterapêutica forem considerados inelegíveis ao tratamento, uma vez que não exista possibilidade de melhora ou se todas as possibilidades terapêuticas associadas à reabilitação já tiverem sido esgotadas;
  - Condições ortopédicas ou reumatológicas com sintomatologia + limitação funcional definitiva já tratados anteriormente;
  - Condições ortopédicas ou reumatológicas sem sintomatologia e/ou limitação funcional;
  - Lesões crônicas já tratadas.
- Ações Sugeridas:
  - Palestras educativas;
  - Materiais impressos (cartilhas, panfletos) e materiais eletrônicos (vídeos informativos);
  - Grupos de apoio à família de portadores de doenças crônicas;
  - Elaboração de capacitações e educação continuada para treinamento dos familiares;
  - Implementação de oficinas destinadas à manutenção de atividade física (grupos de caminhada e esporte adaptado), oficinas de prevenção de quedas e/ou grupos de convivência por meio de práticas integrativas em saúde como lian gong, tai chi chuan, automassagem entre outros.
- Condições clínicas-funcionais que indicam a necessidade de encaminhamento: Limitação/bloqueio de movimento articular, Fraqueza muscular, Dificuldade de deambulação (claudicação, marcha com muletas, bengala, andador, cadeira de roda); Incapacidade funcional (afastado do trabalho e/ou dificuldade na realização das AVDs).

### Anexo — Fluxograma (Saúde Funcional, 2)

> [Fluxograma publicado em imagem (JPEG) junto com esta nota no site da SES-DF — fluxo de encaminhamento para consulta fisioterapêutica em neurologia adulto, paciente com AVC (assunto diferente do da nota; ver Observações da Conversão): Atenção Primária e Atenção Hospitalar ligadas por setas à Regulação; Atenção Especializada e Regulação ligadas por seta de duplo sentido; Regulação ligada ao descritivo mínimo, que se divide em quatro ramos pela classificação na escala de Rankin, cada um com o destino e as ações propostas]

![Fluxo de encaminhamento para consulta fisioterapêutica em neurologia adulto - paciente AVC - SES-DF](../assets/{ID}/anexo-fluxograma-2-figura-1.jpg)

_Texto da figura:_

- FLUXO DE ENCAMINHAMENTO PARA CONSULTA FISIOTERAPÊUTICA EM NEUROLOGIA ADULTO – PACIENTE AVC - SES-DF
- ATENÇÃO PRIMÁRIA → REGULAÇÃO
- ATENÇÃO ESPECIALIZADA ↔ REGULAÇÃO
- ATENÇÃO HOSPITALAR → REGULAÇÃO
- REGULAÇÃO ↔ Descritivo mínimo para encaminhamento:
  - CID;
  - Sinais e sintomas;
  - Tempo de diagnóstico;
  - Limitação funcional
- Classificação Rankin 1 e 2 → Resolução e manutenção do paciente na Atenção Primária à Saúde
  - Ações Propostas:
    - Monitorização
    - Orientações
    - Cartilhas
    - Atividades em grupo
- Classificação Rankin 3 → Ambulatório de Saúde Funcional
  - Ações Propostas:
    - Plano terapêutico para 10 a 20 sessões
- Classificação Rankin 4 → Centro Especializado em Reabilitação
  - Ações Propostas:
    - Plano terapêutico para 10 a 20 sessões
- Classificação Rankin 5 → Internação/ Hospital de Apoio de Brasília / Desospitalização SES-DF
  - Ações Propostas:
    - Avaliar a possibilidade de internação no Hospital de Apoio de Brasília ou desospitalização conforme fluxo da SES.
'''
open(sys.argv[2], 'w').write(t)
