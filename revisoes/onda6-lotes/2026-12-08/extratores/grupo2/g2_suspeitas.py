#!/usr/bin/env python3
"""Rotina de revisão (grupo 2, lote 2026-12-08): lista palavras suspeitas de ligadura trocada num PDF
(wkhtmltopdf/Qt): algarismo, maiúscula ou caractere de controle no meio de palavra minúscula, 'ơ'."""
import sys, re, unicodedata
from collections import Counter
import pymupdf
d = pymupdf.open(sys.argv[1])
c = Counter()
for p in d:
    t = unicodedata.normalize('NFC', p.get_text())
    for w in re.findall(r'\S+', t):
        core = w.strip('.,;:()"“”[]')
        if re.search(r'[a-zà-ú][0-9A-ZÀ-Ú\x00-\x1f=;ơ]|[\x00-\x1f]|ơ', core) and not re.match(r'^(https?|www)', core):
            c[core] += 1
for w, n in sorted(c.items()):
    print(n, repr(w))
