#!/usr/bin/env python3
"""Recorte da Lei nº 7.210/1984 (R9-140): Título II, Capítulo II — Da Assistência (arts. 10 a 27).

Corta o HTML montado da página inteira nos mesmos pontos do recorte do .md, gera o PDF do recorte
com a mesma folha de estilo do onda9_planalto.py (importado, sem alteração) e converte o recorte
em corpo Markdown com o mesmo conversor.

Uso: python3 recorte.py <pagina.html> <saida-recorte.html> <saida-recorte.pdf> <saida-recorte-corpo.md>
"""
import sys
sys.path.insert(0, '/home/claude/doc-governanca-ses-df/ferramentas')
import onda9_planalto as op  # noqa: E402
from bs4 import BeautifulSoup, Tag  # noqa: E402

URL = 'https://www.planalto.gov.br/ccivil_03/leis/l7210.htm'


def p_da_ancora(soup, nome):
    a = soup.find('a', attrs={'name': nome})
    return a.find_parent('p')


def p_com_texto(soup, texto, depois=None):
    for p in soup.find_all('p'):
        if texto in p.get_text(' '):
            return p
    raise SystemExit(f'não achei: {texto}')


def remover_entre(soup, ini, fim):
    """Remove tudo o que fica, na ordem do documento, de `ini` (inclusive) até `fim` (exclusive).
    `fim=None` remove até o fim do documento."""
    ordem = list(soup.descendants)
    pos = {id(x): k for k, x in enumerate(ordem)}
    a = pos[id(ini)]
    b = pos[id(fim)] if fim is not None else len(ordem)
    fim_anc = set()
    if fim is not None:
        fim_anc = {id(x) for x in fim.parents} | {id(fim)}
    sel, sel_ids = [], set()
    for k in range(a, b):
        x = ordem[k]
        if id(x) in fim_anc:
            continue  # contém o marcador do fim: fica (só os filhos anteriores saem)
        if any(id(par) in sel_ids for par in x.parents):
            continue
        if isinstance(x, Tag) and x.name in ('body', 'html'):
            continue
        sel.append(x); sel_ids.add(id(x))
    for x in sel:
        x.extract()
    return len(sel)


def main(entrada, html_out, pdf_out, md_out):
    soup = BeautifulSoup(open(entrada, encoding='utf-8').read(), 'lxml')
    # marcadores, achados antes de cortar
    t1 = p_da_ancora(soup, 'tituloi')               # TÍTULO I (arts. 1º a 4º saem)
    t2 = p_da_ancora(soup, 'tituloii')              # TÍTULO II (rótulo fica)
    c1 = p_da_ancora(soup, 'tituloiicapituloi')     # CAPÍTULO I (arts. 5º a 9º-A saem)
    c2 = p_da_ancora(soup, 'tituloiicapituloii')    # CAPÍTULO II (fica)
    c3 = p_da_ancora(soup, 'tituloiicapituloiii')   # CAPÍTULO III em diante (sai até o fecho)
    fecho = p_com_texto(soup, 'Brasília, 11 de julho')
    anexo = p_com_texto(soup, 'Download para')      # link do anexo e o "*" depois da frase do DOU
    n = [remover_entre(soup, t1, t2), remover_entre(soup, c1, c2), remover_entre(soup, c3, fecho),
         remover_entre(soup, anexo, None)]
    print('nós retirados por corte:', n)
    open(html_out, 'w', encoding='utf-8').write(op.nfc(str(soup)))
    from weasyprint import HTML, CSS as WCSS
    HTML(filename=html_out, base_url=URL).write_pdf(pdf_out, stylesheets=[WCSS(string=op.CSS)])
    import pymupdf
    print('páginas do PDF do recorte:', pymupdf.open(pdf_out).page_count)
    op.converter(html_out, md_out)


if __name__ == '__main__':
    main(*sys.argv[1:5])
