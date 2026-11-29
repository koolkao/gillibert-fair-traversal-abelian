"""dec.py: helper for protoT.py, the sigma/tau path of a row-only rule (D = {}) with ends p, q, built by gen2/ftpath.py."""
import sys
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gen2'))
from ftpath import build
from math import gcd
def rule(b,a,p,q):
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; X=lambda c:(c[0]+c[1]*k)%m
    R=list(range(m-a,m)); G,sp=build(m,k,R,X(p),X(q))
    if G[0]!=('O',X(q)): G=G[::-1]
    return m,k,[(x,s=='I') for s,x in G]
def tokens(Y,m):
    i=0; T=[]
    while i<len(Y):
        x,s=Y[i]
        if i+3<len(Y) and not s and Y[i+1]==(x,True) and Y[i+2][1] and Y[i+3]==(Y[i+2][0],False):
            T.append(('c',x,Y[i+2][0])); i+=4
        elif i+4<len(Y) and not s and Y[i+1]==(x,True) and Y[i+2][1] and Y[i+3][1] and Y[i+4]==(Y[i+3][0],False):
            T.append(('J',x,Y[i+2][0],Y[i+3][0])); i+=5
        else:
            T.append(('o',x)); i+=1
    return T
def group(T,m):
    # group columns into bands: consecutive columns with same D=(z-y)%m or (y-z)%m... treat band = run where lower-chain cells step by +-1
    out=[]
    for t in T:
        if out and t[0]=='c' and out[-1][0]=='band':
            g=out[-1]; last=g[-1]
            # neighbor column: either y or z adjacent to previous exit
            prev_exit=last[2]
            if (t[1]-prev_exit)%m in (1,m-1):
                D1=(last[2]-last[1])%m; D2=(t[2]-t[1])%m
                if D1 in (D2,(m-D2)%m):
                    g.append(t); continue
        if out and t[0]=='o' and out[-1][0]=='run' and (t[1]-out[-1][-1][1])%m in (1,m-1):
            out[-1].append(t); continue
        if t[0]=='c': out.append(['band',t])
        elif t[0]=='o': out.append(['run',t])
        else: out.append(['J',t])
    return out
def show(b,a,p,q):
    m,k,Y=rule(b,a,p,q)
    print("b",b,"a",a,"m",m,"k",k,"m-k",m-k)
    for g in group(tokens(Y,m),m):
        if g[0]=='band':
            cs=g[1:]; lo=[min(c[1],c[2]) for c in cs]
            D=[(c[2]-c[1])%m for c in cs]
            print("band n=%d first=(%d->%d) last=(%d->%d) min=%d max=%d"%(len(cs),cs[0][1],cs[0][2],cs[-1][1],cs[-1][2],min(lo),max(lo)), "D",sorted(set(D)))
        elif g[0]=='run': print("run n=%d %d..%d"%(len(g)-1,g[1][1],g[-1][1]))
        else: print("J",g[1:])
if __name__=="__main__":
    fam=sys.argv[1]; b=int(sys.argv[2]); s=int(sys.argv[3])
    if fam=='T1': c=(b+1)//3; a=c+2*b*s; p=(-2,b-c); q=(-1,c)
    else: c=(b-3)//3; a=c+2*b*s; p=(-2,b-c-1); q=(-1,c+1)
    show(b,a,p,q)
