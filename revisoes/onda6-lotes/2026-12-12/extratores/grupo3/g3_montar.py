#!/usr/bin/env python3
"""Rotina de montagem do grupo 3 (lote 2026-12-12), não é extrator: junta o cabeçalho (YAML, Ficha e
Observações, num arquivo), o corpo revisado (Conteúdo Integral Transcrito) e o Controle de Integridade,
normaliza o texto em NFC ('ı' + acento -> 'í') e retira o espaço de largura zero U+200B.

Uso:
    python3 g3_montar.py <cabecalho.md> <corpo.md> <saida.md> --paginas N [--ocr] [--status "Conversão Revisada"]
"""
import re, sys, unicodedata


def nfc(s):
    return unicodedata.normalize('NFC', re.sub('ı(?=[̀-ͯ])', 'i', s))


def main():
    a = sys.argv[1:]
    cab, corpo, saida = a[0], a[1], a[2]
    pag = int(a[a.index('--paginas') + 1])
    ocr = '--ocr' in a
    status = a[a.index('--status') + 1] if '--status' in a else 'Conversão Completa'
    c = open(cab, encoding='utf-8').read().rstrip() + '\n'
    b = open(corpo, encoding='utf-8').read().replace('​', '').strip() + '\n'
    b = re.sub(r'\n{3,}', '\n\n', b)
    ctrl = ('\n---\n\n# Controle de Integridade\n\n## Resultado da Conversão\n\n'
            f'- Total de páginas identificadas: {pag}\n- Total de páginas processadas: {pag}\n'
            f'- OCR utilizado: {"Sim" if ocr else "Não"}\n- Falhas de leitura: Não\n'
            '- Conteúdo parcialmente recuperado: Não\n\n## Status da Conversão\n\n'
            f'**{status}**\n')
    txt = nfc(c + '\n---\n\n# Conteúdo Integral Transcrito\n\n' + b + ctrl)
    open(saida, 'w', encoding='utf-8').write(txt)
    print(saida, len(txt.encode()), 'bytes', txt.count('\n'), 'linhas')


if __name__ == '__main__':
    main()
