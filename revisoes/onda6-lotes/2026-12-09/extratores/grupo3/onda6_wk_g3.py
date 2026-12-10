# Rotina do grupo 3, lote noturno de 2026-12-09 da Onda 6 (cópia de /home/claude/onda6/g3/comum.py): rotinas comuns das obras do grupo 3, inclusive junção wkhtmltopdf pela margem e trocas de ligadura (importada como 'comum').
# Não altera ferramentas/onda6_sei.py; roda depois dele. Os scripts por obra (R6-NNNN.py) ficam em revisoes/onda6-lotes/2026-12-09/extratores/grupo3/obras/ se a coordenadora os guardar.
import re, sys, os
sys.path.insert(0, '/home/claude/onda6/g3')
from ferr import tabela, md_tabela
from montar import montar, milhar
PDFS = '/mnt/user-data/uploads/00-entrada/onda-6-ses-df'

def ler(r6):
    c = open(f'/home/claude/onda6/g3/{r6}-corpo.md', encoding='utf-8').read().replace('​', '')
    rem = [l for l in open(f'/home/claude/onda6/g3/{r6}-corpo.md.removidos', encoding='utf-8').read().split('\n') if l]
    return c, rem

def titulos(c, h3=(), h4=(), h5=()):
    ps = c.split('\n\n')
    out = []
    for p in ps:
        s = p.strip()
        if s in h3: p = '### ' + s
        elif s in h4: p = '#### ' + s
        elif s in h5: p = '##### ' + s
        out.append(p)
    falt = [x for x in list(h3) + list(h4) + list(h5) if x not in [o.strip() for o in ps]]
    if falt: print('TITULOS NAO ACHADOS:', falt)
    return '\n\n'.join(out)

def trocar_trecho(c, ini, fim, novo, incl_fim=False):
    """troca do parágrafo que começa por ini até antes do parágrafo que começa por fim"""
    a = c.index('\n\n' + ini) + 2 if not c.startswith(ini) else 0
    b = c.index('\n\n' + fim, a) + 2
    if incl_fim:
        b = c.index('\n\n', b) + 2 if '\n\n' in c[b:] else len(c)
    return c[:a] + novo.strip() + '\n\n' + c[b:]

def sub1(c, a, b):
    assert c.count(a) == 1, (c.count(a), a)
    return c.replace(a, b)

import json
GRUPO = json.load(open('/home/claude/onda6/grupo3.json'))['obras']
OB = {o['id']: o for o in GRUPO}

def obs_fonte(r6, secao, sei, processo, impresso, extra=''):
    o = OB[r6]
    return (f"- **Fonte:** PDF publicado no site da SES-DF (página Notas Técnicas, seção \"{secao}\"), baixado em 01/12/2026 pelo computador do Victor "
            f"para a pasta `00-entrada/onda-6-ses-df/` como `{r6}.pdf` (item {r6} do `revisoes/ONDA-6-MANIFESTO.tsv`), com "
            f"{milhar(int(o['bytes']))} bytes e SHA-256 `{o['sha256']}`. O arquivo é o documento SEI nº {sei} (processo {processo}) {impresso}; "
            f"não é publicação no DODF.{extra}")

METODO_SEI = ('- **Método:** `ferramentas/onda6_sei.py` (extrator da família "documento do SEI impresso pelo navegador", §WEB da skill): '
              'linhas visuais pela altura, parágrafo pelo espaço entre linhas, hífen no fim da linha mantido, marcadores de lista desenhados '
              'convertidos em "- ", ligaduras da fonte do SEI desfeitas, sem marcadores de página. Não houve cópia ajustada do extrator.')

def obs_sei(despachos, nass):
    return (f"- **Conteúdo do SEI mantido:** cabeçalho institucional, número e data da nota, elaboradores, blocos de assinatura e despachos ({despachos}), "
            f"as {nass} assinaturas eletrônicas, o texto de conferência de autenticidade, o rodapé institucional e o número do processo fazem parte do documento do SEI e foram transcritos como estão.")

GESSF_H3 = ['ASSUNTO:', 'DO OBJETIVO:', 'DA JUSTIFICATIVA:', 'CONTEÚDO:', 'CONSIDERAÇÕES FINAIS:', 'DA VIGÊNCIA DA NOTA TÉCNICA:']

