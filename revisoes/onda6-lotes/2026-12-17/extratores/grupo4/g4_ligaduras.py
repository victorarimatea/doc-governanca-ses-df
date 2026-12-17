#!/usr/bin/env python3
"""Grupo 4, lote 2026-12-17, R6-0724: ligaduras da fonte Calibri exportadas pelo wkhtmltopdf como
caracteres comuns, desfeitas palavra a palavra (conferidas no contexto e na imagem da página):
  'E' entre minúscula e minúscula ou fim de palavra = ti   (diagnósEco, parEr, degluEr)
  ';' entre letras = ti                                       (diagnós;co, Recommenda;ons)
  '>' entre letras = tí                                       (go>culas, compa>vel, con>nua, pep>deo)
  '[' entre letras = tí                                       (con[nuo)
  '?' entre letras = fí, fora de endereços (.php?)            (super?cies, bene?cio)
  casos isolados: Eragem = tiragem; hlps = https; Admiled = Admitted; Carlof = Carlotti.
Função lig(texto) usada na montagem (lado da transcrição) e na conferência (lado do PDF)."""
import re
MIN = 'a-záàâãéêíóôõúüç'
def _tok(w):
    if '://' in w or '.php?' in w or 'www.' in w:
        return w.replace('hlps:', 'https:')
    w = re.sub(rf'(?<=[{MIN}])E(?=[{MIN}]|$|[^\w])', 'ti', w)
    w = re.sub(rf'(?<=[A-Za-z{MIN}]);(?=[A-Za-z{MIN}])', 'ti', w)
    w = re.sub(rf'(?<=[{MIN}])[>\[](?=[{MIN}])', 'tí', w)
    w = re.sub(rf'(?<=[{MIN}])\?(?=[{MIN}])', 'fí', w)
    return w
FIXOS = {'Eragem': 'tiragem', 'hlps:': 'https:', 'hlps://': 'https://', 'Admiled': 'Admitted', 'Carlof,': 'Carlotti,', 'Carlof': 'Carlotti'}
def lig(s):
    return re.sub(r'\S+', lambda m: FIXOS.get(m.group(), _tok(m.group())), s)
if __name__ == '__main__':
    import sys
    open(sys.argv[2], 'w').write(lig(open(sys.argv[1]).read()))
