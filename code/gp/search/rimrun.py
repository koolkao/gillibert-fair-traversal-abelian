"""Test Fable's 'one rim run' scheme (gen/fable-general.md section 2) for GP(m,k), m = a^2+b^2 primitive, a odd:
crossing cells R = {m-a, ..., m-1}; all other cells are spoke cells; forced inner matching; outer pairs with ends p (odd) < q (even).
For each (a,b) report the (p,q) giving a single Hamiltonian path (and verify it)."""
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
N=int(sys.argv[1])
for a in range(3,N,2):
    for b in range(2,a,2):
        if math.gcd(a,b)!=1: continue
        m,k=kval(a,b)
        if m>int(sys.argv[2]): continue
        r=a; found=[]
        for p in range(1,m-r-2,2):
            for q in range(p+1,m-r-1,2):
                E=build(m,k,r,p,q)
                if E is None: break
                P=single_path(m,E)
                if P: found.append((p,q,valid(m,k,P)))
            if E is None: break
        print(a,b,m,k,"solutions",len(found),found[:3],flush=True)
