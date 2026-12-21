"""Monta os Markdown das RDCs da revisão de 20/12/2026 (front matter, ficha, observações, corpo, integridade)."""
import hashlib, os, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
from conferir import conferir
import pymupdf

W = os.path.join(os.path.dirname(__file__), '..', 'anvisa')
ACERVO = '<acervo>/04-resolucoes-anvisa/'
BAIXADO = '20/12/2026, às 22h52 (horário de Brasília)'
URL = 'https://anvisalegis.datalegis.net/action/ActionDatalegis.php?acao=abrirTextoAto&tipo=RDC&numeroAto={n:08d}&seqAto=000&valorAno={a}&orgao=RDC/DC/ANVISA/MS&cod_menu=9434&cod_modulo=310&pesquisa=true'


def fmt(n):
    return format(n, ',').replace(',', '.')


CFG = [
 dict(src='rdc978', nome='RDC-ANVISA-978-2025-ANALISES-CLINICAS', n=978, ano=2025,
  titulo='Resolução da Diretoria Colegiada ANVISA nº 978, de 6 de junho de 2025 — Dispõe sobre o funcionamento de Serviços que executam as atividades relacionadas aos Exames de Análises Clínicas (EAC)',
  autor='Diretoria Colegiada da ANVISA (Diretor-Presidente Substituto Rômison Rodrigues Mota)',
  criacao='2025-06-06', pub='2025-06-10', veiculo='DOU nº 108, de 10/06/2025, Seção 1, p. 78',
  situacao_portal='Vigente com Alterações',
  status='Vigente com alterações (situação \\"Vigente com Alterações\\" na AnvisaLegis em 20/12/2026), em vigor desde a publicação (art. 194); texto compilado com as alterações das RDC nº 986/2025 e nº 1.043/2026; revoga a RDC nº 786/2023 (art. 193)',
  temas='[apoio-diagnostico, funcionamento-e-infraestrutura-de-servicos]', inicio='2025-06-10',
  rel=['  - {tipo: fundamenta-se-em, referencia: "Lei nº 9.782/1999", alvo: null, dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "RDC nº 585/2021 (Regimento Interno da Anvisa)", alvo: null, dispositivo: null}',
       '  - {tipo: revoga, referencia: "RDC nº 786/2023", alvo: null, dispositivo: null}',
       '  - {tipo: alterada-por, referencia: "RDC nº 986/2025", alvo: null, dispositivo: "art. 5º, XXXV a XLIII e XLVI; art. 10, I; art. 22, I; art. 23, § 1º; art. 38, II; art. 39; art. 51, I; art. 52; art. 67"}',
       '  - {tipo: alterada-por, referencia: "RDC nº 1.043/2026", alvo: "RDC-ANVISA-1043-2026-ALTERA-RDC-978-2025", dispositivo: "art. 5º, XLIV, XLV e XLV-A; art. 25 e parágrafo único; art. 43; art. 44, parágrafo único; art. 50; art. 51, §§ 1º a 3º; art. 53, parágrafo único; art. 122, §§ 4º a 6º"}'],
  obs=['- **Texto compilado:** a página traz a redação atual, com as notas "(Redação dada pela …)", "(Incluído pela …)" e "(Revogado pela …)" ao fim de cada dispositivo: 18 da RDC nº 986, de 15/08/2025, e 19 da RDC nº 1.043, de 01/10/2026 (republicada no DOU nº 195, de 15/10/2026). A redação anterior não aparece riscada na página: fica atrás dos 29 links "Redações Anteriores", que abrem outra janela e foram retirados (§HTML, item 8). Por isso não há texto riscado nesta transcrição. A RDC nº 1.043/2026 está transcrita à parte (`RDC-ANVISA-1043-2026-ALTERA-RDC-978-2025.md`); a RDC nº 986/2025 não está no acervo e não entrou nesta revisão (o texto compilado já a incorpora).',
       '- **Grafia e estrutura do original preservadas:** no Capítulo II, a divisão do Serviço Tipo III aparece como "Subseção IV — Do Serviço Tipo III" (com as Subseções I a III dentro dela), e a seção seguinte é a "Seção V — Do Serviço de EAC Itinerante", sem Seção IV; "Seção III — Fase Pós-Analítica" sem o "Da" das demais.',
       '- **Assinatura:** "RÔMISON RODRIGUES MOTA / Diretor-Presidente / Substituto", em três linhas, como na página.',
       '- **Dados pessoais:** nenhum.'],
  entrada='Onda 7 do `ROADMAP-ACERVO.md` (R7-07; busca temática de 01/12/2026, prioridade alta, `AUTONOMIA.md` §1), transcrita na revisão semanal de 20/12/2026, depois da conferência de vigência na AnvisaLegis pedida pelo roadmap.'),
 dict(src='rdc1043', nome='RDC-ANVISA-1043-2026-ALTERA-RDC-978-2025', n=1043, ano=2026,
  titulo='Resolução da Diretoria Colegiada ANVISA nº 1.043, de 1º de outubro de 2026 — Altera a Resolução da Diretoria Colegiada Anvisa nº 978, de 6 de junho de 2025, que dispõe sobre o funcionamento de serviços que executam atividades relacionadas aos Exames de Análises Clínicas (EAC)',
  autor='Diretoria Colegiada da ANVISA (Diretor-Presidente Leandro Pinheiro Safatle)',
  criacao='2026-10-01', pub='2026-10-05', veiculo='DOU nº 188, de 05/10/2026, Seção 1, p. 98; republicada no DOU de 15/10/2026, Seção 1',
  situacao_portal='Alterador',
  status='Vigente (ato alterador) — situação \\"Alterador\\" na AnvisaLegis em 20/12/2026; em vigor desde a publicação (art. 3º); republicada em 15/10/2026 por incorreção no original de 05/10/2026; alterações incorporadas ao texto compilado da RDC nº 978/2025',
  temas='[apoio-diagnostico, funcionamento-e-infraestrutura-de-servicos]', inicio='2026-10-05',
  rel=['  - {tipo: altera, referencia: "RDC nº 978/2025", alvo: "RDC-ANVISA-978-2025-ANALISES-CLINICAS", dispositivo: "art. 5º, XLIV, XLV e XLV-A; art. 25; art. 43; art. 44, parágrafo único; art. 50; art. 51, §§ 1º a 3º; art. 53, parágrafo único; art. 122, §§ 4º a 6º"}',
       '  - {tipo: revoga, referencia: "RDC nº 978/2025", alvo: "RDC-ANVISA-978-2025-ANALISES-CLINICAS", dispositivo: "art. 25, parágrafo único"}',
       '  - {tipo: fundamenta-se-em, referencia: "Lei nº 9.782/1999", alvo: null, dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "RDC nº 585/2021 (Regimento Interno da Anvisa)", alvo: null, dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "Decreto-Lei nº 4.657/1942 (Lei de Introdução às Normas do Direito Brasileiro)", alvo: null, dispositivo: "art. 30"}',
       '  - {tipo: fundamenta-se-em, referencia: "Lei nº 13.848/2019", alvo: null, dispositivo: "arts. 4º e 9º"}'],
  obs=['- **Redação republicada:** a página da AnvisaLegis traz só a redação republicada em 15/10/2026 ("(*) Republicada por ter saído com incorreção no original, publicado no Diário Oficial da União nº 188, de 5 de outubro de 2026, Seção 1, pág. 98"), com as linhas "PUB D.O.U., 05/10/2026 - Seção 1" e "REP., 15/10/2026 - Seção 1". A redação original não foi transcrita (ETAPA 6: sem o par `-ORIGINAL`/`-REPUBLICADA`, porque a fonte compilada só oferece a republicada); as notas do texto compilado da RDC nº 978/2025 citam a republicação "no DOU nº 195, de 15/10/2026".',
       '- **Ato alterador:** os dispositivos alterados vêm entre aspas, com as linhas pontilhadas e a marca "(NR)", como na página.',
       '- **Dados pessoais:** nenhum.'],
  entrada='Onda 7 do `ROADMAP-ACERVO.md` (R7-07, junto com a RDC nº 978/2025), transcrita na revisão semanal de 20/12/2026.'),
 dict(src='rdc503', nome='RDC-ANVISA-503-2021-TERAPIA-NUTRICIONAL-ENTERAL', n=503, ano=2021,
  titulo='Resolução de Diretoria Colegiada ANVISA nº 503, de 27 de maio de 2021 — Dispõe sobre os requisitos mínimos exigidos para a Terapia de Nutrição Enteral',
  autor='Diretoria Colegiada da ANVISA (Diretora-Presidente Substituta Meiruze Sousa Freitas)',
  criacao='2021-05-27', pub='2021-05-31', veiculo='DOU nº 101, de 31/05/2021, Seção 1, p. 113; republicada no DOU de 21/07/2021, Seção 1',
  situacao_portal='Vigente',
  status='Vigente (situação \\"Vigente\\" na AnvisaLegis em 20/12/2026), em vigor desde 01/07/2021 (art. 288); republicada em 21/07/2021 por incorreção no original de 31/05/2021; revoga a RDC nº 63/2000 (art. 287)',
  temas='[nutricao-clinica, funcionamento-e-infraestrutura-de-servicos]', inicio='2021-07-01',
  rel=['  - {tipo: fundamenta-se-em, referencia: "Lei nº 9.782/1999", alvo: null, dispositivo: null}',
       '  - {tipo: fundamenta-se-em, referencia: "RDC nº 255/2018 (Regimento Interno da Anvisa)", alvo: null, dispositivo: null}',
       '  - {tipo: revoga, referencia: "RDC nº 63/2000", alvo: null, dispositivo: null}'],
  obs=['- **Redação republicada:** a página traz a redação republicada ("(*) Republicada por ter saído, no Diário Oficial da União n° 101, de 31 de maio de 2021, Seção 1, pág. 113, por incorreção no original."), com as linhas "PUB D.O.U., 31/05/2021 - Seção 1" e "REP., 21/07/2021 - Seção 1". Sem notas de alteração: nenhum ato posterior a altera, segundo a página.',
       '- **Anexos em tabela:** o Anexo I (roteiros de inspeção, itens A a M) e o Anexo II (informe cadastral) são nove tabelas na página, transcritas em Markdown com as células mescladas repetidas como colunas vazias e os parágrafos de uma célula unidos por ` <br> `; no PDF, as tabelas com 7 colunas ou mais ficaram em página horizontal (§HTML, item 2). Linhas de preenchimento ("______") e quadros vazios do formulário foram mantidos.',
       '- **Caixas de marcação:** os formulários usam 50 vezes a mesma imagem de 14 pixels de uma caixa de marcação vazia (`https://anexosportal.datalegis.net/imagens/1885351.png`), no meio do texto ("☐ PRESENTE ☐ AUSENTE", "☐ PARCIAL ☐ TOTAL"). Cada uma foi transcrita como "☐", sem marcador de imagem nem arquivo guardado: é elemento de formulário sem informação além do próprio quadrado. Antes de 43 delas a página tem o caractere de controle U+007F, invisível, retirado.',
       '- **Assinatura:** "MEIRUZE SOUSA FREITAS / Diretora-Presidente / Substituta", em três linhas, como na página.',
       '- **Dados pessoais:** nenhum.'],
  entrada='Onda 7 do `ROADMAP-ACERVO.md` (R7-08; busca temática de 01/12/2026, prioridade alta, `AUTONOMIA.md` §1), transcrita na revisão semanal de 20/12/2026.'),
]

