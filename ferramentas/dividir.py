#!/usr/bin/env python3
"""Divide em partes um documento do acervo maior que o limite de leitura do GitHub (1 MB).

Uso: python3 ferramentas/dividir.py <arquivo.md> [--alvo 800000]

Corta só antes de uma unidade estrutural inteira (título Markdown de nível 2 a 6 ou linha de
rótulo TÍTULO, CAPÍTULO ou ANEXO, inclusive tachada), dentro do "Conteúdo Integral Transcrito",
nunca dentro de tabela ou bloco de código. O texto não muda: cada parte guarda um trecho exato
entre marcadores, e o arquivo original vira o índice, com o mesmo nome e cabeçalho, mais o bloco
`divisao:`. A reintegração (ferramentas/reintegrar.py) refaz o original e confere o SHA-256.
Regras em AGENTS.md, seção "Documentos divididos".
"""
import hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reintegrar as R

LIMITE = 1_048_576
ROTULO = re.compile(r'^(?:~~|\*\*)?\s*(T[ÍI]TULO|CAP[ÍI]TULO|ANEXO)\b', re.I)


def nivel(linha):
    m = re.match(r'^(#{2,6}) ', linha)
    if m:
        return len(m.group(1))
    if ROTULO.match(linha) and len(linha) < 200:
        return 4
    return None


def rotulo(linha):
    t = re.sub(r'^#+\s*', '', linha.strip())
    t = t.strip('~*').strip()
    return t[:110] + ('…' if len(t) > 110 else '')


