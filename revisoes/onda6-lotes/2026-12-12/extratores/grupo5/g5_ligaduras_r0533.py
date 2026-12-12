# Tabela de troca das ligaduras do wkhtmltopdf no R6-0533 (NT 8/2020 GESTI), grupo 5, lote 2026-12-12:
# "8" (também antes de hífen: "an8-"), "%" e U+0014 = ti; "C" = fí; "M" = tí; "<" = tti; "q" (sem u) = tt; "Cedom W" = Cedotti W. Fora de endereços.
# Uso: python3 g5_ligaduras_r0533.py <entrada.md> <saida.md>; ou fix(texto) -> (texto, Counter das trocas).
import re,sys,collections
MIN='a-záéíóúâêôãõçàü'
def fix(t, log=None):
    log = log if log is not None else collections.Counter()
    def tok(m):
        w=m.group(); o=w
        if re.search(r'https?:|hqps:|www\.|@|\.php|\.pdf|\.html|/\w+/|%[0-9A-F]{2}', w):
            w=w.replace('hqps:','https:').replace('hqp:','http:')
            if w!=o: log[(o,w)]+=1
            return w
        w=re.sub(r'(?<=[A-Za-zÀ-ú])8(?=[%s])'%MIN,'ti',w)
        w=re.sub(r'(?<![\w])8(?=[%s]{2,})'%MIN,'ti',w)
        w=re.sub(r'(?<=[a-z])8(?=-)','ti',w)
        w=re.sub(r'(?<=[A-Za-zÀ-ú])%%(?=[%s])'%MIN,'ti',w)
        w=re.sub(r'(?<=[%s])C(?=[%s])'%(MIN,MIN),'fí',w)
        w=re.sub(r'(?<![\w])C(?=s[ií]c)', 'fí', w)
        w=re.sub(r'(?<=[%s])M(?=[%s])'%(MIN,MIN),'tí',w)
        w=re.sub(r'(?<=[%s])<'%MIN,'tti',w)
        w=re.sub(r'(?<=[A-Za-z])q(?=[a-z])(?!u)','tt',w)
        if w!=o: log[(o,w)]+=1
        return w
    t=re.sub(r'\S+',tok,t)
    for a,b in [('\x14','ti'),('Cedom W','Cedotti W'),(' Mpicos ',' típicos ')]:
        n=t.count(a)
        if n: log[(a,b)]+=n; t=t.replace(a,b)
    return t, log
if __name__=='__main__':
    t=open(sys.argv[1]).read(); t,log=fix(t)
    open(sys.argv[2],'w').write(t)
    for (a,b),n in sorted(log.items()): print(n,a,'->',b)
