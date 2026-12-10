#!/usr/bin/env python3
"""Consolida um lote da Onda 6: valida as transcrições novas e atualiza os arquivos compartilhados.

Uso:
    python3 ferramentas/onda6_consolidar.py <relatorio1.json> [<relatorio2.json> ...] --data AAAA-MM-DD [--aplicar]
    python3 ferramentas/onda6_consolidar.py --auditar [pasta ou arquivo.md ...]

Para cada obra dos relatórios dos agentes (lista de objetos com id, arquivo_md, titulo_curto,
temas, vigencia_fim_declarada, pdf_bytes, pdf_sha256, problemas, ajustes_extrator, decisoes,
erros, inconsistencias...):
  - confere se o .md existe, se o YAML abre e tem os campos obrigatórios e analíticos, se os
    temas existem em taxonomia-temas.yml, se as cinco seções estão presentes, se o arquivo
    tem até 1 MB (ou está dividido) e se as Observações citam o código R6 e o SHA-256;
  - (v1.66.0, decisão EXTRATOR-ONDA6-L2) reprova, no Conteúdo Integral Transcrito (do documento
    reintegrado, se dividido): linha que começa por marcador de lista escrito como caractere
    (•, ●, ▪, ■, ◦, ○, ❖, ➢, ✓, ►, U+F0B7 e afins; também repetido depois de "- ") ou por "o "
    (o "o" de segundo nível do Word, seguido de maiúscula ou não: um parágrafo que começa por
    "o " minúsculo é marcador ou parágrafo partido); os caracteres de ligadura Ɵ, Ʃ, İ, ﬁ, ﬂ
    (ferramentas/onda6_normalizar.py corrige os dois primeiros casos). Só AVISA (não reprova) o
    parágrafo sem pontuação final seguido, depois de uma linha em branco, de parágrafo que
    começa por minúscula: na auditoria da pasta 10 (04/12/2026) os candidatos que sobram depois
    de excluir alíneas ("a)", "b.", "a2."), listas, tabelas, títulos, citações, imagens,
    legendas ("Fonte:"), endereços e listas de siglas ainda incluem textos de fluxograma, fórmulas
    e campos de formulário, que não são defeito; quem transcreve confere cada aviso no PDF;
  - (v1.71.0, decisão UNICODE-ONDA6-L4) reprova texto fora das Observações que muda com a
    normalização Unicode NFC (acento gravado separado da letra, 'ça' seguido de til solto, ou 'ı'
    sem ponto seguido de acento): na tela parece certo, mas a busca por "infecção" ou "físico" não
    acha o trecho. `ferramentas/onda6_normalizar.py --aplicar` corrige;
  - (v1.66.0, decisão RASTRO-ONDA6-L3) reprova Observações que mencionem "relatório do grupo",
    "relatório do lote" ou "/tmp/" sem citar `revisoes/onda6-lotes/`: o método tem de ficar no
    acervo, não num arquivo que se perde; reprova também obra cujo `ajustes_extrator` aponte
    para uma cópia que não existe; avisa quando o relatório não traz `decisoes`, `erros` e
    `inconsistencias`;
  - sem --aplicar, só mostra o resultado;
  - com --aplicar, antes de tudo guarda o rastro do lote em `revisoes/onda6-lotes/<data>/`:
    copia cada relatório recebido (aprovado ou não) como `relatorio-<grupo>.json`; para cada
    ajuste listado em `ajustes_extrator` ({descricao, arquivo_copia, base}) copia a cópia
    ajustada do extrator para `extratores/<grupo>/` e grava ao lado o diff unificado contra o
    arquivo `base` do repositório (`<nome>.diff`); e escreve `AJUSTES.md` com a lista dos
    ajustes, as obras que usaram cada um e o caminho do diff. Convenção em
    `revisoes/onda6-lotes/README.md`;
  - depois, para as obras aprovadas: acrescenta as linhas no INDICE.md (seção 10 e
    totais), no REVISAO-CONTROLE.md (seção 10 e total), no README.md (contagem da pasta 10)
    e marca o manifesto (coluna transcricao, também nos anexos); obras reprovadas ou não
    entregues voltam a "pendente". Imprime a lista "id<TAB>nome-base" das aprovadas, usada
    para copiar os PDFs para a 00-entrada.

--auditar roda as checagens do Conteúdo e das Observações (sem as do relatório) sobre todos os
.md da pasta 10-protocolos-e-notas-tecnicas/ (ou sobre as pastas e arquivos indicados), com o
número da linha de cada ocorrência; sai com código 1 se houver erro.
"""
import csv, difflib, json, os, re, shutil, sys, unicodedata
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reintegrar as R

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMPOS = ['id_documento', 'titulo', 'tipo_documental', 'instituicao_origem', 'autor', 'data_criacao',
          'data_publicacao', 'idioma', 'status_documental', 'arquivo_original', 'fonte_externa',
          'data_transcricao', 'versao_transcricao', 'temas', 'esfera', 'especie', 'natureza', 'vigencia',
          'relacoes', 'publicacao_oficial', 'acesso']
