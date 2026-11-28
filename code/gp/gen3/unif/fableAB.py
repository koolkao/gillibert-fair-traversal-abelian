"""Check Fable's explicit paths (reviews/gp-uniform-fable-proof-AB.md, Theorems A and B) for rules (A) a = b+1, (B) a = b-1 mod 2b:
build the cell sequence from the block description, and check it is the sigma/tau path of the rule (computed here from
scratch): a permutation of the non-R cells, starting at p, ending at q, alternating sigma, tau.  usage: fableAB.py BMAX SMAX"""
import sys
def check(b,a,cells,p,q):
    import os
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gen2')); from ftpath import build
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; X=lambda c:(c[0]+c[1]*k)%m
    R=list(range(m-a,m)); P=[X(c) for c in cells]
    if len(P)!=m-a or len(set(P))!=m-a or set(P)&set(R): return "not a permutation of non-R cells (len %d, distinct %d)"%(len(P),len(set(P)))
    try: G,sp=build(m,k,R,X(p),X(q))
    except AssertionError as e: return "rule fails: "+str(e)
    if G[0]!=('O',X(p)): G=G[::-1]
    order=[]; seen=set()
    for t in range(len(G)-1):
        if G[t][1]==G[t+1][1] and G[t][0]!=G[t+1][0] and G[t][1] not in seen: order.append(G[t][1]); seen.add(G[t][1])
    if order==P: return "OK"
    d=next((t for t in range(min(len(order),len(P))) if order[t]!=P[t]),None)
    return "differs from the rule path at index %s of %d"%(d,len(P))
def band(cols,top,bot,rule):  # rule(i) True -> order top,bottom
    out=[]
    for i in cols: out+= [(i,top),(i,bot)] if rule(i) else [(i,bot),(i,top)]
    return out
def pathA(b,s):
    a=(2*s+1)*b+1; c=2*s+2; N=a+b; L=[]
    for i in range(1-a,0): L+= [(i,1),(i,-1)] if i%2==0 else [(i,-1),(i,1)]
    for r in range(2,b-1,2):
        for v in range(c-1,-1,-1):
            cols=range(-b,0) if v==c-1 else range(-a,0)
            L+=band(cols,v*b+r+1,v*b+r,lambda i,v=v:(i+v)%2==0)
    L+=[(-b,N-1),(-a,1),(-1,b+1),(-1,b)]
    for w in range(c-1,0,-1):
        cols=(range(-b,-1) if w==1 else range(-b,0)) if w==c-1 else (range(-a,-1) if w==1 else range(-a,0))
        L+=band(cols,w*b+1,w*b,lambda i,w=w:(i+w)%2==1)
    return a,L,(1,b+1),(-2,b)
def pathB(b,s):
    a=(2*s+1)*b-1; c=2*s+2; N=a+b; L=[]
    # B_E: E_v rows (vb+b-2, vb+b-1), leftwards; order bottom,top iff i+v even
    for v in range(0,c-1):
        cols=range(-2,-a-1,-1) if v==0 else (range(-1,-b-1,-1) if v==c-2 else range(-1,-a-1,-1))
        L+=band(cols,v*b+b-1,v*b+b-2,lambda i,v=v:(i+v)%2==1)
    if s==0: L+=[(-1,2*a),(-b,a)]   # c = 2 (a = b-1 < b): Fable's separate trace, step 2
    for v in range(1,c):
        cols=range(-1,-b-1,-1) if v==c-1 else range(-1,-a-1,-1)
        L+=band(cols,v*b+1,v*b,lambda i,v=v:(i+v)%2==1)
    for i in range(-1,-a-1,-1): L+= [(i,1),(i,-1)] if i%2 else [(i,-1),(i,1)]
    L+=[(-1,b-1),(-1,b-2)]
    for r in range(b-4,1,-2):
        for v in range(c-1,-1,-1):
            cols=range(-b,0) if v==c-1 else range(-a,0)
            L+=band(cols,v*b+r+1,v*b+r,lambda i,v=v:(i+v)%2==1)
    return a,L,(-2,b-2),(-1,2)
if __name__=="__main__":
    BM,SM=int(sys.argv[1]),int(sys.argv[2]); bad=0; n=0
    for b in range(4,BM+1,2):
        for s in range(0,SM+1):
            for name,f in (("A",pathA),("B",pathB)):
                a,L,p,q=f(b,s)
                if a<3: continue
                r=check(b,a,L,p,q); n+=1
                if r!="OK": bad+=1; print(name,"b=%d s=%d a=%d:"%(b,s,a),r)
    print("instances",n,"bad",bad)
