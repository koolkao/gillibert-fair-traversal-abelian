"""Driver: infer pieces for (b, class c), shift s so the family is valid for all s >= 0, generate Lean, write file."""
import sys, sympy as sp
from infer import infer, check, s_, t_
import genfam
import os
RULES=eval(open('../gen2/bfamily.py').read().split('RULES=')[1].split('\nb,A0,A')[0])
if os.environ.get('GEN3'):
    sys.path.insert(0,'../gen3'); import rules as _r3; RULES.update(_r3.RULES)
def shifted(info,sh):
    f=lambda e: sp.expand(e.subs(s_,s_+sh)) if e is not None else None
    ps=[]
    for k,c,ents in info['pieces']:
        c=f(c); ents=[(f(e),x) for e,x in ents]
        if k=='blk' and c.is_Integer:   # constant count: unroll into a fixed piece
            k='fix'; ents=[(sp.expand(e.subs(t_,t)),x) for t in range(int(c)) for e,x in ents]; c=None
        if k=='fix' and ps and ps[-1][0]=='fix': ps[-1]=('fix',None,ps[-1][2]+ents)
        else: ps.append((k,c,ents))
    return dict(pieces=ps,m=f(info['m']),k=f(info['k']),a=f(info['a']))
def b4rule(c):
    def f(a,m,k):
        if c==1:
            s0=(-a-2*k)%m; return [m-1]+[(s0+j)%m for j in range(a-1)],k-3,s0-2
        p,q={3:(1,2),5:(1,-2-k),7:(-2+3*k,-1+k)}[c]
        return list(range(m-a,m)),p,q
    return f
RULES[4]={c:(b4rule(c),None) for c in (1,3,5,7)}
def family(b,c):
    patch,ends=RULES[b][c]
    info,err=infer(b,c,patch,ends)
    if err: raise Exception(err)
    sh=0
    while True:
        try:
            for s in range(sh,sh+12): check(info,s,b)
            inf2=shifted(info,sh)
            assert all(int(p[1].subs(s_,s))>=1 for p in inf2['pieces'] if p[0]=='blk' for s in range(0,60))
            break
        except Exception: sh+=1
        assert sh<6
    return shifted(info,sh),sh
if __name__=="__main__":
    OK=[]; META={}
    out=["import FTGPFam","","namespace FTGPF","open FTGP FTGPN FTGPC",""]
    for arg in sys.argv[2:]:
        b,c=map(int,arg.split(':'))
        try: info,sh=family(b,c)
        except Exception as e:
            print(arg,"FAILED",repr(e)[:300],flush=True); continue
        try: body=genfam.gen(f"b{b}c{c}",info,b,"x")
        except Exception as e:
            print(arg,"GEN FAILED",repr(e)[:300],flush=True); continue
        OK.append(arg); META[arg]=dict(b=b,c=c,shift=sh,a=str(info['a']),k=str(info['k']),m=str(info['m']))
        a0=c+2*b*sh
        T=f"b{b}c{c}"
        title=f"Row + patch family b = {b}, a ≡ {c} (mod {2*b}): Fair Traversal for GP(a² + {b*b}, k), a = {a0} + {2*b}s, k ≡ −a/{b}"
        out.append(f"section {T}\n"); out.append(genfam.gen(T,info,b,title)); out.append(f"\nend {T}\n")
        print(arg,"shift",sh,"a =",info['a'],"k =",info['k'],flush=True)
    out.append("end FTGPF\n")
    for arg in OK:
        b,c=map(int,arg.split(':')); out.append(f"#print axioms FTGPF.ft_b{b}c{c}")
    import json; json.dump(META,open(sys.argv[1]+'.json','w'),indent=1)
    open(sys.argv[1],'w').write("\n".join(out)+"\n")
    import subprocess; subprocess.run(['python3','patchgen.py',sys.argv[1]])
