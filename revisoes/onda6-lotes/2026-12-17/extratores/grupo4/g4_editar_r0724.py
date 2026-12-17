#!/usr/bin/env python3
"""Grupo 4, lote 2026-12-17, R6-0724: edição final (depois de g4_montar_r0724.py e g4_ligaduras.py).
Títulos (D11: seções 1 a 8 com ###, 2.1 a 7.5 com ####, 7.3.1 a 7.5.4 com #####), Sumário em tabela
(D3, sem número de página no original), junções conferidas na imagem da página (título, 2.3, 7.2,
7.3.2, 7.5.1, 7.5.4, referências partidas), níveis de lista (filhos de Pré-Oxigenação, Medicamentos SRI,
Intubação Orotraqueal, Pós-Intubação e 7.5.3 no segundo nível; '·' dos parâmetros iniciais no terceiro
nível e os de 7.4.2 item 3 no primeiro). Uso: g4_editar_r0724.py <entrada.md> <saida.md>"""
import re, sys, unicodedata
P = open(sys.argv[1]).read().strip('\n').split('\n\n')

def idx(prefixo, ini=0):
    for i in range(ini, len(P)):
        if P[i].startswith(prefixo):
            return i
    raise SystemExit('não achei: ' + prefixo)

def unir(prefixo, sep=' ', vezes=1):
    i = idx(prefixo)
    for _ in range(vezes):
        P[i] = P[i] + sep + P[i + 1]; del P[i + 1]

unir('DIRETRIZES SOBRE O DIAGNÓSTICO')
unir('#### 2.3. 2.3.')
unir('- Caso o paciente esteja na APS')
unir('Ofertar oxigênio de acordo')
unir('#### 7.5.1. Definição')
unir('- Imunoglobulina endovenosa (IGEV)')
unir('- Anticoagulantes: Pelo risco', vezes=2)
unir('8. REFERÊNCIAS')
for pre in ('1. Hong H', '4. Anvisa.', '7. Carlotti', '20. Typpo K', '23. Protocolo Ins'):
    unir(pre)
unir('27. RECOMENDAÇÕES DO USO', vezes=3)
r = idx('16. Intensive Care'); P[r] = P[r].replace('Latest-News/ Practice', 'Latest-News/Practice')
r = idx('20. Typpo K'); P[r] = P[r].replace('files/ PICUCOV', 'files/PICUCOV')
r = idx('23. Protocolo Ins'); P[r] = P[r].replace('https:// www.', 'https://www.')

# títulos
corpo = idx('1. INTRODUÇÃO', idx('### 8. REFERÊNCIAS'))
for i in range(corpo, len(P)):
    p = P[i]
    if re.match(r'[1-8]\. [A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9\- ]+$', p):
        P[i] = '### ' + p
    elif re.match(r'#### \d\.\d\.\d\. ', p):
        P[i] = '#' + p
# Sumário (D3)
def ancora(h):
    t = h.lstrip('#').strip().lower()
    t = re.sub(r'[^\w\- ]', '', t)
    return t.replace(' ', '-')
heads = [p for p in P[corpo:] if p.startswith('#')]
def acha(prefixo):
    for h in heads:
        if h.lstrip('# ').startswith(prefixo):
            return h
    raise SystemExit('título não achado: ' + prefixo)
s0 = idx('SUMÁRIO') + 1; s1 = corpo
linhas = ['| Item | Página (PDF) |', '|---|---|']
sec = None; mapa7 = {'5': '7.4.4.', '6': '7.5.'}
for p in P[s0:s1]:
    m = re.match(r'(?:### )?(\d)\. (.*)', p)
    if p.startswith('###'):
        sec = m.group(1); alvo = acha(f'{sec}. ')
        linhas.append(f'| [{m.group(1)}. {m.group(2)}](#{ancora(alvo)}) | — |')
    else:
        n = m.group(1)
        pref = mapa7[n] if sec == '7' and n in mapa7 else f'{sec}.{n}.'
        alvo = acha(pref)
        linhas.append(f'| [{n}. {m.group(2)}](#{ancora(alvo)}) | — |')
P[s0:s1] = ['\n'.join(linhas)]

# níveis de lista
def filhos(prefixo, ate):
    i = idx(prefixo) + 1
    while not P[i].startswith(ate):
        if P[i].startswith('- '):
            P[i] = '  ' + P[i]
        i += 1
filhos('- Pré-Oxigenação:', 'PREFERENCIALMENTE')
filhos('- Medicamentos - Sequência Rápida', '| Medicamento')
filhos('- Intubação Orotraqueal', 'EVITAR:')
filhos('- Pós-Intubação:', '3. Ventilação Mecânica Invasiva')
i = idx('- Exames complementares:', idx('##### 7.5.3.')) + 1
while not P[i].startswith('#####'):
    P[i] = '  ' + P[i]; i += 1
i3 = idx('3. Ventilação Mecânica Invasiva')
for i in range(len(P)):
    if P[i].startswith('· '):
        P[i] = ('    - ' if i < i3 else '- ') + P[i][2:]
txt = unicodedata.normalize('NFC', '\n\n'.join(P) + '\n')
open(sys.argv[2], 'w').write(txt)
