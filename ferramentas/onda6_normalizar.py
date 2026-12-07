#!/usr/bin/env python3
"""Normaliza marcadores de lista e ligaduras em transcrições já publicadas (decisão EXTRATOR-ONDA6-L2).

Uso:
    python3 ferramentas/onda6_normalizar.py <arquivo.md> [...] [--aplicar]

Sem --aplicar, só mostra o que mudaria. Trabalha no documento inteiro (o dividido em partes
deve ser reintegrado antes, com ferramentas/reintegrar.py, e dividido de novo depois). Regras:

- marcadores de lista escritos como caractere no começo da linha do Conteúdo Integral
  Transcrito viram lista Markdown: os de primeiro nível (•, ●, ■, ❖, ➢, ✓, ►, U+F0B7 e afins)
  viram "- ", e, se a mesma sequência usa outro desses símbolos depois do primeiro (ex.: "●
  Prioridade Vermelha:" seguido de "➢ …"), o segundo símbolo vira "  - " e o terceiro "    - ";
  segundo nível (◦, ○ e o "o " do Word em Courier) "  - "; ▪ (terceiro nível do Word) vira
  "    - " quando vem depois de um item de segundo nível na mesma sequência, "  - " depois de um
  de primeiro nível e "- " quando abre a sequência. A sequência é o conjunto de itens separados
  só por linhas em branco; qualquer outro parágrafo a encerra. Itens Markdown que já existem
  não mudam de nível; o marcador repetido dentro deles ("- • texto") sai;
- ligaduras sem caractere próprio (Ɵ = ti, Ʃ = tt, İ = fí, ﬁ = fi, ﬂ = fl, ﬀ, ﬃ, ﬄ) são
  desfeitas no cabeçalho, na Ficha, no Conteúdo e no Controle; as Observações não mudam (podem
  citar os caracteres para explicar a correção);
- o espaço U+F020 da fonte Symbol vira espaço comum;
- (v1.71.0, decisão UNICODE-ONDA6-L4) o documento inteiro passa a Unicode NFC: o acento gravado
  separado da letra (NFD, 'ça' seguido de til solto) é composto com ela, e o 'ı' sem ponto seguido
  de acento vira 'í'. O 'ı' sozinho (nomes turcos nas referências) fica. As palavras não mudam,
  só a forma de gravar o acento: a contagem do Conteúdo antes e depois tem de ser a mesma.

O texto não muda: a contagem de palavras do Conteúdo (\\w+ em NFKC, minúsculas) antes e depois
só pode diferir pelos "o" retirados (marcador, não palavra) e pelos tokens das ligaduras, que o
script imprime. Parágrafos partidos não são unidos aqui: cada um é conferido no contexto e unido
à mão (o `onda6_consolidar.py --auditar` lista os candidatos).
"""
import re, sys, unicodedata
from collections import Counter

