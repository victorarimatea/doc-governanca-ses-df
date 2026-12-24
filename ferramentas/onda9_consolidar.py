#!/usr/bin/env python3
"""Consolida um lote da Onda 9 (leis federais da saúde pública, pasta 01-legislacao-federal).

Uso:
    python3 ferramentas/onda9_consolidar.py <relatorio1.json> [<relatorio2.json> ...] --data AAAA-MM-DD [--aplicar]
    python3 ferramentas/onda9_consolidar.py --auditar [pasta ou arquivo.md ...]

Usa as checagens de ferramentas/onda6_consolidar.py (YAML com os campos obrigatórios e analíticos,
temas e subtemas da taxonomia, cinco seções, 1 MB ou divisão, marcadores e ligaduras, Unicode NFC,
rastro do método), com estas diferenças:
  - o código da obra é R9-NNN (coluna id de revisoes/ONDA-9-MANIFESTO.tsv) e tem de aparecer nas
    Observações, junto com o SHA-256 completo do PDF gerado (campo pdf_sha256 do relatório);
  - o .md tem de estar em 01-legislacao-federal/ e o front matter tem de trazer esfera federal,
    orgao_emissor congresso-nacional (ou presidencia-da-republica, nos decretos-leis) e especie
    igual à do manifesto (lei, lei-complementar, decreto-lei);
  - o relatório traz, por obra: id, arquivo_md, titulo_curto, temas, pdf_bytes, pdf_sha256,
    html_sha256, baixado_em, palavras_pdf, palavras_md, faltando, sobrando, explicacao_diferencas,
    vigencia (situacao), alteracao_mais_recente, dividido, problemas, ajustes_extrator, decisoes,
    erros, inconsistencias;
  - o rastro do lote vai para revisoes/onda9-lotes/<data>/.
Com --aplicar: guarda o rastro, marca o manifesto (aprovadas recebem o caminho do .md; reprovadas
e não entregues voltam a "pendente"), acrescenta as linhas na seção 01 do INDICE.md e do
REVISAO-CONTROLE.md, atualiza os totais e a contagem da pasta 01 no README.md e grava
../onda9-pdfs.tsv (id, nome-base) para a coordenadora guardar os PDFs gerados no ramo `entrada`.
--auditar roda as checagens do Conteúdo sobre 01-legislacao-federal/ (ou os alvos indicados).
"""
import csv, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import onda6_consolidar as C

RAIZ = C.RAIZ
C.LOTES = os.path.join('revisoes', 'onda9-lotes')
MAN = os.path.join(RAIZ, 'revisoes', 'ONDA-9-MANIFESTO.tsv')
PASTA = '01-legislacao-federal'


