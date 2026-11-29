"""units2dom.py: convert anneal3 FOUND lines (D entries i,j,type; type 0 v(i,j), 1 h(i,j) [unsupported here],
2 U(e,t) = v(e,t), v(-1-e,t+1), 3 mirror v(-1-e,t), v(e,t+1)) to rules_b<b>.txt format (vertical dominoes i,j).
usage: units2dom.py found3_b<b>.txt  -> lines on stdout"""
import sys,re
for l in open(sys.argv[1]):
    m=re.match(r'(c=\d+ FOUND b=\d+ a0=\d+ ninst=\d+ it=\d+) D=(\S*) E=(\S+)',l)
    if not m: continue
    out=[]
    for t in m[2].split(';'):
        if not t: continue
        i,j,ty=map(int,t.split(','))
        if ty==0: out.append((i,j))
        elif ty==2: out+= [(i,j),(-1-i,j+1)]
        elif ty==3: out+= [(-1-i,j),(i,j+1)]
        else: raise SystemExit("horizontal domino not supported: "+l)
    print("%s D=%s E=%s"%(m[1],";".join("%d,%d"%d for d in out),m[3]))
