# Rotina do grupo 3, lote noturno de 2026-12-09 da Onda 6 (cópia de /home/claude/onda6/g3/montar.py): montagem das cinco seções do .md (importada como 'montar').
# Não altera ferramentas/onda6_sei.py; roda depois dele. Os scripts por obra (R6-NNNN.py) ficam em revisoes/onda6-lotes/2026-12-09/extratores/grupo3/obras/ se a coordenadora os guardar.
#!/usr/bin/env python3
"""Monta o .md final (5 seções) de uma obra do grupo 3 a partir de um dicionário de metadados e do corpo revisto."""
import json, os, re, sys, unicodedata
import yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ferr

REPO = '/home/claude/doc-governanca-ses-df'
PDFS = '/mnt/user-data/uploads/00-entrada/onda-6-ses-df'
DATA = '2026-12-09'


def milhar(n):
    return format(n, ',').replace(',', '.')


def q(s):
    return json.dumps(s, ensure_ascii=False)


def montar(m, corpo, removidos=(), explic=None, menos_pdf=(), menos_md=(), trocas=None, gravar=True):
    pdf = os.path.join(PDFS, m['r6'] + '.pdf')
    corpo = unicodedata.normalize('NFC', corpo).replace('​', '')
    n, k, falta, sobra = ferr.conferir(pdf, corpo, removidos, menos_pdf, menos_md, trocas)
    nf, ns = sum(falta.values()), sum(sobra.values())
    if nf == 0 and ns == 0:
        conf = (f"- **Conferência palavra a palavra:** {milhar(n)} palavras no PDF{m.get('conf_extra_pdf', '')} e "
                f"{milhar(k)} na transcrição{m.get('conf_extra_md', '')}; nenhuma faltando e nenhuma sobrando.")
    else:
        conf = (f"- **Conferência palavra a palavra:** {milhar(n)} palavras no PDF{m.get('conf_extra_pdf', '')} e "
                f"{milhar(k)} na transcrição{m.get('conf_extra_md', '')}; {nf} faltando e {ns} sobrando: {explic}")
    v = m['vigencia']
    rel = m.get('relacoes', [])
    y = ['---',
         f"id_documento: {q(m['id'])}",
         f"titulo: {q(m['titulo'])}",
         'tipo_documental: "Nota Técnica"',
         f"instituicao_origem: {q(m['instituicao'])}",
         f"autor: {q(m['autor'])}",
         f"data_criacao: {q(m['data_criacao'])}",
         f"data_publicacao: {q(m['data_publicacao'])}",
         'idioma: "Português (Brasil)"',
         f"status_documental: {q(m['status'])}",
         f"arquivo_original: {q(m['id'] + '.pdf')}",
         f"fonte_externa: {q(m['url'])}",
         f"data_transcricao: \"{DATA}\"",
         'versao_transcricao: "1.0"',
         f"temas: [{', '.join(m['temas'])}]"]
    if m.get('subtemas'):
        y.append(f"subtemas: [{', '.join(m['subtemas'])}]")
    y += ['esfera: distrital', 'orgao_emissor: sesdf-unidade', f"unidade_emissora: {q(m['unidade'])}",
          'especie: nota-tecnica', 'natureza: assistencial', 'vigencia:',
          f"  situacao: {v['situacao']}", f"  inicio: {v['inicio']}", '  fim: null', f"  verificada_em: {DATA}",
          f"  fonte_verificacao: {q(v['fonte'])}"]
    if rel:
        y.append('relacoes:')
        for r in rel:
            y.append(f"  - tipo: {r['tipo']}")
            y.append(f"    referencia: {q(r['referencia'])}")
            y.append(f"    alvo: {r['alvo'] if r['alvo'] else 'null'}")
    else:
        y.append('relacoes: []')
    y += ['publicacao_oficial:', '  publicado: false', '  veiculo: publicacao-institucional', 'acesso: publico', '---']
    ficha = ['# Ficha Técnica Documental', '', '| Campo | Valor |', '|---|---|',
             f"| Título do Documento | {m['titulo']} |",
             '| Tipo Documental | Nota Técnica |',
             f"| Instituição de Origem | {m['instituicao']} |",
             f"| Autor(es) | {m.get('autor_ficha', m['autor'])} |",
             f"| Data de Criação | {m['data_criacao']} (data do documento) |",
             f"| Data de Publicação | {m['pub_ficha']} |",
             f"| Data de Transcrição | {DATA} |",
             '| Idioma | Português (Brasil) |',
             f"| Número de Páginas | {m['paginas']} |",
             f"| Nome do Arquivo Original | {m['id']}.pdf |",
             f"| Link Externo de Acesso | {m['url']} |",
             '| Versão da Transcrição | 1.0 |']
    obs = ['# Observações da Conversão', '']
    rot = ('- **Rotinas do grupo 3:** as correções feitas depois do extrator usaram rotinas próprias, guardadas em '
           '`revisoes/onda6-lotes/2026-12-09/extratores/grupo3/`, sem mudar o extrator do repositório: `onda6_tabelas_g3.py` '
           '(tabelas sem grade montadas pelas posições das palavras; células de tabelas com grade lidas pelas palavras e pelos '
           'marcadores desenhados; conferência palavra a palavra do .md final contra o PDF, com a normalização do extrator)')
    if m.get('wk'):
        rot += (', `onda6_wk_g3.py` (trocas de ligadura do wkhtmltopdf aplicadas aos dois lados da conferência; junção dos '
                'parágrafos partidos pela margem esquerda da linha no PDF; separação dos CIDs; títulos numerados)')
    rot += ' e `onda6_montar_g3.py` (montagem das cinco seções e validação do YAML).'
    obs += m['obs'] + [rot, conf]
    ctrl = ['# Controle de Integridade', '', '## Resultado da Conversão', '',
            f"- Total de páginas identificadas: {m['paginas']}", f"- Total de páginas processadas: {m['paginas']}",
            '- OCR utilizado: Não', '- Falhas de leitura: Não', '- Conteúdo parcialmente recuperado: Não', '',
            '## Status da Conversão', '', f"**{m.get('status_conv', 'Conversão Completa')}**", '']
    txt = '\n'.join(y) + '\n\n' + '\n'.join(ficha) + '\n\n---\n\n' + '\n'.join(obs) + '\n\n---\n\n# Conteúdo Integral Transcrito\n\n' + corpo.strip() + '\n\n---\n\n' + '\n'.join(ctrl)
    txt = unicodedata.normalize('NFC', txt)
    yaml.safe_load(txt.split('---\n', 2)[1])
    dest = os.path.join(REPO, '10-protocolos-e-notas-tecnicas', m['id'] + '.md')
    print(f"{m['r6']} pdf={n} md={k} faltando={nf} sobrando={ns}")
    if falta: print('  faltando:', dict(falta.most_common(30)))
    if sobra: print('  sobrando:', dict(sobra.most_common(30)))
    if gravar:
        open(dest, 'w', encoding='utf-8').write(txt)
        print('  gravado', dest, len(txt.encode()), 'bytes', txt.count('\n'), 'linhas')
    return {'n': n, 'k': k, 'falta': nf, 'sobra': ns, 'linhas': txt.count('\n'), 'dest': dest}
