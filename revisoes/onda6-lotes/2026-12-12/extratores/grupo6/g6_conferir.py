#!/usr/bin/env python3
"""Conferência palavra a palavra do .md final contra o PDF (cópia do g5_conferir.py do grupo 5 usada pelo grupo 6, lote 2026-12-12;
ajuste do grupo 6: --mapa "3=ti,F=tí" aplica ao texto do PDF a troca de ligaduras do g6_ligaduras.py, a mesma aplicada ao .md;
--hifen-condicional retira do PDF o U+00AD e junta as partes, como no .md).

Uso: python3 g5_conferir.py <md> <pdf>[:<removidos>] [<pdf2>[:<removidos2>] ...] [--descontar arquivo.txt] [--sem-corte] [--sobrescritos] [--fixar trocas.py]

--fixar: aplica ao texto do PDF a função fix() do módulo indicado (tabela de troca de ligaduras do arquivo).

--sobrescritos: algarismos sobrescritos do .md (chamadas de referência) voltam a algarismos comuns antes da
contagem, como estão no texto do PDF.
--sem-corte: lê o texto do PDF sem o corte na borda da página (linhas do wkhtmltopdf que passam da margem).

- PDF: texto de todas as páginas, ligaduras desfeitas (Ɵ, Ʃ, İ, ﬁ, ﬂ) e NFC, menos as palavras
  das linhas retiradas pelo extrator (cabeçalho e rodapé de impressão, arquivo .removidos) e das
  linhas do arquivo --descontar (texto lido em imagem, por exemplo).
- .md: só o Conteúdo Integral Transcrito, sem marcadores de imagem ("> [", "![") nem o texto das
  figuras (lista ou tabela logo depois de "_Texto da figura:_"), sem marcação Markdown.
Mesma regra de palavras do onda6_sei.py: Counter(re.findall(r'\\w+', ...)).
"""
import re, sys, unicodedata
from collections import Counter
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})


def nfc(s):
    s = unicodedata.normalize('NFC', s)
    return re.sub('ı([̀-ͯ])', lambda m: unicodedata.normalize('NFC', 'i' + m.group(1)), s)


def words(s):
    return Counter(re.findall(r'\w+', s))


def corpo_md(md):
    t = md.split('# Conteúdo Integral Transcrito', 1)[1].split('# Controle de Integridade', 1)[0]
    out, fig = [], False
    for ln in t.split('\n'):
        s = ln.strip()
        if s.startswith('_Texto da figura:_'):
            fig = True
            continue
        if fig:
            if s == '' or s.startswith('-') or s.startswith('|') or ln.startswith('  '):
                continue
            fig = False
        if s.startswith('> [') or s.startswith('!['):
            continue
        out.append(ln)
    t = '\n'.join(out)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'</?(br|sub|sup)\s*/?>', ' ', t)
    t = re.sub(r'^#+ |^\s*- ', '', t, flags=re.M)
    t = re.sub(r'^\|?\s*-{3,}.*$', '', t, flags=re.M)
    return nfc(t)


def main():
    args = sys.argv[1:]
    desc = []
    sem_corte = '--sem-corte' in args
    sobres = '--sobrescritos' in args
    fixar = None
    if '--fixar' in args:
        i = args.index('--fixar'); import importlib.util as iu
        sp = iu.spec_from_file_location('fx', args[i + 1]); fx = iu.module_from_spec(sp); sp.loader.exec_module(fx)
        fixar = lambda s: fx.fix(s)[0]; del args[i:i + 2]
    if '--mapa' in args:
        i = args.index('--mapa'); import importlib.util as iu, os
        sp = iu.spec_from_file_location('g6l', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g6_ligaduras.py'))
        g6l = iu.module_from_spec(sp); sp.loader.exec_module(g6l)
        mapa = dict(x.split('=', 1) for x in args[i + 1].split(','))
        fixar = lambda s, m=mapa: g6l.corrigir(s, m)[0]; del args[i:i + 2]
    shy = '--hifen-condicional' in args
    if shy: args.remove('--hifen-condicional')
    if sobres: args.remove('--sobrescritos')
    if sem_corte: args.remove('--sem-corte')
    if '--descontar' in args:
        i = args.index('--descontar'); desc = open(args[i + 1], encoding='utf-8').read(); del args[i:i + 2]
    md = open(args[0], encoding='utf-8').read()
    a = Counter()
    for spec in args[1:]:
        pdf, _, rem = spec.partition(':')
        doc = pymupdf.open(pdf)
        kw = dict(flags=pymupdf.TEXTFLAGS_TEXT & ~pymupdf.TEXT_MEDIABOX_CLIP, clip=pymupdf.INFINITE_RECT()) if sem_corte else {}
        txt = nfc(' '.join(p.get_text(**kw) for p in doc).translate(LIG))
        if shy: txt = re.sub('\u00ad\\s*', '', txt)
        if fixar: txt = fixar(txt)
        a += words(txt)
        if rem:
            a -= words(nfc(open(rem, encoding='utf-8').read().translate(LIG)))
    if desc:
        a -= words(nfc(desc))
    a = +a
    cm = corpo_md(md)
    if sobres:
        cm = cm.translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-'))
    b = words(cm)
    falta, sobra = a - b, b - a
    print(f'palavras_pdf={sum(a.values())} palavras_md={sum(b.values())} '
          f'faltando={sum(falta.values())} sobrando={sum(sobra.values())}')
    if falta: print('faltando:', dict(falta.most_common(40)))
    if sobra: print('sobrando:', dict(sobra.most_common(40)))


if __name__ == '__main__':
    main()
