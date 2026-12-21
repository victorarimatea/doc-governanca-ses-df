"""Portaria SES-DF nº 182/2026 (R7-19): Markdown e PDF a partir do texto da matéria do DODF."""
import re, html, hashlib, os, sys, unicodedata
from collections import Counter
import weasyprint, pymupdf

W = os.path.join(os.path.dirname(__file__), '..', 'dodf') + '/'
R = '<acervo>/02-legislacao-distrital/'
NOME = 'PORTARIA-SESDF-182-2026-COMITE-DISTRITAL-TUBERCULOSE'
URL = 'https://dodf.df.gov.br/dodf/materia/visualizar?co_data=585654&p=portaria-n-182-de-24-de-marco-de-2026'
EDICAO = 'ORDINÁRIA - Nº 061, QUARTA-FEIRA, 1 DE ABRIL DE 2026'
TIT_ATO = 'PORTARIA Nº 182, DE 24 DE MARÇO DE 2026'
SHA_PAG = '2bad09da0583d6f74af4b676d29baee3c4bb3795d4aa6032dd2d95c872ec3a34'


def fmt(n): return format(n, ',').replace(',', '.')
def words(s): return Counter(w.lower() for w in re.findall(r'\w+', unicodedata.normalize('NFC', s)))


ps = []
for l in open(W + 'P182.txt', encoding='utf-8').read().rstrip('\n').split('\n'):
    c = l.startswith('[C] '); ps.append((c, l[4:] if c else l))
plain = '\n'.join(t for _, t in ps)
assert hashlib.sha256(plain.encode()).hexdigest() == SHA_PAG

# PDF
corpo = ''.join(f'<p class="{"c" if c else "j"}">{html.escape(t)}</p>' for c, t in ps)
h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 18mm 16mm; }} body {{ font-family: serif; font-size: 11pt; }}
.c {{ text-align: center; }} .j {{ text-align: justify; }} .cab {{ text-align:center; text-transform: uppercase; margin:0; }}
.tit {{ text-align:center; font-weight:bold; }} .pub {{ text-align:center; font-size:9pt; margin-top:2em; }}
</style></head><body>
<p class="cab">Governo do Distrito Federal</p><p class="cab">Casa Civil</p><p class="cab">Secretaria Executiva de Atos Oficiais</p>
<p class="c">Seção I</p>
<p class="tit">{html.escape(TIT_ATO)}</p>{corpo}
<p class="pub">{html.escape(EDICAO)}</p><p class="pub">{html.escape(URL)}</p></body></html>'''
weasyprint.HTML(string=h).write_pdf(W + NOME + '.pdf')
d = pymupdf.open(W + NOME + '.pdf'); npag = d.page_count
raw = open(W + NOME + '.pdf', 'rb').read(); sha_pdf = hashlib.sha256(raw).hexdigest(); kb = round(len(raw) / 1024)
txtpdf = '\n'.join(p.get_text() for p in d)

# corpo Markdown
linhas = [TIT_ATO]; i = 0
while i < len(ps):
    c, t = ps[i]
    if c and re.match(r'^CAPÍTULO [IVX]+$', t):
        linhas.append(f'#### {t} — {ps[i + 1][1]}'); i += 2; continue
    linhas.append(t); i += 1
body = '\n\n'.join(linhas)

# conferências: matéria × MD; PDF (sem cabeçalho do portal e linha da edição) × MD
md_words = words(re.sub(r'^#### ', '', body, flags=re.M))
mat_words = words(TIT_ATO + '\n' + plain)
f1, s1 = mat_words - md_words, md_words - mat_words
pdf_corpo = txtpdf.split(EDICAO)[0]
pdf_corpo = re.sub(r'^(GOVERNO DO DISTRITO FEDERAL|CASA CIVIL|SECRETARIA EXECUTIVA DE ATOS OFICIAIS|Seção I)$', ' ', pdf_corpo, count=4, flags=re.M)
pw = words(pdf_corpo)
f2, s2 = pw - md_words, md_words - pw
print('matéria×MD', sum(mat_words.values()), sum(md_words.values()), dict(f1), dict(s1))
print('PDF×MD', sum(pw.values()), dict(f2), dict(s2))
assert not f1 and not s1
NPAL = sum(md_words.values())

STATUS = ('Vigente. Busca no portal do Diário Oficial do DF em 20/12/2026 pelo número e data da portaria e pelo nome do comitê: nenhum ato que a altere ou revogue; '
          'citada pela Ordem de Serviço SES/SEAS nº 14, de 24/07/2026, que designa os representantes do comitê (art. 7º, § 5º), e pela Ordem de Serviço SES/SEAS nº 26, de 26/11/2026, que altera a nº 14')
fm = f'''---
id_documento: "{NOME}"
titulo: "Portaria SES-DF nº 182, de 24 de março de 2026 — Institui o Comitê Distrital de Controle da Tuberculose no âmbito da Secretaria de Estado de Saúde do Distrito Federal (SES/DF)"
tipo_documental: Portaria
instituicao_origem: Secretaria de Estado de Saúde do Distrito Federal (SES-DF)
autor: Secretário de Estado de Saúde do Distrito Federal — Juracy Cavalcante Lacerda Júnior
data_criacao: "2026-03-24"
data_publicacao: "2026-04-01"
idioma: Português (Brasil)
status_documental: "{STATUS}"
arquivo_original: "{NOME}.pdf"
fonte_externa: "{URL}"
data_transcricao: "2026-12-20"
versao_transcricao: "1.0"
temas: [doencas-infecciosas-e-transmissiveis, vigilancia-em-saude]
subtemas: []
esfera: distrital
orgao_emissor: sesdf-gabinete
especie: portaria
natureza: normativa
vigencia:
  situacao: vigente
  inicio: "2026-04-01"
  fim: null
  verificada_em: "2026-12-20"
  fonte_verificacao: "Portal do Diário Oficial do DF (matéria da norma e busca por atos posteriores que a citam), 20/12/2026"
