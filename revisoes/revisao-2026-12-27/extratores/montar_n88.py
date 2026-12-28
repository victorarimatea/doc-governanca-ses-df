"""Monta o par EN/PT do IMDRF N88 (revisão semanal de 27/12/2026).
Uso: python3 -I montar_n88.py <pasta de trabalho com n88.pdf, en.md e pt.md> <acervo>
"""
import hashlib, os, re, sys
W, ACERVO = sys.argv[1], sys.argv[2]
ID = 'IMDRF-AIML-GMLP-2025'
PDF = os.path.join(W, 'n88.pdf')
raw = open(PDF, 'rb').read(); SHA = hashlib.sha256(raw).hexdigest(); TAM = format(len(raw), ',').replace(',', '.')
URLPDF = 'https://www.imdrf.org/sites/default/files/2025-02/IMDRF_AIML%20WG_GMLP_N88%20Final.pdf'
URLPAG = 'https://www.imdrf.org/documents/good-machine-learning-practice-medical-device-development-guiding-principles'
T = {
 'EN': dict(titulo='Good machine learning practice for medical device development: Guiding principles (IMDRF/AIML WG/N88 FINAL:2025)',
            idioma='Inglês (EN)', versao='Original', par=ID + '-PT.md'),
 'PT': dict(titulo='Boas práticas de aprendizado de máquina para o desenvolvimento de dispositivos médicos: Princípios orientadores (IMDRF/AIML WG/N88 FINAL:2025)',
            idioma='Português (Brasil)', versao='Tradução integral PT-BR', par=ID + '-EN.md'),
}
STATUS = 'Vigente — documento final do IMDRF (N88 FINAL:2025, de 27/01/2025); cita o N10 FINAL:2013 e o N12 FINAL:2014, já no acervo'
OBS_EN = [
 f'- **Fonte:** PDF do documento final N88 do IMDRF (9 páginas; gerado pelo Acrobat PDFMaker 11 a partir do Word em 27/01/2025), publicado no portal do IMDRF ({URLPDF}; página do documento: {URLPAG}). O portal recusa download automatizado: o Victor salvou o PDF na pasta `00-entrada` em 21/12/2026 como `IMDRF_AIML WG_GMLP_N88 Final_0.pdf` (ação ONDA7-PDFS); a cópia idêntica `IMDRF-AIML-GMLP-N88-2025.pdf` foi criada no mesmo dia, e nesta revisão uma terceira cópia idêntica, `{ID}.pdf`, com o nome-base deste par (ETAPA 6). {TAM} bytes; SHA-256 `{SHA}`. Lido pelo Claude a partir do Google Drive na revisão semanal de 27/12/2026 (Onda 7, item R7-11), pela skill de transcrição v1.22 (Fase 2, par EN/PT).',
 '- **Método:** PyMuPDF (`get_text("dict")`), linhas agrupadas pela posição vertical; parágrafo novo pelo espaço entre linhas (acima de 14 pt) e na troca de tamanho de fonte. Títulos de 30 pt com `###` (D11). Cada princípio vira item de lista numerada, com o título do princípio em negrito, como no PDF; o número do princípio, que no PDF fica numa coluna à parte, foi posto na mesma linha do texto. Hífen no fim da linha mantido (documento sem hifenização automática: "real-world", "data-driven", "fit-for-purpose"). Extrator e ajustes de forma em `revisoes/revisao-2026-12-27/extratores/imdrf_n88.py` e `imdrf_n88_ajustes.py`.',
 '- **Retirado do corpo:** o cabeçalho corrido "IMDRF/AIML WG/N88 FINAL: 2025" e o número de página (páginas 3 a 9). Sem marcador: o logotipo do IMDRF da capa e do Prefácio, a faixa decorativa do rodapé do Prefácio e a assinatura manuscrita em imagem acima de "Naoyuki YASUDA, IMDRF Chair" (critério de guarda de imagens: logotipo e elemento decorativo não são guardados). Nenhuma figura, gráfico ou tabela no documento; o Sumário da página 3 virou tabela com âncoras (D3).',
 '- **Capa:** a data "27 January 2025" fica no rodapé da página 1 e foi transcrita depois do grupo autor; o título, em quatro linhas de 30 pt, foi reunido numa só linha.',
 '- **Notas de rodapé:** as dez chamadas de nota (páginas 6 a 8) viraram sobrescritos (¹ a ¹⁰), colados à palavra anterior, como no PDF; o texto das notas 1 a 8 (página 6) e 9 e 10 (página 7) vem em `<sub>` depois do trecho da página. O princípio 7 continua na página 8; o parágrafo foi unido e as notas da página 7 ficaram depois dele (§WORD, regra 14; ETAPA 2, parágrafo partido na quebra de página).',
 '- **Grafia e estrutura do original preservadas:** o Sumário numera as seções ("1. Introduction", "2. References", "3. Guiding principles"), mas os títulos no corpo não têm número; o Prefácio anuncia "the following acknowledgement (delete inapplicable):" e não traz o texto do reconhecimento (o par N90 o traz); a contracapa diz "© Copyright 205" (o Prefácio diz 2025) e repete o texto do Prefácio com uma vírgula a mais ("All other rights are reserved, and"); o título do princípio 7 termina em ponto, os demais em dois-pontos; as referências N79 e N81 aparecem como DRAFT (o N81 tem versão FINAL:2025).',
 '- **Dados pessoais:** nenhum.',
 '- **Conferência:** palavra a palavra (`conferir_notas.py`: chamadas de nota separadas da palavra nos dois lados), o PDF, sem o cabeçalho corrido e os números de página, tem 2.097 palavras e a transcrição 2.100; nenhuma palavra do PDF falta, e as três que sobram são os cabeçalhos editoriais da tabela do Sumário ("Item", "Página", "PDF").',
 f'- **Par:** tradução integral em `{ID}-PT.md`, com a mesma estrutura (58 blocos: títulos, parágrafos, itens de lista, notas e o Sumário em tabela).',
]
OBS_PT = [
 f'- **Fonte:** tradução integral para o português do Brasil feita pelo Claude em 27/12/2026 a partir da transcrição em inglês `{ID}-EN.md` (mesmo PDF-fonte: `{ID}.pdf`, SHA-256 `{SHA}`). Tradução não oficial: o IMDRF autoriza a tradução para uso pessoal, de pesquisa, educacional ou interno, sem fim comercial, e não endossa traduções (Prefácio).',
 '- **Estrutura:** a mesma da versão em inglês, bloco a bloco (58 blocos), com as dez chamadas de nota nos mesmos lugares e o Sumário em tabela com âncoras para os títulos traduzidos.',
 '- **Termos:** "Good Machine Learning Practice (GMLP)" traduzido como Boas Práticas de Aprendizado de Máquina, mantida a sigla GMLP; "intended use/ intended purpose" como uso pretendido/finalidade pretendida; "total product life cycle" como ciclo de vida do produto; "reference standard" como padrão de referência; "dataset drift" como deriva do conjunto de dados; "overfitting" como sobreajuste (com o termo em inglês entre parênteses na primeira ocorrência); "human-AI team" como equipe humano-IA; "foundation models" como modelos de fundação. Os títulos das referências e das notas ficaram em inglês, por serem nomes de documentos. Os traços do original foram mantidos: "© Copyright 205" da contracapa e o reconhecimento anunciado e ausente no Prefácio.',
 '- **Conferência:** a versão traduzida tem 2.337 palavras; a correspondência com a versão em inglês foi conferida bloco a bloco (mesma sequência de 58 blocos, mesmos títulos e itens e as mesmas chamadas de nota em cada bloco).',
]
for lang in ('EN', 'PT'):
    t = T[lang]
    body = open(os.path.join(W, lang.lower() + '.md'), encoding='utf-8').read().rstrip('\n')
    obs = OBS_EN if lang == 'EN' else OBS_PT
    md = f"""---
id_documento: '{ID}'
titulo: '{t['titulo']}'
tipo_documental: 'Documento Técnico Final — International Medical Device Regulators Forum'
instituicao_origem: 'International Medical Device Regulators Forum (IMDRF)'
autor: 'IMDRF Artificial Intelligence/Machine Learning-enabled Working Group (AIML WG)'
data_criacao: '2025-01-27'
data_publicacao: '2025-02'
idioma: '{t['idioma']}'
status_documental: '{STATUS}'
arquivo_original: '{ID}.pdf'
fonte_externa: '{URLPDF}'
data_transcricao: '2026-12-27'
versao_transcricao: '1.0'
idioma_original: 'Inglês (EN)'
versao_idioma: '{t['versao']}'
documento_par: '{t['par']}'
temas: [ia-e-software-medico]
subtemas: []
esfera: internacional
orgao_emissor: organismo-internacional
especie: guia
natureza: referencia-externa
vigencia:
  situacao: sem-vigencia-normativa
  inicio: null
  fim: null
  verificada_em: "2026-12-27"
  fonte_verificacao: "Natureza do documento (não normativo); página do documento no portal do IMDRF"
relacoes: []
publicacao_oficial:
  publicado: false
  veiculo: "publicacao-institucional"
acesso: publico
---

# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | {t['titulo']} |
| Tipo Documental | Documento Técnico Final — International Medical Device Regulators Forum |
| Instituição de Origem | International Medical Device Regulators Forum (IMDRF) |
| Autor(es) | IMDRF Artificial Intelligence/Machine Learning-enabled Working Group (AIML WG) |
| Data de Criação | 2025-01-27 |
| Data de Publicação | 2025-02 (documento datado de 27/01/2025; pasta 2025-02 do portal do IMDRF) |
| Data de Transcrição | 2026-12-27 |
| Idioma | {t['idioma']} |
| Número de Páginas | 9 |
| Nome do Arquivo Original | {ID}.pdf |
| Link Externo de Acesso | {URLPDF} |
| Versão da Transcrição | 1.0 |

---

# Observações da Conversão

{chr(10).join(obs)}

---

# Conteúdo Integral Transcrito

{body}

---

# Controle de Integridade

## Resultado da Conversão

- Total de páginas identificadas: 9
- Total de páginas processadas: 9
- OCR utilizado: Não
- Falhas de leitura: Não
- Conteúdo parcialmente recuperado: Não

## Status da Conversão

**Conversão Completa**
"""
    open(os.path.join(ACERVO, '05-referencias-internacionais', f'{ID}-{lang}.md'), 'w', encoding='utf-8').write(md)
print(SHA, TAM)
