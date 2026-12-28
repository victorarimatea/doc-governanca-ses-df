"""Portaria SES-DF nº 542/2025 (R7-20): Markdown e PDF a partir do texto da matéria do DODF.
Uso: python3 -I montar_p542.py <pasta de trabalho> <acervo>
Texto: DODF-PORTARIA-SESDF-542-2025-materia.txt (um parágrafo por linha; "[C] " = centralizado), copiado do
navegador do aplicativo Claude no computador do Victor e conferido pelo SHA-256 calculado na página.
Base: montar_p182.py da revisão de 20/12/2026.
"""
import re, html, hashlib, os, sys, unicodedata
from collections import Counter
import weasyprint, pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
W, ACERVO = sys.argv[1], sys.argv[2]
R = os.path.join(ACERVO, '02-legislacao-distrital') + '/'
NOME = 'PORTARIA-SESDF-542-2025-TELESSAUDE-SESDF'
URL = 'https://dodf.df.gov.br/dodf/materia/visualizar?co_data=557448&p=portaria-n-542-de-04-de-dezembro-de-2025'
EDICAO = 'ORDINÁRIA - Nº 237, TERÇA-FEIRA, 16 DE DEZEMBRO DE 2025'
TIT_ATO = 'PORTARIA Nº 542, DE 04 DE DEZEMBRO DE 2025'
SHA_PAG = '65d45e4b052d7a907c92fa3ca89d084cebf805565d92f4f5415ad49629d657fc'
TITULO = 'Portaria SES-DF nº 542, de 4 de dezembro de 2025 — Regulamenta a prática da telessaúde no âmbito do Distrito Federal (SES-DF)'


def fmt(n): return format(n, ',').replace(',', '.')
def words(s): return Counter(w.lower() for w in re.findall(r'\w+', unicodedata.normalize('NFC', s)))


ps = []
for l in open(os.path.join(AQUI, 'DODF-PORTARIA-SESDF-542-2025-materia.txt'), encoding='utf-8').read().rstrip('\n').split('\n'):
    c = l.startswith('[C] '); ps.append((c, l[4:] if c else l))
plain = '\n'.join(t for _, t in ps)
assert hashlib.sha256(plain.encode()).hexdigest() == SHA_PAG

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
PDF = os.path.join(W, NOME + '.pdf')
weasyprint.HTML(string=h).write_pdf(PDF)
d = pymupdf.open(PDF); npag = d.page_count
raw = open(PDF, 'rb').read(); sha_pdf = hashlib.sha256(raw).hexdigest(); kb = round(len(raw) / 1024)
txtpdf = '\n'.join(p.get_text() for p in d)

linhas = [TIT_ATO]
for c, t in ps:
    m = re.match(r'^(CAPÍTULO [IVX]+|ANEXO [IVX]+) - (.+)$', t)
    if c and m:
        nivel = '####' if t.startswith('CAPÍTULO') else '###'
        linhas.append(f'{nivel} {m.group(1)} — {m.group(2)}'); continue
    if c and re.fullmatch(r'_+', t):
        linhas.append(t.replace('_', '\\_')); continue
    if c and t.startswith('Brasília, ____'):
        linhas.append(t.replace('_', '\\_')); continue
    linhas.append(t)
body = '\n\n'.join(linhas)

md_txt = re.sub(r'^#{3,4} ', '', body, flags=re.M).replace('\\_', '_')
md_words = words(md_txt)
mat_words = words(TIT_ATO + '\n' + plain)
f1, s1 = mat_words - md_words, md_words - mat_words
pdf_corpo = txtpdf.split(EDICAO)[0]
pdf_corpo = re.sub(r'^(GOVERNO DO DISTRITO FEDERAL|CASA CIVIL|SECRETARIA EXECUTIVA DE ATOS OFICIAIS|Seção I)$', ' ', pdf_corpo, count=4, flags=re.M)
pw = words(pdf_corpo)
f2, s2 = pw - md_words, md_words - pw
print('matéria×MD', sum(mat_words.values()), sum(md_words.values()), dict(f1), dict(s1))
print('PDF×MD', sum(pw.values()), dict(f2), dict(s2))
assert not f1 and not s1 and not f2 and not s2
NPAL = sum(md_words.values())

