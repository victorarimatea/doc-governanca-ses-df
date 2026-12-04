#!/usr/bin/env python3
"""Reintegra um documento dividido em partes do acervo governanca-ses-df.

Uso:
  python3 ferramentas/reintegrar.py <arquivo-indice.md> [saida.md]
  python3 ferramentas/reintegrar.py --verificar-todos [pasta-do-acervo]

O arquivo-índice é o arquivo do documento com o bloco `divisao:` no cabeçalho YAML.
A saída é o arquivo original, byte a byte: o script confere o SHA-256 registrado no índice
e encerra com erro se não bater. Regras completas em AGENTS.md, seção "Documentos divididos".
"""
import glob, hashlib, os, re, sys

FM_INI = '# >>> divisao-em-partes'
FM_FIM = '# <<< divisao-em-partes'
AVISO_INI = '<!-- >>> divisao-em-partes:aviso -->'
AVISO_FIM = '<!-- <<< divisao-em-partes:aviso -->'
CONT_INI = '<!-- >>> divisao-em-partes:conteudo -->'
CONT_FIM = '<!-- <<< divisao-em-partes:conteudo -->'
TRECHO_INI = '<!-- >>> trecho -->\n'
TRECHO_FIM = '<!-- <<< trecho -->\n'


def _corta_bloco(texto, ini, fim):
    """Remove as linhas de `ini` a `fim`, inclusive; devolve (antes, depois)."""
    a = texto.index(ini)
    a = texto.rfind('\n', 0, a) + 1
    b = texto.index(fim, a)
    b = texto.index('\n', b) + 1
    return texto[:a], texto[b:]


def eh_dividido(texto):
    return FM_INI in texto and CONT_INI in texto


def dados_divisao(texto):
    """Lê do bloco `divisao:` a lista de partes e o SHA-256 do integral, sem depender de YAML."""
    bloco = texto[texto.index(FM_INI):texto.index(FM_FIM)]
    partes = re.findall(r'^\s+- arquivo:\s*(\S+)', bloco, re.M)
    sha = re.search(r'^\s+sha256_integral:\s*(\w+)', bloco, re.M).group(1)
    return partes, sha


def trecho(caminho_parte):
    s = open(caminho_parte, encoding='utf-8', newline='').read()
    a = s.index(TRECHO_INI) + len(TRECHO_INI)
    b = s.index(TRECHO_FIM, a)
    return s[a:b]


def reintegrar(caminho_indice):
    s = open(caminho_indice, encoding='utf-8', newline='').read()
    if not eh_dividido(s):
        return s
    partes, sha = dados_divisao(s)
    antes, depois = _corta_bloco(s, FM_INI, FM_FIM)
    s = antes + depois
    antes, depois = _corta_bloco(s, AVISO_INI, AVISO_FIM)
    s = antes + depois
    antes, depois = _corta_bloco(s, CONT_INI, CONT_FIM)
    pasta = os.path.dirname(caminho_indice)
    integral = antes + ''.join(trecho(os.path.join(pasta, p)) for p in partes) + depois
    obtido = hashlib.sha256(integral.encode('utf-8')).hexdigest()
    if obtido != sha:
        raise ValueError(f'{caminho_indice}: SHA-256 da reintegração ({obtido}) diferente do registrado ({sha})')
    return integral


def verificar_todos(acervo):
    n = 0
    # pastas numeradas do acervo (01- a 11-; antes só '0*', o que deixava de fora 10- e 11-)
    for f in sorted(glob.glob(os.path.join(acervo, '[0-9][0-9]-*', '**', '*.md'), recursive=True)):
        if '--PARTE-' in os.path.basename(f):
            continue
        s = open(f, encoding='utf-8', newline='').read()
        if eh_dividido(s):
            reintegrar(f)
            n += 1
            print('ok', os.path.relpath(f, acervo))
    print(f'{n} documento(s) dividido(s) reintegrado(s) com SHA-256 conferido')


if __name__ == '__main__':
    if len(sys.argv) >= 2 and sys.argv[1] == '--verificar-todos':
        verificar_todos(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..'))
    elif len(sys.argv) >= 2:
        texto = reintegrar(sys.argv[1])
        if len(sys.argv) > 2:
            open(sys.argv[2], 'w', encoding='utf-8', newline='').write(texto)
        else:
            sys.stdout.write(texto)
    else:
        print(__doc__)
        sys.exit(1)