LIGADURAS = str.maketrans({'Ɵ': 'ti', 'Ʃ': 'tt', 'İ': 'fí', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'})
LIG_CHARS = 'ƟƩİﬁﬂﬀﬃﬄ'
N1 = '•●■❖➢✓►\uf0b7\uf0a7\uf0d8\uf0fc\uf076\uf0d7\uf0a8'
N2 = '◦○'
N3 = '▪'
MARC = re.compile('^(\\s*)([' + N1 + N2 + N3 + '])\\s*|^(\\s*)o\\s+(?=\\S)')
MD = re.compile(r'^(\s*)[-*+] ')
MARC2X = re.compile('^[' + N1 + N2 + N3 + ']\\s*')
DUP = re.compile('^(\\s*)[-*+]\\s+[' + N1 + N2 + N3 + ']\\s*')


def nfc(s):
    """Unicode NFC, com 'ı' + acento combinante trocado por 'i' + acento antes (vira 'í')."""
    return unicodedata.normalize('NFC', re.sub('\u0131(?=[\u0300-\u036f])', 'i', s))


def acentos_soltos(s):
    """Quantos caracteres mudam com nfc(): acentos combinantes e 'ı' + acento."""
    return sum(1 for c in s if unicodedata.combining(c)) - sum(1 for c in nfc(s) if unicodedata.combining(c))


def palavras(s):
    return Counter(re.findall(r'\w+', nfc(unicodedata.normalize('NFKC', s)).lower()))


def secoes(txt):
    """(antes_das_obs, obs, conteudo, depois): Observações e Conteúdo separados do resto."""
    i_obs = txt.index('# Observações da Conversão')
    i_cont = txt.index('# Conteúdo Integral Transcrito')
    i_ctrl = txt.find('\n# Controle de Integridade', i_cont)
    i_ctrl = len(txt) if i_ctrl < 0 else i_ctrl
    return txt[:i_obs], txt[i_obs:i_cont], txt[i_cont:i_ctrl], txt[i_ctrl:]


def listas(conteudo):
    out, cont = [], Counter()
    ultimo = 0  # nível do último item da sequência (0 = fora de sequência)
    ordem = []  # marcadores de primeiro nível na ordem em que aparecem na sequência
    n3 = None  # nível do ▪ na sequência
    for l in conteudo.split('\n'):
        if not l.strip():
            out.append(l); continue
        m = MARC.match(l)
        if m:
            g = m.group(2)
            if g is None:
                nivel = 2; cont['o'] += 1
            elif g in N1:
                if g not in ordem:
                    ordem.append(g)
                nivel = min(3, ordem.index(g) + 1); cont[g] += 1
            elif g in N2:
                nivel = 2; cont[g] += 1
            else:  # ▪: nível fixado na primeira vez que aparece na sequência
                if n3 is None:
                    n3 = 3 if ultimo >= 2 else (2 if ultimo == 1 else 1)
                nivel = n3; cont[g] += 1
            resto = l[m.end():]
            while MARC2X.match(resto):  # "● ➢ texto", "• •texto": marcador repetido sai
                resto = resto[MARC2X.match(resto).end():]; cont['repetido'] += 1
            out.append('  ' * (nivel - 1) + '- ' + resto)
            ultimo = nivel
            continue
        md = MD.match(l)
        if md:
            ultimo = min(3, len(md.group(1)) // 2 + 1)
            dup = DUP.match(l)
            if dup:  # "- • texto": marcador repetido dentro do item Markdown
                l = dup.group(1) + '- ' + l[dup.end():]; cont['repetido'] += 1
        else:
            ultimo, ordem, n3 = 0, [], None
        out.append(l)
    return '\n'.join(out), cont


def normalizar(txt):
    soltos = acentos_soltos(txt)
    txt = nfc(txt)
    antes, obs, cont, depois = secoes(txt)
    p0 = palavras(cont)
    lig = Counter(ch for ch in antes + cont + depois if ch in LIG_CHARS)
    tok_lig = sum(1 for w in re.findall(r'\w+', cont) if any(c in LIG_CHARS for c in w))
    cont2, marc = listas(cont)
    f020 = (antes + cont2 + depois).count('\uf020')
    antes2 = antes.translate(LIGADURAS).replace('\uf020', ' ')
    cont2 = cont2.translate(LIGADURAS).replace('\uf020', ' ')
    depois2 = depois.translate(LIGADURAS).replace('\uf020', ' ')
    p1 = palavras(cont2)
    novo = antes2 + obs + cont2 + depois2
    return novo, {'acentos_soltos': soltos, 'marcadores': marc, 'ligaduras': lig, 'tokens_ligadura': tok_lig, 'f020': f020,
                  'palavras_antes': sum(p0.values()), 'palavras_depois': sum(p1.values()),
                  'faltando': p0 - p1, 'sobrando': p1 - p0}


if __name__ == '__main__':
    aplicar = '--aplicar' in sys.argv
    for p in [a for a in sys.argv[1:] if a.endswith('.md')]:
        txt = open(p, encoding='utf-8', newline='').read()
        novo, r = normalizar(txt)
        m = r['marcadores']
        print(f"{p}\tacentos_soltos={r['acentos_soltos']}\tmarcadores={sum(m.values())} {dict(m)}\tligaduras={sum(r['ligaduras'].values())} {dict(r['ligaduras'])}"
              f"\ttokens_com_ligadura={r['tokens_ligadura']}\tU+F020={r['f020']}"
              f"\tpalavras {r['palavras_antes']} -> {r['palavras_depois']}"
              f"\tsairam={dict(r['faltando'].most_common(8))}\tentraram={dict(r['sobrando'].most_common(8))}")
        if aplicar and novo != txt:
            open(p, 'w', encoding='utf-8', newline='').write(novo)
