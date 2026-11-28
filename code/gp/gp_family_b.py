"""Check of NOTE.md Propositions 9.8-9.10 (b = 6, 8, 10): for a odd, gcd(a, b) = 1, m = a^2 + b^2, k = -a/b mod m
(k^2 = -1), x(i, j) = i + j*k: crossing cells R = [m-a, m) (row 0) plus the patch RULES[b][a mod 2b][0] (cells x(i, j)),
ends x(RULES[b][a mod 2b][1]); the edge set (build() below) is a single Hamiltonian path of GP(m, k) with m - |R| >=
(2m - 1)/3 spokes.  Usage: python3 gp_family_b.py b A0 A   (e.g. 8 3 401)"""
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
import sys, math

RULES={
 6:{5:([],((-2,4),(1,4))),7:([],((1,0),(-2,-1))),11:([(0,0),(0,1)],((-2,-1),(-2,3))),1:([(-1,7),(0,7),(-1,8),(0,8)],((-2,4),(-1,2)))},
 8:{3:([],((0,5),(1,3))),5:([],((-2,2),(1,1))),7:([],((-2,4),(1,2))),9:([],((-2,-1),(1,0))),11:([],((0,7),(1,1))),
    13:([],((-2,5),(1,2))),15:([(-1,3),(-1,4),(0,4),(0,5)],((0,7),(1,1))),1:([(-1,3),(-1,4),(0,2),(0,3),(2,-2),(2,-1)],((0,-3),(0,-1)))},
 10:{3:([],((-1,3),(0,6))),7:([],((-2,2),(-1,1))),9:([],((-2,6),(1,2))),11:([],((-2,-1),(1,0))),13:([],((0,9),(1,1))),
    17:([(-1,7),(-1,8)],((-1,3),(1,8))),19:([(-1,3),(-1,4),(0,0),(0,1),(0,4),(0,5)],((-2,-1),(0,7))),
    1:([(-1,3),(-1,4),(0,2),(0,3),(2,-2),(2,-1),(-1,-2),(-1,-1)],((-2,8),(-1,6)))},
}
b,A0,A=map(int,sys.argv[1:4]); bad=[]; n=0
for a in range(A0,A+1,2):
    if math.gcd(a,b)!=1: continue
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; assert (k*k+1)%m==0
    x=lambda ij:(ij[0]+ij[1]*k)%m
    patch,ends=RULES[b][a%(2*b)]
    R=list(range(m-a,m))+[x(c) for c in patch]
    try:
        assert len(set(R))==len(R),"patch overlaps row"
        P,sp=build(m,k,R,x(ends[0]),x(ends[1])); assert sp==m-len(R) and 3*sp>=2*m-1,"spokes"; n+=1
    except AssertionError as e: bad.append((a,str(e)))
print("b=%d: checked %d values of a in [%d,%d]; failures:"%(b,n+len(bad),A0,A),bad)
