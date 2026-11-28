"""Check of NOTE.md Proposition 9.7: for a odd >= 5, m = a^2 + 16, k = -a/4 mod m (k^2 = -1), the crossing-set edge set
below is a single Hamiltonian path of GP(m, k) with m - a spokes (>= (2m - 1)/3).
  a = 3, 5, 7 (mod 8): R = [m-a, m) (one rim run), ends (1, 2), (1, -2-k), (-2+3k, -1+k);
  a = 1 (mod 8): R = {m-1} u [s, s+a-1), s = -a-2k (runs of lengths 1 and a-1), ends (k-3, s-2).
The edge-set rule (turn cells use their spokes; each maximal R-chain on the rim and on the inner cycle joins its two
neighbouring turn cells; other turn cells paired consecutively, skipping the ends on the rim) is in build() below.
Usage: python3 gp_family4.py 401"""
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
import sys

A=int(sys.argv[1]); bad=[]
for a in range(5,A+1,2):
    m=a*a+16; kk=(-a*pow(4,-1,m))%m; assert (kk*kk+1)%m==0
    c=a%8
    if c==1:
        s=(-a-2*kk)%m; R=[m-1]+[(s+j)%m for j in range(a-1)]; p,q=kk-3,s-2
    else:
        R=list(range(m-a,m)); p,q={3:(1,2),5:(1,-2-kk),7:(-2+3*kk,-1+kk)}[c]
    try:
        P,sp=build(m,kk,R,p,q); assert sp==m-a and 3*sp>=2*m-1
    except AssertionError as e: bad.append((a,str(e)))
print("b=4: checked odd a in [5,%d]; failures:"%A,bad)
