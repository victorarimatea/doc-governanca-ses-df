"""Monta o Markdown da RDC ANVISA nº 986/2025 (revisão semanal de 27/12/2026).
Uso: python3 -I montar_rdc986.py <pasta de trabalho> <acervo>
A pasta de trabalho tem rdc986.body.md e rdc986.pdf, gerados por anvisa_md.py da página da AnvisaLegis.
"""
import hashlib, os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conferir import conferir
import pymupdf

W, ACERVO = sys.argv[1], sys.argv[2]
NOME = 'RDC-ANVISA-986-2025-ALTERA-RDC-978-2025'
URL = 'https://anvisalegis.datalegis.net/action/ActionDatalegis.php?acao=abrirTextoAto&tipo=RDC&numeroAto=00000986&seqAto=000&valorAno=2025&orgao=RDC/DC/ANVISA/MS&cod_menu=9434&cod_modulo=310&pesquisa=true'
BAIXADO = '27/12/2026, às 22h52 (horário de Brasília)'
TIT = 'Resolução da Diretoria Colegiada ANVISA nº 986, de 15 de agosto de 2025 — Altera a Resolução da Diretoria Colegiada ANVISA nº 978, de 06 de junho de 2025'
AUTOR = 'Diretoria Colegiada da ANVISA (Diretor-Presidente Substituto Rômison Rodrigues Mota)'
VEIC = 'DOU de 19/08/2025, Seção 1'
DISP = 'art. 5º, XXXV a XLVI; art. 10, I; art. 22, I; art. 23, § 1º; art. 38, II; art. 39; art. 51, I e § 1º; art. 52; art. 67'


def fmt(n):
    return format(n, ',').replace(',', '.')


