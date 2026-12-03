#!/usr/bin/env python3
"""Calcula a camada e o ramo de cada documento pela árvore da força normativa (hierarquia.yml).

Uso: python3 ferramentas/hierarquia.py [--lista]
Sem argumentos, mostra a contagem por camada e ramo e avisa documento sem camada.
Com --lista, imprime uma linha por documento: caminho, camada, ramo, sub-ramo.
Sai com código 1 se algum documento não casar com nenhuma regra.
"""
import os, re, sys, collections
import yaml

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PULAR = {'.git', 'ferramentas', 'revisoes', 'assets', '.github'}


def carregar():
    return yaml.safe_load(open(os.path.join(RAIZ, 'hierarquia.yml'), encoding='utf-8'))


def casa(valor, cond):
    return cond is None or valor == cond or (isinstance(cond, list) and valor in cond)


def classificar(fm, H):
    camada = next((r['camada'] for r in H['regras']
                   if casa(fm.get('natureza'), r.get('natureza')) and casa(fm.get('especie'), r.get('especie'))), None)
    org = H['orgaos'].get(fm.get('orgao_emissor') or '')
    ramo = org['ramo'] if org else H['ramo_por_esfera'].get(fm.get('esfera'))
    sub = org.get('subramo') if org and camada == 'D' else None
    return camada, ramo, sub


def documentos():
    for d, ds, fs in os.walk(RAIZ):
        ds[:] = sorted(x for x in ds if x not in PULAR)
        for f in sorted(fs):
            if not f.endswith('.md') or os.path.dirname(os.path.join(d, f)) == RAIZ:
                continue
            p = os.path.join(d, f)
            m = re.match(r'^---\n(.*?)\n---', open(p, encoding='utf-8').read(), re.S)
            if not m:
                continue
            fm = yaml.safe_load(m.group(1)) or {}
            if 'natureza' in fm:
                yield os.path.relpath(p, RAIZ), fm


def main():
    H = carregar()
    nomes = {c['codigo']: c['nome'] for c in H['camadas']}
    cont, sem = collections.Counter(), []
    for p, fm in documentos():
        c, r, s = classificar(fm, H)
        if c is None:
            sem.append(p)
        cont[(c, r, s)] += 1
        if '--lista' in sys.argv:
            print(f'{p}\t{c}\t{r}\t{s or ""}')
    if '--lista' not in sys.argv:
        for (c, r, s), n in sorted(cont.items(), key=lambda x: tuple(str(v) for v in x[0])):
            print(f'{n:4d}  {c} {nomes.get(c, "SEM CAMADA")} · {r}{" · " + s if s else ""}')
        print(f'{sum(cont.values()):4d}  total')
    for p in sem:
        print('SEM CAMADA:', p, file=sys.stderr)
    sys.exit(1 if sem else 0)


if __name__ == '__main__':
    main()
