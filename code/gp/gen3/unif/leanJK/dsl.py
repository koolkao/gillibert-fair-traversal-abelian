# tiny DSL for symbolic Y-lists: linear forms over atoms, pieces, numeric check
O,I=False,True
class Lin:
    def __init__(s,d=None):
        s.d={k:v for k,v in (d or {}).items() if v!=0}
    @staticmethod
    def c(x): return x if isinstance(x,Lin) else Lin({'1':x})
    def __add__(s,o):
        o=Lin.c(o); d=dict(s.d)
        for k,v in o.d.items(): d[k]=d.get(k,0)+v
        return Lin(d)
    __radd__=__add__
    def __neg__(s): return Lin({k:-v for k,v in s.d.items()})
    def __sub__(s,o): return s+(-Lin.c(o))
    def __rsub__(s,o): return Lin.c(o)-s
    def __mul__(s,c):
        assert isinstance(c,int); return Lin({k:v*c for k,v in s.d.items()})
    __rmul__=__mul__
    def ev(s,env): return sum(v*env[k] for k,v in s.d.items())
    def subs(s,var,val):  # substitute atom var by Lin val
        d=dict(s.d); c=d.pop(var,0); return Lin(d)+Lin.c(val)*c
    def __repr__(s): return "+".join("%d*%s"%(v,k) for k,v in sorted(s.d.items()))
def A_(name): return Lin({name:1})
ONE=Lin({'1':1})
# pieces: tuples
def col(y,D,f): return ('col',y,D,f)
def zevA(D,y0,n): return ('zevA',D,y0,n)
def zup(D,y0,n): return ('zup',D,y0,n)
def zerD(D,y0,n): return ('zerD',D,y0,n)
def zevD(D,y0,n): return ('zevD',D,y0,n)
def colC(P,M,u,x0,n): return ('colC',P,M,u,x0,n)
def colE(P,M,u,x0,n): return ('colE',P,M,u,x0,n)
def lit(*cells): return ('lit',list(cells))
def run(y0,n): return ('run',y0,n)
def runD(y0,n): return ('runD',y0,n)
def rep(unit,t0,cnt): return ('rep',unit,t0,cnt)     # unit: function u-> list of pieces (u is Lin-valued var); ascending t0..t0+cnt-1
def repD(unit,t0,cnt): return ('repD',unit,t0,cnt)  # descending t0+cnt-1 .. t0
def cells(piece,env):
    k=piece[0]; E=lambda x: Lin.c(x).ev(env)
    if k=='col':
        y,D=E(piece[1]),E(piece[2])
        c=[(y,O),(y,I),(y+D,I),(y+D,O)]
        return c if piece[3]=='L' else [(y+D,O),(y+D,I),(y,I),(y,O)]
    if k in('zevA','zup','zerD','zevD'):
        D,y0,n=E(piece[1]),E(piece[2]),E(piece[3]); assert n>=0
        def zz(t): y=y0+2*t; return [(y,O),(y,I),(y+D,I),(y+D,O),(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O)]
        def zzU(t): y=y0+2*t; return [(y+D,O),(y+D,I),(y,I),(y,O),(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O)]
        def zzr(t): y=y0+2*t; return [(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O),(y+D,O),(y+D,I),(y,I),(y,O)]
        def zzu(t): y=y0+2*t; return [(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O),(y,O),(y,I),(y+D,I),(y+D,O)]
        f={'zevA':zz,'zup':zzU,'zerD':zzr,'zevD':zzu}[k]
        ts=range(n) if k in('zevA','zup') else range(n-1,-1,-1)
        return sum((f(t) for t in ts),[])
    if k in ('colC','colE'):
        P,M,u,x0,n=[E(x) for x in piece[1:]]
        out=[]
        ts=range(n) if k=='colC' else range(n-1,-1,-1)
        for t in ts:
            x=x0+2*t
            if k=='colC': out+=[(P+x,O),(P+x,I),(M+x,I),(u+x,I),(u+x,O),(u+x+1,O),(u+x+1,I),(M+x+1,I),(P+x+1,I),(P+x+1,O)]
            else: out+=[(P+x+1,O),(P+x+1,I),(M+x+1,I),(u+x+1,I),(u+x+1,O),(u+x,O),(u+x,I),(M+x,I),(P+x,I),(P+x,O)]
        return out
    if k=='lit': return [(E(y),sd) for y,sd in piece[1]]
    if k=='run': y0,n=E(piece[1]),E(piece[2]); return [(y0+t,O) for t in range(n)]
    if k=='runD': y0,n=E(piece[1]),E(piece[2]); return [(y0+t,O) for t in range(n-1,-1,-1)]
    if k in ('rep','repD'):
        t0,cnt=E(piece[2]),E(piece[3]); out=[]
        ts=range(t0,t0+cnt) if k=='rep' else range(t0+cnt-1,t0-1,-1)
        for t in ts:
            env2=dict(env); env2['u']=t; env2['uL']=t*env['L']
            for p in piece[1]: out+=cells(p,env2)
        return out
    raise Exception(k)
def ylist(pieces,env): return sum((cells(p,env) for p in pieces),[])
def check(Y,m,k):
    assert len(Y)==2*m,(len(Y),2*m)
    assert sorted(Y)==sorted((y,sd) for y in range(m) for sd in (O,I)),"cover"
    for i,((x,p),(y,q)) in enumerate(zip(Y,Y[1:])):
        if p!=q: assert x==y,("spoke",i,x,y)
        elif not p: assert (y-x)%m in (1,m-1),("rim",i,x,y)
        else: assert (y-x)%m in (k%m,(-k)%m),("inner",i,x,y)
    sp=sum(1 for u,v in zip(Y,Y[1:]) if u[1]!=v[1]); assert 2*m<=3*sp+1
    return sp
def firstdiff(Y,G):
    for i,(u,v) in enumerate(zip(Y,G)):
        if u!=v: return i
    return min(len(Y),len(G))
