"""Check Fable's explicit paths (reviews/gp-uniform-fable-proof-CD.md, Theorems C0, C2, D0, D2) for rules (C) a = 1, (D) a = 2b-1 mod 2b:
build the cell sequence from the block tables and check it is the sigma/tau path of the rule (c1rules.rule, built by
../../gen2/ftpath.build with R = row [m-a, m) plus the D cells): a permutation of the non-R cells, starting at one end,
ending at the other, alternating sigma, tau.  Cells (i,j) -> i + j k mod m; (i; v,r) is row j = v b + r.
usage: fableCD.py BMAX SMAX      (C: a = 2 s b + 1, s >= 1;  D: a = (2 s + 2) b - 1, s >= 0)"""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fableAB import band
from c1rules import rule
def check(b,a,cells):
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gen2')); from ftpath import build
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; X=lambda c:(c[0]+c[1]*k)%m
    D,E=rule(b,a%(2*b))
    R=list(range(m-a,m))+[X((i,j+e)) for (i,j) in D for e in (0,1)]
    P=[X(c) for c in cells]
    if len(set(R))!=len(R): return "R not distinct"
    if len(P)!=m-len(R) or len(set(P))!=len(P) or set(P)&set(R): return "not a permutation of non-R cells (len %d need %d, distinct %d, in R %d)"%(len(P),m-len(R),len(set(P)),len(set(P)&set(R)))
    ends={X(e) for e in E}
    if {P[0],P[-1]}!=ends: return "path ends %s, rule ends %s"%((P[0],P[-1]),sorted(ends))
    try: G,sp=build(m,k,R,X(E[0]),X(E[1]))
    except AssertionError as e: return "rule fails: "+str(e)
    if G[0]!=('O',P[0]): G=G[::-1]
    order=[]; seen=set()
    for t in range(len(G)-1):
        if G[t][1]==G[t+1][1] and G[t][0]!=G[t+1][0] and G[t][1] not in seen: order.append(G[t][1]); seen.add(G[t][1])
    if order==P: return "OK"
    d=next((t for t in range(min(len(order),len(P))) if order[t]!=P[t]),None)
    return "differs from the rule path at index %s of %d"%(d,len(P))
L_=lambda lo,hi: range(lo,hi+1)          # rightwards lo..hi
R_=lambda hi,lo: range(hi,lo-1,-1)       # leftwards hi..lo
def sweep(b,a,c,rows,colsof,first_bottom_iff):
    """rows(v) -> (bottom,top); colsof(v) -> column iterable; first_bottom_iff(i,v) -> bottom cell first."""
    out=[]
    for v,cols in colsof:
        bot,top=rows(v)
        out+=band(cols,top,bot,lambda i,v=v:not first_bottom_iff(i,v))
    return out
def band0(cols,top_first):
    out=[]
    for i in cols: out+= [(i,-1),(i,1)] if top_first(i) else [(i,1),(i,-1)]
    return out
# ---------------- rule (C): a = c b + 1 ----------------
def GC(b,a,c,t):
    cell=lambda i,v,r:(i,v*b+r)
    def Cband(r,par):  # leftwards over -2..-a (v=0), all (1..c-1), -1..1-b (v=c); bottom first iff i+v = par mod 2
        cols=[(0,R_(-2,-a))]+[(v,R_(-1,-a)) for v in range(1,c)]+[(c,R_(-1,1-b))]
        return sweep(b,a,c,lambda v:(v*b+r,v*b+r+1),cols,lambda i,v:(i+v)%2==par)
    return [cell(-b,c,t),cell(-b,c,t+3)]+Cband(t+2,0)+Cband(t,1)+[cell(-1,0,t),cell(-1,0,t+3)]
def pathC(b,s):
    c=2*s; a=c*b+1; N=a+b; L=[]
    Srows=lambda w:(w*b,w*b+1)
    if b%4==0:
        cols=[(c,L_(1-b,-1))]+[(w,L_(-a,-1)) for w in range(c-1,1,-1)]+[(1,L_(-a,-2))]
        L+=sweep(b,a,c,Srows,cols,lambda i,w:(i+w)%2==0)
        L+=[(-b,a),(-b,a-1),(-b-1,a-1),(-1,1)]
        for t in range(2,b-5,4): L+=GC(b,a,c,t)
        L+=[(-b,N-3),(-a,1),(-1,b+1),(-1,b-2)]
        r=b-2; cols=[(c,L_(1-b,-1))]+[(v,L_(-a,-1)) for v in range(c-1,0,-1)]+[(0,L_(-a,-2))]
        L+=sweep(b,a,c,lambda v:(v*b+r,v*b+r+1),cols,lambda i,v:(i+v)%2==0)
        L+=band0(L_(1-a,-2),lambda i:i%2==0)
        name="C0"
    else:
        cols=[(c,L_(1-b,-1))]+[(w,L_(-a,-1)) for w in range(c-1,0,-1)]
        L+=sweep(b,a,c,Srows,cols,lambda i,w:(i+w)%2==1)
        L+=[(-b,a),(-b,a-1),(-b-1,a-1),(-1,1)]
        for t in range(2,b-3,4): L+=GC(b,a,c,t)
        L+=band0(L_(-a,-2),lambda i:i%2==1)
        name="C2"
    return name,a,L
