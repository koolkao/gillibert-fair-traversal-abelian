"""Build and check the Hamiltonian path of a two-run configuration found by multirun.c and save it as a certificate.
usage: python3 emit.py m k kk s1 r1 s2 r2 p q   (runs [s1,s1+r1), [s2,s2+r2); ends p,q)"""
import sys, json, collections
m,k,kk,s1,r1,s2,r2,p,q=map(int,sys.argv[1:10])
R=set((s1+j)%m for j in range(r1))|set((s2+j)%m for j in range(r2))
E=[]
def chain_pairs(step,layer,outer):
    # walk the cycle x -> x+step; maximal R-chains join their spoke neighbours; spoke cells otherwise paired consecutively
    cyc=[(j*step)%m for j in range(m)]
    i0=next(i for i,x in enumerate(cyc) if x in R and cyc[i-1] not in R)
    seq=cyc[i0:]+cyc[:i0]
    i=0; out=[]
    while i<m:
        # seq[i] starts an R-chain
        j=i
        while seq[j%m] in R: j+=1
        for t in range(i-1,j): out.append(((layer,seq[t%m]),(layer,seq[(t+1)%m])))
        # spoke segment seq[j+1 .. l-2], where seq[l] next R start (seq[j], seq[l-1] are chain neighbours)
        l=j+1
        while seq[l%m] not in R: l+=1
        seg=[seq[t%m] for t in range(j+1,l-1)]
        if outer:
            seg=[x for x in seg if x not in (p,q)] if False else seg
            t=0
            while t<len(seg):
                if seg[t] in (p,q): t+=1; continue
                out.append(((layer,seg[t]),(layer,seg[t+1]))); t+=2
        else:
            assert len(seg)%2==0
            for t in range(0,len(seg),2): out.append(((layer,seg[t]),(layer,seg[t+1])))
        i=l
    return out
E+=chain_pairs(kk,'I',False)+chain_pairs(1,'O',True)
E+=[(('O',x),('I',x)) for x in range(m) if x not in R]
adj=collections.defaultdict(list)
for u,v in E: adj[u].append(v); adj[v].append(u)
assert len(adj)==2*m and all(len(adj[v])<=2 for v in adj)
ends=[v for v in adj if len(adj[v])==1]; assert len(ends)==2
P=[ends[0]]; prev=None
while True:
    nx=[w for w in adj[P[-1]] if w!=prev]
    if not nx: break
    prev=P[-1]; P.append(nx[0])
assert len(P)==2*m and len(set(P))==2*m
for (s,x),(t,y) in zip(P,P[1:]):
    if s!=t: assert x==y
    elif s=='O': assert (x-y)%m in (1,m-1)
    else: assert (x-y)%m in (kk,m-kk)
sp=sum(1 for u,v in zip(P,P[1:]) if u[0]!=v[0]); assert 3*sp>=2*m-1
json.dump({"k_used":kk,"method":"rim2run","spokes":sp,"runs":[[s1,r1],[s2,r2]],"ends":[p,q],"path":[list(v) for v in P]},open(f"cert_{m}_{k}.json","w"))
print("OK",m,k,"kk",kk,"spokes",sp)