def dividir(caminho, alvo=800_000):
    s = open(caminho, encoding='utf-8', newline='').read()
    if R.eh_dividido(s):
        raise SystemExit(f'{caminho} já está dividido')
    linhas = s.splitlines(keepends=True)
    off = [0]
    for l in linhas:
        off.append(off[-1] + len(l.encode('utf-8')))
    ini_c = next(i for i, l in enumerate(linhas) if l.startswith('# Conteúdo Integral Transcrito'))
    fim_c = next((i for i, l in enumerate(linhas) if l.startswith('# Controle de Integridade')), len(linhas))
    while fim_c - 1 > ini_c and linhas[fim_c - 1].strip() in ('', '---'):
        fim_c -= 1
    # candidatos a corte
    cand, cerca = [], False
    for i in range(ini_c + 1, fim_c):
        l = linhas[i]
        if l.startswith('```'):
            cerca = not cerca
        if cerca or l.startswith('|'):
            continue
        n = nivel(l)
        if n:
            cand.append((i, n))
    cortes, ini = [], ini_c + 1
    while off[fim_c] - off[ini] > alvo:
        janela = [(i, n) for i, n in cand if i > ini and off[i] - off[ini] <= alvo]
        if not janela:
            raise SystemExit(f'{caminho}: unidade maior que o alvo a partir da linha {ini + 1}')
        boas = [(i, n) for i, n in janela if off[i] - off[ini] >= 0.1 * alvo] or janela
        melhor = min(n for _, n in boas)
        i = max(i for i, n in boas if n == melhor)
        cortes.append(i)
        ini = i
    limites = [ini_c + 1] + cortes + [fim_c]
    N = len(limites) - 1
    fm_fim = s.index('\n---', 3) + 1  # início da linha '---' que fecha o cabeçalho
    id_doc = re.search(r'^id_documento:\s*(.+)$', s, re.M).group(1).strip().strip('"\'')
    titulo = re.search(r'^titulo:\s*(.+)$', s, re.M).group(1).strip().strip('"\'')
    base = os.path.basename(caminho)[:-3]
    pasta = os.path.dirname(caminho)
    partes = []
    for k in range(N):
        a, b = limites[k], limites[k + 1]
        tr = ''.join(linhas[a:b])
        unid = [rotulo(linhas[i]) for i, n in cand if a <= i < b and n == min([nn for ii, nn in cand if a <= ii < b] or [9])]
        primeiro = 'Início do texto (preâmbulo)' if k == 0 else rotulo(linhas[a])
        nv = dict(cand).get(a)
        if k and nv and nv > 3:
            ctx = [i for i, n in cand if i < a and n <= 3]
            if ctx:
                primeiro = f'{rotulo(linhas[ctx[-1]])} (continuação) — {primeiro}'
        ultimo = unid[-1] if unid else primeiro
        abr = primeiro if primeiro == ultimo else f'{primeiro} … {ultimo}'
        nome = f'{base}--PARTE-{k + 1:02d}-DE-{N:02d}.md'
        partes.append(dict(nome=nome, trecho=tr, abr=abr, sha=hashlib.sha256(tr.encode('utf-8')).hexdigest(), bytes=len(tr.encode('utf-8'))))
    sha_int = hashlib.sha256(s.encode('utf-8')).hexdigest()
    esc = lambda t: t.replace('\\', '\\\\').replace('"', '\\"')
    # partes
    for k, p in enumerate(partes):
        ant = f'[parte {k}]({partes[k - 1]["nome"]})' if k else 'nenhuma (esta é a primeira)'
        prox = f'[parte {k + 2}]({partes[k + 1]["nome"]})' if k + 1 < N else 'nenhuma (esta é a última; o Controle de Integridade está no índice)'
        cab = (f'---\nparte_de: {id_doc}\ndocumento_integral: {base}.md\n'
               f'titulo: "{esc(titulo)} — Parte {k + 1} de {N}"\nparte: {k + 1}\ntotal_partes: {N}\n'
               f'abrangencia: "{esc(p["abr"])}"\n'
               f'aviso: "Trecho de documento dividido. Não é o documento integral nem transcrição incompleta. Para a redação completa, leia as {N} partes em ordem ou reintegre (AGENTS.md)."\n'
               f'sha256_trecho: {p["sha"]}\n---\n\n'
               f'> **PARTE {k + 1} DE {N} — trecho de documento dividido.** Este arquivo NÃO é o documento integral. '
               f'Documento: {titulo}. Esta parte contém: {p["abr"]}. '
               f'Índice, ficha técnica e lista das partes: [{base}.md]({base}.md). Parte anterior: {ant}. Próxima: {prox}. '
               f'Regras de leitura e reintegração: [AGENTS.md](../AGENTS.md).\n\n')
        rod = (f'\n> **Fim da parte {k + 1} de {N}.** Próxima: {prox}.\n')
        open(os.path.join(pasta, p['nome']), 'w', encoding='utf-8', newline='').write(cab + R.TRECHO_INI + p['trecho'] + R.TRECHO_FIM + rod)
    # índice
    bloco = [R.FM_INI + ' (bloco acrescentado na divisão; não faz parte da transcrição)\n', 'divisao:\n', '  dividido: true\n',
             '  motivo: "Arquivo acima de 1 MB, limite de leitura de arquivos pelo GitHub (API de conteúdo e conectores de agentes)"\n',
             f'  total_partes: {N}\n', f'  bytes_integral: {len(s.encode("utf-8"))}\n', f'  sha256_integral: {sha_int}\n',
             '  regras: AGENTS.md (Documentos divididos)\n', '  partes:\n']
    for p in partes:
        bloco += [f'    - arquivo: {p["nome"]}\n', f'      abrangencia: "{esc(p["abr"])}"\n', f'      bytes: {p["bytes"]}\n', f'      sha256: {p["sha"]}\n']
    bloco.append(R.FM_FIM + '\n')
    aviso = (f'{R.AVISO_INI}\n> **Documento dividido em {N} partes — este arquivo é o índice e a ficha técnica, não o texto integral.** '
             f'O original passou de 1 MB, limite de leitura do GitHub, e o Conteúdo Integral Transcrito foi distribuído, sem nenhuma alteração, '
             f'pelas {N} partes listadas na seção "Conteúdo Integral Transcrito". Para analisar a redação completa, leia todas as partes, na ordem, '
             f'ou reintegre com `python3 ferramentas/reintegrar.py {os.path.relpath(caminho, os.path.join(pasta, ".."))}` (o script confere o SHA-256 do original). '
             f'Regras: [AGENTS.md](../AGENTS.md).\n{R.AVISO_FIM}\n')
    lista = [f'{R.CONT_INI}\n', f'> **Conteúdo integral em {N} partes, nesta ordem** (a numeração de artigos, anexos e páginas é a do documento original):\n>\n']
    for k, p in enumerate(partes):
        lista.append(f'> {k + 1}. [Parte {k + 1} de {N}]({p["nome"]}) — {p["abr"]}\n')
    lista.append(f'{R.CONT_FIM}\n')
    a_ini = off[ini_c + 1]
    a_fim = off[fim_c]
    sb = s.encode('utf-8')
    antes = sb[:a_ini].decode('utf-8')
    depois = sb[a_fim:].decode('utf-8')
    antes = antes[:fm_fim] + ''.join(bloco) + antes[fm_fim:]
    p_fm = antes.index('\n---', 3) + len('\n---\n')
    antes = antes[:p_fm] + aviso + antes[p_fm:]
    indice = antes + ''.join(lista) + depois
    open(caminho, 'w', encoding='utf-8', newline='').write(indice)
    assert R.reintegrar(caminho) == s
    return partes


if __name__ == '__main__':
    alvo = int(sys.argv[sys.argv.index('--alvo') + 1]) if '--alvo' in sys.argv else 800_000
    for p in dividir(sys.argv[1], alvo):
        print(f'{p["nome"]}  {p["bytes"] // 1024} KB  {p["abr"]}')
