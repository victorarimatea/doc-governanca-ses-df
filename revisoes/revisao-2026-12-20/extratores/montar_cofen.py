"""Resolução Cofen nº 766/2024 (R7-14): Markdown a partir do PDF do SEI/Cofen."""
import hashlib, os, shutil, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from conferir import palavras
import pymupdf

W = os.path.join(os.path.dirname(__file__), '..', 'cofen') + '/'
R = '<acervo>/06-resolucoes-conselhos-profissionais/'
NOME = 'RESOLUCAO-COFEN-766-2024-ATENCAO-DOMICILIAR'
URL_PAG = 'https://www.cofen.gov.br/resolucao-cofen-no-766-de-05-de-novembro-de-2024/'
URL_PDF = 'https://www.cofen.gov.br/wp-content/uploads/2024/11/Resolucao-Cofen-no-766-2024-Aprova-as-normas-e-diretrizes-para-atuacao-da-Equipe-de-Enfermagem-na-Atencao-Domiciliar.pdf'
URL_DOU = 'https://www.cofen.gov.br/wp-content/uploads/2024/11/Resolucao-766-2024.pdf'


def fmt(n): return format(n, ',').replace(',', '.')


shutil.copy(W + 'sei766.pdf', W + NOME + '.pdf')
raw = open(W + NOME + '.pdf', 'rb').read(); sha = hashlib.sha256(raw).hexdigest(); kb = round(len(raw) / 1024)
dou = open(W + 'Resolucao-766-2024.pdf', 'rb').read(); sha_dou = hashlib.sha256(dou).hexdigest()
d = pymupdf.open(W + NOME + '.pdf')
txt = []
for i, p in enumerate(d):
    if i == 3: continue
    for l in p.get_text().split('\n'):
        if re.match(r'^(05/11/2024, 12:25|SEI/COFEN - 0453284 - Resolução|https://sei\.cofen\.gov\.br/sei/controlador\.php\?acao=documento_imprimir_web.*|\d/4)$', l): continue
        txt.append(l)
