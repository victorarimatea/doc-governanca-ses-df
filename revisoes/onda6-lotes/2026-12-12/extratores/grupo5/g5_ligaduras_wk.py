# Cópia sem mudança de g1_ligaduras_wk.py (grupo 1, lote 2026-12-09), usada pelo grupo 5 (lote 2026-12-12) só para listar palavras fora do dicionário (listar()) no R6-0547 e no R6-0533.
#!/usr/bin/env python3
"""Tabela de troca por arquivo para as ligaduras da Calibri que o wkhtmltopdf do SEI grava como outro
caractere (grupo 1, lote 2026-12-09; lição das v1.74.0 e v1.75.0). Cada PDF troca "ti", "tí", "tt", "fí"
por um caractere diferente. A troca só se aplica entre letras minúsculas (ou no começo da palavra, seguida
de minúsculas, quando o resultado está no dicionário português), nunca em endereços.
Uso como módulo: corrigir(texto, mapa) -> (texto, Counter das trocas); listar(texto) -> palavras suspeitas
com o corretor pyspellchecker (pt)."""
import re
from collections import Counter
try:
    from spellchecker import SpellChecker
    SP = SpellChecker(language='pt')
except Exception:
    SP = None
MIN = 'a-záéíóúâêôãõçàü'
def _nodic(w):
    core = re.sub(r'^[^\wÀ-ú]+|[^\wÀ-ú]+$', '', w).lower()
    return SP is not None and core in SP
def corrigir(texto, mapa):
    """mapa: caractere -> troca, ou caractere -> (troca, True) quando a troca só vale se a palavra
    resultante estiver no dicionário (caso do "." e de letras comuns)."""
    trocas = Counter()
    # a tabulação (U+0009) é espaço para o \S+: trata antes, depois de letra minúscula
    if '\t' in mapa:
        rep = mapa['\t'] if isinstance(mapa['\t'], str) else mapa['\t'][0]
        n = len(re.findall(r'(?<=[%s])\t' % MIN, texto))
        texto = re.sub(r'(?<=[%s])\t' % MIN, rep, texto)
        if n: trocas[('\\t', rep)] += n
    def tok(m):
        w = m.group()
        if re.search(r'https?:|_|\.php|www\.', w):
            return w
        orig = w
        for ch, rep in mapa.items():
            if ch == '\t':
                continue
            dic = False
            if not isinstance(rep, str):
                rep, dic = rep
            e = re.escape(ch)
            antes = w
            w = re.sub(r'(?<=[%s])%s(?=[%s])' % (MIN, e, MIN), rep, w)
            if dic and w != antes and not _nodic(w):
                w = antes
            def ini(mm):
                cand = rep + mm.group(1)
                return cand if (SP and cand.lower() in SP) else mm.group(0)
            w = re.sub(r'(?<![\w%s])%s([%s]{2,})' % (MIN, e, MIN), ini, w)
        if w != orig:
            trocas[(orig, w)] += 1
        return w
    return re.sub(r'\S+', tok, texto), trocas
def listar(texto):
    if not SP:
        return []
    ws = re.findall(r'[A-Za-zÀ-ú]+', texto)
    return sorted({w for w in ws if len(w) > 3 and w.lower() not in SP})