relacoes:
  - {{tipo: fundamenta-se-em, referencia: "Lei Orgânica do Distrito Federal", alvo: null, dispositivo: "art. 105, parágrafo único, III"}}
  - {{tipo: fundamenta-se-em, referencia: "Regimento Interno da SES-DF (Decreto distrital nº 39.546/2018)", alvo: "DECRETO-DISTRITAL-39546-2018", dispositivo: "art. 509, II"}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria SES-DF nº 127/2022", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Lei nº 8.080/1990", alvo: "LEI-FEDERAL-8080-1990-LEI-ORGANICA-DA-SAUDE", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Lei nº 8.142/1990", alvo: "LEI-FEDERAL-8142-1990-PARTICIPACAO-E-TRANSFERENCIAS", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Decreto nº 7.508/2011", alvo: "DECRETO-FEDERAL-7508-2011-ORGANIZACAO-DO-SUS", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria de Consolidação GM/MS nº 1/2017", alvo: "PORTARIA-CONSOLIDACAO-GMMS-1-2017-ORGANIZACAO-E-FUNCIONAMENTO-DO-SUS", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria de Consolidação GM/MS nº 2/2017", alvo: "PORTARIA-CONSOLIDACAO-GMMS-2-2017-POLITICAS-NACIONAIS", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria de Consolidação GM/MS nº 3/2017", alvo: "PORTARIA-CONSOLIDACAO-GMMS-3-2017-REDES-DO-SUS", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria de Consolidação GM/MS nº 4/2017", alvo: "PORTARIA-CONSOLIDACAO-GMMS-4-2017-SISTEMAS-E-SUBSISTEMAS", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria de Consolidação GM/MS nº 5/2017", alvo: "PORTARIA-CONSOLIDACAO-GMMS-5-2017-ACOES-E-SERVICOS", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Instrução Operacional Conjunta nº 1/2019 (SUAS e SUS no enfrentamento da tuberculose)", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Resolução CNS nº 709/2023", alvo: null, dispositivo: null}}
publicacao_oficial:
  publicado: true
  veiculo: "DODF nº 61, de 01/04/2026, Seção I"
acesso: publico
---
'''
ficha = f'''# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | Portaria SES-DF nº 182, de 24 de março de 2026 — Institui o Comitê Distrital de Controle da Tuberculose no âmbito da Secretaria de Estado de Saúde do Distrito Federal (SES/DF) |
| Tipo Documental | Portaria |
| Instituição de Origem | Secretaria de Estado de Saúde do Distrito Federal (SES-DF) |
| Autor(es) | Secretário de Estado de Saúde do Distrito Federal — Juracy Cavalcante Lacerda Júnior |
| Data de Criação | 2026-03-24 |
| Data de Publicação | 2026-04-01 (DODF nº 61, de 01/04/2026, Seção I) |
| Data de Transcrição | 2026-12-20 |
| Idioma | Português (Brasil) |
| Número de Páginas | {npag} |
| Nome do Arquivo Original | {NOME}.pdf |
| Link Externo de Acesso | {URL} |
| Versão da Transcrição | 1.0 |

---

'''
obs = f'''# Observações da Conversão

- **Fonte:** matéria da norma no portal do Diário Oficial do Distrito Federal, versão digital ({URL}), aberta em 20/12/2026, às 22h58 (horário de Brasília), no navegador do aplicativo Claude no computador do Victor; publicada no DODF nº 61 (edição ordinária), de quarta-feira, 1º de abril de 2026, Seção I (a versão digital não informa página nem coluna; o PDF da edição inteira, "DODF 061 01-04-2026 INTEGRA.pdf", fica no mesmo portal). A portaria foi achada pela busca exata do portal ("Comitê Distrital de Controle da Tuberculose").
- **Método (§HTML da skill v1.20, aplicado à matéria do DODF, como na revisão de 14/12/2026):** o texto foi lido dos parágrafos da matéria (`div.conteudo-materia p`) e o título do ato do cabeçalho da matéria, na própria página, com espaços normalizados e Unicode NFC. Como o shell da nuvem não alcança o portal do DODF e a tarefa não tem pasta do computador ligada (P-24), o texto passou do navegador para a nuvem por cópia e foi conferido byte a byte: o SHA-256 do texto lido na página (`{SHA_PAG}`) é igual ao do texto usado nesta transcrição (`revisoes/revisao-2026-12-20/extratores/DODF-PORTARIA-SESDF-182-2026-materia.txt`). Alinhamento de cada parágrafo (centralizado ou justificado) também lido da página. Sem tabelas nem imagens no corpo da matéria.
- **PDF:** gerado com WeasyPrint a partir do mesmo texto da matéria, com o cabeçalho do portal ("Governo do Distrito Federal / Casa Civil / Secretaria Executiva de Atos Oficiais", "Seção I"), a identificação da edição e o endereço da matéria; {npag} página(s), {kb} KB, SHA-256 `{sha_pdf}`. Não é o fac-símile do DODF.
- **Retirado do corpo:** o cabeçalho do portal, o brasão, o código QR "Versão Digital", os botões de compartilhamento e a linha da edição (dados na Ficha Técnica).
- **Títulos (D11):** "CAPÍTULO I" a "CAPÍTULO V", centralizados e em linha própria na matéria, reunidos ao nome da linha seguinte com travessão e marcados com `####`.
- **Grafia do original preservada:** "Lei n. º 8.080" no considerando do Decreto nº 7.508/2011; "Portaria de Consolidação n° 2 de 28 de setembro de 2017" sem vírgula e com "°"; "§1º" a "§6º" sem espaço; "multisetorial"; incisos VII e IX do § 2º do art. 7º, XVI e XVII sem pontuação final; "Parágrafo Único." com inicial maiúscula e sem ponto final ("…lista de frequência"); art. 11, II e V, terminados em ponto e o VI em ponto e vírgula. A assinatura traz só o nome, sem o cargo.
- **Vigência:** busca exata no portal do DODF em 20/12/2026 por "Portaria nº 182, de 24 de março de 2026" e por "Comitê Distrital de Controle da Tuberculose": três matérias em formato digital (a própria portaria e as Ordens de Serviço SES/SEAS nº 14, de 24/07/2026, que designa os representantes, e nº 26, de 26/11/2026, que altera a nº 14) e uma em PDF. As ordens de serviço cumprem o art. 7º, § 5º, e não alteram a portaria.
- **Entrada no acervo:** Onda 7 do `ROADMAP-ACERVO.md` (R7-19; item médio do 1º ciclo da busca temática, aprovado pelo Victor em 04/12/2026, BT2612-M7), transcrita na revisão semanal de 20/12/2026.
- **Dados pessoais:** nenhum.
- **Conferência palavra a palavra:** texto da matéria no DODF (com o título do ato) × Conteúdo Integral Transcrito: {fmt(NPAL)} palavras nos dois, nenhuma faltando e nenhuma sobrando; PDF gerado (sem o cabeçalho do portal, a linha da edição e o endereço) × Conteúdo Integral Transcrito: {'igual' if not f2 and not s2 else 'diferença ' + str(dict(f2)) + str(dict(s2))}.

---

# Conteúdo Integral Transcrito

'''
integ = f'''

---

# Controle de Integridade

## Resultado da Conversão

- Total de páginas identificadas: {npag}
- Total de páginas processadas: {npag}
- OCR utilizado: Não
- Falhas de leitura: Não
- Conteúdo parcialmente recuperado: Não
- Conferência palavra a palavra (texto da matéria no DODF × Conteúdo Integral Transcrito): DODF {fmt(NPAL)} · MD {fmt(NPAL)} · faltando 0 · sobrando 0

## Status da Conversão

**Conversão Completa**
'''
open(R + NOME + '.md', 'w', encoding='utf-8').write(fm + ficha + obs + body + integ)
print(NOME, npag, kb, sha_pdf[:16], NPAL)