body = open(os.path.join(W, 'rdc986.body.md'), encoding='utf-8').read()
pdf = os.path.join(W, NOME + '.pdf')
shutil.copy(os.path.join(W, 'rdc986.pdf'), pdf)
raw = open(pdf, 'rb').read(); sha = hashlib.sha256(raw).hexdigest(); kb = round(len(raw) / 1024)
npag = pymupdf.open(pdf).page_count
n, np_, nm, f, s = conferir(pdf, os.path.join(W, 'rdc986.body.md'))
assert not f and not s, (f, s)
md = f'''---
id_documento: "{NOME}"
titulo: "{TIT}"
tipo_documental: "Resolução da Diretoria Colegiada"
instituicao_origem: "Agência Nacional de Vigilância Sanitária (ANVISA)"
autor: "{AUTOR}"
data_criacao: "2025-08-15"
data_publicacao: "2025-08-19"
idioma: "Português (Brasil)"
status_documental: "Vigente (ato alterador) — situação \\"Alterador\\" na AnvisaLegis em 27/12/2026; em vigor desde a publicação (art. 2º); alterações incorporadas ao texto compilado da RDC nº 978/2025; os incisos XLIV e XLV do art. 5º receberam depois nova redação da RDC nº 1.043/2026"
arquivo_original: "{NOME}.pdf"
fonte_externa: "{URL}"
data_transcricao: "2026-12-27"
versao_transcricao: "1.0"
temas: [apoio-diagnostico, funcionamento-e-infraestrutura-de-servicos]
subtemas: []
esfera: federal
orgao_emissor: anvisa
especie: resolucao
natureza: normativa
vigencia:
  situacao: vigente
  inicio: "2025-08-19"
  fim: null
  verificada_em: "2026-12-27"
  fonte_verificacao: "AnvisaLegis (situação do ato: \\"Alterador\\")"
relacoes:
  - {{tipo: altera, referencia: "RDC nº 978/2025", alvo: "RDC-ANVISA-978-2025-ANALISES-CLINICAS", dispositivo: "{DISP}"}}
  - {{tipo: fundamenta-se-em, referencia: "Lei nº 9.782/1999", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "RDC nº 585/2021 (Regimento Interno da Anvisa)", alvo: null, dispositivo: null}}
publicacao_oficial:
  publicado: true
  veiculo: "{VEIC}"
acesso: publico
---
# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | {TIT} |
| Tipo Documental | Resolução da Diretoria Colegiada |
| Instituição de Origem | Agência Nacional de Vigilância Sanitária (ANVISA) |
| Autor(es) | {AUTOR} |
| Data de Criação | 2025-08-15 |
| Data de Publicação | 2025-08-19 ({VEIC}) |
| Data de Transcrição | 2026-12-27 |
| Idioma | Português (Brasil) |
| Número de Páginas | {npag} |
| Nome do Arquivo Original | {NOME}.pdf |
| Link Externo de Acesso | {URL} |
| Versão da Transcrição | 1.0 |

---

# Observações da Conversão

- **Fonte:** texto do ato na AnvisaLegis, base oficial de normas da ANVISA ({URL}), baixado da nuvem em {BAIXADO}. O PDF com o nome-base deste Markdown foi gerado só com o bloco do texto do ato (HTML convertido em PDF com WeasyPrint 70), sem o menu e os botões do portal; não é o fac-símile do DOU (§HTML, item 8, da skill). {npag} páginas, {kb} KB, SHA-256 `{sha}`.
- **Retirado do corpo:** o aviso "Este texto não substitui a Publicação Oficial." ao fim do texto. As remissões a outros atos são links internos do portal (`javascript:LinkTexto`) e ficaram como texto.
- **Publicação:** a linha "PUB D.O.U., 19/08/2025 - Seção 1" ao fim do texto ficou no corpo e dá a data de publicação; a página não informa número da edição nem página do DOU.
- **Método:** transcrição do código HTML (página em Windows-1252, texto normalizado em NFC), com o extrator `revisoes/revisao-2026-12-27/extratores/anvisa_md.py` (o mesmo de 20/12/2026, sem ajuste); sem marcadores de página.
- **Situação na AnvisaLegis em 27/12/2026:** "Alterador". Não há texto em `seqAto=002` ("Este ato está sendo processado").
- **Ato alterador:** os dispositivos alterados vêm entre aspas, com as linhas pontilhadas e a marca "(NR)", como na página. Grafia do original preservada: "n°" e "nº" alternados, "2021,resolve" sem espaço, "Art. 2°" com o sinal de grau.
- **Relação com o acervo:** a RDC nº 978/2025 (`RDC-ANVISA-978-2025-ANALISES-CLINICAS.md`) está transcrita do texto compilado, que já incorpora estas alterações; a RDC nº 1.043/2026 deu depois nova redação aos incisos XLIV e XLV do art. 5º e ao art. 51 (§§ 1º a 3º).
- **Dados pessoais:** nenhum.
- **Entrada no acervo:** Onda 7 do `ROADMAP-ACERVO.md` (R7-21, aprovada pelo Victor em 21/12/2026, item R7-21-RDC-986 da caixa de decisões), transcrita na revisão semanal de 27/12/2026.
- **Conferência:** palavra a palavra, o PDF (gerado do bloco do ato) e a transcrição têm {fmt(np_)} palavras cada, sem nenhuma faltando ou sobrando.

---

# Conteúdo Integral Transcrito

{body.rstrip(chr(10))}

---

# Controle de Integridade

## Resultado da Conversão

- Total de páginas identificadas: {npag}
- Total de páginas processadas: {npag}
- OCR utilizado: Não
- Falhas de leitura: Não
- Conteúdo parcialmente recuperado: Não
- Conferência palavra a palavra (PDF gerado do bloco do ato × Conteúdo Integral Transcrito): PDF {fmt(np_)} · MD {fmt(nm)} · faltando 0 · sobrando 0

## Status da Conversão

**Conversão Completa**
'''
out = os.path.join(ACERVO, '04-resolucoes-anvisa', NOME + '.md')
open(out, 'w', encoding='utf-8').write(md)
n, np_, nm, f, s = conferir(pdf, out)
print(NOME, npag, kb, sha, np_, nm, sum(f.values()), sum(s.values()))
