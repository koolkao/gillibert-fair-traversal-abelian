"""Build the Hamiltonian path of GP(m,kk) determined by a crossing set R and two ends p, q, and check it
independently (vertex set, edges, spoke count).  Turn cells = cells not in R (spoke used); along the rim (x -> x+1)
and the inner cycle (x -> x+kk) each maximal R-chain joins its two neighbouring turn cells, and the other turn cells
are paired consecutively, skipping p and q on the rim.  Returns (path, spokes) or raises AssertionError."""
import collections
def chain_pairs(m,R,step,layer,skip):
    cyc=[(j*step)%m for j in range(m)]
    i0=next(i for i,x in enumerate(cyc) if x in R and cyc[i-1] not in R)
    seq=cyc[i0:]+cyc[:i0]; i=0; out=[]
    while i<m:
        j=i
        while seq[j%m] in R: j+=1
        for t in range(i-1,j): out.append(((layer,seq[t%m]),(layer,seq[(t+1)%m])))
        l=j+1
        while seq[l%m] not in R: l+=1
        seg=[seq[t%m] for t in range(j+1,l-1)]
        t=0
        while t<len(seg):
            if seg[t] in skip: t+=1; continue
            assert t+1<len(seg) and seg[t+1] not in skip, "bad pairing"
            out.append(((layer,seg[t]),(layer,seg[t+1]))); t+=2
        i=l
    return out
def build(m,kk,R,p,q):
    R=set(x%m for x in R); p%=m; q%=m
    assert p not in R and q not in R and p!=q
    E=chain_pairs(m,R,kk,'I',())+chain_pairs(m,R,1,'O',(p,q))+[(('O',x),('I',x)) for x in range(m) if x not in R]
    adj=collections.defaultdict(list)
    for u,v in E: adj[u].append(v); adj[v].append(u)
    assert len(adj)==2*m and all(len(adj[v])<=2 for v in adj), "degree"
    ends=[v for v in adj if len(adj[v])==1]; assert len(ends)==2, "ends"
    P=[ends[0]]; prev=None
    while True:
        nx=[w for w in adj[P[-1]] if w!=prev]
        if not nx: break
        prev=P[-1]; P.append(nx[0])
    assert len(P)==2*m and len(set(P))==2*m, "not a single path"
    for (s,x),(t,y) in zip(P,P[1:]):
        if s!=t: assert x==y
        elif s=='O': assert (x-y)%m in (1,m-1)
        else: assert (x-y)%m in (kk%m,(-kk)%m)
    sp=sum(1 for u,v in zip(P,P[1:]) if u[0]!=v[0])
    return P,sp