ASS6_2022 = ('seis assinaturas eletrônicas: Gerente de Serviços de Saúde Funcional, Diretor(a) de Atenção Secundária e Integração de Serviços substituto(a), '
             'Coordenador(a) de Atenção Secundária e Integração de Serviços, Subsecretário(a) de Atenção Integral à Saúde, Secretário(a) Adjunto(a) de '
             'Assistência à Saúde e Coordenador(a) de Atenção Primária à Saúde substituto(a)')
AUTOR_GESSF = ('Gerência de Serviços de Saúde Funcional (GESSF) da SES-DF; elaboradores nomeados no documento; assinada também pela DASIS, '
               'pela COASIS, pela COAPS, pela SAIS e pela Secretaria Adjunta de Assistência à Saúde')
INST_GESSF = 'Secretaria de Estado de Saúde do Distrito Federal — SES-DF (Gerência de Serviços de Saúde Funcional — GESSF/DASIS/COASIS/SAIS)'
DESP_2022 = '"De acordo.", "De acordo, e encaminha-se para o Gabinete do SAA/SES para autorização da implementação da Nota Técnica.", "Autorizo, e que proceda ampla divulgação a Nota Técnica."'

def obs_titulos(h3, h4):
    return ('- **Títulos (D11):** as partes em negrito e caixa alta (' + ', '.join(f'"{x}"' for x in h3) + ') com `###`; os subtítulos em negrito ('
            + ', '.join(f'"{x}"' for x in h4) + ') com `####`.')

ZWSP = '- **Outras correções manuais:** retirado o espaço de largura zero (U+200B) gravado depois de "DO OBJETIVO" (invisível; impedia a busca pelo título); '

def dasis2018(c):
    """Correções do modelo das notas DASIS de 2018 (critérios de encaminhamento em pediatria)."""
    log = []
    c2 = re.sub(r'^(Brasília-DF, [^\n]+?) (Nota Técnica SEI-GDF n\.º [^\n]+)$', r'\2\n\n\1', c, flags=re.M)
    if c2 != c: log.append('número e data reordenados')
    c = c2
    # Assunto partido
    m = re.search(r'^(Assunto: [^\n]+)\n\n(?!DO OBJETIVO)([^\n]+)\n\nDO OBJETIVO', c, flags=re.M)
    if m:
        c = c.replace(m.group(0), m.group(1) + ' ' + m.group(2) + '\n\nDO OBJETIVO'); log.append('assunto unido')
    # motivo colado ao "Condições clínicas"
    c2 = re.sub(r'^(\d+\. [^\n]{2,80}?) (Condições cl[ií]nicas que indicam)', r'\1\n\n\2', c, flags=re.M)
    if c2 != c: log.append('motivo separado de "Condições clínicas"')
    c = c2
    ps = c.split('\n\n')
    dentro = False
    out = []
    for p in ps:
        s = re.sub(r'^#+ ', '', p.strip())
        if s in ('DO OBJETIVO', 'DOS MOTIVOS DE ENCAMINHAMENTO', 'DA CONCLUSÃO', 'DOS MOTIVOS DO ENCAMINHAMENTO'):
            dentro = s.startswith('DOS MOTIVOS')
            out.append('### ' + s); continue
        if dentro and re.match(r'^\d+\. \S', s) and len(s) < 90 and not re.search(r'[.;:]$', s):
            out.append('#### ' + s); continue
        out.append(p)
    return '\n\n'.join(out), log

INST_DASIS = ('Secretaria de Estado de Saúde do Distrito Federal — SES-DF (Subsecretaria de Atenção Integral à Saúde — SAIS; Coordenação de Atenção '
              'Secundária e Integração de Serviços — COASIS; Diretoria de Atenção Secundária e Integração de Serviços — DASIS)')
AUTOR_DASIS = ('Diretoria de Atenção Secundária e Integração de Serviços (DASIS) e Coordenação de Atenção Secundária e Integração de Serviços (COASIS) '
               'da SES-DF; elaboradores nomeados no documento')

