#!/usr/bin/env python3
"""Troca das ligaduras da Calibri gravadas como algarismo ou letra pelo SEI (grupo 6, lote 2026-12-12).

Script auxiliar novo, na linha do g1_ligaduras_wk.py (grupo 1, lote 2026-12-09) e do g5_ligaduras_wk.py.
Cada PDF troca "ti"/"tí" por um caractere diferente (R6-0694: "3" = ti, "F" = tí; R6-0680: "2" e "1" = ti).
A troca só se aplica:
- entre duas letras minúsculas ("cons3tuiu" -> "constituiu", "goFculas" -> "gotículas"); ou
- no começo da palavra seguido de 2+ minúsculas, quando o resultado está no dicionário português
  (pyspellchecker) ou na lista --aceitar ("Fpica" -> "típica");
- nunca em endereços (http, www, @, .php) nem em códigos com maiúsculas e algarismos (MSE24553).

Uso:
    python3 g6_ligaduras.py <arquivo.md> 3=ti F=tí [--aceitar típica,...]   # corrige só o Conteúdo, em lugar
Como módulo: corrigir(texto, mapa, aceitar=()) -> (texto, Counter das trocas).
"""
import re, sys
from collections import Counter
try:
    from spellchecker import SpellChecker
    SP = SpellChecker(language='pt')
except Exception:
    SP = None
MIN = 'a-záéíóúâêôãõçàü'


def _dic(w, aceitar):
    w = w.lower()
    return w in aceitar or (SP is not None and w in SP)


def corrigir(texto, mapa, aceitar=()):
    trocas = Counter()

    def tok(m):
        w = m.group()
        if re.search(r'https?:|www\.|@|\.php|_', w):
            return w
        orig = w
        for ch, rep in mapa.items():
            e = re.escape(ch)
            w = re.sub(r'(?<=[%s])%s(?=[%s])' % (MIN, e, MIN), rep, w)
            def ini(mm):
                cand = rep + mm.group(1)
                core = re.sub(r'[^\wÀ-ú]', '', cand)
                return cand if _dic(core, aceitar) else mm.group(0)
            w = re.sub(r'(?<![\w])%s([%s]{2,}\w*)' % (e, MIN), ini, w)
        if w != orig:
            trocas[(orig, w)] += 1
        return w
    return re.sub(r'\S+', tok, texto), trocas


def main():
    args = sys.argv[1:]
    aceitar = ()
    if '--aceitar' in args:
        i = args.index('--aceitar'); aceitar = tuple(args[i + 1].split(',')); del args[i:i + 2]
    path = args[0]
    mapa = dict(a.split('=', 1) for a in args[1:])
    t = open(path, encoding='utf-8').read()
    marca = '# Conteúdo Integral Transcrito'
    if marca in t:
        a, b = t.split(marca, 1)
        b, c = b.split('# Controle de Integridade', 1) if '# Controle de Integridade' in b else (b, None)
        b, tr = corrigir(b, mapa, aceitar)
        t = a + marca + b + ('# Controle de Integridade' + c if c is not None else '')
    else:
        t, tr = corrigir(t, mapa, aceitar)
    open(path, 'w', encoding='utf-8').write(t)
    for (o, n), k in sorted(tr.items()):
        print(f'{k}x {o} -> {n}')
    print('total', sum(tr.values()))


if __name__ == '__main__':
    main()