def manifesto():
    with open(MAN, encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    return rows, list(rows[0].keys())


def validar(o, slugs, man):
    erros, info = C.validar(o, slugs)
    erros = [e.replace('código R6', 'código R9') for e in erros]
    if info is None:
        return erros, info
    fm = info['fm']
    if not o['arquivo_md'].replace(os.sep, '/').startswith(PASTA + '/'):
        erros.append(f'arquivo fora de {PASTA}/')
    r = man.get(o['id'])
    if not r:
        erros.append('id fora do manifesto da Onda 9')
    else:
        if fm.get('especie') != r['especie']:
            erros.append(f"especie {fm.get('especie')!r} diferente do manifesto ({r['especie']})")
    if fm.get('esfera') != 'federal':
        erros.append('esfera diferente de federal')
    if fm.get('orgao_emissor') not in ('congresso-nacional', 'presidencia-da-republica'):
        erros.append(f"orgao_emissor inesperado: {fm.get('orgao_emissor')!r}")
    if 'planalto.gov.br' not in str(fm.get('fonte_externa') or ''):
        erros.append('fonte_externa não é a página do Planalto')
    obs = C.observacoes(open(info['path'], encoding='utf-8').read())
    if not re.search(r'palavra a palavra', obs, re.I):
        erros.append('Observações sem a linha da conferência palavra a palavra')
    return erros, info


def auditar(alvos):
    return C.auditar(alvos or [os.path.join(RAIZ, PASTA)])


def main():
    if '--auditar' in sys.argv:
        sys.exit(auditar([a for a in sys.argv[1:] if a != '--auditar']))
    rels = [a for a in sys.argv[1:] if a.endswith('.json')]
    data = sys.argv[sys.argv.index('--data') + 1]
    aplicar = '--aplicar' in sys.argv
    slugs = C.temas_validos()
    rows, cols = manifesto()
    man = {r['id']: r for r in rows}
    obras = []
    for r in rels:
        if os.path.exists(r):
            for o in json.load(open(r, encoding='utf-8')):
                o['_grupo'] = C.grupo_de(r)
                obras.append(o)
    aprov, reprov = [], []
    for o in obras:
        if o.get('problemas') and not o.get('arquivo_md'):
            reprov.append((o['id'], o['problemas'])); continue
        erros, info = validar(o, slugs, man)
        if erros:
            reprov.append((o['id'], '; '.join(erros)))
        else:
            aprov.append((o, info))
        for av in (info or {}).get('avisos', []):
            print('AVISO', o['id'], av, sep='\t')
    for o, info in aprov:
        print('APROVADA', o['id'], os.path.basename(info['path']), info['linhas'], sep='\t')
    for i, e in reprov:
        print('REPROVADA', i, e, sep='\t')
    if not aplicar:
        return
    C.guardar_rastro(rels, obras, data)
    feito = {o['id']: os.path.relpath(info['path'], RAIZ) for o, info in aprov}
    for r in rows:
        if r['id'] in feito:
            r['transcricao'] = feito[r['id']]
        elif r['transcricao'].startswith('em-andamento-'):
            r['transcricao'] = 'pendente'
    with open(MAN, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
    if not aprov:
        print('aplicado: nenhuma aprovada; manifesto atualizado'); return
    ordem = sorted(aprov, key=lambda x: x[1]['path'])
    # INDICE.md, seção 01
    ip = os.path.join(RAIZ, 'INDICE.md'); s = open(ip, encoding='utf-8').read()
    sec = re.search(r'## 01-legislacao-federal/ \((\d+) documentos?\)', s)
    total01 = int(sec.group(1)) + len(aprov)
    s = s.replace(sec.group(0), f'## 01-legislacao-federal/ ({total01} documentos)')
    ini = s.index('## 01-legislacao-federal/')
    fim_tab = s.index('\n\n', s.index('|---|', ini))
    novas = ''.join(f"| `{os.path.basename(info['path'])}` | {o['titulo_curto']} | ~{info['linhas']} |\n" for o, info in ordem)
    s = s[:fim_tab] + '\n' + novas.rstrip('\n') + s[fim_tab:]
    m = re.search(r'\*\*Total de arquivos:\*\* (\d+) \((\d+) documentos', s)
    s = s.replace(m.group(0), f'**Total de arquivos:** {int(m.group(1)) + len(aprov)} ({int(m.group(2)) + len(aprov)} documentos')
    s = re.sub(r'\*\*Última atualização:\*\* [^\n]*', f'**Última atualização:** {data} (Onda 9: {len(aprov)} leis federais da saúde pública na pasta 01)', s, count=1)
    open(ip, 'w', encoding='utf-8').write(s)
    # README.md, contagem da pasta 01
    rp = os.path.join(RAIZ, 'README.md'); s = open(rp, encoding='utf-8').read()
    s = re.sub(r'(01-legislacao-federal/\s+Leis e decretos federais \()\d+( documentos?\))', lambda mm: f'{mm.group(1)}{total01}{mm.group(2)}', s)
    open(rp, 'w', encoding='utf-8').write(s)
    # REVISAO-CONTROLE.md, seção 01
    cp = os.path.join(RAIZ, 'REVISAO-CONTROLE.md'); s = open(cp, encoding='utf-8').read()
    lin = ''
    for o, info in ordem:
        nb = os.path.splitext(os.path.basename(info['path']))[0]
        kb = round(int(o.get('pdf_bytes') or 0) / 1024)
        a, mth = int(data[:4]), int(data[5:7]) + 6
        prox = f'{a + (mth > 12)}-{(mth - 1) % 12 + 1:02d}{data[7:]}'  # revisão em 6 meses
        lin += f"| `{nb}` | 1.0 | {data} | v1.22 | `{nb}.pdf` · {kb} KB · `{(o.get('pdf_sha256') or '')[:16]}` | {data} (texto compilado do Planalto) | {prox} |\n"
    ini = s.index('## 01-legislacao-federal/')
    fim = s.index('\n## ', ini + 5)
    bloco = s[ini:fim].rstrip('\n') + '\n' + lin
    s = s[:ini] + bloco + s[fim:]
    m = re.search(r'Uma linha por documento do acervo \((\d+) linhas', s)
    s = s.replace(m.group(0), f'Uma linha por documento do acervo ({int(m.group(1)) + len(aprov)} linhas')
    open(cp, 'w', encoding='utf-8').write(s)
    with open(os.path.join(RAIZ, '..', 'onda9-pdfs.tsv'), 'w', encoding='utf-8') as f:
        for o, info in aprov:
            f.write(f"{o['id']}\t{os.path.splitext(os.path.basename(info['path']))[0]}\n")
    print(f'aplicado: {len(aprov)} aprovadas, {len(reprov)} reprovadas')


if __name__ == '__main__':
    main()
