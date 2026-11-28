"""Check of NOTE.md Proposition 9.6: for a odd >= 5, m = a^2 + 4, k = -a/2 mod m, the "one rim run" edge set (crossing
cells R = {m-a, ..., m-1}; ends p, q as below) is a single Hamiltonian path of GP(m, k) with m - a spokes.
Usage: python3 gp_family3.py 151"""
import sys, math
def kval(a,b):
    m=a*a+b*b
    # lattice (a,b),(-b,a) in (u,v) with u + k v = 0: a + k b = 0 -> k = -a * b^{-1}
    return m, (-a*pow(b,-1,m))%m
def build(m,k,r,p,q):
    R=set(range(m-r,m)); E=[]
    for x in range(m-r-1,m): E.append((('O',x),('O',(x+1)%m)))
    def pairs(lo,hi):  # pairs (lo,lo+1),(lo+2,lo+3)...,(hi-1,hi)
        return [(x,x+1) for x in range(lo,hi,2)]
    H=pairs(1,p-1)+pairs(p+1,q-1)+pairs(q+1,m-r-2)
    for x,y in H: E.append((('O',x),('O',y)))
    for x in range(m):
        if x not in R: E.append((('O',x),('I',x)))
    cyc=[(j*k)%m for j in range(m)]
    pos={x:i for i,x in enumerate(cyc)}
    # start at an R cell
    i0=next(i for i,x in enumerate(cyc) if x in R)
    seq=cyc[i0:]+cyc[:i0]
    rs=[i for i,x in enumerate(seq) if x in R]+[m]
    for a_,b_ in zip(rs,rs[1:]):
        seg=seq[a_+1:b_]   # turn cells between
        if len(seg)%2: return None
        if not seg:
            E.append((('I',seq[a_]),('I',seq[b_%m])))
            continue
        E.append((('I',seq[a_]),('I',seg[0])))
        E.append((('I',seg[-1]),('I',seq[b_%m])))
        for j in range(1,len(seg)-1,2): E.append((('I',seg[j]),('I',seg[j+1])))
    return E
def single_path(m,E):
    from collections import defaultdict
    adj=defaultdict(list)
    for u,v in E: adj[u].append(v); adj[v].append(u)
    if len(adj)!=2*m or len(E)!=2*m-1: return None
    ends=[v for v in adj if len(adj[v])==1]
    if any(len(adj[v])>2 for v in adj) or len(ends)!=2: return None
    P=[ends[0]]; prev=None
    while True:
        nx=[w for w in adj[P[-1]] if w!=prev]
        if not nx: break
        prev=P[-1]; P.append(nx[0])
    return P if len(P)==2*m else None
def valid(m,k,P):
    for (s,x),(t,y) in zip(P,P[1:]):
        if s!=t: assert x==y
        elif s=='O': assert (x-y)%m in (1,m-1)
        else: assert (x-y)%m in (k,m-k)
    assert len(set(P))==2*m
    return sum(1 for u,v in zip(P,P[1:]) if u[0]!=v[0])
bad=[]
for a in range(5,int(sys.argv[1])+1,2):
    m=a*a+4; k=(-a*pow(2,-1,m))%m
    if a%4==3: p,q=1,(a*a-3*a+4)//2
    else: p=(a*a-3*a)//2; q=p+3
    E=build(m,k,a,p,q)
    P=single_path(m,E) if E else None
    if not P: bad.append(a); continue
    s=valid(m,k,P); assert s==m-a and 3*s>=2*m-1
print("checked odd a in [5,%s]; failures:"%sys.argv[1], bad)