def dasis_meta(r6, id_, num, assunto, sei, nass, ass_desc, secao, obs_extra, fidel, data_ass='16/10/2018 a 24/10/2018', paginas=None, temas=None):
    o = OB[r6]
    pag = paginas or o['paginas']
    m = dict(r6=r6, id=id_,
      titulo=f'Nota Técnica SEI-GDF n.º {num}/2018 - SES/SAIS/COASIS/DASIS — {assunto}',
      instituicao=INST_DASIS, autor=AUTOR_DASIS,
      autor_ficha=AUTOR_DASIS + f'; {nass} assinaturas eletrônicas ({ass_desc})',
      data_criacao='2018-10-16', data_publicacao='2018-10-24', paginas=pag, url=o['url'], unidade='SES/SAIS/COASIS/DASIS',
      pub_ficha=f'2018-10-24 (última assinatura eletrônica; assinaturas de {data_ass}); publicada no site da SES-DF, sem publicação no DODF',
      temas=temas or ['regulacao-do-acesso', 'saude-da-crianca-e-do-adolescente', 'atencao-ambulatorial-especializada'],
      subtemas=['acesso-ambulatorial-eletivo'],
      status=f'Vigente — sem prazo de validade declarado; assinaturas de {data_ass}; publicada no site da SES-DF, página Notas Técnicas (seção {secao}), consultada em 01/12/2026',
      vigencia=dict(situacao='vigente', inicio='2018-10-24', fonte='Texto da própria nota (sem prazo de validade) e página Notas Técnicas do site da SES-DF'),
      obs=[obs_fonte(r6, secao, sei, '00060-00479866/2018-63', 'aberto no SEI-GDF e impresso pelo Chrome em 25/10/2018 (metadados `Chrome/64` e `Skia/PDF m64`)'),
           METODO_SEI,
           f'- **Saiu do corpo:** cabeçalho e rodapé de impressão do navegador em cada página — data "25/10/2018", título "SEI/GDF - {sei} - Nota Técnica" e endereço de impressão do SEI seguido de "N/{pag}" —, {3*pag} linhas.',
           obs_sei('"De acordo.", "De acordo. Encaminhe-se ao Gabinete da SAA/SES/DF para autorização da implementação da proposta acima.", "Autorizo. Divulgue-se."', nass)]
          + obs_extra + [f'- **Fidelidade:** grafias do original mantidas, como {fidel}.'])
    return m

ASS6_2023 = ('seis assinaturas eletrônicas: Gerente de Serviços de Saúde Funcional, Diretor(a) de Atenção Secundária e Integração de Serviços, '
             'Coordenador(a) de Atenção Secundária e Integração de Serviços, Secretário(a) Adjunto(a) de Assistência à Saúde, Subsecretário(a) de '
             'Atenção Integral à Saúde e Coordenador(a) de Atenção Primária à Saúde')
DESP_2023 = '"De acordo,", "De acordo, e encaminha-se para o Gabinete do SAA/SES para autorização da implementação da Nota Técnica.", "Autorizo, e que proceda ampla divulgação a Nota Técnica."'

def tabela_grade(pdf, pno, idx=0):
    import pymupdf
    from ferr import grade
    d = pymupdf.open(pdf); p = d[pno]
    t = p.find_tables().tables[idx]
    return grade(p, t)

def titulos_num(c, h3=(), h4=()):
    """Títulos que começam pelo texto dado (prefixo), com ou sem ### do extrator."""
    ps = c.split('\n\n'); out = []
    achados = set()
    for p in ps:
        s = re.sub(r'^#+ ', '', p.strip())
        hit = None
        for x in h3:
            if s == x: hit = '### '; achados.add(x)
        for x in h4:
            if s == x: hit = '#### '; achados.add(x)
        out.append(hit + s if hit else p)
    falt = [x for x in list(h3) + list(h4) if x not in achados]
    if falt: print('TITULOS NAO ACHADOS:', falt)
    return '\n\n'.join(out)

TERM = re.compile(r'[.;:!?]$')
def eh_titulo(p):
    return bool(re.match(r'^#+ ', p)) or bool(re.match(r'^\d+(\.\d+)*\.\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9 ,\-–/()]+$', p))
