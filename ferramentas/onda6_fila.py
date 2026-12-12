#!/usr/bin/env python3
"""Próximas obras da fila da Onda 6, pulando as que já estão no acervo.

Uso:
    python3 ferramentas/onda6_fila.py <N> [--marcar] [--json saida.json]

Lê revisoes/ONDA-6-MANIFESTO.tsv e devolve as próximas N obras pendentes
(situacao "baixado", anexo_de vazio, transcricao "pendente"), na ordem do lote e do id,
com os anexos de cada uma. Antes de pôr uma obra na lista, confere se ela já está
transcrita no acervo por três sinais:
  1. o código R6-NNNN aparece num .md do acervo (Observações da Conversão);
  2. o SHA-256 do PDF (ou os 16 primeiros caracteres) aparece num .md do acervo ou no
     REVISAO-CONTROLE.md;
  3. mesma espécie, número, ano e unidade (notas técnicas e informativas) ou título
     quase igual (protocolos e manuais, semelhança >= 0,92) de um documento do acervo. O título
     não vale para edição anterior ("versão anterior") nem revogada (grupo PR): é outra obra (v1.69.0).
Com --marcar, as obras puladas recebem na coluna transcricao "ja-no-acervo: <caminho>"
(e os seus anexos também), e o manifesto é regravado.
"""
import csv, json, os, re, sys, unicodedata, difflib, glob

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(RAIZ, 'revisoes', 'ONDA-6-MANIFESTO.tsv')


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def chave_nota(t):
    m = re.search(r'nota\s+(t[eé]cnica|informativa)[^0-9]{0,25}?(\d+)\s*[/\-_]\s*(\d{4})', t, re.I)
    if not m:
        return None
    resto = re.split(r'\s[—–]\s|\(|:', t[m.end():])[0]  # v1.79.0: só a assinatura da unidade, sem o assunto
    unid = re.findall(r'\b([A-Z]{3,}[A-Z0-9]*)\b', resto)
    # v1.79.0: siglas próprias da unidade, sem as genéricas da estrutura (SES, SAIS, SVS...):
    # "NT 01/2019 DISAT/SVS/SES-DF" e "NT 1/2019 SES/SAIS/COASIS" tinham a mesma última sigla (SES)
    # e eram dadas como a mesma nota (R6-0630, lote de 12/12/2026).
    proprias = [u for u in unid if u not in GENERICAS]
    return (m.group(1)[0].lower(), int(m.group(2)), m.group(3), unid[-1] if unid else '',
            frozenset(proprias), proprias[-1] if proprias else '')


GENERICAS = {'SES', 'GDF', 'SEI', 'SEAS', 'SAIS', 'SVS', 'NOTA', 'ANEXO'}


def mesma_nota(a, b):
    if not a or not b or a[:3] != b[:3]:
        return False
    if a[5] and b[5]:
        # a sigla mais específica de cada uma aparece na outra (COAPS/DAEAP/GASPVP x COAPS/DAEAP/GESSP: não)
        return a[5] in b[4] and b[5] in a[4]
    return bool(a[3]) and a[3] == b[3]  # sem sigla nenhuma não há como afirmar (R6-0705 x NT 1/2015 SAPS)


def acervo():
    docs = []
    for f in glob.glob(os.path.join(RAIZ, '0*', '*.md')) + glob.glob(os.path.join(RAIZ, '1*', '*.md')):
        if '--PARTE-' in f:
            continue
        txt = open(f, encoding='utf-8').read()
        m = re.search(r'^titulo:\s*"?(.*?)"?\s*$', txt, re.M)
        docs.append({'path': os.path.relpath(f, RAIZ), 'txt': txt, 'titulo': m.group(1) if m else ''})
    ctrl = open(os.path.join(RAIZ, 'REVISAO-CONTROLE.md'), encoding='utf-8').read()
    return docs, ctrl


def ja_transcrita(r, docs, ctrl):
    for d in docs:
        if re.search(r'\b' + re.escape(r['id']) + r'\b', d['txt']):
            return d['path'], 'codigo R6'
        if r['sha256'] and (r['sha256'] in d['txt']):
            return d['path'], 'SHA-256'
    if r['sha256'] and r['sha256'][:16] in ctrl:
        linha = [l for l in ctrl.splitlines() if r['sha256'][:16] in l][0]
        m = re.search(r'`([A-Z0-9-]+)`', linha)
        return (m.group(1) if m else 'REVISAO-CONTROLE.md'), 'SHA-256 no controle'
    k = chave_nota(r['titulo'])
    if k:
        for d in docs:
            if mesma_nota(chave_nota(d['titulo']), k):
                return d['path'], 'mesma nota (espécie, número, ano e unidade)'
    elif 'versão anterior' in r['titulo'].lower() or r.get('grupo') == 'PR':
        # v1.69.0: edição anterior ou revogada é outra obra, mesmo com o título igual ao da vigente
        # (R6-0218, "versão anterior" do câncer colorretal, foi pulada por engano em 04/12/2026);
        # só o código R6 e o SHA-256 a dão como repetida.
        pass
    else:
        a = norm(re.sub(r'\(.*?\)', '', r['titulo']))
        for d in docs:
            b = norm(re.sub(r'^.*? — ', '', d['titulo']))
            if a and b and difflib.SequenceMatcher(None, a, b).ratio() >= 0.92:
                return d['path'], 'título quase igual'
    return None


def main():
    n = int(sys.argv[1])
    marcar = '--marcar' in sys.argv
    out_json = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
    rows = list(csv.DictReader(open(MAN, encoding='utf-8'), delimiter='\t'))
    cols = list(rows[0].keys())
    docs, ctrl = acervo()
    pend = [r for r in rows if r['situacao'] == 'baixado' and not r['anexo_de'] and r['transcricao'] == 'pendente']
    pend.sort(key=lambda r: (int(r['lote'] or 9), r['id']))
    fila, pulos = [], []
    for r in pend:
        if len(fila) >= n:
            break
        j = ja_transcrita(r, docs, ctrl)
        if j:
            pulos.append((r['id'], r['titulo'][:70], j[0], j[1]))
            if marcar:
                r['transcricao'] = f'ja-no-acervo: {j[0]}'
                for a in rows:
                    if a['anexo_de'] == r['id'] and a['transcricao'] == 'pendente':
                        a['transcricao'] = f'ja-no-acervo: {j[0]}'
            continue
        anexos = [a for a in rows if a['anexo_de'] == r['id'] and a['situacao'] == 'baixado']
        fila.append({'id': r['id'], 'grupo': r['grupo'], 'lote': r['lote'], 'area': r['area_secao'],
                     'titulo': r['titulo'], 'vigencia': r['vigencia'], 'url': r['url'], 'arquivo': r['arquivo'],
                     'bytes': r['bytes'], 'sha256': r['sha256'],
                     'anexos': [{'id': a['id'], 'titulo': a['titulo'], 'arquivo': a['arquivo'], 'url': a['url'],
                                 'sha256': a['sha256']} for a in anexos]})
    if marcar and pulos:
        with open(MAN, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n')
            w.writeheader(); w.writerows(rows)
    for p in pulos:
        print('PULADA', *p, sep=' | ')
    for o in fila:
        print('FILA', o['id'], o['lote'], o['grupo'], o['arquivo'], len(o['anexos']), o['titulo'][:70], sep=' | ')
    if out_json:
        json.dump(fila, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
