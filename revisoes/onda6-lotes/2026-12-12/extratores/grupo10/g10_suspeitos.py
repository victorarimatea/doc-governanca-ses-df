#!/usr/bin/env python3
"""Rotina de revisão do grupo 4 (lote 2026-12-08), não é extrator: lista palavras suspeitas de
ligadura trocada nos PDFs que o SEI exporta pelo wkhtmltopdf/Qt 4.8.7 (lição da v1.74.0).

Uso:
    python3 g4_suspeitos.py <arquivo.md ou .txt> [...]

Mostra, com a contagem: caractere de controle; "ơ"; palavra com maiúscula ou algarismo no meio
de letras minúsculas ("aten8vo", "consAtui", "esQmulo"); palavra fora do dicionário português
(pyspellchecker, se instalado) que não é sigla, número nem nome próprio em maiúscula.
"""
import re, sys
from collections import Counter

try:
    from spellchecker import SpellChecker
    SP = SpellChecker(language='pt')
except Exception:
    SP = None

MEIO = re.compile(r'\b[a-zà-ú]+[A-Z0-9;=_\x00-\x1fơ][a-zà-ú]+\b|\b[a-zà-ú]{2,}[A-Z0-9ơ]\b')


def main(arqs):
    for a in arqs:
        txt = open(a, encoding='utf-8').read()
        if '# Conteúdo Integral Transcrito' in txt:
            txt = txt.split('# Conteúdo Integral Transcrito', 1)[1]
        ctl = Counter(c for c in txt if ord(c) < 32 and c not in '\n\t')
        o = txt.count('ơ')
        meio = Counter(m.group(0) for m in MEIO.finditer(txt))
        fora = Counter()
        if SP:
            for w in re.findall(r'\b[a-zà-úç]{3,}\b', txt):
                if w not in SP:
                    fora[w] += 1
        print(f'== {a}: controle={dict(ctl)} ơ={o}')
        print('   meio:', dict(meio))
        if SP:
            print('   fora do dicionário:', ', '.join(f'{w}({n})' for w, n in sorted(fora.items())))


if __name__ == '__main__':
    main(sys.argv[1:])
