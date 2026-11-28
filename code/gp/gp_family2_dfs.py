import sys
sys.setrecursionlimit(100000)
def alt(m,k,limit=2*10**6):
    seen={0}; seq=[0]; cnt=[0]
    def rec(t):
        if len(seq)==m: return True
        cnt[0]+=1
        if cnt[0]>limit: return False
        st=(k,-k) if t%2==0 else (1,-1)
        for s in st:
            x=(seq[-1]+s)%m
            if x not in seen:
                seen.add(x); seq.append(x)
                if rec(t+1): return True
                seen.discard(x); seq.pop()
        return False
    return seq if rec(0) else None
for k in range(3,int(sys.argv[1])+1,2):
    m=(k*k+1)//2
    s=alt(m,k)
    if s is None: print(k,m,"none/limit"); continue
    signs=''.join('+' if (s[i+1]-s[i])%m in (1,k%m) else '-' for i in range(m-1))
    print(k,m,signs)
