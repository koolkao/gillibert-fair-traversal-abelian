"""Check the construction of NOTE.md §9.4 (Proposition 9.4, due to Fable) for GP(k^2+1, k), k even >= 4:
a Hamiltonian path with k^2 - k - 1 >= (2m-1)/3 spokes."""
import sys
def path(k):
    m=k*k+1; q=k+1; L=(k-1)*(k-2)//2
    O=lambda x:('O',x%m); I=lambda x:('I',x%m)
    R=lambda t:[I(k-3+t*q),O(k-3+t*q),O(k-2+t*q),I(k-2+t*q)]
    T=lambda j:[O(j*q-1),O(j*q),I(j*q),I(j*q+k),I(j*q+2*k),O(j*q+2*k)]
    P=[I(-2),I(k-2)]
    for t in range(1,L): P+=R(t)
    P+=[I(-1),I(k-1),O(k-1)]
    for j in range(1,k-2,2): P+=T(j)
    P+=[O(-3),O(-2)]
    for j in range(0,k-3,2): P+=T(j)
    P+=T(k-2)[:4]
    P+=[I(k-3),O(k-3),O(k-2)]
    return m,P
def adj(m,k,u,v):
    (a,x),(b,y)=u,v
    if a!=b: return x==y
    if a=='O': return (x-y)%m in (1,m-1)
    return (x-y)%m in (k%m,(-k)%m)
def check(k):
    m,P=path(k)
    assert len(P)==2*m, (k,len(P),2*m)
    assert len(set(P))==2*m, ('dup',k)
    for u,v in zip(P,P[1:]): assert adj(m,k,u,v),(k,u,v)
    s=sum(1 for u,v in zip(P,P[1:]) if u[0]!=v[0])
    assert s==k*k-k-1 and 3*s>=2*m-1,(k,s)
    return m,s
N=int(sys.argv[1]) if len(sys.argv)>1 else 60
for k in range(4,N+1,2):
    m,s=check(k)
print("OK: k even, 4 <=", "k <=",N, "; e.g. last m =",m,"spokes",s)
