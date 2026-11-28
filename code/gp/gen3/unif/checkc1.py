"""Independent check of c1rules.py (no anneal.c): for even b in [B1,B2] and each class a = 1, b-1, b+1, 2b-1 (mod 2b),
every a >= 3 in the class with a <= AMAX is rebuilt by gen2/ftpath.build (all 2m vertices distinct, every edge, spokes
= m - |R| >= (2m-1)/3).  usage: checkc1.py B1 B2 AMAX"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gen2')); from ftpath import build
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from c1rules import rule
B1,B2,AMAX=map(int,sys.argv[1:4]); bad=[]; n=0
for b in range(B1+(B1%2),B2+1,2):
    for cl in (1,b-1,b+1,2*b-1):
        D,E=rule(b,cl)
        for a in range(cl if cl>=3 else cl+2*b,AMAX+1,2*b):
            m=a*a+b*b; k=(-a*pow(b,-1,m))%m; assert (k*k+1)%m==0
            x=lambda ij:(ij[0]+ij[1]*k)%m
            R=list(range(m-a,m))+[x((i,j+h)) for i,j in D for h in (0,1)]; n+=1
            if len(set(R))!=len(R): bad.append((b,a,'overlap')); continue
            try: P,sp=build(m,k,R,x(E[0]),x(E[1]))
            except AssertionError as e: bad.append((b,a,str(e))); continue
            if len(P)!=2*m or len(set(P))!=2*m or sp!=m-len(R) or 3*sp<2*m-1: bad.append((b,a,'path/spokes'))
    print("b=%d done n=%d bad=%d"%(b,n,len(bad)),flush=True)
print("TOTAL instances=%d failures:"%n,bad); sys.exit(1 if bad else 0)
