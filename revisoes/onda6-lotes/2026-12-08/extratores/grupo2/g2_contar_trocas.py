#!/usr/bin/env python3
"""Rotina de revisão (grupo 2, 2026-12-08): conta quantas vezes cada troca (regex) do JSON casa no texto do PDF."""
import json, re, sys, unicodedata
import pymupdf
tro = json.load(open(sys.argv[2])); t = ''
for f in sys.argv[1].split(','):
    t += '\n'.join(unicodedata.normalize('NFC', p.get_text()) for p in pymupdf.open(f))
tot = 0
for a, b in tro:
    ws = [m.group(0) for m in re.finditer(r'\S*' + a + r'\S*', t)]
    n = len(re.findall(a, t)); tot += n
    print(n, repr(a), '->', b, ws[:6])
print('total', tot)
