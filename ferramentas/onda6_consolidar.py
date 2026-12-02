#!/usr/bin/env python3
"""Consolida um lote da Onda 6: valida as transcrições novas e atualiza os arquivos compartilhados.

Uso:
    python3 ferramentas/onda6_consolidar.py <relatorio1.json> [<relatorio2.json> ...] --data AAAA-MM-DD [--aplicar]

Para cada obra dos relatórios dos agentes (lista de objetos com id, arquivo_md, titulo_curto,
temas, vigencia_fim_declarada, pdf_bytes, pdf_sha256, problemas...):
  - confere se o .md existe, se o YAML abre e tem os campos obrigatórios e analíticos, se os
    temas existem em taxonomia-temas.yml, se as cinco seções estão presentes, se o arquivo
    tem até 1 MB (ou está dividido) e se as Observações citam o código R6 e o SHA-256;
  - sem --aplicar, só mostra o resultado;
  - com --aplicar, para as obras aprovadas: acrescenta as linhas no INDICE.md (seção 10 e
    totais), no REVISAO-CONTROLE.md (seção 10 e total), no README.md (contagem da pasta 10)
    e marca o manifesto (coluna transcricao, também nos anexos); obras reprovadas ou não
    entregues voltam a "pendente". Imprime a lista "id<TAB>nome-base" das aprovadas, usada
    para copiar os PDFs para a 00-entrada.
"""
import csv, json, os, re, sys
import yaml

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMPOS = ['id_documento', 'titulo', 'tipo_documental', 'instituicao_origem', 'autor', 'data_criacao',
          'data_publicacao', 'idioma', 'status_documental', 'arquivo_original', 'fonte_externa',
          'data_transcricao', 'versao_transcricao', 'temas', 'esfera', 'especie', 'natureza', 'vigencia',
          'relacoes', 'publicacao_oficial', 'acesso']
SECOES = ['# Ficha Técnica Documental', '# Observações da Conversão', '# Conteúdo Integral Transcrito',
          '# Controle de Integridade']


def temas_validos():
    """Tema -> conjunto dos slugs dos seus subtemas (taxonomia v2.0); só o nível de tema vale no campo `temas`."""
    tax = yaml.safe_load(open(os.path.join(RAIZ, 'taxonomia-temas.yml'), encoding='utf-8'))
    return {t['slug']: {s['slug'] for s in t.get('subtemas') or []} for e in tax['eixos'] for t in e['temas']}


def validar(o, slugs):
    erros = []
    p = os.path.join(RAIZ, o.get('arquivo_md') or '')
    if not o.get('arquivo_md') or not os.path.isfile(p):
        return ['arquivo .md não encontrado'], None
    txt = open(p, encoding='utf-8').read()
    try:
        fm = yaml.safe_load(txt.split('---', 2)[1])
    except Exception as e:
        return [f'YAML inválido: {e}'], None
    for c in CAMPOS:
        if c not in fm:
            erros.append(f'campo ausente: {c}')
    for t in fm.get('temas') or []:
        if t not in slugs:
            erros.append(f'tema fora da taxonomia: {t}')
    permitidos = set().union(*(slugs.get(t, set()) for t in fm.get('temas') or [])) if fm.get('temas') else set()
    for st in fm.get('subtemas') or []:
        if st not in permitidos:
            erros.append(f'subtema fora dos temas do documento: {st}')
    for s in SECOES:
        if s not in txt:
            erros.append(f'seção ausente: {s}')
    dividido = 'divisao:' in txt.split('---', 2)[1]
    if os.path.getsize(p) > 1048576 and not dividido:
        erros.append('arquivo acima de 1 MB sem divisão')
    obs = txt.split('# Observações da Conversão', 1)[-1].split('# Conteúdo Integral Transcrito', 1)[0]
    if o['id'] not in obs:
        erros.append('Observações sem o código R6')
    if o.get('pdf_sha256') and o['pdf_sha256'] not in obs:
        erros.append('Observações sem o SHA-256 do PDF')
    if 'Não identificado' in txt.split('# Conteúdo Integral Transcrito', 1)[0]:
        erros.append('campo "Não identificado" no cabeçalho ou na ficha')
    linhas = txt.count('\n') + 1
    return erros, {'fm': fm, 'linhas': linhas, 'path': p}


