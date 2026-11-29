"""protoF.py: Python prototype of the vertex lists of FTGPUnifF.lean (family (F), Theorem 9.13), checked as Hamiltonian paths and compared with the rule's sigma/tau path (ext.py, gen2/ftpath.py) for b <= 40, s <= 4; exit 1 on any failure. usage: python3 protoF.py"""
import sys
from ext import rule
O,I=False,True
def zz(D,y0,t): y=y0+2*t; return [(y,O),(y,I),(y+D,I),(y+D,O),(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O)]
def zzr(D,y0,t): y=y0+2*t; return [(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O),(y+D,O),(y+D,I),(y,I),(y,O)]
def zzu(D,y0,t): y=y0+2*t; return [(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O),(y,O),(y,I),(y+D,I),(y+D,O)]
def zzU(D,y0,t): y=y0+2*t; return [(y+D,O),(y+D,I),(y,I),(y,O),(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O)]
def blk(f,n): return sum((f(t) for t in range(n)),[])
def blkD(f,n): return sum((f(t) for t in range(n-1,-1,-1)),[])
def zigD(D,y0,n): y=y0+2*n; return [(y+D,O),(y+D,I),(y,I),(y,O)]+blkD(lambda t:zzr(D,y0,t),n)
def zevD(D,y0,n): return blkD(lambda t:zzu(D,y0,t),n)
def zerD(D,y0,n): return blkD(lambda t:zzr(D,y0,t),n)
def zevA(D,y0,n): return blk(lambda t:zz(D,y0,t),n)
def zup(D,y0,n): return blk(lambda t:zzU(D,y0,t),n)
def colLH(y,D): return [(y,O),(y,I),(y+D,I),(y+D,O)]
def colC(P,M,u,x0,t):
    x=x0+2*t
    return [(P+x,O),(P+x,I),(M+x,I),(u+x,I),(u+x,O),(u+x+1,O),(u+x+1,I),(M+x+1,I),(P+x+1,I),(P+x+1,O)]
def par(case,B,s):
    b=6*B+(8 if case==2 else 10); a=2*s*b+6*B+(5 if case==2 else 7)
    hA=s*b+3*B+(2 if case==2 else 3); Lp=2*s*a+b; hP=s*a+3*B+(4 if case==2 else 5)
    L=Lp+a; hL=hP+hA; e=(2*B+2)*L+Lp
    g=(4*B+3)*L+2*Lp if case==2 else (4*B+5)*L+2*Lp
    m=e+g; M=(6*B+4)*L+4*Lp if case==2 else (6*B+6)*L+4*Lp
    assert a==2*hA+1 and Lp==2*hP and L==2*hL+1 and m==a*a+b*b and M==m-a
    assert (g==2*e-L) if case==2 else (g==2*e+L)
    return b,a,hA,Lp,hP,L,hL,e,g,m,M
def Y2(B,s):
    b,a,hA,Lp,hP,L,hL,e,g,m,M=par(2,B,s)
    Y=zerD(g,2*B*L+Lp,hL)
    for t in range(B-1,-1,-1):
        b2=(2*t+1)*L+Lp; b3=e+Lp+2*t*L; b4=Lp+2*t*L
        Y+=colLH(b2+2*hL,e)+zevD(e,b2,hL)+colLH(b3+2*hL,e)+zevD(e,b3,hL)+zigD(g,b4,hL)
    Y+=zerD(e,0,hP)
    Y+=[(M+t,O) for t in range(a-1,-1,-1)]
    Y+=zevD(e,(4*B+2)*L+2*Lp,hP)
    sg=2*B*L+2*hL+Lp
    Y+=[(sg+g,O),(sg+g,I),(sg,I),(sg,O)]
    Y+=zevA(e,(2*B+1)*L+Lp,hP)
    P=(2*B+1)*L+2*Lp; u=(4*B+2)*L+3*Lp
    Y+=blk(lambda t:colC(P,M,u,0,t),hA)+[(P+2*hA,O),(P+2*hA,I),(M+2*hA,I),(u+2*hA,I),(u+2*hA,O)]
    return b,a,m,(-e)%m,Y
def Y4(B,s):
    b,a,hA,Lp,hP,L,hL,e,g,m,M=par(4,B,s)
    Y=zerD(e,(4*B+3)*L+2*Lp,hL)
    for t in range(B-1,-1,-1):
        Y+=zigD(e,2*L+Lp+2*t*L,hL)
        b2=L+Lp+2*t*L
        Y+=colLH(b2+2*hL,g)+zevD(g,b2,hL)
        Y+=zigD(e,(2*B+3)*L+2*Lp+2*t*L,hL)
    Y+=zigD(e,Lp,hL)+zerD(g,0,hP)
    Y+=[(M+t,O) for t in range(a-1,-1,-1)]
    Y+=zevD(g,(2*B+1)*L+Lp,hP)
    sg=(4*B+3)*L+2*Lp+2*hL
    Y+=[(sg+e,O),(sg+e,I),(sg,I),(sg,O)]
    Y+=zup(e,e,hP)
    P=2*e+Lp; u=(2*B+1)*L+2*Lp
    Y+=blk(lambda t:colC(P,M,u,0,t),hA)+[(P+2*hA,O),(P+2*hA,I),(M+2*hA,I),(u+2*hA,I),(u+2*hA,O)]
    return b,a,m,e,Y
def chk(Y,m,k):
    assert len(Y)==2*m,(len(Y),2*m)
    assert sorted(Y)==sorted((y,sd) for y in range(m) for sd in (O,I)),"cover"
    for (x,p),(y,q) in zip(Y,Y[1:]):
        if p!=q: assert x==y,(x,y)
        elif not p: assert (y-x)%m in (1,m-1),(x,y)
        else: assert (y-x)%m in (k%m,(-k)%m),(x,y)
    sp=sum(1 for u,v in zip(Y,Y[1:]) if u[1]!=v[1]); assert 2*m<=3*sp+1 and (k*k+1)%m==0
def same_as_rule(b,a,m,k,Y):
    mm,kk,G=rule(b,a)
    GG=[(x,s=='I') for s,x in G]
    # rule uses k=kk with bk=-a; our k may be +-; path as vertex list
    return GG==Y or GG[::-1]==Y
if __name__=="__main__":
    n=0; bad=0
    for case,f in ((2,Y2),(4,Y4)):
        for B in range(0,6):
            for s in range(0,5):
                b,a,m,k,Y=f(B,s)
                try: chk(Y,m,k)
                except AssertionError as e: print("F",case,B,s,"chk fail",str(e)[:80]); bad+=1; continue
                ok=same_as_rule(b,a,m,k,Y) if b<=40 else None
                n+=1
                if ok is False: print("differs from rule",case,B,s,b,a); bad+=1
    print("checked",n,"bad",bad)
    sys.exit(1 if bad else 0)
