#!/usr/bin/env python3
"""Rotina de revisão do grupo 3 (lote 2026-12-12), não é extrator: retira do corpo o rodapé de impressão
do SEI exportado pelo wkhtmltopdf ("<Tipo> <nº> (<doc. SEI>) SEI <processo> / pg. N"), por padrão de
texto e não por posição, e une a frase partida por ele (lição das v1.74.0 a v1.76.0): quando o texto
depois do rodapé começa por minúscula, continua o parágrafo anterior com espaço; nos demais casos o
rodapé vira quebra de parágrafo. Grava as linhas retiradas em <saida>.removidos, para a conferência.
Uso: python3 g3_rodape.py <entrada.md> <saida.md> '<regex do rodapé sem o "/ pg. N">'"""
import re, sys
ent, sai, pat = sys.argv[1], sys.argv[2], sys.argv[3]
t = open(ent, encoding='utf-8').read()
rx = re.compile(r'[ \n]*(' + pat + r' / pg\. \d+)[ \n]*')
rem = []
def f(m):
    rem.append(m.group(1))
    depois = t[m.end():m.end() + 1]
    antes = t[max(0, m.start() - 1):m.start()]
    if depois and (depois.islower() or depois == '(') and antes not in '.:;':
        return ' '
    return '\n\n' if depois else '\n'
t = rx.sub(f, t)
open(sai, 'w', encoding='utf-8').write(t)
open(sai + '.removidos', 'w', encoding='utf-8').write('\n'.join(rem) + '\n')
print('rodapés retirados:', len(rem))
