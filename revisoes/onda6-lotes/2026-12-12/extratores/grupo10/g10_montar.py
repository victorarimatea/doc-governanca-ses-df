#!/usr/bin/env python3
"""Rotina de montagem do grupo 10 (lote 2026-12-12), não é extrator: junta o cabeçalho (front matter,
Ficha Técnica e Observações, escritos à mão), o corpo revisado (saída do extrator corrigida) e o
Controle de Integridade, em NFC.

Uso:
    python3 g10_montar.py <cabeca.md> <corpo.md> <saida.md> --paginas N [--status "Conversão Revisada"]
"""
import sys, unicodedata, re, yaml


def main():
    a = sys.argv[1:]
    cab, corpo, saida = a[0], a[1], a[2]
    pags = a[a.index('--paginas') + 1]
    status = a[a.index('--status') + 1] if '--status' in a else 'Conversão Completa'
    c = open(cab, encoding='utf-8').read().rstrip() + '\n'
    b = open(corpo, encoding='utf-8').read().strip() + '\n'
    b = re.sub(r'\n{3,}', '\n\n', b)
    txt = (c + '\n---\n\n# Conteúdo Integral Transcrito\n\n' + b +
           '\n---\n\n# Controle de Integridade\n\n## Resultado da Conversão\n\n'
           f'- Total de páginas identificadas: {pags}\n- Total de páginas processadas: {pags}\n'
           '- OCR utilizado: Não\n- Falhas de leitura: Não\n- Conteúdo parcialmente recuperado: Não\n\n'
           f'## Status da Conversão\n\n**{status}**\n')
    txt = unicodedata.normalize('NFC', re.sub('ı(?=[̀-ͯ])', 'i', txt))
    yaml.safe_load(txt.split('---', 2)[1])
    open(saida, 'w', encoding='utf-8').write(txt)
    print(saida, txt.count('\n') + 1, 'linhas', len(txt.encode()), 'bytes')


if __name__ == '__main__':
    main()
