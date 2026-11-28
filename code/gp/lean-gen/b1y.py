"""Prop 9.4 (b = 1) path in y-coordinates (column x = q*y, q = k+1), k = 2j; check Hamiltonicity + spokes."""
import sys
def ylist(j):
    k=2*j; h=2*j*j+j+1; L=(2*j-1)*(j-1); I,O=True,False
    P=[(k-1,I),(h+k-1,I)]
    for t in range(1,L): P+=[(2*k-1+t,I),(2*k-1+t,O),(h+k-1+t,O),(h+k-1+t,I)]
    P+=[(h-1,I),(k,I),(k,O)]
    T=lambda jj:[(h+jj-1,O),(jj,O),(jj,I),(h+jj,I),(k+1+jj,I),(k+1+jj,O)]
    for jj in range(1,k-2,2): P+=T(jj)
    P+=[(h+k-2,O),(k-1,O)]
    for jj in range(0,k-3,2): P+=T(jj)
    P+=T(k-2)[:3]+[(h+k-2,I)]
    P+=[(2*k-1,I),(2*k-1,O),(h+k-1,O)]
    return P
def check(j):
    k=2*j; m=k*k+1; q=k+1; P=ylist(j)
    V=[(q*y%m,s) for y,s in P]
    assert len(V)==2*m and len(set(V))==2*m, j
    assert all(0<=y<m for y,_ in P)
    sp=0
    for (x,s),(x2,s2) in zip(V,V[1:]):
        if s!=s2: assert x==x2; sp+=1
        else:
            d=(x2-x)%m; st=k if s else 1
            assert d in (st,m-st),(j,x,s,x2)
    assert sp==k*k-k-1 and 3*sp>=2*m-1
    return sp
for j in range(2,int(sys.argv[1])+1): check(j)
print("ok")
