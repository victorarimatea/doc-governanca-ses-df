#!/usr/bin/env python3
"""Rotina de revisão do grupo 4 (lote 2026-12-16): marca com ** o negrito do original (§SEI, regra 3).

Uso: python3 g4_negrito.py <pdf> <corpo.md> <saida.md>
Não é extrator e não muda palavra: alinha (difflib) as palavras do corpo já extraído com as
palavras do PDF (spans de get_text('dict'), com a marca de negrito caractere a caractere: fonte
"Bold" ou flag 16) e envolve com ** cada sequência contígua de palavras em negrito dentro da mesma
linha do Markdown. Pontuação final fora do negrito fica fora do **. Linhas de título (#), tabela
(|), imagem e citação de marcador ficam como estão. O resultado é revisado à mão contra a imagem da
página.
"""
import re, sys, unicodedata, difflib
import pymupdf

LIG = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})


def norm(w):
    w = unicodedata.normalize('NFC', w).translate(LIG).lower()
    return re.sub(r'\W', '', w)


def pdf_words(pdf):
    out = []  # (norm, texto, mascara)
    for page in pymupdf.open(pdf):
        spans = []
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if s['text'].strip():
                        spans.append(s)
        spans.sort(key=lambda s: (round(s['bbox'][1] / 3), s['bbox'][0]))
        cur, mask = '', []
        for s in spans:
            bold = 'Bold' in s['font'] or bool(s['flags'] & 16)
            t = s['text'].translate(LIG)
            if cur and not cur.endswith(' ') and not t.startswith(' '):
                cur += ' '; mask.append(False)
            cur += t; mask += [bold] * len(t)
        i = 0
        for m in re.finditer(r'\S+', cur):
            out.append((norm(m.group()), m.group(), mask[m.start():m.end()]))
    return [w for w in out if w[0]]


def main():
    pdf, src, dst = sys.argv[1:4]
    pw = pdf_words(pdf)
    lines = open(src, encoding='utf-8').read().split('\n')
    toks = []  # (linha, start, end, norm, texto)
    for li, ln in enumerate(lines):
        s = ln.lstrip()
        if not s or s.startswith(('#', '|', '![', '> [', '<!--', '_Texto')):
            continue
        for m in re.finditer(r'\S+', ln):
            n = norm(m.group())
            if n:
                toks.append((li, m.start(), m.end(), n, m.group()))
    sm = difflib.SequenceMatcher(None, [t[3] for t in toks], [w[0] for w in pw], autojunk=False)
    bold = [None] * len(toks)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            word = pw[b + k]
            txt = word[1]
            alnum = [c for c, mk in zip(txt, word[2]) if c.isalnum()]
            bmask = [mk for c, mk in zip(txt, word[2]) if c.isalnum()]
            if bmask and all(bmask):
                # posição do último caractere alfanumérico ou em negrito no token do md
                t = toks[a + k][4]
                last = max(i for i, c in enumerate(t) if c.isalnum())
                # inclui pontuação final que também está em negrito no PDF
                tail_bold = word[2][len(txt.rstrip()) - 1] if txt else False
                bold[a + k] = len(t) if tail_bold else last + 1
    # agrupa sequências por linha
    edits = {}
    i = 0
    while i < len(toks):
        if bold[i] is None:
            i += 1; continue
        j = i
        while j + 1 < len(toks) and bold[j + 1] is not None and toks[j + 1][0] == toks[i][0]:
            j += 1
        li = toks[i][0]
        lead = len(toks[i][4]) - len(toks[i][4].lstrip('"“(\''))
        start = toks[i][1] + lead
        end = toks[j][1] + bold[j]
        edits.setdefault(li, []).append((start, end))
        i = j + 1
    nrun = 0
    for li, spans in edits.items():
        ln = lines[li]
        for s, e in sorted(spans, reverse=True):
            ln = ln[:s] + '**' + ln[s:e] + '**' + ln[e:]
            nrun += 1
        lines[li] = ln
    open(dst, 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'trechos em negrito marcados: {nrun}')


if __name__ == '__main__':
    main()
