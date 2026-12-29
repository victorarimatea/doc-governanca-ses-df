"""Conta tema principal e total por tema (e subtemas) sobre os documentos do acervo (partes fora).
Uso: python3 contar_temas.py [--sem lista.txt]  (lista de arquivos a ignorar, para conferir a contagem anterior)"""
import glob,yaml,sys,json,collections,os
sem=set()
if '--sem' in sys.argv: sem=set(open(sys.argv[sys.argv.index('--sem')+1]).read().split())
P=collections.Counter(); T=collections.Counter(); S=collections.Counter(); n=0
for f in sorted(glob.glob('[01]*/*.md')):
    if '--PARTE-' in f or f in sem or os.path.basename(f).upper().startswith('README'): continue
    t=open(f,encoding='utf-8').read()
    if not t.startswith('---\n'): continue
    fm=yaml.safe_load(t[4:t.index('\n---',4)]) or {}
    tm=fm.get('temas') or []
    if isinstance(tm,str): tm=[tm]
    if not tm: continue
    n+=1; P[tm[0]]+=1
    for x in set(tm): T[x]+=1
    for s in (fm.get('subtemas') or []): S[s]+=1
print(json.dumps({'n':n,'P':P,'T':T,'S':S},ensure_ascii=False))
