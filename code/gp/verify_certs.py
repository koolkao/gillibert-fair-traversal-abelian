"""Independent check of gp_open_certs_lt400.json: for each entry (m, k), the path is a Hamiltonian path of
GP(m, k_used), k_used in {k, m - k}, k^2 = -1 mod m, m odd, with at least (2m - 1)/3 spokes. Standard library only."""
import json, sys
data=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'gp_open_certs_lt400.json'))
ok=0
for key,d in data.items():
    m,k=map(int,key.split(',')); ku=d['k_used']; P=[tuple(v) for v in d['path']]
    assert m%2==1 and (k*k+1)%m==0 and ku%m in (k%m,(-k)%m), key
    assert len(P)==2*m and len(set(P))==2*m, key
    for (s,x),(t,y) in zip(P,P[1:]):
        if s!=t: assert x==y, key
        elif s=='O': assert (x-y)%m in (1,m-1), key
        else: assert (x-y)%m in (ku%m,(-ku)%m), key
    sp=sum(1 for a,b in zip(P,P[1:]) if a[0]!=b[0])
    assert sp==d['spokes'] and 3*sp>=2*m-1, key
    ok+=1
print("OK", ok, "certificates")
