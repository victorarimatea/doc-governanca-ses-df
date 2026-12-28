"""Assinatura da contagem de palavras da Seção 4 (para comparar com a matéria do DODF no navegador, sem copiar o texto).
Uso: python3 -I assinatura_palavras.py <md> [--sem-tachado] [--sem-notas REGEX]
Imprime: total de palavras e SHA-256 da lista ordenada "palavra:contagem" (minúsculas, NFC), a mesma que o
script do navegador calcula sobre título do ato + div.conteudo-materia.
"""
import re, sys, hashlib, unicodedata
from collections import Counter


def corpo(path, sem_tachado=False, sem_notas=None):
    t = open(path, encoding='utf-8').read()
    t = t.split('# Conteúdo Integral Transcrito', 1)[1].split('\n# Controle de Integridade', 1)[0]
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    if sem_tachado:
        t = re.sub(r'~~.*?~~', ' ', t, flags=re.S)
    if sem_notas:
        t = re.sub(sem_notas, ' ', t)
    t = re.sub(r'<br>', ' ', t)
    t = re.sub(r'^\|?(\s*-{3,}\s*\|)+\s*$', ' ', t, flags=re.M)
    t = re.sub(r'^#{1,6} ', '', t, flags=re.M)
    t = re.sub(r'^> \[[^\]]*\]$', ' ', t, flags=re.M)
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)
    return t.replace('~~', '').replace('**', '').replace('\\|', ' ').replace('\\_', '_')


def cont(s):
    return Counter(w.lower() for w in re.findall(r'\w+', unicodedata.normalize('NFC', s)))


def paragrafos(path):
    """Hash curto (12 hex) das palavras de cada parágrafo da Seção 4, na ordem."""
    out = []
    for b in re.split(r'\n\s*\n', corpo(path)):
        ws = [w.lower() for w in re.findall(r'\w+', unicodedata.normalize('NFC', b))]
        if ws: out.append(hashlib.sha256(' '.join(ws).encode()).hexdigest()[:12])
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--paragrafos' in a:
        a.remove('--paragrafos'); print(' '.join(paragrafos(a[0]))); sys.exit()
    sn = None
    if '--sem-notas' in a:
        i = a.index('--sem-notas'); sn = a[i + 1]; del a[i:i + 2]
    c = cont(corpo(a[0], '--sem-tachado' in a, sn))
    lista = '\n'.join(f'{w}:{n}' for w, n in sorted(c.items()))
    print(sum(c.values()), hashlib.sha256(lista.encode()).hexdigest())


def baldes(path, sem_tachado=False, sem_notas=None):
    """Hash curto (8 hex) de cada balde de palavras pela primeira letra (o mesmo cálculo do navegador),
    para achar onde a contagem difere sem copiar o texto."""
    c = cont(corpo(path, sem_tachado, sem_notas))
    b = {}
    for w, n in c.items():
        b.setdefault(w[0], []).append(f'{w}:{n}')
    return {k: hashlib.sha256('\n'.join(sorted(v)).encode()).hexdigest()[:8] for k, v in sorted(b.items())}
