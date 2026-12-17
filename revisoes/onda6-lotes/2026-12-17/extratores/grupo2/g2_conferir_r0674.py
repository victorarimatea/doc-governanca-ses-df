# Conferência palavra a palavra do R6-0674 (grupo 2, lote 2026-12-17): PDF sem rodapé do SEI, cabeçalho repetido do relatório, números de página e os três e-mails omitidos, com as trocas de ligadura dos dois lados; Markdown só da seção Conteúdo, sem marcadores, imagens, texto das figuras, títulos editoriais de anexo e cabeçalho do Sumário.
import pymupdf, re, unicodedata, sys
from collections import Counter
sys.path.insert(0,'/tmp/g2w/man')
def nfc(s): return unicodedata.normalize('NFC', s)
LIG = str.maketrans({'ﬁ':'fi','ﬂ':'fl','\u202c':'','\u202d':''})
def lig(t):
    t = t.replace('OTcio','Ofício').replace('Execu\x18va','Executiva').replace('Execuva','Executiva')
    return re.sub(r'\S+', lambda m: m.group() if re.search(r'https?:|www\.|_|@', m.group()) else re.sub(r'(?<=[a-záéíóúâêôãõç])[124567](?=[a-záéíóúâêôãõç])','ti',m.group()), t)
W = lambda s: Counter(re.findall(r'\w+', s.lower()))
d = pymupdf.open('/tmp/g2w/doc.pdf')
lines = []
rem = Counter()
for p in d:
    for ln in p.get_text().split('\n'):
        s = ln.strip()
        if re.search(r'SEI 00060-00319580/2021-25 / pg\. \d+$', s): rem['rodape'] += 1; continue
        if 5 < p.number + 1 <= 28 and s in ('PROJETO HEPATITES VIRAIS - MS/OPAS/UNIVILLE', 'DISTRITO FEDERAL'): rem['cabecalho'] += 1; continue
        if 5 < p.number + 1 <= 28 and re.fullmatch(r'\d{1,2}', s): rem['numero_pagina'] += 1; continue
        lines.append(ln)
pdf = nfc(lig(' '.join(lines).translate(LIG)))
emails = re.findall(r'\(([\w.]+@gmail\.com)\)', pdf)
for e in emails: pdf = pdf.replace(e, ' ')
a = W(pdf)
omic = a.get('ο', 0); a['ο'] = 0  # marcador "Ο" (ômicron grego) dos informativos
md = open(sys.argv[1]).read()
md = md.split('# Conteúdo Integral Transcrito',1)[-1].split('# Controle de Integridade',1)[0]
# tira marcadores, imagens e texto das figuras
out = []; skip = False
for bl in md.split('\n\n'):
    if bl.startswith('_Texto da figura:_'): skip = True; continue
    if skip:
        if bl.startswith('|') or bl.startswith('"') or bl.startswith('UF Estab') or bl.startswith('- Encaminhada') : continue
        skip = False
    if bl.startswith('> [') or bl.startswith('!['): continue
    out.append(bl)
t = '\n\n'.join(out)
t = re.sub(r'\]\(#[^)]*\)', ']', t)
t = t.replace('| Item | Página (PDF) |', '').replace('[dado pessoal omitido]', '')
t = re.sub(r'^#+ Anexo — .*$', '', t, flags=re.M)
t = re.sub(r'<br>', ' ', t)
b = W(nfc(t))
f = a - b; s = b - a
print('removidos', dict(rem), 'emails', len(emails), 'omicron', omic)
print('palavras_pdf', sum(a.values()), 'palavras_md', sum(b.values()), 'faltando', sum(f.values()), 'sobrando', sum(s.values()))
print('faltando', dict(f.most_common(40))); print('sobrando', dict(s.most_common(40)))
