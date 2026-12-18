#!/usr/bin/env python3
"""Grupo 2, lote de 18/12/2026 — retira a marca d'água "REVOGADO" dos PDFs da página de
protocolos revogados da CPPAS (arquivos "-marcado-pdf"), antes do onda6_word.py.

Uso: python3 g2_tirar_marca_revogado.py <entrada.pdf> <saida.pdf>

A marca foi acrescentada depois da geração do PDF (iLovePDF) como o ÚLTIMO fluxo de conteúdo
de cada página: "Q q /gsN gs ... sc BT /FN 100 Tf <matriz girada 45°> Tm (...) Tj ET Q".
O script troca só esse fluxo por "Q\n" (mantém o equilíbrio do "q" do primeiro fluxo),
sem tocar no texto do documento. Imprime as páginas onde achou a marca. O PDF original
não é alterado; a saída é uma cópia de trabalho usada para a extração e a conferência.
"""
import re, sys
import pymupdf

PAT = re.compile(rb'^Q\s*q\s*/\w+ gs\s*/DeviceRGB cs\s*[\d.]+ [\d.]+ [\d.]+ sc\s*BT\s*/\w+ (\d+(?:\.\d+)?) Tf\s*'
                 rb'(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) [-\d.]+ [-\d.]+ Tm\s*\(.*\) Tj\s*ET\s*Q\s*$', re.S)

def main():
    src, dst = sys.argv[1], sys.argv[2]
    doc = pymupdf.open(src)
    achadas = []
    for page in doc:
        cs = page.get_contents()
        if not cs:
            continue
        x = cs[-1]
        s = doc.xref_stream(x)
        m = PAT.match(s)
        if m and float(m.group(1)) >= 40 and abs(float(m.group(3))) > 0.3:
            doc.update_stream(x, b'Q\n')
            achadas.append(page.number + 1)
    doc.save(dst)
    print(f'marca retirada em {len(achadas)} de {len(doc)} páginas: {achadas}')

if __name__ == '__main__':
    main()