def main():
    rels = [a for a in sys.argv[1:] if a.endswith('.json')]
    data = sys.argv[sys.argv.index('--data') + 1]
    aplicar = '--aplicar' in sys.argv
    slugs = temas_validos()
    obras = []
    for r in rels:
        if os.path.exists(r):
            obras += json.load(open(r, encoding='utf-8'))
    aprov, reprov = [], []
    for o in obras:
        if o.get('problemas') and not o.get('arquivo_md'):
            reprov.append((o['id'], o['problemas'])); continue
        erros, info = validar(o, slugs)
        if erros:
            reprov.append((o['id'], '; '.join(erros)))
        else:
            aprov.append((o, info))
    for o, info in aprov:
        print('APROVADA', o['id'], os.path.basename(info['path']), info['linhas'], sep='\t')
    for i, e in reprov:
        print('REPROVADA', i, e, sep='\t')
    if not aplicar:
        return
    man = os.path.join(RAIZ, 'revisoes', 'ONDA-6-MANIFESTO.tsv')
    rows = list(csv.DictReader(open(man, encoding='utf-8'), delimiter='\t')); cols = list(rows[0].keys())
    feito = {o['id']: os.path.relpath(info['path'], RAIZ) for o, info in aprov}
    for r in rows:
        alvo = r['id'] if r['id'] in feito else (r['anexo_de'] if r['anexo_de'] in feito else None)
        if alvo:
            r['transcricao'] = feito[alvo]
        elif r['transcricao'].startswith('em-andamento-'):
            r['transcricao'] = 'pendente'
    with open(man, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
    # INDICE
    ip = os.path.join(RAIZ, 'INDICE.md'); s = open(ip, encoding='utf-8').read()
    novas = ''.join(f"| `{os.path.basename(info['path'])}` | {o['titulo_curto']} | ~{info['linhas']} |\n" for o, info in sorted(aprov, key=lambda x: x[1]['path']))
    sec = re.search(r'## 10-protocolos-e-notas-tecnicas/ \((\d+) documentos?\)', s)
    total10 = int(sec.group(1)) + len(aprov)
    s = s.replace(sec.group(0), f'## 10-protocolos-e-notas-tecnicas/ ({total10} documentos)')
    bloco_ini = s.index('## 10-protocolos-e-notas-tecnicas/')
    fim_tab = s.index('\n\n---', bloco_ini)
    s = s[:fim_tab] + '\n' + novas.rstrip('\n') + s[fim_tab:]
    m = re.search(r'\*\*Total de arquivos:\*\* (\d+) \((\d+) documentos', s)
    s = s.replace(m.group(0), f'**Total de arquivos:** {int(m.group(1)) + len(aprov)} ({int(m.group(2)) + len(aprov)} documentos')
    s = re.sub(r'\*\*Última atualização:\*\* [^\n]*', f'**Última atualização:** {data} (Onda 6: {len(aprov)} protocolos e notas técnicas da SES-DF na pasta 10)', s, count=1)
    open(ip, 'w', encoding='utf-8').write(s)
    # README
    rp = os.path.join(RAIZ, 'README.md'); s = open(rp, encoding='utf-8').read()
    s = re.sub(r'(10-protocolos-e-notas-tecnicas/\s+Protocolos, manuais e notas técnicas da SES-DF — Onda 6 \()\d+( documentos?\))', lambda mm: f'{mm.group(1)}{total10} documentos)', s)
    open(rp, 'w', encoding='utf-8').write(s)
    # REVISAO-CONTROLE
    cp = os.path.join(RAIZ, 'REVISAO-CONTROLE.md'); s = open(cp, encoding='utf-8').read()
    lin = ''
    for o, info in sorted(aprov, key=lambda x: x[1]['path']):
        nb = os.path.splitext(os.path.basename(info['path']))[0]
        kb = round(int(o.get('pdf_bytes') or 0) / 1024)
        fim = o.get('vigencia_fim_declarada') or ''
        prox = fim if re.match(r'\d{4}-\d{2}-\d{2}', str(fim)) and str(fim) > data else f'{int(data[:4]) + 1}{data[4:]}'
        lin += f"| `{nb}` | 1.0 | {data} | v1.14 | `{nb}.pdf` · {kb} KB · `{(o.get('pdf_sha256') or '')[:16]}` | {data} (página da CPPAS e portaria de aprovação) | {prox} |\n"
    s = s.rstrip('\n') + '\n' + lin
    m = re.search(r'Uma linha por documento do acervo \((\d+) linhas', s)
    s = s.replace(m.group(0), f'Uma linha por documento do acervo ({int(m.group(1)) + len(aprov)} linhas')
    open(cp, 'w', encoding='utf-8').write(s)
    with open(os.path.join(RAIZ, '..', 'onda6-copiar.tsv'), 'w', encoding='utf-8') as f:
        for o, info in aprov:
            f.write(f"{o['id']}\t{os.path.splitext(os.path.basename(info['path']))[0]}\n")
    print(f'aplicado: {len(aprov)} aprovadas, {len(reprov)} reprovadas')


if __name__ == '__main__':
    main()
