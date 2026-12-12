"""Script auxiliar do grupo 1 do lote de 12/12/2026 (não é cópia ajustada de extrator do repositório):
desfaz a ligadura "ti" que a fonte Calibri do SEI exportada pelo wkhtmltopdf grava como "E" ou "."
dentro de palavras (fora de endereços eletrônicos). Usado na obra R6-0573."""
"""Ligadura "ti" que o wkhtmltopdf grava como "E" ou "." (fonte Calibri do SEI)."""
import re
def corrige(s, extras=()):
    s = s.translate(str.maketrans({'ﬁ': 'fi', 'ﬂ': 'fl'}))
    def tok(m):
        w = m.group(0)
        if re.search(r'/|@|www|http|\.(br|com|gov|org)\b', w):
            return w
        w = re.sub(r'(?<=[a-zà-úU])E(?=[a-zà-ú])', 'ti', w)
        w = re.sub(r'(?<=[a-zà-ú])\.(?=[a-zà-ú])', 'ti', w)
        return w
    s = re.sub(r'\S+', tok, s)
    for a, b in extras:
        s = re.sub(a, b, s)
    return s
