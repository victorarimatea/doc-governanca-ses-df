#!/usr/bin/env python3
"""Grupo 4, lote 2026-12-17, obra R6-0724 (Nota Técnica nº 10/2020 - SES/SAIS/CAT-COVID19, wkhtmltopdf).
Primeira passada sobre a saída de onda6_sei_g4_wk.py: tira os parágrafos só com U+200B, desfaz os
títulos '###' postos pelo extrator nos itens numerados que não são títulos (referências, subitens de
7.4.2 e item 4 de 7.4.4), une o título '8. REFERÊNCIAS' / 'BIBLIOGRÁFICAS' e junta as linhas partidas
com g1_juntar (o wkhtmltopdf grava cada linha justificada como parágrafo), sem juntar as linhas que o
original separa (decididas por conteúdo, abaixo). Uso: g4_montar_r0724.py <corpo.md> <saida.md>"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g1_juntar import juntar

P = open(sys.argv[1]).read().strip('\n').split('\n\n')
P = [p.replace('\u200b', '').strip() for p in P]
P = [p for p in P if p]
out = []; refs = False
for p in P:
    if p == '8. REFERÊNCIAS':
        refs = True
    if refs and re.match(r'### \d+\. ', p):
        p = p[4:]
    if re.match(r'### [1-3]\. Ventila|### 4\. Medicamentos de uso', p):
        p = p[4:]
    out.append(p)
P = out

def nao_juntar(i):
    q, p = P[i - 1], P[i]
    if p in ('E', 'Paciente:', 'Material:', 'Equipe:', 'COLABORADORAS:') or q == 'E':
        return True
    if p.startswith('·') or p.startswith('A falha da VNI') or p.startswith('EVITAR:'):
        return True
    if q.startswith('Nota Técnica N.º') or q.startswith('GOVERNO') or q.startswith('Câmara Técnica de Diretrizes'):
        return True
    if q.endswith('NA FAIXA ETÁRIA PEDIÁTRICA') or p == 'SUMÁRIO' or p.startswith('CÂMARA TÉCNICA'):
        return True
    # bloco de nomes e cargos (páginas 19 a 21): linha em maiúsculas ou cargo
    if re.fullmatch(r"[A-ZÁÂÃÉÊÍÓÔÕÚÇ' ]{6,}", p) or re.fullmatch(r"[A-ZÁÂÃÉÊÍÓÔÕÚÇ' ]{6,}", q):
        return True
    return False

manter = {i for i in range(1, len(P)) if nao_juntar(i)}
forcar = {i for i in range(1, len(P)) if P[i] == 'BIBLIOGRÁFICAS' or P[i].startswith('18. Chen Z')
          or (P[i - 1].startswith('Tabela A:') and P[i].startswith('- adaptado'))}
open(sys.argv[2], 'w').write('\n\n'.join(juntar(P, manter, forcar)) + '\n')
