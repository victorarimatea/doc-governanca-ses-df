"""Lista (ou une, com --unir) parágrafos partidos: anterior sem pontuação final e seguinte começando
por minúscula, '(' ou número seguido de '-' ou ';' (ex.: '3-4;'), fora de tabela/título/figura."""
import sys, re
p = sys.argv[1]; unir = '--unir' in sys.argv
skip = [a[7:] for a in sys.argv if a.startswith('--skip=')]
bs = open(p, encoding='utf-8').read().split('\n\n')
out = []; n = 0
for b in bs:
    prev = out[-1] if out else ''
    if (prev and not re.match(r'^(#|\||>|!\[|_Texto|\s*$)', prev) and not re.match(r'^(#|\||>|!\[|_Texto|\s*-\s|\s*$)', b)
        and not re.search(r'[.:;!?]\s*$', prev)
        and (re.match(r'^[a-zà-ú(]', b) or re.match(r'^\d[\d,\-]*;', b))
        and not re.match(r'^[a-z]{1,2}[\).]\s', b) and not any(b.startswith(x) for x in skip)):
        print('PARTIDO:', prev[-60:].replace('\n', ' '), '||', b[:60].replace('\n', ' '))
        n += 1
        if unir:
            out[-1] = prev + ' ' + b; continue
    out.append(b)
if unir: open(p, 'w', encoding='utf-8').write('\n\n'.join(out))
print('total', n)
