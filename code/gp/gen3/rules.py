"""RULES dict (bfamily.py format: {b: {c: (patch cells, (end1, end2))}}) from gen3/rules_b<b>.txt (anneal output)."""
import re,os,glob
RULES={}; A0={}
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rules_b*.txt'))):
    for l in open(f):
        mm=re.match(r'c=(\d+) FOUND b=(\d+) a0=(\d+) .*D=(\S*) E=(\S+)',l)
        if not mm: continue
        c,b,a0=int(mm[1]),int(mm[2]),int(mm[3])
        D=[tuple(map(int,t.split(','))) for t in mm[4].split(';') if t]; E=[tuple(map(int,t.split(','))) for t in mm[5].split(';')]
        RULES.setdefault(b,{})[c]=([(i,j+h) for i,j in D for h in (0,1)],(E[0],E[1])); A0[(b,c)]=a0
