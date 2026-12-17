#!/usr/bin/env python3
"""Primeira passada sobre a saída do onda6_sei_g2_wk.py para o R6-0674 (grupo 2, lote 2026-12-17):
(a) desfaz a ligadura "ti" que o wkhtmltopdf gravou como algarismo entre letras minúsculas (cada documento
do processo usa um algarismo: 1 na Nota Informativa e no Memorando, 4, 7, 6, 7, 5 e 2 nos despachos),
fora de endereços; "OTcio" -> "Ofício" e "Execuva" (ligadura perdida no negrito) -> "Executiva";
(b) tira o cabeçalho repetido do relatório da UNIVILLE ("PROJETO HEPATITES VIRAIS - MS/OPAS/UNIVILLE",
"DISTRITO FEDERAL") nas páginas 6 a 28 (fica a primeira ocorrência, na capa) e os números de página soltos;
(c) junta o marcador "- " vazio ao parágrafo seguinte;
(d) une os parágrafos partidos pela regra do g1_juntar.py (lote 2026-12-09) e imprime cada junção.
Uso: g2_montar_r0674.py <corpo.md> <saida.md>"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g1_juntar import juntar
src = open(sys.argv[1]).read()
def lig(m):
    w = m.group()
    if re.search(r'https?:|www\.|_|@', w):
        return w
    return re.sub(r'(?<=[a-záéíóúâêôãõç])[124567](?=[a-záéíóúâêôãõç])', 'ti', w)
txt, n = re.subn(r'\S+', lig, src)
txt = txt.replace('OTcio', 'Ofício').replace('Execu\x18va', 'Executiva').replace('Execuva', 'Executiva')
# rodapé dos despachos ("Despacho SES/SAIS 66209447 SEI <processo> / pg. N"), que o extrator não reconheceu
RODAPE = re.compile(r'\s*(Despacho [A-Z/]+ \d{8}|Memorando 33 \(\d{8}\)|Nota Informativa 2 \(\d{8}\)|Projeto Hepatites - UNIVILLE \(\d{8}\)) +SEI 00060-00319580/2021-25 / pg\. \d+')
txt, nrod = RODAPE.subn('', txt)
print(f'rodapes_despachos={nrod}', file=sys.stderr)
P = [p.strip() for p in txt.strip('\n').split('\n\n')]
out = []; cab = 0; seen = False; npg = 0
for p in P:
    if p in ('PROJETO HEPATITES VIRAIS - MS/OPAS/UNIVILLE', 'DISTRITO FEDERAL'):
        if seen and p == 'PROJETO HEPATITES VIRAIS - MS/OPAS/UNIVILLE' or (seen and p == 'DISTRITO FEDERAL' and cab_dist):
            cab += 1; continue
        if p == 'DISTRITO FEDERAL': cab_dist = True; seen = True
        out.append(p); continue
    if re.fullmatch(r'\d{1,2}', p):
        npg += 1; continue
    out.append(p)
cab_dist = False
# marcador vazio
o2 = []
for p in out:
    if o2 and o2[-1] == '-':
        o2[-1] = '- ' + p; continue
    o2.append(p)
print(f'cabecalhos_retirados={cab} numeros_pagina={npg}', file=sys.stderr)
# linhas que abrem parágrafo próprio (cabeçalho institucional, vocativo, destinatário, capa, quadros)
ABRE = re.compile(r'^(GOVERNO DO|SECRETARIA DE|Diretoria de|Gerência de|Coordenação de|Subsecretaria de|Assessoria de|Secretaria Executiva do|Brasília|Nota Informativa n|Memorando Nº|Despacho -|À |Ao |Com vistas|com vistas|\(c/c|Senhor|Trata-se|Em atenção|Reportamo|Encaminha-se|Após iniciado|Ponto focal|Apoiadora|2021$|SUMÁRIO|Os formulários de avaliação|Em contrapartida|Diante dos|Policlínica|Horário|Período|Atividade|15/06|Atenciosamente|Respeitosamente|Distrito Federal$|Moderadora|Palestrantes)')
manter = {i for i, p in enumerate(o2) if ABRE.match(p)}
res = juntar(o2, manter)
open(sys.argv[2], 'w').write('\n\n'.join(res) + '\n')
