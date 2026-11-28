"""Check rules_b<b>.txt independently of anneal.c: for each class c of a mod 2b, every a >= 3 in the class with a <= AMAX
is rebuilt by gen2/ftpath.build (all 2m vertices distinct, every edge, 3*spokes >= 2m-1). Exits nonzero if a class is
missing or any check fails. usage: checkrules.py b AMAX [pyAMAX]"""
import sys,re,subprocess,math
sys.path.insert(0,'../gen2'); from ftpath import build
b=int(sys.argv[1]); AMAX=int(sys.argv[2]); PYMAX=int(sys.argv[3]) if len(sys.argv)>3 else AMAX
rules={}; bad_lines=False
for l in open('rules_b%d.txt'%b):
    mm=re.match(r'c=(\d+) FOUND b=\d+ a0=(\d+) .*D=(\S*) E=(\S+)',l)
    if not mm: print("MISSING",l.strip()); bad_lines=True; continue
    c,a0,D,E=int(mm[1]),int(mm[2]),mm[3],mm[4]
    D=[tuple(map(int,t.split(','))) for t in D.split(';') if t]; E=[tuple(map(int,t.split(','))) for t in E.split(';')]
    rules[c]=(a0,D,E)
bad=[];n=0
for c,(a0,D,E) in sorted(rules.items()):
    for a in range(c if c>=3 else c+2*b,AMAX+1,2*b):
        m=a*a+b*b; k=(-a*pow(b,-1,m))%m; assert (k*k+1)%m==0
        x=lambda ij:(ij[0]+ij[1]*k)%m
        R=list(range(m-a,m))+[x((i,j+h)) for i,j in D for h in (0,1)]
        n+=1
        if a>PYMAX: continue
        try:
            assert len(set(R))==len(R),"overlap"
            P,sp=build(m,k,R,x(E[0]),x(E[1])); assert sp==m-len(R) and 3*sp>=2*m-1,"spokes"
        except AssertionError as e: bad.append((c,a,str(e)))
print("b=%d classes=%d instances=%d (python-checked a<=%d) failures:"%(b,len(rules),n,PYMAX),bad)
import math as _m
need=[c for c in range(1,2*b,2) if _m.gcd(c,b)==1]
miss=[c for c in need if c not in rules]
if miss: print("MISSING CLASSES",miss)
sys.exit(1 if (bad or miss or bad_lines) else 0)
