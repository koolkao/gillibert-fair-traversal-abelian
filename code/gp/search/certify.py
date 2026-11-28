"""Exact certificates for Fair Traversal of GP(m,k), k^2 = -1 (mod m), m odd, m < M: a Hamiltonian path with
>= (2m-1)/3 spokes, found by (1) Prop 9.4 (m = k^2+1), (2) Prop 9.5 (m = (k^2+1)/2), (3) the one-rim-run scheme,
(4) spoke-first DFS. Every path is re-verified by verify(). Writes certs_lt<M>.json."""
import sys, json, math, random
sys.setrecursionlimit(1000000)
def verify(m,k,P):
    assert len(P)==2*m and len(set(map(tuple,P)))==2*m
    for (s,x),(t,y) in zip(P,P[1:]):
        if s!=t: assert x==y
        elif s=='O': assert (x-y)%m in (1,m-1)
        else: assert (x-y)%m in (k%m,(-k)%m)
    sp=sum(1 for u,v in zip(P,P[1:]) if u[0]!=v[0]); assert 3*sp>=2*m-1; return sp
def alt_path(m,c):
    P=[]
    for t,x in enumerate(c):
        P+= [('O',x),('I',x)] if t%2==0 else [('I',x),('O',x)]
    return P
exec(open('../gp_fable_family.py').read().split('def adj')[0])           # path(k) for Prop 9.4
F2=open('../fam2/fam2_rule.py').read().split('def check')[0]; exec(F2)   # signs(k) for Prop 9.5
RR=open('rimrun.py').read().split('N=int(sys.argv[1])')[0]; exec(RR)    # build, single_path
HS=open('hs.py').read().split("m,k=int(sys.argv[1])")[0]; exec(HS)      # search
def fam1(m,k):
    for kk in (k, m-k):
        if kk%2==0 and kk*kk+1==m and kk>=4:
            mm,P=path(kk); return [(s,x) for s,x in P], kk
    return None
def fam2(m,k):
    for kk in (k, m-k):
        if kk%2==1 and kk*kk+1==2*m:
            sg=signs(kk); c=[0]
            for t,x in enumerate(sg):
                st=kk if t%2==0 else 1; c.append((c[-1]+(st if x=='+' else -st))%m)
            return alt_path(m,c), kk
    return None
def rim(m,k):
    for kk in (k,m-k):
        for r in range(1,int(math.isqrt(m))+3,2):
            if 3*(m-r)<2*m-1: break
            for p in range(1,m-r-2,2):
                for q in range(p+1,m-r-1,2):
                    E=build(m,kk,r,p,q)
                    if E is None: break
                    P=single_path(m,E)
                    if P: return P,kk
                if E is None: break
    return None
M=int(sys.argv[1]); certs={}
pairs=[(m,k) for m in range(5,M,2) for k in range(2,(m+1)//2) if (k*k+1)%m==0]
for m,k in pairs:
    res=None; how=None
    for name,f in (("prop9.4",fam1),("prop9.5",fam2),("rimrun",rim)):
        r=f(m,k)
        if r: res,how=r; meth=name; break
    if res is None:
        rng=random.Random(1); T=-(-(2*m-1)//3)
        for it in range(100):
            P=search(m,k,T,100000,rng)
            if P: res,how,meth=[("O" if v[0]==0 else "I", v[1]) for v in P],k,"dfs"; break
    if res is None: print(m,k,"NONE",flush=True); continue
    sp=verify(m,how,res); certs[f"{m},{k}"]={"k_used":how,"method":meth,"spokes":sp,"path":[list(v) for v in res]}
    print(m,k,meth,"k_used",how,"spokes",sp,"need",-(-(2*m-1)//3),flush=True)
json.dump(certs,open(f'certs_lt{M}.json','w'))
print("pairs",len(pairs),"certified",len(certs))
