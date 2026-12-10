#!/usr/bin/env python3
"""Monta o Markdown do Anexo 1 da R6-0363 a partir do JSON de g1_anexo_planilha.py (grupo 1, 2026-12-09).
Por grupo: faixa cinza (texto), título #### com o nome girado da coluna 1, tabela
Nº | Encaminhamento | Prioridade | Descrição (cabeçalho editorial; a ordem das linhas é a da planilha; a
condição em azul vira linha em negrito; célula mesclada aparece só na primeira linha) e o descritivo mínimo
específico da coluna 6 em lista."""
import json, re, sys
I = json.load(open(sys.argv[1]))
# linhas que o wkhtmltopdf corta na quebra de página e repete na página seguinte (ou só um pedaço delas):
# fica uma cópia, a inteira (lista conferida na imagem de cada página; p, y na página, começo do texto)
REPETIDAS = [(56, 552.1, 'ã )'), (58, 47.2, 'F Hb entre'), (58, 552.6, 'História pessoal o familiar'),
             (59, 551.4, 'i l d i t'), (60, 49.4, 'AVALIAÇÃO DE'), (62, 47.7, 'VERMELHA'),
             (62, 48.9, 'No dia do atendimento'), (62, 50.2, 'B - Gestante com Coombs'), (62, 51.3, 'Código Interno:'),
             (63, 547.5, 'cálculo acima de 2 5'), (64, 50.2, 'EMERGÊNCIA'), (64, 51.0, 'Comorbidades maternas;'),
             (67, 46.1, 'ADO'), (67, 49.6, 'G')]
def _rep(i):
    y = i['y'] - (i['p'] - 55) * 1000 if i['p'] > 55 else i['y']
    return any(i['p'] == p and abs(y - yy) < 0.6 and i['t'].startswith(t) for p, yy, t in REPETIDAS)
RET = [i for i in I if _rep(i)]
I = [i for i in I if not _rep(i)]
sys.stderr.write('linhas repetidas retiradas: %d\n' % len(RET))
PRI = {'preto': 1, 'vermelho': 1, 'amarelo': 1, 'verde': 1}
def junta(a, b):
    if not a: return b
    if a.endswith('-') and not a.endswith(' -') and not re.search(r'\d-$', a): return a + b
    return a + ' ' + b
grupos = sorted({i['g'] for i in I})
out = []
for g in grupos:
    G = [i for i in I if i['g'] == g]
    barra = [i for i in G if i['fill'] == 'cinza' and i['c'] in (3, 4, 45, 5)]
    nome = sorted([i for i in G if i['rot'] and i['c'] == 1], key=lambda i: i['x0'])
    c6 = [i for i in G if i['c'] == 6]
    c0 = [i for i in G if i['c'] == 0]
    corpo = [i for i in G if i not in barra and not i['rot'] and i['c'] in (2, 3, 4, 5, 45)]
    if barra:
        out.append(' <br> '.join(i['t'] for i in sorted(barra, key=lambda i: i['y'])))
    if nome:
        out.append('#### ' + ' '.join(i['t'] for i in nome))
    # c4: rótulos de prioridade por (linha, cor)
    rot4 = {}
    for i in corpo:
        if i['c'] == 4 and i['fill'] in PRI:
            rot4.setdefault((i['r'], i['fill']), []).append(i['t'])
    linhas = []  # [n, nivel, prio, desc, chave]
    niveis = {}
    for i in corpo:
        if i['c'] in (2, 3):
            niveis.setdefault(i['n'], {2: [], 3: []})[i['c']].append(i['t'])
    vistos_n, vistos_k = set(), set()
    cur = None
    for i in sorted([i for i in corpo if i['c'] in (5, 45) or (i['c'] == 4 and i['fill'] not in PRI)], key=lambda i: (round(i['y'], 1), i['x0'])):
        t = i['t']
        if i['fill'] == 'azul':
            if cur is not None and cur['azul'] and cur['r'] == i['r']:
                cur['desc'] = cur['desc'][:-2] + ' ' + t + '**'; continue
            cur = {'n': i['n'], 'k': None, 'desc': '**' + t + '**', 'azul': True, 'r': i['r']}
            linhas.append(cur); continue
        chave = (i['r'], i.get('fill4')) if i.get('fill4') in PRI else None
        novo = re.match(r'^[A-Z]\d? ?- ?', t) is not None
        if cur is not None and not novo and cur['r'] == i['r'] and cur['n'] == i['n']:
            cur['desc'] = junta(cur['desc'], t); continue
        if cur is not None and not novo and cur['n'] == i['n'] and chave and cur['k'] == chave:
            cur['desc'] = junta(cur['desc'], t); continue
        cur = {'n': i['n'], 'k': chave, 'desc': t, 'azul': False, 'r': i['r']}
        linhas.append(cur)
    if linhas:
        out.append('| Nº | Encaminhamento | Prioridade | Descrição |\n|---|---|---|---|')
        rows = []
        for L in linhas:
            nn = nv = pr = ''
            if L['n'] not in vistos_n:
                vistos_n.add(L['n'])
                nv_ = niveis.get(L['n'], {2: [], 3: []})
                nn = ' '.join(nv_[2]); nv = ' '.join(nv_[3])
            if L['k'] and L['k'] not in vistos_k:
                vistos_k.add(L['k']); pr = ' '.join(rot4.get(L['k'], []))
            rows.append('| %s | %s | %s | %s |' % (nn, nv, pr, L['desc'].replace('|', '\\|')))
        # níveis sem linha de descrição
        for n, v in niveis.items():
            if n not in vistos_n: rows.append('| %s | %s |  |  |' % (' '.join(v[2]), ' '.join(v[3])))
        sobra4 = [k for k in rot4 if k not in vistos_k]
        for k in sobra4: rows.append('|  |  | %s |  |' % ' '.join(rot4[k]))
        out[-1] += '\n' + '\n'.join(rows)
    if c6:
        par = []
        for i in sorted(c6, key=lambda i: i['y']):
            t = i['t']
            if not par or re.match(r'^(\*|-|•|[IVX]+ -|OBSERVA|Observa|DESCRITIVO|Critérios|No dia|É importante|Caso|Pacientes|AMARELO|VERDE|VERMELHO|A classificação|As |Os |Para |Nos |Gestante|Na |Até|Se |Ambulatório|Após|São |O agendamento)', t) or re.search(r'[.:;]$', par[-1]) and t[:1].isupper():
                par.append(t)
            else:
                par[-1] = junta(par[-1], t)
        out.append('**Descritivo mínimo específico:**')
        # "* " de lista vira "- "; as chamadas de nota (*, **, *** …) das observações ficam como texto
        out.append('\n\n'.join(re.sub(r'^\*(?=[ A-ZÀ-Ú])\s?(?!\*)', '- ', p) if not re.match(r'^\*{2,}', p) else p.replace('*', '\\*', p.count('*') - p.lstrip('*').count('*')) for p in par))
    if c0:
        out.append('\n\n'.join(i['t'] for i in sorted(c0, key=lambda i: i['y'])))
print('\n\n'.join(out))