STATUS = ('Vigente. Busca exata no portal do Diário Oficial do DF em 27/12/2026 pelo número e data da portaria: nenhum ato que a altere ou revogue; '
          'citada como norma vigente pela Portaria Conjunta SES/FEPECS nº 32, de 22/09/2026 (telessaúde nos programas de residência), ao lado da Instrução Normativa SES-DF nº 1/2023')
REL = [
 ('fundamenta-se-em', 'Lei Orgânica do Distrito Federal', 'null', '"art. 105, parágrafo único, I e III"'),
 ('fundamenta-se-em', 'Regimento Interno da SES-DF (Decreto distrital nº 39.546/2018)', '"DECRETO-DISTRITAL-39546-2018"', '"art. 509, II"'),
 ('fundamenta-se-em', 'Lei nº 14.510/2022', '"LEI-FEDERAL-14510-2022-TELESSAUDE"', 'null'),
 ('fundamenta-se-em', 'Portaria GM/MS nº 1.348/2022', 'null', 'null'),
 ('fundamenta-se-em', 'Portaria GM/MS nº 3.232/2024', 'null', 'null'),
 ('fundamenta-se-em', 'Portaria GM/MS nº 3.691/2024', 'null', 'null'),
]
rel = '\n'.join(f'  - {{tipo: {a}, referencia: "{b}", alvo: {c}, dispositivo: {e}}}' for a, b, c, e in REL)
fm = f'''---
id_documento: "{NOME}"
titulo: "{TITULO}"
tipo_documental: Portaria
instituicao_origem: Secretaria de Estado de Saúde do Distrito Federal (SES-DF)
autor: Secretário de Estado de Saúde do Distrito Federal — Juracy Cavalcante Lacerda Júnior
data_criacao: "2025-12-04"
data_publicacao: "2025-12-16"
idioma: Português (Brasil)
status_documental: "{STATUS}"
arquivo_original: "{NOME}.pdf"
fonte_externa: "{URL}"
data_transcricao: "2026-12-27"
versao_transcricao: "1.0"
temas: [telessaude]
subtemas: []
esfera: distrital
orgao_emissor: sesdf-gabinete
especie: portaria
natureza: normativa
vigencia:
  situacao: vigente
  inicio: "2025-12-16"
  fim: null
  verificada_em: "2026-12-27"
  fonte_verificacao: "Portal do Diário Oficial do DF (matéria da norma e busca exata por atos posteriores que a citam), 27/12/2026"
relacoes:
{rel}
publicacao_oficial:
  publicado: true
  veiculo: "DODF nº 237, de 16/12/2025, Seção I"
acesso: publico
---
'''
ficha = f'''# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | {TITULO} |
| Tipo Documental | Portaria |
| Instituição de Origem | Secretaria de Estado de Saúde do Distrito Federal (SES-DF) |
| Autor(es) | Secretário de Estado de Saúde do Distrito Federal — Juracy Cavalcante Lacerda Júnior |
| Data de Criação | 2025-12-04 |
| Data de Publicação | 2025-12-16 (DODF nº 237, de 16/12/2025, Seção I) |
| Data de Transcrição | 2026-12-27 |
| Idioma | Português (Brasil) |
| Número de Páginas | {npag} |
| Nome do Arquivo Original | {NOME}.pdf |
| Link Externo de Acesso | {URL} |
| Versão da Transcrição | 1.0 |

---

'''
obs = f'''# Observações da Conversão

- **Fonte:** matéria da norma no portal do Diário Oficial do Distrito Federal, versão digital ({URL}), aberta em 27/12/2026, às 23h, no navegador do aplicativo Claude no computador do Victor; publicada no DODF nº 237 (edição ordinária), de terça-feira, 16 de dezembro de 2025, Seção I, Secretaria de Estado de Saúde (a versão digital não informa página nem coluna). A matéria foi achada pela busca exata do portal (`/dodf/materia/busca?termo=PORTARIA Nº 542, DE 04 DE DEZEMBRO DE 2025`), que devolveu um resultado.
- **Método (§DODF, item 7, da skill v1.22):** o texto foi lido dos parágrafos da matéria (`div.conteudo-materia p`) e o título do ato do cabeçalho da matéria, na própria página, com espaços normalizados e Unicode NFC; o alinhamento de cada parágrafo (centralizado ou justificado) também veio da página. Como o shell da nuvem não alcança o portal do DODF e a tarefa não tem pasta do computador ligada (P-24), o texto passou do navegador para a nuvem por cópia e foi conferido byte a byte: o SHA-256 do texto lido na página (`{SHA_PAG}`) é igual ao do texto usado nesta transcrição (`revisoes/revisao-2026-12-27/extratores/DODF-PORTARIA-SESDF-542-2025-materia.txt`). Sem tabelas nem imagens no corpo da matéria.
- **PDF:** gerado com WeasyPrint a partir do mesmo texto da matéria, com o cabeçalho do portal ("Governo do Distrito Federal / Casa Civil / Secretaria Executiva de Atos Oficiais", "Seção I"), a identificação da edição e o endereço da matéria; {npag} página(s), {kb} KB, SHA-256 `{sha_pdf}`. Não é o fac-símile do DODF; guardado na pasta `00-entrada` (pelo conector do Google Drive) com o nome-base deste Markdown.
- **Retirado do corpo:** o cabeçalho do portal, o brasão, o código QR "Versão Digital", os botões de compartilhamento e a linha da edição (dados na Ficha Técnica). A matéria não tem ementa: o texto começa pelo preâmbulo; a ementa do título deste arquivo resume o art. 1º e não é do original.
- **Títulos (D11):** "CAPÍTULO I" a "CAPÍTULO IX" e o "ANEXO I", centralizados na matéria com rótulo e nome no mesmo parágrafo separados por " - ", foram marcados com `####` (capítulos) e `###` (anexo), com " — " entre rótulo e nome; nenhuma palavra muda.
- **Grafia do original preservada:** "Art. 8º 8º" (número repetido); "III –" com travessão no art. 10, os demais incisos com hífen; "Anexo 1" no art. 10, III, para o "ANEXO I"; "Lei 14.063/2020" sem "nº" no art. 12; "Eu,[Nome Completo do Paciente]" sem espaço; "Artigo IX" para o item IX do termo; alíneas d) e e) do item IX terminadas em ponto e as demais em ponto e vírgula. A assinatura traz só o nome, sem o cargo. As linhas de preenchimento do termo ("____") ficaram como estão, com o sublinhado escapado no Markdown.
- **Dados pessoais:** nenhum. O termo de consentimento traz apenas campos a preencher ("[Nome Completo do Paciente]", "[CPF do Paciente]", "[Nome da unidade de saúde]"), transcritos como estão; o telefone 162 e o portal Participa DF são canais institucionais.
- **Vigência:** busca exata no portal do DODF em 27/12/2026 por "542, de 04 de dezembro de 2025", "542, de 4 de dezembro de 2025", "Portaria nº 542/2025" e "Portaria SES/DF nº 542": a própria portaria e a Portaria Conjunta SES/FEPECS nº 32, de 22/09/2026, que a cita como vigente ao lado da Instrução Normativa SES-DF nº 1/2023; os demais resultados são outras portarias de número 542 (de outras datas ou de outras secretarias), uma ordem de serviço da Secretaria de Educação e uma portaria da Secretaria de Economia que revoga a Portaria SEEC nº 542, de 10/07/2025 — nenhum ato altera ou revoga esta portaria. Ela não revoga a Instrução Normativa SES-DF nº 1/2023 nem a Portaria SES-DF nº 513/2022 e não as cita.
- **Entrada no acervo:** Onda 7 do `ROADMAP-ACERVO.md` (R7-20, aprovada pelo Victor em 21/12/2026, item R7-20-PORTARIA-542 da caixa de decisões), transcrita na revisão semanal de 27/12/2026.
- **Conferência palavra a palavra:** texto da matéria no DODF (com o título do ato) × Conteúdo Integral Transcrito: {fmt(NPAL)} palavras nos dois, nenhuma faltando e nenhuma sobrando; PDF gerado (sem o cabeçalho do portal, a linha da edição e o endereço) × Conteúdo Integral Transcrito: igual.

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
print(NOME, npag, kb, sha_pdf, NPAL)