SECOES = ['# Ficha Técnica Documental', '# Observações da Conversão', '# Conteúdo Integral Transcrito',
          '# Controle de Integridade']
LOTES = os.path.join('revisoes', 'onda6-lotes')

# --- checagens do Conteúdo Integral Transcrito (v1.66.0, EXTRATOR-ONDA6-L2) ---
LIGADURAS = 'ƟƩİﬁﬂ'
MARCADOR = re.compile('^\\s*(([-*+]\\s+)?[•●▪■◦○❖➢✓►\uf0b7\uf0a7\uf0d8\uf0fc\uf076\uf0d7\uf0a8]|o\\s+\\S)')
# parágrafo partido: o que não conta como parágrafo comum
NAO_PARAGRAFO_A = re.compile(r'^(#|\||>|!\[|<|_Texto|\$|```)')
NAO_PARAGRAFO_B = re.compile(r'^(#|\||>|!\[|<|_Texto|\s*[-*+] |\s*\d+[.)]\s|\$|```|\*|\[|Fonte:|Legenda:|Notas?:)')
ALINEA = re.compile(r'^\(?([a-z]{1,2}\d{0,2}|[ivxl]{1,5}|\d{1,3})[\).]')
SIGLA = re.compile(r'^[^\s:]{1,12}\s?[-–:]\s')
RASTRO_VAGO = re.compile(r'relat[óo]rio d[oe] (grupo|lote)|/tmp/', re.I)


def corpo(txt):
    """Conteúdo Integral Transcrito e o número da linha em que começa (texto já reintegrado)."""
    if '# Conteúdo Integral Transcrito' not in txt:
        return '', 0
    a = txt.index('# Conteúdo Integral Transcrito')
    b = txt.find('\n# Controle de Integridade', a)
    return txt[a:len(txt) if b < 0 else b], txt[:a].count('\n')


def observacoes(txt):
    return txt.split('# Observações da Conversão', 1)[-1].split('# Conteúdo Integral Transcrito', 1)[0]


def _resumo(rotulo, linhas):
    mostra = ', '.join(str(n) for n in linhas[:5]) + (' …' if len(linhas) > 5 else '')
    return f'{rotulo}: {len(linhas)} (linhas {mostra})'


def _cpf_valido(d):
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for k in (9, 10):
        r = (sum(int(d[i]) * (k + 1 - i) for i in range(k)) * 10) % 11 % 10
        if r != int(d[k]):
            return False
    return True


def _cns_valido(d):
    return len(d) == 15 and d[0] in '12789' and sum(int(c) * (15 - i) for i, c in enumerate(d)) % 11 == 0


CPF_RE = re.compile(r'(?<![\d.])(\d{3})\.?(\d{3})\.?(\d{3})-?(\d{2})(?!\d)')
CNS_RE = re.compile(r'(?<!\d)(\d{3}\s?\d{4}\s?\d{4}\s?\d{4})(?!\d)')


def checar_dados_pessoais(txt):
    """Aviso de CPF ou CNS com dígito verificador válido no Conteúdo (LGPD, decisão de 10/12/2026).
    Número de registro na ANVISA pode passar no teste do CPF: confira e, se for dado pessoal, troque por [número omitido]."""
    c, off = corpo(txt)
    linhas = []
    for i, l in enumerate(c.split('\n')):
        if any(_cpf_valido(''.join(m.groups())) for m in CPF_RE.finditer(l)) or \
           any(_cns_valido(re.sub(r'\s', '', m.group(1))) for m in CNS_RE.finditer(l)):
            linhas.append(off + i + 1)
    return [_resumo('possível CPF ou CNS (dígito verificador válido); dado pessoal não entra no acervo (LGPD)', linhas)] if linhas else []


