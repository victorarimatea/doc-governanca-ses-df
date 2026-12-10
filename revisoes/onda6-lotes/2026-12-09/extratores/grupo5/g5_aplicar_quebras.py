"""Aplica as quebras listadas por quebras.py quando o corpo tem as duas linhas juntas no mesmo parágrafo."""
import subprocess, sys, re
pdf, md = sys.argv[1], sys.argv[2]
out = subprocess.run(['python3', '/home/claude/onda6/extratores/grupo5/g5_quebras.py', pdf], capture_output=True, text=True).stdout
t = open(md).read(); n = 0
for ln in out.splitlines():
    m = re.match(r"p\d+ \.\.\.(.*) \|\| (.*)$", ln)
    a, b = eval(m.group(1)), eval(m.group(2))
    a = a.replace('\xa0', ' ').strip(); b = b.replace('\xa0', ' ').strip()
    tt = t.replace('\xa0', ' ')
    key = a + ' ' + b
    if key in tt:
        i = tt.index(key); t = t[:i + len(a)] + '\n\n' + t[i + len(a) + 1:]; n += 1
        print('quebra:', a[-30:], '||', b[:30])
open(md, 'w').write(t); print(n, 'quebras')
