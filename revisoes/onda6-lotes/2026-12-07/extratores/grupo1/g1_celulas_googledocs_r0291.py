#!/usr/bin/env python3
"""Rotina de revisão do grupo 1 (não é extrator): monta o Markdown dos Anexos do R6-0291 a partir de
r0291-grade.json (grade0291.py). Junta as linhas de cada célula com espaço; abre linha (<br>) em item
("-", "□"), rótulo em negrito ou conhecido, depois de ":" "." ";" seguido de maiúscula e em bloco em
caixa alta depois de texto comum; junta sem espaço palavra partida pela largura da coluna (pedaço
final que não é palavra e junção que é palavra do dicionário português, endereço de e-mail ou URL,
hífen no fim da linha) e os casos da lista JUNTA (conferidos na imagem). Imprime as junções sem
espaço para revisão. Uso: anexo0291.py <grade.json> <saida.md>"""
import json, re, sys
from spellchecker import SpellChecker

SP = SpellChecker(language='pt')
ROT = re.compile(r'^(Público Alvo|Tipos? de [Vv]iolência|Modalidades? de Atendimento|Atendimento (Médico|Psicossocial|Pediátrico|Ginecológico)|Obs\.|OBS|HORÁRIOS? DE FUNCIONAMENTO|ACOLHIMENTO|ATENDIMENTO|ENCAMINHAMENTO|SES –|De segunda|Segunda|Whatsapp?|Acesse a Localização|Atendimentos? individua|Avaliação de casos)')
JUNTA = {('99451496', '7'), ('2017-114', '5'), ('2017-220', '4/2017-2'), ('2017-2204/2017-2', '200'), ('9.9155-2', '702'),
         ('R:5218/533', '8'), ('98478-92', '62'), ('2017-162', '4'), ('9.9171-430', '0'), ('Whatsap', 'p:'),
         ('Whatsap', 'p:9451-'), ('PLANALT', 'INA-DF)'), ('Planaltin', 'a'), ('Taguating', 'a-(HRT)'),
         ('CRUZEIRO,LAG', 'O'), ('CANDANGOLÂ', 'NDIA,'), ('ADOLESCEN', 'TRO'), ('ÁreaEspecia', 'l'),
         ('Administrati', 'v'), ('ambulató', 'r'), ('3119/315', '0')}  # conferidos na imagem: juntar sem espaço
SEPARA = set()  # idem: manter espaço
LOG = []


def caps(s):
    letras = [c for c in s if c.isalpha()]
    return len(letras) >= 4 and all(c.isupper() for c in letras)


def minus(s):
    letras = [c for c in s if c.isalpha()]
    return bool(letras) and sum(c.islower() for c in letras) > len(letras) / 2


def palavra(w):
    w = w.lower().strip('.,;:()“”"')
    return bool(w) and (w.isdigit() or bool(SP.known([w])))


def junta(linhas):
    if not linhas:
        return ''
    out = linhas[0]['t'].strip()
    prev_b = linhas[0]['b']
    for ln in linhas[1:]:
        out = _junta1(out, ln, prev_b)
        prev_b = ln['b']
    for a, b in POS.items():
        out = out.replace(a, b)
    return out


POS = {'Administrativ a': 'Administrativa', 'ambulatór ioao': 'ambulatório ao', 'TARDE TERÇA': 'TARDE<br>TERÇA', 'MANHã QUINTA': 'MANHã<br>QUINTA'}


def _junta1(out, ln, prev_b):
    if True:
        b = ln['t'].strip()
        a_tok = re.split(r'\s|<br>', out)[-1]
        b_tok = re.split(r'\s', b)[0]
        par = (a_tok, b_tok)
        if par in JUNTA:
            out += b; LOG.append(('JUNTA', a_tok, b_tok)); return out
        if par in SEPARA:
            out += ' ' + b; return out
        if out.split('<br>')[-1].strip() in ('-', '□'):
            out += ' ' + b; return out
        if out.endswith('-') and not out.endswith(' -') and not out.endswith('–'):
            out += b; LOG.append(('HIFEN', a_tok, b_tok)); return out
        if ('@' in a_tok or a_tok.startswith('http')) and not a_tok.endswith(')'):
            out += b; LOG.append(('EMAIL/URL', a_tok, b_tok)); return out
        if re.match(r'^[A-Za-zÀ-ÿ]+$', a_tok) and re.match(r'^[a-zà-ÿ]', b_tok) and not palavra(a_tok):
            w = re.match(r'^[A-Za-zÀ-ÿ]+', b_tok).group(0)
            if palavra(a_tok + w):
                out += b; LOG.append(('PARTIDA', a_tok, b_tok)); return out
        if re.match(r'^\d+$', a_tok) and re.match(r'^\d', b_tok):
            LOG.append(('DIGITOS?', a_tok, b_tok))
        if b.startswith(('-', '□', '•')) or (ln['b'] and not prev_b) or ROT.match(b):
            out += '<br>' + b
        elif out.endswith((':', '.', ';')) and (b[:1].isupper() or b[:1] in '(-'):
            out += '<br>' + b
        elif caps(b) and len(b.split()) >= 2 and not out.endswith(',') and minus(out.split('<br>')[-1]):
            out += '<br>' + b
        else:
            out += ' ' + b
        return out



def celula(c):
    return junta(c or []).replace('|', '\\|')


def main():
    G = json.load(open(sys.argv[1], encoding='utf-8'))
    out = {}
    for pg in sorted(G, key=int):
        P = G[pg]
        out[pg] = {'tabelas': [[[celula(c) if c is not None else None for c in r] for r in tb['rows']] for tb in P['tabelas']],
                   'fora': [l['t'] for l in sorted(P['fora'], key=lambda l: (round(l['y0']), l['x0']))]}
    json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for x in LOG:
        print(*x, sep='\t')


main()