def checar_corpo(txt):
    """Erros e avisos do Conteúdo: marcadores como texto, ligaduras, parágrafos partidos."""
    c, off = corpo(txt)
    ls = c.split('\n')
    marc, lig, part = [], [], []
    for i, l in enumerate(ls):
        if MARCADOR.match(l):
            marc.append(off + i + 1)
        if any(ch in l for ch in LIGADURAS):
            lig.append(off + i + 1)
    # parágrafos separados por exatamente uma linha em branco
    for i in range(len(ls) - 2):
        a, vazio, b = ls[i], ls[i + 1], ls[i + 2]
        if not a.strip() or vazio.strip() or not b.strip():
            continue
        if NAO_PARAGRAFO_A.match(a) or NAO_PARAGRAFO_B.match(b) or ALINEA.match(b) or MARCADOR.match(b):
            continue
        if re.search(r'[.:;!?…)\]"”»*_]\s*$', a) or not re.match(r'[a-zà-ú]', b):
            continue
        if re.match(r'(https?:|www\.|ou$|e$|x ?\d)', b) or (SIGLA.match(a) and SIGLA.match(b)):
            continue
        part.append(off + i + 1)
    erros, avisos = [], []
    if marc:
        erros.append(_resumo('marcador de lista como texto (•, ●, ▪, ◦, "o"…) em vez de "- " / "  - "', marc))
    if lig:
        erros.append(_resumo('ligadura sem caractere (Ɵ, Ʃ, İ, ﬁ, ﬂ)', lig))
    if part:
        avisos.append(_resumo('possível parágrafo partido (sem pontuação final, seguinte em minúscula)', part))
    avisos += checar_dados_pessoais(txt)
    return erros, avisos


def checar_nfc(txt):
    """Acento gravado separado da letra (NFD) ou 'ı' + acento, fora das Observações (UNICODE-ONDA6-L4)."""
    ls = txt.split('\n')
    obs = [n for n, l in enumerate(ls) if l.startswith('# Observações da Conversão')]
    cont = [n for n, l in enumerate(ls) if l.startswith('# Conteúdo Integral Transcrito')]
    pula = range(obs[0], cont[0]) if obs and cont and obs[0] < cont[0] else range(0)
    linhas = [n + 1 for n, l in enumerate(ls) if n not in pula
              and (unicodedata.normalize('NFC', l) != l or re.search('\u0131[\u0300-\u036f]', l))]
    if not linhas:
        return []
    return [_resumo('acento separado da letra (Unicode NFD) ou "ı" + acento; corrija com ferramentas/onda6_normalizar.py --aplicar', linhas)]


def checar_rastro(txt):
    """Observações que mandam o leitor a um relatório que não está no acervo."""
    obs = observacoes(txt)
    if RASTRO_VAGO.search(obs) and LOTES.replace(os.sep, '/') not in obs:
        return ['Observações citam "relatório do grupo/lote" ou "/tmp/" sem citar `revisoes/onda6-lotes/<data>/`']
    return []


def texto_integral(p):
    """Texto do documento; se dividido em partes, o original reintegrado (SHA-256 conferido)."""
    txt = open(p, encoding='utf-8', newline='').read()
    return R.reintegrar(p) if R.eh_dividido(txt) else txt


def checar_ajustes(o):
    erros = []
    for aj in o.get('ajustes_extrator') or []:
        cp = aj.get('arquivo_copia') or ''
        if not cp or not os.path.isfile(cp):
            erros.append(f'ajustes_extrator: cópia do extrator não encontrada ({cp or "sem caminho"})')
        if not aj.get('descricao'):
            erros.append(f'ajustes_extrator: ajuste sem descrição ({cp})')
        if aj.get('base') and not os.path.isfile(os.path.join(RAIZ, aj['base'])):
            erros.append(f'ajustes_extrator: base {aj["base"]} não existe no repositório')
    return erros


def temas_validos():
    """Tema -> conjunto dos slugs dos seus subtemas (taxonomia v2.0 em diante); só o nível de tema vale no campo `temas`."""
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
    try:
        integral = texto_integral(p)
    except Exception as e:
        return [f'reintegração falhou: {e}'], None
    e_corpo, avisos = checar_corpo(integral)
    erros += e_corpo + checar_nfc(integral) + checar_rastro(txt) + checar_ajustes(o)
    for campo in ('decisoes', 'erros', 'inconsistencias'):
        if campo not in o:
            avisos.append(f'relatório sem o campo "{campo}" (use [] se não houve nenhum)')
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
    return erros, {'fm': fm, 'linhas': linhas, 'path': p, 'avisos': avisos}


def grupo_de(rel):
    nome = os.path.splitext(os.path.basename(rel))[0]
    return re.sub(r'^relatorio-', '', nome) or nome


