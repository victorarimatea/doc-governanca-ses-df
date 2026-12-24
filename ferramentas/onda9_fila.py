#!/usr/bin/env python3
"""Próximas leis da fila da Onda 9 (leis federais da saúde pública), pulando as que já estão no acervo.

Uso:
    python3 ferramentas/onda9_fila.py <N> [--palavras P] [--marcar] [--json saida.json]

Lê revisoes/ONDA-9-MANIFESTO.tsv e devolve as próximas N leis pendentes (transcricao "pendente"),
na ordem do lote (= prioridade: 1 alta, 2 média, 3 baixa) e do id. Com --palavras, para antes de
passar de P palavras somadas (coluna palavras_pagina, contagem da página do Planalto em 24/12/2026;
nas leis com recorte, conta um quinto da página). A lei que sozinha passa de P entra se for a primeira.

Antes de pôr uma lei na lista, confere se ela já está no acervo:
  1. o código R9-NNN aparece num .md do acervo (Observações da Conversão);
  2. existe em 01-legislacao-federal/ um .md cujo nome começa por <ESPECIE>-FEDERAL-<numero>-<ano>-
     (LEI-FEDERAL, LEI-COMPLEMENTAR-FEDERAL ou DECRETO-LEI-FEDERAL), qualquer que seja o assunto;
  3. o arquivo previsto (coluna arquivo_previsto) já existe.
Com --marcar, as puladas recebem "ja-no-acervo: <caminho>" na coluna transcricao, e as da lista
recebem "em-andamento-<data>"; o manifesto é regravado. O consolidador devolve a "pendente" as que
não forem aprovadas.
"""
import csv, datetime, glob, json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(RAIZ, 'revisoes', 'ONDA-9-MANIFESTO.tsv')
PREF = {'lei': 'LEI-FEDERAL', 'lei-complementar': 'LEI-COMPLEMENTAR-FEDERAL', 'decreto-lei': 'DECRETO-LEI-FEDERAL'}


def ler():
    with open(MAN, encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    return rows, list(rows[0].keys())


def gravar(rows, cols):
    with open(MAN, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)


def no_acervo(r, textos):
    pasta = os.path.join(RAIZ, '01-legislacao-federal')
    if os.path.isfile(os.path.join(RAIZ, r['arquivo_previsto'])):
        return r['arquivo_previsto']
    pref = f"{PREF[r['especie']]}-{r['numero']}-{r['ano']}-"
    for f in sorted(glob.glob(os.path.join(pasta, pref + '*.md'))):
        if '--PARTE-' not in f:
            return os.path.relpath(f, RAIZ)
    for f, t in textos.items():
        if re.search(r'\b' + re.escape(r['id']) + r'\b', t):
            return os.path.relpath(f, RAIZ)
    return None


def peso(r):
    p = int(r.get('palavras_pagina') or 0)
    return p // 5 if r.get('recorte') else p


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    n = int(sys.argv[1])
    lim = int(sys.argv[sys.argv.index('--palavras') + 1]) if '--palavras' in sys.argv else None
    marcar = '--marcar' in sys.argv
    saida = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
    rows, cols = ler()
    textos = {}
    for f in glob.glob(os.path.join(RAIZ, '0*', '*.md')) + glob.glob(os.path.join(RAIZ, '1*', '*.md')):
        if '--PARTE-' not in f:
            try:
                textos[f] = open(f, encoding='utf-8').read()
            except Exception:
                pass
    pend = [r for r in rows if r['transcricao'] == 'pendente']
    pend.sort(key=lambda r: (int(r['lote']), r['id']))
    fila, puladas, soma = [], [], 0
    hoje = datetime.date.today().isoformat()
    for r in pend:
        if len(fila) >= n:
            break
        ja = no_acervo(r, textos)
        if ja:
            puladas.append((r, ja)); continue
        if lim and fila and soma + peso(r) > lim:
            continue  # tenta as menores que ainda cabem
        fila.append(r); soma += peso(r)
    for r, ja in puladas:
        print(f"PULADA\t{r['id']}\t{r['norma']}\tjá no acervo: {ja}")
        if marcar:
            r['transcricao'] = f'ja-no-acervo: {ja}'
    for r in fila:
        print(f"FILA\t{r['id']}\tlote {r['lote']}\t{r['norma']}\t{r['titulo_curto']}\t{peso(r)} palavras")
        if marcar:
            r['transcricao'] = f'em-andamento-{hoje}'
    print(f'{len(fila)} lei(s) na fila, {soma} palavras; {len(puladas)} pulada(s)')
    if marcar:
        gravar(rows, cols)
    if saida:
        campos = ['id', 'lote', 'grupo', 'especie', 'numero', 'ano', 'norma', 'titulo_curto', 'ementa', 'temas',
                  'por_que', 'observacao', 'recorte', 'url', 'palavras_pagina', 'arquivo_previsto', 'origem']
        json.dump([dict({k: r[k] for k in campos}, peso=peso(r)) for r in fila], open(saida, 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
