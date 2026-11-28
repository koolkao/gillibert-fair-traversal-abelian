"""The Hamiltonian paths of FTGPUnifA.lean (YA, case (A) of Theorem 9.12, k = Lambda) and FTGPUnifB.lean (YB, case (B),
k = -Lambda) as Python lists of (rim position, side) pairs (side False = outer, True = inner), b = 2n + 4, and a check
that each is a Hamiltonian path of GP(a^2 + b^2, k) with >= (2m - 1)/3 spokes and k^2 = -1.  The Lean files prove this
for all n, s; this script only guards the transcription.  usage: leanAB.py NMAX SMAX"""
import sys
if not __debug__: sys.exit('leanAB.py: run without -O (the checks are assert statements)')
# prototype of the (beta,s) list Y for class A, checked as a Hamiltonian path of GP(m, Lam)
def YA(be,s):
    b=2*be+4; a=(2*s+1)*b+1; L=b+(2*s+1)*a; m=a*a+b*b; O,I=False,True
    out=[]
    hA=(2*s+1)*(be+2)
    for t in range(hA):
        x1=b+2*s*a+1+2*t; x2=(b-1)*L+1+2*t; R=b*L+1+2*t
        out+=[(x1,O),(x1,I),(R,I),(x2,I),(x2,O),(x2+1,O),(x2+1,I),(R+1,I),(x1+1,I),(x1+1,O)]
    hL=be+2+(2*s+1)**2*(be+2)+s; assert 2*hL+1==L
    for rho in range(be+1):
        y0=(2*rho+1)*L
        for t in range(hL):
            y=y0+2*t
            out+=[(y,O),(y,I),(y+L,I),(y+L,O),(y+L+1,O),(y+L+1,I),(y+1,I),(y+1,O)]
        y=y0+2*hL
        out+=[(y,O),(y,I),(y+L,I),(y+L,O)]
    P1=(b-1)*L; u=b+2*s*a
    out+=[(P1,O),(P1,I),(b*L,I),(u,I),(u,O),(u-1,O),(u-1,I),(b*L-1,I),(b*L-1,O)]
    out+=[(b*L+t,O) for t in range(a)]
    B=(b-1)*L+a; hS=be+1+s*a
    for t in range(hS):
        y=2*t
        out+=[(y,O),(y,I),(y+B,I),(y+B,O),(y+1+B,O),(y+1+B,I),(y+1,I),(y+1,O)]
    y=2*hS; out+=[(y,O),(y,I),(y+B,I),(y+B,O)]
    return m,L,out
def chk(be,s):
    m,k,Yl=YA(be,s)
    assert len(Yl)==2*m, (len(Yl),2*m)
    assert sorted(Yl)==sorted((y,sd) for y in range(m) for sd in (False,True)), "cover"
    for (x,p),(y,q) in zip(Yl,Yl[1:]):
        if p!=q: assert x==y
        elif not p: assert (y-x)%m in (1,m-1),(x,y)
        else: assert (y-x)%m in (k%m,(-k)%m),(x,y)
    sp=sum(1 for u,v in zip(Yl,Yl[1:]) if u[1]!=v[1])
    assert 2*m<=3*sp+1 and (k*k+1)%m==0
    return sp
def YB(n,s):
    b=2*n+4; a=2*s*b+2*n+3; Lp=b+2*s*a; L=Lp+a; m=a*a+b*b; O,I=False,True
    h1=n+1+s*a; hA=2*s*(n+2)+n+1; hL=h1+hA+1; y3=(2*n+1)*L+Lp; MB=(2*n+2)*L+2*Lp; U=y3+Lp
    assert Lp==2*h1+2 and a==2*hA+1 and L==2*hL+1 and MB+a==m and b*L==m+a and MB==y3+L+Lp
    out=[]
    D=L; y0=0; out+=[(y0+2*h1+D,O),(y0+2*h1+D,I),(y0+2*h1,I),(y0+2*h1,O)]
    for t in range(h1-1,-1,-1):
        y=y0+2*t; out+=[(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O),(y+D,O),(y+D,I),(y,I),(y,O)]
    for t in range(a-1,-1,-1): out.append((MB+t,O))
    for t in range(h1,-1,-1):
        y=y3+2*t; out+=[(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O),(y,O),(y,I),(y+D,I),(y+D,O)]
    for t in range(hA-1,-1,-1):
        out+=[(U+2*t+2,O),(U+2*t+2,I),(MB+2*t+2,I),(Lp+2*t+2,I),(Lp+2*t+2,O),(Lp+2*t+1,O),(Lp+2*t+1,I),(MB+2*t+1,I),(U+2*t+1,I),(U+2*t+1,O)]
    out+=[(U,O),(U,I),(MB,I),(Lp,I),(Lp,O)]
    out+=[(2*h1+1,O),(2*h1+1,I),(2*h1+1+L,I),(2*h1+1+L,O)]
    for r in range(n):
        y0=Lp+(2*r+1)*L
        for t in range(hL):
            y=y0+2*t; out+=[(y,O),(y,I),(y+L,I),(y+L,O),(y+1+L,O),(y+1+L,I),(y+1,I),(y+1,O)]
        y=y0+2*hL; out+=[(y,O),(y,I),(y+L,I),(y+L,O)]
    return m,L,out
def chkB(n,s):
    m,L,Yl=YB(n,s); k=-L
    assert len(Yl)==2*m,(len(Yl),2*m)
    assert sorted(Yl)==sorted((y,sd) for y in range(m) for sd in (False,True)),"cover"
    for (x,p),(y,q) in zip(Yl,Yl[1:]):
        if p!=q: assert x==y
        elif not p: assert (y-x)%m in (1,m-1),(x,y)
        else: assert (y-x)%m in (k%m,(-k)%m),(x,y)
    sp=sum(1 for u,v in zip(Yl,Yl[1:]) if u[1]!=v[1]); assert 2*m<=3*sp+1 and (L*L+1)%m==0
if __name__=="__main__":
    NM,SM=int(sys.argv[1]),int(sys.argv[2]); c=0
    for n in range(NM+1):
        for s in range(SM+1): chk(n,s); chkB(n,s); c+=2
    print("instances",c,"all OK (A: b = 2n + 4, a = (2s + 1)b + 1; B: a = (2s + 1)b - 1)")
