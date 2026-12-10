"""Junta parágrafos partidos por chamada sobrescrita solta: P1 / REF / P2 -> P1 P2 com ' <sup>REF</sup>' no lugar do
primeiro espaço antes de pontuação em P2. Uso: python3 juntar_sup.py corpo.md [--aplicar]"""
import re, sys
p = sys.argv[1]; paras = open(p).read().split('\n\n')
REF = re.compile(r'^\d[\d,\s–-]*$')
out = []; i = 0
while i < len(paras):
    if out and i + 1 < len(paras) and REF.match(paras[i].strip()):
        p1, ref, p2 = out[-1], paras[i].strip(), paras[i + 1]
        m = re.search(r' (?=[.,;:])', p2)
        if m and not re.search(r'[.:;]$', p1.strip()) and not p1.startswith('#'):
            out[-1] = p1 + ' ' + p2[:m.start()] + f' <sup>{ref}</sup>' + p2[m.end():]
            print('JUNTA:', repr(p1[-40:]), ref, repr(p2[max(0, m.start()-30):m.start()+15]))
            i += 2; continue
        print('NAO JUNTOU:', repr(p1[-50:]), ref, repr(p2[:60]))
    out.append(paras[i]); i += 1
if '--aplicar' in sys.argv: open(p, 'w').write('\n\n'.join(out))
