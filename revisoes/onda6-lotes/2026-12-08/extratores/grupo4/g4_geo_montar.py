#!/usr/bin/env python3
"""Rotina de revisão do grupo 4 (lote 2026-12-08), não é extrator: monta o corpo das notas de
critérios de encaminhamento da GEO (Gerência de Serviços de Odontologia, NT 25 a 32/2024) a
partir da saída do `ferramentas/onda6_sei.py`.

Uso:
    python3 g4_geo_montar.py <arquivo.pdf> <corpo_do_onda6_sei.md> <saida.md>

Passos (todos conferidos depois, à mão, contra a imagem das páginas):
1. retira o rodapé que o SEI grava em cada página do PDF exportado pelo wkhtmltopdf
   ("Nota Técnica 25 (154453803) SEI 00060-00499436/2024-14 / pg. 1"), que o extrator deixa
   colado ao texto, e une o parágrafo que ele partia (linha anterior sem pontuação final);
   as linhas retiradas vão para <saida.md>.removidos, para a conferência;
2. marca os títulos (D11): as faixas numeradas "1. CONTEXTO", "2. RELATO", "3. CONCLUSÃO"
   com ### e os subtítulos em negrito e caixa alta (DO OBJETIVO, CONDIÇÕES DE ENCAMINHAMENTO,
   CLASSIFICAÇÃO DE RISCO, VIGÊNCIA etc.) com ####;
3. troca o trecho do quadro de classificação de risco (lido em linhas soltas, com as cores
   misturadas aos critérios) pelo quadro refeito da grade do PDF por g4_tabela_risco.py, em
   blocos (D1: cor em negrito e critérios em lista), conferindo que as palavras do trecho
   trocado e do quadro refeito são as mesmas;
4. une parágrafos partidos por quebra de página ou de linha que o extrator separou: nota de
   rodapé do quadro ("¹Síndrome…") em três linhas, ano da referência ("Ministério da Saúde," /
   "2018. 342 p."), "17 de setembro de" / "2015." da assinatura e o e-mail sozinho depois de
   "por meio do email:".
"""
import re, sys
from collections import Counter
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g4_tabela_risco as T

RODAPE = re.compile(r'\s*Nota Técnica \d+[^\n]*?\(\d+\)\s+SEI [\d./-]+ / pg\. \d+\s*')
SECOES = re.compile(r'^(\d\.)\s+(CONTEXTO|RELATO|CONCLUSÃO)(?:\s+(DO OBJETIVO))?\s*$')
SUBT = ['DO OBJETIVO', 'DO CONTEÚDO', 'CONDIÇÕES DE ENCAMINHAMENTO', 'PARAMETRIZAÇÃO MÍNIMA DO ATENDIMENTO',
        'CLASSIFICAÇÃO DE RISCO', 'ORIENTAÇÕES A SEREM REPASSADAS AOS PACIENTES (incluir no Preparo)',
        'VIGÊNCIA', 'CONSIDERAÇÕES FINAIS', 'ELABORADORES', 'REFERÊNCIAS BIBLIOGRÁFICAS']
FIM = re.compile(r'[.:;!?)]$')


def palavras(s):
    s = re.sub(r'[*#]', ' ', s)
    s = re.sub(r'^\s*- ', ' ', s, flags=re.M)
    return Counter(re.findall(r'\w+', s.lower()))


def main(pdf, corpo, saida):
    pars = [p.strip() for p in open(corpo, encoding='utf-8').read().split('\n\n') if p.strip()]
    removidos = []
    # 1. rodapé do SEI
    out = []
    for p in pars:
        m = RODAPE.search(p)
        if m:
            removidos.append(m.group(0).strip())
            resto = (p[:m.start()] + ' ' + p[m.end():]).strip()
            if not resto:
                continue
            if m.start() == 0 and out and not FIM.search(out[-1]) and not out[-1].startswith('#'):
                out[-1] = out[-1] + ' ' + resto
                continue
            p = resto
        out.append(p)
    pars = out
    # parágrafo partido pela página que ficou separado do rodapé (linha anterior sem pontuação
    # final e seguinte começando por minúscula)
    out = []
    for p in pars:
        if out and not FIM.search(out[-1]) and re.match(r'^[a-zà-ú]', p) and not out[-1].startswith('#'):
            out[-1] += ' ' + p
        else:
            out.append(p)
    pars = out
    # 2. títulos
    out = []
    for p in pars:
        m = SECOES.match(p)
        if m:
            out.append(f'### {m.group(1)} {m.group(2)}')
            if m.group(3):
                out.append(f'#### {m.group(3)}')
            continue
        if p in SUBT:
            out.append('#### ' + p)
            continue
        out.append(p)
    pars = out
    # 3. quadro de classificação de risco
    blocos = T.quadro(pdf)
    if blocos:
        i0 = pars.index('#### CLASSIFICAÇÃO DE RISCO')
        i1 = next(i for i in range(i0 + 1, len(pars)) if pars[i].startswith('#### ORIENTAÇÕES') or pars[i].startswith('¹'))
        velho = '\n'.join(pars[i0 + 1:i1])
        novo = T.markdown(blocos).strip()
        dv, dn = palavras(velho), palavras(novo)
        print('quadro: palavras no trecho trocado', sum(dv.values()), 'no quadro refeito', sum(dn.values()),
              'faltando', dict(dv - dn), 'sobrando', dict(dn - dv))
        pars = pars[:i0 + 1] + [novo] + pars[i1:]
    # 4. junções
    out = []
    for p in pars:
        if out and (re.match(r'^\d{4}\. \d+ p\.', p) or p == '2015.' or
                    (re.match(r'^[\w.-]+@[\w.-]+$', p) and out[-1].endswith(':')) or
                    (out[-1].startswith('¹') and re.match(r'^[a-zà-ú]', p))):
            out[-1] += ' ' + p
        else:
            out.append(p)
    pars = out
    txt = '\n\n'.join(pars) + '\n'
    open(saida, 'w', encoding='utf-8').write(txt)
    open(saida + '.removidos', 'w', encoding='utf-8').write('\n'.join(removidos) + ('\n' if removidos else ''))
    print('rodapés do SEI retirados:', len(removidos))


if __name__ == '__main__':
    main(*sys.argv[1:4])