def guardar_rastro(rels, obras, data):
    """Copia relatórios e cópias ajustadas dos extratores para revisoes/onda6-lotes/<data>/ (RASTRO-ONDA6-L3)."""
    dest = os.path.join(RAIZ, LOTES, data)
    os.makedirs(dest, exist_ok=True)
    for r in rels:
        if os.path.exists(r):
            shutil.copyfile(r, os.path.join(dest, f'relatorio-{grupo_de(r)}.json'))
    ajustes = {}  # (grupo, cópia) -> {descricao, base, obras}
    for o in obras:
        for aj in o.get('ajustes_extrator') or []:
            k = (o['_grupo'], aj.get('arquivo_copia') or '')
            e = ajustes.setdefault(k, {'descricao': aj.get('descricao') or '', 'base': aj.get('base') or '', 'obras': []})
            e['obras'].append(o['id'])
    linhas = [f'# Ajustes de extrator do lote de {data}', '',
              'Gerado por `ferramentas/onda6_consolidar.py --aplicar` (decisão RASTRO-ONDA6-L3). Cada ajuste: a cópia',
              'usada pelo agente, guardada em `extratores/<grupo>/`, e o diff contra o arquivo do repositório.', '']
    if not ajustes:
        linhas.append('Nenhum relatório deste lote declarou ajuste de extrator (`ajustes_extrator` vazio ou ausente).')
    for (grupo, cp), e in sorted(ajustes.items()):
        gdir = os.path.join(dest, 'extratores', grupo)
        os.makedirs(gdir, exist_ok=True)
        nome = os.path.basename(cp) or 'sem-nome.py'
        rel_copia = rel_diff = '(cópia não encontrada)'
        if cp and os.path.isfile(cp):
            shutil.copyfile(cp, os.path.join(gdir, nome))
            rel_copia = f'extratores/{grupo}/{nome}'
            base = os.path.join(RAIZ, e['base']) if e['base'] else ''
            if base and os.path.isfile(base):
                a = open(base, encoding='utf-8').read().splitlines(keepends=True)
                b = open(cp, encoding='utf-8').read().splitlines(keepends=True)
                d = ''.join(difflib.unified_diff(a, b, fromfile=e['base'], tofile=f'{grupo}/{nome}'))
                open(os.path.join(gdir, nome + '.diff'), 'w', encoding='utf-8').write(d or '(sem diferença)\n')
                rel_diff = f'extratores/{grupo}/{nome}.diff'
            else:
                rel_diff = '(base não informada ou inexistente: sem diff)'
        linhas += [f'## {grupo} — `{nome}`', '', f'- Ajuste: {e["descricao"]}', f'- Base: `{e["base"] or "—"}`',
                   f'- Cópia: `{rel_copia}`', f'- Diff: `{rel_diff}`', f'- Obras: {", ".join(sorted(set(e["obras"])))}', '']
    open(os.path.join(dest, 'AJUSTES.md'), 'w', encoding='utf-8').write('\n'.join(linhas).rstrip('\n') + '\n')
    print(f'rastro guardado em {os.path.relpath(dest, RAIZ)}: {len(rels)} relatório(s), {len(ajustes)} ajuste(s) de extrator')


def auditar(alvos):
    """Checagens do Conteúdo e do rastro sobre .md já publicados (sem relatório)."""
    if not alvos:
        alvos = [os.path.join(RAIZ, '10-protocolos-e-notas-tecnicas')]
    arqs = []
    for a in alvos:
        if os.path.isdir(a):
            arqs += sorted(os.path.join(a, f) for f in os.listdir(a) if f.endswith('.md'))
        else:
            arqs.append(a)
    n_err = n_av = 0
    for p in arqs:
        if '--PARTE-' in os.path.basename(p):
            continue  # a parte é checada dentro do documento reintegrado
        txt = open(p, encoding='utf-8', newline='').read()
        try:
            integral = texto_integral(p)
        except Exception as e:
            print('ERRO', os.path.basename(p), f'reintegração falhou: {e}', sep='\t'); n_err += 1; continue
        erros, avisos = checar_corpo(integral)
        erros += checar_nfc(integral) + checar_rastro(txt)
        for e in erros:
            print('ERRO', os.path.basename(p), e, sep='\t')
        for e in avisos:
            print('AVISO', os.path.basename(p), e, sep='\t')
        n_err += bool(erros); n_av += bool(avisos)
    print(f'auditados: {len(arqs)} arquivo(s); com erro: {n_err}; com aviso: {n_av}')
    return 1 if n_err else 0


def main():
    if '--auditar' in sys.argv:
        sys.exit(auditar([a for a in sys.argv[1:] if a != '--auditar']))
    rels = [a for a in sys.argv[1:] if a.endswith('.json')]
    data = sys.argv[sys.argv.index('--data') + 1]
    aplicar = '--aplicar' in sys.argv
    slugs = temas_validos()
    obras = []
    for r in rels:
        if os.path.exists(r):
            for o in json.load(open(r, encoding='utf-8')):
                o['_grupo'] = grupo_de(r)
                obras.append(o)
    aprov, reprov = [], []
    for o in obras:
        if o.get('problemas') and not o.get('arquivo_md'):
            reprov.append((o['id'], o['problemas'])); continue
        erros, info = validar(o, slugs)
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
    guardar_rastro(rels, obras, data)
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