def juntar_wk(c, ini, fim, log=None):
    """wkhtmltopdf: junta os parágrafos partidos (primeira linha recuada separada do resto, quebra de página,
    lista quebrada) entre os parágrafos que começam por ini e fim."""
    a = c.index(ini); b = c.index(fim, a)
    ps = c[a:b].split('\n\n')
    out = []
    n = 0
    for p in ps:
        s = p.strip()
        if not s:
            continue
        if out:
            prev = out[-1]
            novo_bloco = eh_titulo(s) or s.startswith(('- ', '|', '#', '**', '> [', '![', '_Texto')) or re.match(r'^\d+\.\s', s)
            prev_bloco = eh_titulo(prev) or prev.startswith(('|', '#', '**', '> [', '![', '_Texto'))
            cont = (not prev_bloco and not novo_bloco and (not TERM.search(prev) or re.match(r'^[a-zà-ú0-9(]', s)))
            if cont:
                sep = '' if prev.endswith('-') and not prev.endswith(' -') else ' '
                out[-1] = prev + sep + s; n += 1
                if log is not None: log.append((prev[-30:], s[:30]))
                continue
        out.append(s)
    print('juntados:', n)
    return c[:a] + '\n\n'.join(out) + '\n\n' + c[b:]

WK54 = [('>', 'ti'), ('^', 'tí'), ('esquelé ca', 'esquelética'), ('exame Bsico', 'exame físico')]

def marcar_titulos_num(c, ini, fim):
    a = c.index(ini); b = c.index(fim, a)
    ps = c[a:b].split('\n\n'); out = []; tit = []
    for p in ps:
        s = p.strip()
        m_ = re.match(r'^(\d+(?:\.\d+)*)\.\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9 ,\-–/():]+$', s)
        if m_ and not s.startswith('#'):
            lvl = m_.group(1).count('.')
            p = ('### ' if lvl == 0 else '#### ') + s; tit.append(s)
        out.append(p)
    return c[:a] + '\n\n'.join(out) + '\n\n' + c[b:], tit

def mapa_x0(pdf, trocas):
    """Prefixo normalizado de cada linha do PDF -> lista de x0 (margem esquerda da linha)."""
    import pymupdf
    from ferr import linhas
    d = pymupdf.open(pdf)
    mp = {}
    for p in d:
        for l in linhas(p.get_text('words')):
            from ferr import LIG, nfc
            t = nfc(l['t'].translate(LIG))
            for a, b in trocas: t = t.replace(a, b)
            k = re.sub(r'\W', '', t)[:22]
            mp.setdefault(k, []).append(l['w'][0][0])
    return mp

def juntar_wk_geo(c, ini, fim, pdf, trocas, margem=100, log=None):
    """wkhtmltopdf: une o parágrafo cuja primeira linha começa na margem esquerda (continuação do anterior:
    o extrator separa a primeira linha recuada de cada parágrafo do resto e parte na quebra de página)."""
    mp = mapa_x0(pdf, trocas)
    a = c.index(ini); b = c.index(fim, a)
    ps = [p.strip() for p in c[a:b].split('\n\n') if p.strip()]
    out = []; n = 0; amb = []
    for s in ps:
        if out:
            prev = out[-1]
            novo_bloco = eh_titulo(s) or s.startswith(('- ', '|', '#', '**', '> [', '![', '_Texto')) or re.match(r'^\d+(\.\d+)*\.\s', s)
            prev_bloco = eh_titulo(prev) or prev.startswith(('|', '#', '**', '> [', '![', '_Texto'))
            if not novo_bloco and not prev_bloco:
                k = re.sub(r'\W', '', s)[:22]
                xs = mp.get(k, [])
                if xs and all(x < margem for x in xs):
                    cont = True
                elif xs and all(x >= margem for x in xs):
                    cont = False
                else:
                    cont = (not TERM.search(prev) or re.match(r'^[a-zà-ú0-9(]', s)) is not None and True
                    amb.append((s[:40], xs))
                if cont:
                    sep = '' if prev.endswith('-') and not prev.endswith(' -') else ' '
                    out[-1] = prev + sep + s; n += 1
                    if log is not None: log.append((prev[-30:], s[:30]))
                    continue
        out.append(s)
    print('juntados:', n, 'ambíguos:', amb)
    return c[:a] + '\n\n'.join(out) + '\n\n' + c[b:]
