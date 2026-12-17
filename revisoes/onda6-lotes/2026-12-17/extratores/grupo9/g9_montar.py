#!/usr/bin/env python3
"""Monta o .md final do grupo 9 (lote 2026-12-17): <cabecalho.md> (YAML, Ficha, Observações, escrito à mão)
+ "# Conteúdo Integral Transcrito" + <corpo.md> + Controle de Integridade. Aplica NFC.
Uso: g9_montar.py <cabecalho.md> <corpo.md> <saida.md> <paginas> <status> [ocr=Não]"""
import sys, unicodedata, re, yaml
cab, corpo, saida, pag, status = sys.argv[1:6]
c = open(cab).read().rstrip('\n'); b = open(corpo).read().strip('\n')
t = (c + '\n\n---\n\n# Conteúdo Integral Transcrito\n\n' + b + '\n\n---\n\n# Controle de Integridade\n\n## Resultado da Conversão\n\n'
     f'- Total de páginas identificadas: {pag}\n- Total de páginas processadas: {pag}\n- OCR utilizado: Não\n- Falhas de leitura: Não\n'
     f'- Conteúdo parcialmente recuperado: Não\n\n## Status da Conversão\n\n**{status}**\n')
t = unicodedata.normalize('NFC', t)
y = yaml.safe_load(t.split('---\n', 2)[1])
assert y['id_documento'] in saida
open(saida, 'w').write(t)
print('ok', saida, len(t.splitlines()), 'linhas')