for c in CFG:
    body = open(os.path.join(W, c['src'] + '.body.md'), encoding='utf-8').read()
    pdf_src = os.path.join(W, c['src'] + '.pdf')
    pdf = os.path.join(W, c['nome'] + '.pdf')
    shutil.copy(pdf_src, pdf)
    raw = open(pdf, 'rb').read(); sha = hashlib.sha256(raw).hexdigest(); kb = round(len(raw) / 1024)
    npag = pymupdf.open(pdf).page_count
    n, np_, nm, f, s = conferir(pdf, os.path.join(W, c['src'] + '.body.md'))
    assert not f and not s, (c['nome'], f, s)
    url = URL.format(n=c['n'], a=c['ano'])
    rel = '\n'.join(c['rel'])
    fm = f'''---
id_documento: "{c['nome']}"
titulo: "{c['titulo']}"
tipo_documental: "Resolução da Diretoria Colegiada"
instituicao_origem: "Agência Nacional de Vigilância Sanitária (ANVISA)"
autor: "{c['autor']}"
data_criacao: "{c['criacao']}"
data_publicacao: "{c['pub']}"
idioma: "Português (Brasil)"
status_documental: "{c['status']}"
arquivo_original: "{c['nome']}.pdf"
fonte_externa: "{url}"
data_transcricao: "2026-12-20"
versao_transcricao: "1.0"
temas: {c['temas']}
subtemas: []
esfera: federal
orgao_emissor: anvisa
especie: resolucao
natureza: normativa
vigencia:
  situacao: vigente
  inicio: "{c['inicio']}"
  fim: null
  verificada_em: "2026-12-20"
  fonte_verificacao: "AnvisaLegis (situação do ato: \\"{c['situacao_portal']}\\")"
relacoes:
{rel}
publicacao_oficial:
  publicado: true
  veiculo: "{c['veiculo']}"
acesso: publico
---
'''
    ficha = f'''# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | {c['titulo']} |
| Tipo Documental | Resolução da Diretoria Colegiada |
| Instituição de Origem | Agência Nacional de Vigilância Sanitária (ANVISA) |
| Autor(es) | {c['autor']} |
| Data de Criação | {c['criacao']} |
| Data de Publicação | {c['pub']} ({c['veiculo']}) |
| Data de Transcrição | 2026-12-20 |
| Idioma | Português (Brasil) |
| Número de Páginas | {npag} |
| Nome do Arquivo Original | {c['nome']}.pdf |
| Link Externo de Acesso | {url} |
| Versão da Transcrição | 1.0 |

---

'''
    obs = [f'- **Fonte:** texto do ato na AnvisaLegis, base oficial de normas da ANVISA ({url}), baixado da nuvem em {BAIXADO}. O PDF guardado com o nome-base deste Markdown foi gerado só com o bloco do texto do ato (HTML convertido em PDF com WeasyPrint 70), sem o menu e os botões do portal; não é o fac-símile do DOU (§HTML, item 8, da skill). {npag} páginas, {kb} KB, SHA-256 `{sha}`.',
           '- **Retirado do corpo:** o aviso "Este texto não substitui a Publicação Oficial." ao fim do texto. As remissões a outros atos são links internos do portal (`javascript:LinkTexto`) e ficaram como texto.',
           '- **Publicação:** as linhas "PUB D.O.U., …" (e "REP., …", quando há) ao fim do texto ficaram no corpo e dão a data de publicação.',
           '- **Método:** transcrição do código HTML (página em Windows-1252, texto normalizado em NFC), com o extrator `revisoes/revisao-2026-12-20/extratores/anvisa_md.py`; CAPÍTULO com `####`, Seção com `#####`, Subseção com `######` e ANEXO com `###`, reunidos ao nome por travessão (D11); sem marcadores de página.',
           f'- **Situação na AnvisaLegis em 20/12/2026:** "{c["situacao_portal"]}". Não há texto em `seqAto=002` ("Este ato está sendo processado").',
           ] + c['obs'] + [
           f'- **Entrada no acervo:** {c["entrada"]}',
           f'- **Conferência:** palavra a palavra, o PDF (gerado do bloco do ato) e a transcrição têm {fmt(np_)} palavras cada, sem nenhuma faltando ou sobrando.']
    integ = f'''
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
    md = fm + ficha + '# Observações da Conversão\n\n' + '\n'.join(obs) + '\n\n---\n\n# Conteúdo Integral Transcrito\n\n' + body.rstrip('\n') + '\n' + integ
    open(ACERVO + c['nome'] + '.md', 'w', encoding='utf-8').write(md)
    # reconferir no arquivo final
    n, np_, nm, f, s = conferir(pdf, ACERVO + c['nome'] + '.md')
    print(c['nome'], npag, kb, sha[:16], np_, nm, sum(f.values()), sum(s.values()))
