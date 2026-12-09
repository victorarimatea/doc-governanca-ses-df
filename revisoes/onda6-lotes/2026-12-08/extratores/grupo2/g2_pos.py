#!/usr/bin/env python3
"""Rotina de revisão do grupo 2 (lote 2026-12-08), não é extrator: arruma o fim dos documentos do SEI
extraídos pelo g2_wk.py ou pelo onda6_sei.py.
- junta ao parágrafo "Documento assinado eletronicamente por …" os pedaços que o extrator partiu
  (o bloco de assinaturas do SEI tem margem mais estreita que o corpo);
- junta, sem espaço, o endereço de conferência do SEI partido em "…php?" / "acao=…" e, com espaço,
  "verificador= … código CRC= …";
- junta "00060-… Doc. SEI/GDF NNN" em duas linhas, como no modelo.
Uso: python3 g2_pos.py <arquivo.md>   (reescreve no lugar)
"""
import re, sys

p = sys.argv[1]
blocos = open(p).read().strip('\n').split('\n\n')
out = []
for b in blocos:
    if out:
        ant = out[-1]
        if ant.startswith('Documento assinado eletronicamente') and not re.search(r'setembro de 2015\.$', ant) \
                and not b.startswith(('Documento assinado', 'A autenticidade')):
            out[-1] = ant + ('' if ant.endswith('-') and not ant.endswith(' -') else ' ') + b
            continue
        if ant.endswith('controlador_externo.php?') or (ant.startswith('http://sei.df.gov.br') and b.startswith('acao=')):
            out[-1] = ant + b
            continue
        if ant.startswith('http://sei.df.gov.br') and b.startswith('verificador='):
            out[-1] = ant + ' ' + b
            continue
    out.append(b)
txt = '\n\n'.join(out) + '\n'
txt = re.sub(r'^(\d{5}-\d{8}/\d{4}-\d{2}) (Doc\. SEI/GDF \d+)$', r'\1\n\n\2', txt, flags=re.M)
open(p, 'w').write(txt)
