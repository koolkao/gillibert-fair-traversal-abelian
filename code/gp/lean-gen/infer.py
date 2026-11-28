"""Block inference: from the row+patch rule of gen2/bfamily.py (or b4family), build the path for a = a0 + 2b*s,
s = S0..S0+5, split the move sequence into fixed words and repeated words, and fit every entry as a polynomial in s
(and affine in the block index t). Output: pieces usable by the Lean generator, or a mismatch report."""
import sys, math, sympy as sp
sys.path.insert(0,'../gen2')
from ftpath import build
s_,t_=sp.symbols('s t')
def path_for(b,a,patch,ends):
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m
    x=lambda ij:(ij[0]+ij[1]*k)%m
    if callable(patch): R,p,q=patch(a,m,k)
    else: R,p,q=list(range(m-a,m))+[x(c) for c in patch],x(ends[0]),x(ends[1])
    P,sp_=build(m,k,R,p,q)
    if P[0]!=('O',p%m): P=P[::-1]
    assert P[0]==('O',p%m)
    return m,k,[(x,lay=='I') for lay,x in P]
def symb(m,k,u,v):
    (x1,s1),(x2,s2)=u,v
    if s1!=s2: return 'S'
    d=x2-x1
    cands={'O':{1:'+1',-1:'-1',m-1:'+m-1',-(m-1):'-m+1'},'I':{k:'+k',-k:'-k',m-k:'+m-k',-(m-k):'-m+k'}}['I' if s1 else 'O']
    return ('I' if s1 else 'O')+cands[d]
def skeleton(seq,PMAX=24,MINREP=3):
    out=[]; i=0; n=len(seq); fixed=[]
    while i<n:
        best=None
        for p in range(1,PMAX+1):
            r=1
            while i+(r+1)*p<=n and seq[i+r*p:i+(r+1)*p]==seq[i:i+p]: r+=1
            if r>=MINREP and (best is None or p*r>best[0]*best[1]+p): best=(p,r)
        if best:
            if fixed: out.append(('fix',tuple(fixed))); fixed=[]
            p,r=best; out.append(('rep',tuple(seq[i:i+p]),r)); i+=p*r
        else: fixed.append(seq[i]); i+=1
    if fixed: out.append(('fix',tuple(fixed)))
    return out
def shape(sk): return [(e[0],e[1]) for e in sk]
def fit(vals,svals,deg=2):
    poly=sp.expand(sp.interpolate(list(zip(svals[:deg+1],vals[:deg+1])),s_))
    for sv,v in zip(svals,vals): assert poly.subs(s_,sv)==v,("fit",vals)
    return poly
def infer(b,a0,patch,ends,S0=2,NS=6):
    data=[]
    for s in range(S0,S0+NS):
        a=a0+2*b*s; m,k,P=path_for(b,a,patch,ends)
        seq=[symb(m,k,u,v) for u,v in zip(P,P[1:])]
        data.append((s,a,m,k,P,skeleton(seq)))
    sh=shape(data[0][5])
    for d in data[1:]:
        if shape(d[5])!=sh: return None,("skeleton mismatch",[len(x[5]) for x in data])
    svals=[d[0] for d in data]
    pieces=[]; pos=[0]*len(data)
    for pi,(kind,word) in enumerate(sh):
        if kind=='fix':
            L=len(word)
            ents=[]
            for j in range(L):
                ents.append((fit([d[4][pos[n]+j][0] for n,d in enumerate(data)],svals),data[0][4][pos[0]+j][1]))
            pieces.append(('fix',None,ents)); pos=[q+L for q in pos]
        else:
            p=len(word); reps=[d[5][pi][2] for d in data]
            cnt=fit(reps,svals)
            ents=[]
            for j in range(p):
                c0=fit([d[4][pos[n]+j][0] for n,d in enumerate(data)],svals)
                c1=fit([d[4][pos[n]+p+j][0]-d[4][pos[n]+j][0] for n,d in enumerate(data)],svals)
                ents.append((sp.expand(c0+c1*t_),data[0][4][pos[0]+j][1]))
            pieces.append(('blk',cnt,ents)); pos=[q+p*r for q,r in zip(pos,reps)]
    # last vertex belongs to final piece
    last=fit([d[4][-1][0] for d in data],svals)
    if pieces[-1][0]=='fix': pieces[-1][2].append((last,data[0][4][-1][1]))
    else: pieces.append(('fix',None,[(last,data[0][4][-1][1])]))
    m=fit([d[2] for d in data],svals); k=fit([d[3] for d in data],svals)
    return dict(pieces=pieces,m=m,k=k,a=sp.expand(a0+2*b*s_)),None
def realize(info,s):
    P=[]
    for kind,cnt,ents in info['pieces']:
        if kind=='fix': P+=[(int(e.subs(s_,s)),sd) for e,sd in ents]
        else:
            n=int(cnt.subs(s_,s))
            for t in range(n): P+=[(int(e.subs({s_:s,t_:t})),sd) for e,sd in ents]
    return P
def check(info,s,b):
    a=int(info['a'].subs(s_,s)); m=a*a+b*b; k=(-a*pow(b,-1,m))%m
    assert int(info['m'].subs(s_,s))==m and int(info['k'].subs(s_,s))==k
    P=realize(info,s)
    assert len(P)==2*m and len(set(P))==2*m and all(0<=x<m for x,_ in P)
    sp_=0
    for (x,u),(y,v) in zip(P,P[1:]):
        if u!=v: assert x==y; sp_+=1
        else: assert (y-x)%m in ((k,m-k) if u else (1,m-1))
    assert 3*sp_>=2*m-1
    return sp_
if __name__=="__main__":
    sys.argv=[sys.argv[0]]+sys.argv[1:]
    import importlib.util
    spec=importlib.util.spec_from_file_location('bf','../gen2/bfamily.py')
    RULES=eval(open('../gen2/bfamily.py').read().split('RULES=')[1].split('\nb,A0,A')[0])
    for b in map(int,sys.argv[1].split(',')):
        for c,(patch,ends) in sorted(RULES[b].items()):
            info,err=infer(b,c,patch,ends)
            if err: print(b,c,"FAIL",err); continue
            try:
                bad=[]
                for s in range(0,15):
                    try: check(info,s,b)
                    except Exception: bad.append(s)
                assert all(x<min(set(range(15))-set(bad)) for x in bad), bad
                ok="ok except s in %s"%bad
            except Exception as e: ok="check failed: %r"%(e,)
            print(b,c,"pieces",len(info['pieces']),[ (p[0], str(p[1]) if p[1] is not None else '', len(p[2])) for p in info['pieces']],ok)
