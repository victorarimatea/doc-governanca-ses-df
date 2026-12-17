#!/usr/bin/env python3
"""Grupo 7, lote 2026-12-17 — script auxiliar (não substitui o extrator) usado no R6-0818 (Nota Técnica 6/2024 - SES/SAIS/COAPS):
monta as células das Tabelas 1 a 3, que não têm grade desenhada, pelas posições das palavras (get_text("words")):
cada palavra vai para a coluna pela posição horizontal e para a linha pela faixa vertical do campo (faixas conferidas na imagem);
parágrafos (blocos) de uma célula separados por <br>. A tabela Markdown substitui o texto corrido que onda6_sei.py produz nessas páginas."""
import pymupdf, unicodedata
d=pymupdf.open('/home/claude/entrada/onda-6-ses-df/R6-0818.pdf')
def cells(pg, y0, y1, cols):
    """retorna lista de textos por coluna; blocos separados por <br>"""
    p=d[pg]
    words=p.get_text('words')  # x0,y0,x1,y1,w,block,line,wn
    out=[]
    for ci,(a,b) in enumerate(cols):
        sel=[w for w in words if a<=w[0]<b and y0<=(w[1]+w[3])/2<y1]
        sel.sort(key=lambda w:(w[5],w[6],w[7]))
        blocks={}
        for w in sel:
            blocks.setdefault(w[5],[]).append(w)
        parts=[]
        for bn in sorted(blocks, key=lambda k:min(w[1] for w in blocks[k])):
            ws=sorted(blocks[bn], key=lambda w:(round(w[1]),w[0]))
            # group into lines by y
            lines=[];cur=[];cy=None
            for w in ws:
                if cy is None or abs(w[1]-cy)<2.5: cur.append(w); cy=w[1] if cy is None else cy
                else: lines.append(cur); cur=[w]; cy=w[1]
            if cur: lines.append(cur)
            txt=''
            for ln in lines:
                s=' '.join(x[4] for x in sorted(ln,key=lambda w:w[0]))
                if txt and not txt.endswith('-') : txt+=' '+s
                elif txt: txt+=s if txt.endswith('-') and False else ' '+s
                else: txt=s
            parts.append(txt)
        out.append(' <br> '.join(parts))
    return out
