"""Heuristic search: Hamiltonian path of GP(m,k) with >= ceil((2m-1)/3) spokes (spoke-first DFS, Warnsdorff tie-break,
random restarts). Prints the path when found; independently re-checked by check()."""
import sys, random
sys.setrecursionlimit(1000000)
def nbrs(m,k,v):
    s,x=v
    if s==0: return [(1,x),(0,(x+1)%m),(0,(x-1)%m)]
    return [(0,x),(1,(x+k)%m),(1,(x-k)%m)]
def check(m,k,P):
    assert len(P)==2*m and len(set(P))==2*m
    for a,b in zip(P,P[1:]): assert b in nbrs(m,k,a)
    return sum(1 for a,b in zip(P,P[1:]) if a[0]!=b[0])
def search(m,k,T,limit,rng):
    seen=set(); P=[]; cnt=[0]
    start=(0,0); seen.add(start); P.append(start)
    def free(v): return sum(1 for w in nbrs(m,k,v) if w not in seen)
    def rec(sp):
        if len(P)==2*m: return sp>=T
        cnt[0]+=1
        if cnt[0]>limit: return False
        # bound: remaining vertices r; spokes can add at most ... skip
        v=P[-1]; ws=[w for w in nbrs(m,k,v) if w not in seen]
        rng.shuffle(ws)
        ws.sort(key=lambda w:(0 if w[0]!=v[0] else 1, free(w)))
        for w in ws:
            seen.add(w); P.append(w)
            if rec(sp+(1 if w[0]!=v[0] else 0)): return True
            seen.discard(w); P.pop()
        return False
    return list(P) if rec(0) else None
m,k=int(sys.argv[1]),int(sys.argv[2]); T=-(-(2*m-1)//3)
rng=random.Random(1)
for r in range(int(sys.argv[3]) if len(sys.argv)>3 else 200):
    P=search(m,k,T,200000,rng)
    if P:
        s=check(m,k,P); print("FOUND",m,k,"spokes",s,"T",T,"restart",r); print(P); break
else: print("none",m,k)
