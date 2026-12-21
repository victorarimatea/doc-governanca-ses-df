import os, hashlib, re, json
S='/home/claude/onda6/s020'; E='/home/claude/entrada/onda-6-ses-df'; R='/home/claude/doc-governanca-ses-df'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def kb(p): return os.path.getsize(p)
def fmt(n): return f"{n:,}".replace(',','.')
HOJE='2026-12-21'
def q(s): return '"'+s.replace('\\','\\\\').replace('"','\\"')+'"'
def fonte_pdf(rid, url, extra=''):
    p=f'{E}/{rid}.pdf'
    return f"PDF baixado do site da SES-DF ({url}) pelo computador do Victor para a pasta `00-entrada/onda-6-ses-df/` como `{rid}.pdf` (item {rid} do `revisoes/ONDA-6-MANIFESTO.tsv`; {fmt(kb(p))} bytes, SHA-256 `{sha(p)}`){extra}"
def build(d):
    fm=['---',
    f"id_documento: {q(d['id'])}", f"titulo: {q(d['titulo'])}", f"tipo_documental: {q(d['tipo'])}",
    f"instituicao_origem: {q(d['inst'])}", f"autor: {q(d['autor'])}", f"data_criacao: {q(d['criacao'])}",
    f"data_publicacao: {q(d['publicacao'])}", 'idioma: "Português (Brasil)"', f"status_documental: {q(d['status'])}",
    f"arquivo_original: {q(d['arquivo'])}", f"fonte_externa: {q(d['url'])}", f"data_transcricao: {q(HOJE)}", 'versao_transcricao: "1.0"',
    f"temas: [{', '.join(d['temas'])}]", 'subtemas: []', f"esfera: distrital", f"orgao_emissor: {d['orgao']}",
    f"unidade_emissora: {q(d['unidade'])}", f"especie: {d['especie']}", f"natureza: {d['natureza']}",
    'vigencia:', f"  situacao: {d['vig'][0]}", f"  inicio: {d['vig'][1]}", f"  fim: {d['vig'][2]}", f"  verificada_em: {HOJE}", f"  fonte_verificacao: {q(d['vig'][3])}"]
    if d['rel']:
        fm.append('relacoes:')
        for r in d['rel']:
            s='  - {tipo: '+r[0]+', referencia: '+q(r[1])+', alvo: '+(q(r[2]) if r[2] else 'null')
            if len(r)>3: s+=', dispositivo: '+q(r[3])
            fm.append(s+'}')
    else: fm.append('relacoes: []')
    fm+=['publicacao_oficial:', f"  publicado: {d['pub'][0]}", f"  veiculo: {d['pub'][1]}", 'acesso: publico','---','']
    ficha=['# Ficha Técnica Documental','','| Campo | Valor |','|---|---|',
     f"| Título do Documento | {d['titulo']} |", f"| Tipo Documental | {d['tipo']} |", f"| Instituição de Origem | {d['inst']} |",
     f"| Autor(es) | {d['autor']} |", f"| Data de Criação | {d['criacao_f']} |", f"| Data de Publicação | {d['publicacao_f']} |",
     f"| Data de Transcrição | {HOJE} |", '| Idioma | Português (Brasil) |', f"| Número de Páginas | {d['paginas']} |"]
    if d.get('sei'): ficha.append(f"| Processo e documento SEI | {d['sei']} |")
    ficha+=[f"| Nome do Arquivo Original | {d['arquivo']} |", f"| Link Externo de Acesso | {d.get('link',d['url'])} |", '| Versão da Transcrição | 1.0 |','','---','']
    obs=['# Observações da Conversão','']+['- '+o for o in d['obs']]+['','---','']
    corpo=open(d['corpo'],encoding='utf-8').read().strip()
    if d.get('anexo'): corpo+='\n\n---\n\n'+open(d['anexo'],encoding='utf-8').read().strip()
    ctl=['','---','','# Controle de Integridade','','## Resultado da Conversão','',
     f"- Total de páginas identificadas: {d['paginas_n']}", f"- Total de páginas processadas: {d['paginas_n']}", '- OCR utilizado: Não',
     '- Falhas de leitura: Não', f"- Conteúdo parcialmente recuperado: {d.get('parcial','Não')}",'','## Status da Conversão','',f"**{d['status_conv']}**",'']
    txt='\n'.join(fm+ficha+obs)+'\n# Conteúdo Integral Transcrito\n\n'+corpo+'\n'+'\n'.join(ctl)
    out=f"{S}/final/{d['pasta']}/{d['id']}.md"; os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,'w',encoding='utf-8').write(txt); print(out, len(txt.split()))
