#!/usr/bin/env python3
"""Rotina de revisão do grupo 3 (lote 2026-12-12), não é extrator: lista palavras suspeitas de ligadura
trocada (wkhtmltopdf) ou erro de OCR num texto: caractere de controle, algarismo ou sinal dentro de palavra,
maiúscula no meio de palavra minúscula, e palavras fora do dicionário português do pyspellchecker.
Uso: python3 g3_suspeitos.py <arquivo>"""
import re, sys
from collections import Counter
from spellchecker import SpellChecker
SP = SpellChecker(language='pt')
t = open(sys.argv[1], encoding='utf-8').read()
c = Counter()
for w in re.findall(r'\S+', t):
    if re.search(r'https?:|www\.|@|\.php', w):
        continue
    core = re.sub(r'^[^\wÀ-ú]+|[^\wÀ-ú]+$', '', w)
    if re.search(r'[\x00-\x08\x0b-\x1f]', w) or re.search(r'[a-zà-ú][0-9?>=;:*^\\@][a-zà-ú]', core) or re.search(r'[a-zà-ú]{2}[A-Z][a-zà-ú]', core):
        c['!' + core] += 1
    for p in re.findall(r'[A-Za-zÀ-ú]+', core):
        if len(p) > 3 and p.lower() not in SP and not p.isupper():
            c[p] += 1
for w, n in sorted(c.items()):
    print(n, w)