body = open(W + 'cofen766.body.md', encoding='utf-8').read().rstrip('\n')
a, b = palavras('\n'.join(txt)), palavras(body)
assert a == b
N = sum(a.values())
TIT = 'Resolução Cofen nº 766, de 5 de novembro de 2024 — Aprova as normas e diretrizes para atuação da Equipe de Enfermagem na Atenção Domiciliar'
AUT = 'Conselho Federal de Enfermagem (Cofen), assinada por Manoel Carlos Neri da Silva, Presidente, e Vencelau Jackson da Conceição Pantoja, Primeiro-Secretário'
fm = f'''---
id_documento: {NOME}
titulo: "{TIT}"
tipo_documental: Resolução
instituicao_origem: Conselho Federal de Enfermagem (Cofen)
autor: "{AUT}"
data_criacao: "2024-11-05"
data_publicacao: "2024-11-06"
idioma: Português (Brasil)
status_documental: "Vigente. Em vigor desde a publicação (art. 7º); revoga a Resolução Cofen nº 464/2014. Página da norma no portal do Cofen e busca no portal em 20/12/2026: sem alteração nem revogação; citada (\\"ou outra que sobrevier\\") pelas Resoluções Cofen nº 787/2025 (lesões cutâneas) e nº 813/2026 (podiatria clínica), que não a alteram"
arquivo_original: "{NOME}.pdf"
fonte_externa: "{URL_PAG}"
data_transcricao: "2026-12-20"
versao_transcricao: "1.0"
temas: [atencao-domiciliar, etica-e-exercicio-profissional]
subtemas: []
esfera: federal
orgao_emissor: cofen
especie: resolucao
natureza: normativa
vigencia:
  situacao: vigente
  inicio: "2024-11-06"
  fim: null
  verificada_em: "2026-12-20"
  fonte_verificacao: "Portal do Cofen (página da norma, sem nota de alteração, e busca por atos que a citam), 20/12/2026"
relacoes:
  - {{tipo: revoga, referencia: "Resolução Cofen nº 464/2014", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Lei nº 5.905/1973", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Resolução Cofen nº 726/2023 (Regimento da Autarquia)", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Lei nº 7.498/1986", alvo: "LEI-FEDERAL-7498-1986-EXERCICIO-DA-ENFERMAGEM", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Decreto nº 94.406/1987", alvo: "DECRETO-FEDERAL-94406-1987-REGULAMENTA-LEI-7498-1986", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Lei nº 8.080/1990", alvo: "LEI-FEDERAL-8080-1990-LEI-ORGANICA-DA-SAUDE", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Lei nº 10.424/2002", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Resolução Cofen nº 270/2002", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Resolução Cofen nº 735/2024", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Resolução Cofen nº 736/2024", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Resolução Cofen nº 564/2017 (Código de Ética dos Profissionais de Enfermagem)", alvo: "RESOLUCAO-COFEN-564-2017-CODIGO-DE-ETICA-DA-ENFERMAGEM", dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Resolução Cofen nº 754/2024", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "RDC ANVISA nº 11/2006", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria GM/MS nº 2.029/2011", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria GM/MS nº 2.488/2011", alvo: null, dispositivo: null}}
  - {{tipo: fundamenta-se-em, referencia: "Portaria GM/MS nº 3.005/2024", alvo: null, dispositivo: null}}
publicacao_oficial:
  publicado: true
  veiculo: "DOU nº 215, de 06/11/2024, Seção 1, p. 118"
acesso: publico
---
'''
ficha = f'''# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | {TIT} |
| Tipo Documental | Resolução |
| Instituição de Origem | Conselho Federal de Enfermagem (Cofen) |
| Autor(es) | {AUT} |
| Data de Criação | 2024-11-05 |
| Data de Publicação | 2024-11-06 (DOU nº 215, de 06/11/2024, Seção 1, p. 118) |
| Data de Transcrição | 2026-12-20 |
| Idioma | Português (Brasil) |
| Número de Páginas | {d.page_count} |
| Nome do Arquivo Original | {NOME}.pdf |
| Link Externo de Acesso | {URL_PAG} |
| Processo e documento SEI | Processo nº 00196.002247/2024-04 · SEI nº 0453284 (SEI/Cofen) |
| Versão da Transcrição | 1.0 |

---

'''
obs = f'''# Observações da Conversão

- **Fonte:** PDF da resolução publicado pelo Cofen na página da norma ({URL_PAG}), link "Resolução Cofen nº 766/2024" ({URL_PDF}), baixado da nuvem em 20/12/2026, às 23h05 (horário de Brasília). É o documento SEI/Cofen nº 0453284 impresso pelo Chrome 130 (Skia/PDF) em 05/11/2024, às 12:25; {d.page_count} páginas, {kb} KB, SHA-256 `{sha}`. A página do portal, que tem o mesmo texto em HTML, foi aberta no navegador do aplicativo Claude no computador do Victor para conferir a vigência; o portal recusa o shell da nuvem (resposta 418), mas os arquivos de `wp-content/uploads` baixam.
- **Publicação oficial:** DOU nº 215, de quarta-feira, 6 de novembro de 2024, Seção 1, p. 118, segundo o PDF da página do DOU também publicado pelo Cofen ("Publicação no Diário Oficial da União", {URL_DOU}; 1 página, SHA-256 `{sha_dou}`). Esse PDF não foi transcrito: a mesma página traz outros atos.
- **Método (§SEI e §WEB da skill v1.20, aplicados ao SEI do Cofen):** extração com PyMuPDF (`get_text("dict")`), com o extrator `revisoes/revisao-2026-12-20/extratores/cofen_sei.py`; parágrafo novo no recuo da primeira linha ou no espaço entre linhas; hífen no fim da linha mantido (página impressa pelo navegador: "ENF-" + "IR"); endereço partido em duas linhas unido. As duas assinaturas, lado a lado no PDF, ficaram em sequência (esquerda e depois direita), com nome, registro no Coren e cargo, como no documento (agentes públicos no exercício da função, ETAPA 4, Dados pessoais).
- **Retirado do corpo:** o cabeçalho e o rodapé de impressão do navegador ("05/11/2024, 12:25", "SEI/COFEN - 0453284 - Resolução", endereço de impressão e "n/4"); a página 4 inteira ("Referência: Processo nº 00196.002247/2024-04", "SEI nº 0453284" e o endereço e o telefone do Cofen), com processo e documento SEI na Ficha Técnica (§SEI, regras 5 e 6). O brasão do topo da página 1 e os dois selos de assinatura eletrônica e o código QR da página 3 não receberam marcador (§SEI, regra 4). O texto de autenticação (código verificador e CRC) ficou no corpo (§SEI, regra 5).
- **Grafia do original preservada:** "12 julho de 1973" sem "de"; o preâmbulo termina em ponto antes dos considerandos; "Portaria Nº 2.488, de 21 e outubro 2011"; "Portaria GM/MS 3005 de 2024 que, altera"; "§1º" sem espaço e "§ 1º" com espaço no art. 5º; "Resolução Cofennº 736/2024" colado (art. 4º); "associado com" (dois espaços no PDF, normalizados); art. 2º, VII, termina em ponto e vírgula.
- **Vigência (20/12/2026):** a página da norma no portal do Cofen não traz nota de alteração ou revogação; a busca do portal por "766" achou só a própria resolução, a Resolução Cofen nº 464/2014 ("REVOGADA PELA RESOLUÇÃO COFEN Nº 766/2024"), o Parecer nº 1/2024/COFEN/CAMTEC/CTEGNENF e as Resoluções Cofen nº 787/2025 e nº 813/2026, que só a citam nos considerandos.
- **Entrada no acervo:** Onda 7 do `ROADMAP-ACERVO.md` (R7-14; item médio do 1º ciclo da busca temática, aprovado pelo Victor em 04/12/2026, BT2612-M4), transcrita na revisão semanal de 20/12/2026. A data da norma é 05/11/2024 (o roadmap dizia 23/08/2024).
- **Dados pessoais:** nenhum além de nome, registro profissional e cargo dos dois signatários.
- **Conferência palavra a palavra:** PDF (páginas 1 a 3, sem o cabeçalho e o rodapé de impressão) × Conteúdo Integral Transcrito: {fmt(N)} palavras nos dois, nenhuma faltando e nenhuma sobrando.

---

# Conteúdo Integral Transcrito

'''
integ = f'''

---

# Controle de Integridade

## Resultado da Conversão

- Total de páginas identificadas: {d.page_count}
- Total de páginas processadas: {d.page_count}
- OCR utilizado: Não
- Falhas de leitura: Não
- Conteúdo parcialmente recuperado: Não
- Conferência palavra a palavra (PDF × Conteúdo Integral Transcrito): PDF {fmt(N)} · MD {fmt(N)} · faltando 0 · sobrando 0

## Status da Conversão

**Conversão Completa**
'''
open(R + NOME + '.md', 'w', encoding='utf-8').write(fm + ficha + obs + body + integ)
print(NOME, d.page_count, kb, sha[:16], N)
