import sys, random, json
sys.setrecursionlimit(1000000)
HS=open('hs.py').read().split("m,k=int(sys.argv[1])")[0]; exec(HS)
exec(open('certify.py').read().split("def alt_path")[0].split('sys.setrecursionlimit(1000000)')[1])  # verify
m,k=int(sys.argv[1]),int(sys.argv[2]); T=-(-(2*m-1)//3)
for seed in range(1000):
    rng=random.Random(seed)
    for kk in (k,m-k):
        P=search(m,kk,T,1000000,rng)
        if P:
            P=[('O' if v[0]==0 else 'I', v[1]) for v in P]; sp=verify(m,kk,P); print("FOUND",m,k,"k_used",kk,"spokes",sp,"seed",seed,flush=True)
            json.dump({"k_used":kk,"method":"dfs-deep","spokes":sp,"path":[list(v) for v in P]},open(f'deep_{m}_{k}.json','w'))
            sys.exit(0)
print("NONE",m,k)
