#!/usr/bin/env python3
"""Rotina de revisão (grupo 2, 2026-12-08): lista os trechos sobrescritos (flag 1 do PyMuPDF) de um PDF,
com o texto em volta, para convertê-los à mão em ¹ ² ³ (chamadas de nota) ou º (ordinais)."""
import sys
import pymupdf
for i, p in enumerate(pymupdf.open(sys.argv[1])):
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            ss = l['spans']
            for k, s in enumerate(ss):
                if s['flags'] & 1 and s['text'].strip():
                    antes = ss[k - 1]['text'][-30:] if k else ''
                    depois = ss[k + 1]['text'][:15] if k + 1 < len(ss) else ''
                    print(i + 1, repr(antes), '[', repr(s['text']), ']', repr(depois))
