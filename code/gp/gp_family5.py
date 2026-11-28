"""Check of NOTE.md Proposition 9.8 (b = 6): for a odd, 3 not dividing a, a >= 5, m = a^2 + 36, k = -a/6 mod m (k^2 = -1),
the crossing-set edge set below is a single Hamiltonian path of GP(m, k) with m - |R| >= (2m - 1)/3 spokes.
With x(i, j) = i + j*k and R0 = [m-a, m) (row 0):
  a = 5 (12):  R = R0, ends (x(-2,4), x(1,4));            a = 7 (12): R = R0, ends (x(1,0), x(-2,-1));
  a = 11 (12): R = R0 u {x(0,0), x(0,1)}, ends (x(-2,-1), x(-2,3));
  a = 1 (12):  R = R0 u {x(-1,7), x(0,7), x(-1,8), x(0,8)}, ends (x(-2,4), x(-1,2)).
The edge-set rule is in build() below (same as gp_family4.py).
Usage: python3 gp_family5.py 5 401"""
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

A0,A=int(sys.argv[1]),int(sys.argv[2]); bad=[]; n=0
for a in range(A0,A+1,2):
    if a%3==0: continue
    m=a*a+36; k=(-a*pow(6,-1,m))%m; assert (k*k+1)%m==0
    x=lambda i,j:(i+j*k)%m
    R=list(range(m-a,m)); c=a%12
    if c==5: e=(x(-2,4),x(1,4))
    elif c==7: e=(x(1,0),x(-2,-1))
    elif c==11: R+= [x(0,0),x(0,1)]; e=(x(-2,-1),x(-2,3))
    else: R+=[x(-1,7),x(0,7),x(-1,8),x(0,8)]; e=(x(-2,4),x(-1,2))
    try:
        assert len(set(R))==len(R)
        P,sp=build(m,k,R,*e); assert sp==m-len(R) and 3*sp>=2*m-1; n+=1
    except AssertionError as err: bad.append((a,str(err)))
print("b=6: checked %d values of a in [%d,%d]; failures:"%(n+len(bad),A0,A),bad)