# ---------------- rule (D): a = c b - 1 ----------------
def GD(b,a,c,u,up):
    cell=lambda i,v,r:(i,v*b+r)
    def Cband(r,par,right):
        if right: cols=[(c,L_(1-b,-1))]+[(v,L_(-a,-1)) for v in range(c-1,0,-1)]+[(0,L_(-a,-2))]
        else:     cols=[(0,R_(-2,-a))]+[(v,R_(-1,-a)) for v in range(1,c)]+[(c,R_(-1,1-b))]
        return sweep(b,a,c,lambda v:(v*b+r,v*b+r+1),cols,lambda i,v:(i+v)%2==par)
    if up: return [cell(-1,0,u),cell(-1,0,u+3)]+Cband(u+2,1,True)+Cband(u,0,True)+[cell(-b,c,u),cell(-b,c,u+3)]
    return [cell(-b,c,u+3),cell(-b,c,u)]+Cband(u,1,False)+Cband(u+2,0,False)+[cell(-1,0,u+3),cell(-1,0,u)]
def pathD(b,s):
    c=2*s+2; a=c*b-1; N=a+b; L=[]
    Erows=lambda v:(v*b+b-2,v*b+b-1); Frows=lambda v:(v*b,v*b+1)
    if b%4==0:
        cols=[(0,R_(-2,-a))]+[(v,R_(-1,-a)) for v in range(1,c-1)]+[(c-1,R_(-1,-b))]
        L+=sweep(b,a,c,Erows,cols,lambda i,v:(i+v)%2==1)
        cols=[(v,R_(-1,-a)) for v in range(1,c)]+[(c,R_(-1,-b))]
        L+=sweep(b,a,c,Frows,cols,lambda i,v:(i+v)%2==0)
        for u in range(2,b-5,4): L+=GD(b,a,c,u,True)
        L+=[(-1,b-2),(-1,b-1)]
        L+=band0(L_(-a,-1),lambda i:i%2==1)
        name="D-0"
    else:
        cols=[(c-1,L_(1-b,-1))]+[(v,L_(-a,-1)) for v in range(c-2,0,-1)]+[(0,L_(-a,-2))]
        L+=sweep(b,a,c,Erows,cols,lambda i,v:(i+v)%2==1)
        r=b-4; cols=[(c,L_(1-b,-1))]+[(v,L_(-a,-1)) for v in range(c-1,0,-1)]+[(0,L_(-a,-2))]
        L+=sweep(b,a,c,lambda v:(v*b+r,v*b+r+1),cols,lambda i,v:(i+v)%2==0)
        L+=[(-b,N-3),(-a,1),(-1,b+1),(-1,b),(-b,a),(-b,a-1)]
        L+=band0(R_(-1,1-a),lambda i:i%2==1)
        L+=[(-1,b-1),(-1,b-4)]
        for u in range(b-8,1,-4): L+=GD(b,a,c,u,False)
        cols=[(c,L_(-b,-1))]+[(v,L_(-a,-1)) for v in range(c-1,1,-1)]+[(1,L_(-a,-2))]
        L+=sweep(b,a,c,Frows,cols,lambda i,v:(i+v)%2==1)
        name="D-2"
    return name,a,L
if __name__=="__main__":
    BM,SM=int(sys.argv[1]),int(sys.argv[2]); tally={}
    for b in range(4,BM+1,2):
        for s in range(0,SM+1):
            for f in (pathC,pathD):
                name,a,L=f(b,s)
                if a<3: continue
                r=check(b,a,L); t=tally.setdefault(name,[0,0]); t[0]+=1
                if r=="OK": t[1]+=1
                else: print(name,"b=%d s=%d a=%d:"%(b,s,a),r)
    for nm in sorted(tally): print(nm,"instances",tally[nm][0],"match",tally[nm][1])
