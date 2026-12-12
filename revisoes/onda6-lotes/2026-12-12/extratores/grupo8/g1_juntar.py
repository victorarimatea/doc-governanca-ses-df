#!/usr/bin/env python3
"""Junção de parágrafos partidos (grupo 1, lote 2026-12-09) nos PDFs do SEI exportados pelo wkhtmltopdf,
em que cada linha do texto justificado sai como parágrafo: o parágrafo anterior que não termina em
. : ; ! ? recebe o seguinte quando este não abre item (numeração, alínea, inciso, "- ", "Considerando",
"Documento assinado", título "###") e o anterior não é linha de cabeçalho institucional ou título curto
em maiúsculas. Imprime cada junção para revisão; aceita a lista de índices a não juntar (--manter)."""
import re, sys
def juntar(P, manter=(), forcar=(), log=True):
    out = []; idx = []
    for i, p in enumerate(P):
        if out and i not in manter:
            q = out[-1]
            abre = re.match(r'^(#|\||- |\d+(\.\d+)*[.)]?\s|[a-z]\)\s|[IVX]+ -|Considerando|Documento assinado|A autenticidade|"Brasília|Referências|Elaboradores|\\\*|\d{5}-\d{8}/|Doc\. SEI|Telefone|Sítio)', p)
            fecha = re.search(r'[.:;!?]$', q.rstrip()) or q.startswith('#') or q.startswith('|')
            titulo = (q.isupper() and len(q.split()) <= 8) or (len(q) < 50 and p[:1].isupper())
            if i in forcar or (not fecha and not abre and not titulo):
                if log: print(f'  [{i}] …{q[-45:]!r} + {p[:45]!r}')
                out[-1] = q + ('' if q.endswith('-') and not q.endswith(' -') and not re.search(r'\d-$', q) else ' ') + p
                continue
        out.append(p); idx.append(i)
    return out
if __name__ == '__main__':
    P = open(sys.argv[1]).read().strip('\n').split('\n\n')
    manter = set(int(x) for x in sys.argv[3].split(',') if x) if len(sys.argv) > 3 else set()
    forcar = set(int(x) for x in sys.argv[4].split(',') if x) if len(sys.argv) > 4 else set()
    open(sys.argv[2], 'w').write('\n\n'.join(juntar(P, manter, forcar)) + '\n')
