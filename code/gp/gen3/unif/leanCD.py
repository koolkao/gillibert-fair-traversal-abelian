"""The Hamiltonian paths of FTGPUnifC.lean (YC0p, YC2p: case (C) of Theorem 9.12, a = 2sb + 1, k = Lambda) and
FTGPUnifD.lean (YD0p, YD2p: case (D), a = 2(s + 1)b - 1, k = -Lambda) as Python lists of (rim position, side) pairs
(side False = outer, True = inner), b = 4n + 4 (C0, D0) or 4n + 6 (C2, D2), built from the same blocks as the Lean
files (zig, zup, zevA, zerD, zevD bands; colC/colE double columns; GCt/GDt 4-chain blocks), and a check that each is
a Hamiltonian path of GP(a^2 + b^2, k) with >= (2m - 1)/3 spokes and k^2 = -1.  The Lean files prove this for all
n, s; this script only guards the transcription.  usage: leanCD.py NMAX SMAX   (C: s >= 1; D: s >= 0)"""
import sys
if not __debug__: sys.exit('leanCD.py: run without -O (the checks are assert statements)')
O,I=False,True
def zz(D,y0,t): y=y0+2*t; return [(y,O),(y,I),(y+D,I),(y+D,O),(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O)]
def zig(D,y0,n): 
    out=[]
    for t in range(n): out+=zz(D,y0,t)
    y=y0+2*n; return out+[(y,O),(y,I),(y+D,I),(y+D,O)]
def zzU(D,y0,t): y=y0+2*t; return [(y+D,O),(y+D,I),(y,I),(y,O),(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O)]
def zup(D,y0,n): return sum((zzU(D,y0,t) for t in range(n)),[])
def zzr(D,y0,t): y=y0+2*t; return [(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O),(y+D,O),(y+D,I),(y,I),(y,O)]
def zzu(D,y0,t): y=y0+2*t; return [(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O),(y,O),(y,I),(y+D,I),(y+D,O)]
def zerD(D,y0,n): return sum((zzr(D,y0,t) for t in range(n-1,-1,-1)),[])
def zevD(D,y0,n): return sum((zzu(D,y0,t) for t in range(n-1,-1,-1)),[])
def colC(P,M,u,x0,t):
    p,q,r=P+x0+2*t,M+x0+2*t,u+x0+2*t
    return [(p,O),(p,I),(q,I),(r,I),(r,O),(r+1,O),(r+1,I),(q+1,I),(p+1,I),(p+1,O)]
def GC(L,X,Y,rho):
    B=(4*rho+1)*L
    out=[(B,O),(B,I),(B+L,I),(B+2*L,I),(B+3*L,I),(B+3*L,O),(B+3*L-1,O)]
    out+=zerD(L,B+2*L+1,X+Y)
    out+=[(B+2*L,O),(B+2*L-1,O)]
    out+=zevD(L,B+1,X+Y)
    out+=[(B+L,O),(B+L-1,O),(B+L-1,I),(B+2*L-1,I),(B+3*L-1,I),(B+4*L-1,I),(B+4*L-1,O)]
    return out
def C2(n,s):  # b=4n+6, a=2sb+1, s>=1
    b=4*n+6; a=2*s*b+1; L=b+2*s*a; m=a*a+b*b; M=b*L; P=M-L; u=L-a
    X=(a-1)//2; Y=(L-a-1)//2; assert a==2*X+1 and L==2*X+2*Y+2 and M+a==m
    out=zup(m-L,1,Y)+[(M+t,O) for t in range(a)]
    out+=[(0,O),(0,I),(m-L,I),(m-L,O),(m-L-1,O),(m-L-1,I),(m-1,I),(L-1,I),(L-1,O)]
    for r in range(n+1): out+=GC(L,X,Y,r)
    for t in range(X): out+=colC(P,M,u,0,t)
    return m,L,out
def C0(n,s):  # b=4n+4
    b=4*n+4; a=2*s*b+1; L=b+2*s*a; m=a*a+b*b; M=b*L; P=M-L; u=L-a
    X=(a-3)//2; Y=(L-a-3)//2; assert a==2*X+3 and L==2*X+2*Y+6 and M+a==m
    Xg,Yg=X+1,Y+1  # GC uses (L-2)/2 = Xg+Yg
    out=zig(m-L,1,Y)+[(M-1+t,O) for t in range(a+1)]
    out+=[(0,O),(0,I),(m-L,I),(m-L,O),(m-L-1,O),(m-L-1,I),(m-1,I),(L-1,I),(L-1,O)]
    for r in range(n): out+=GC(L,Xg,Yg,r)
    Q=P-L
    out+=[(Q-L,O),(Q-L,I),(Q,I),(P,I),(M,I),(u,I),(u,O),(u-1,O),(u-1,I),(M-1,I),(P-1,I),(Q-1,I),(Q-1,O),(Q,O)]
    out+=zup(L,Q-L+1,Xg+Yg)
    out+=[(P-1,O),(P,O)]
    for t in range(X): out+=colC(P,M,u,1,t)
    out+=[(P+a-2,O),(P+a-2,I),(M+a-2,I),(L-2,I),(L-2,O)]
    return m,L,out
def zevA(D,y0,n): return sum((zz(D,y0,t) for t in range(n)),[])
def zigD(D,y0,n):
    y=y0+2*n; return [(y+D,O),(y+D,I),(y,I),(y,O)]+zerD(D,y0,n)
def colE(P,M,u,x0,t):
    x=x0+2*t
    return [(P+x+1,O),(P+x+1,I),(M+x+1,I),(u+x+1,I),(u+x+1,O),(u+x,O),(u+x,I),(M+x,I),(P+x,I),(P+x,O)]
def GD(L,H,g):
    out=[(g+4*L-1,O),(g+4*L-1,I),(g+3*L-1,I),(g+2*L-1,I),(g+L-1,I),(g+L-1,O),(g+L,O)]
    out+=zup(L,g+1,H)+[(g+2*L-1,O),(g+2*L,O)]+zevA(L,g+2*L+1,H)
    out+=[(g+3*L-1,O),(g+3*L,O),(g+3*L,I),(g+2*L,I),(g+L,I),(g,I),(g,O)]
    return out
def D0(n,s):  # b=4n+4, a=(2s+2)b-1
    b=4*n+4; a=(2*s+2)*b-1; L=b+(2*s+2)*a; m=a*a+b*b; M=m-a; u=L-a; P=M-L
    assert b*L==m+a and (L-a-1)%2==0 and L%2==0
    H=(L-2)//2; h=(L-a-1)//2
    out=zerD(L,0,h)+[(M+a-1-t,O) for t in range(a)]+zigD(L,m-2*L,h)
    for i in range(n-1,-1,-1): out+=GD(L,H,L+u+4*i*L)
    out+=[(L+u-1,O),(L+u-1,I),(u-1,I),(u-1,O),(u,O),(u,I),(M,I),(P,I),(P,O)]
    for t in range((a-1)//2): out+=colC(P,M,u,1,t)
    return m,-L,out
def D2(n,s):  # b=4n+6
    b=4*n+6; a=(2*s+2)*b-1; L=b+(2*s+2)*a; m=a*a+b*b; M=m-a; u=L-a; P=M-L
    assert b*L==m+a
    H=(L-2)//2
    out=zig(L,1,(L-a-3)//2)+[(L+u-1,O),(L+u,O)]+zevA(L,L+u+1,H)+[(2*L+u-1,O)]
    out+=[(2*L+u,O),(2*L+u,I),(L+u,I),(u,I),(M,I),(P,I),(P,O),(P-1,O),(P-1,I),(M-1,I),(M-1,O)]
    out+=[(M+t,O) for t in range(a)]
    out+=[(0,O),(0,I),(L,I),(L,O),(L-1,O),(L-1,I),(m-1,I),(m-1-L,I),(m-1-L,O)]
    for t in range((a-3)//2-1,-1,-1): out+=colE(P,M,u,2,t)
    out+=[(P+1,O),(P+1,I),(M+1,I),(u+1,I),(u+1,O),(u,O)]
    out+=[(u-1,O),(u-1,I),(L+u-1,I),(2*L+u-1,I),(3*L+u-1,I),(3*L+u-1,O)]
    for j in range(n): out+=GCb(L,H,3*L+u+4*j*L)
    out+=zevA(L,3*L+u+4*n*L,(L-a-1)//2)
    return m,-L,out
def GCb(L,H,B):
    out=[(B,O),(B,I),(B+L,I),(B+2*L,I),(B+3*L,I),(B+3*L,O),(B+3*L-1,O)]
    out+=zerD(L,B+2*L+1,H)+[(B+2*L,O),(B+2*L-1,O)]+zevD(L,B+1,H)
    out+=[(B+L,O),(B+L-1,O),(B+L-1,I),(B+2*L-1,I),(B+3*L-1,I),(B+4*L-1,I),(B+4*L-1,O)]
    return out
def chk(f,n,s):
    m,k,Yl=f(n,s)
    assert len(Yl)==2*m,(len(Yl),2*m)
    assert sorted(Yl)==sorted((y,sd) for y in range(m) for sd in (False,True)),"cover"
    for (x,p),(y,q) in zip(Yl,Yl[1:]):
        if p!=q: assert x==y
        elif not p: assert (y-x)%m in (1,m-1),(x,y)
        else: assert (y-x)%m in (k%m,(-k)%m),(x,y)
    sp=sum(1 for u,v in zip(Yl,Yl[1:]) if u[1]!=v[1]); assert 2*m<=3*sp+1 and (k*k+1)%m==0
    return sp,m

if __name__=="__main__":
    NM,SM=int(sys.argv[1]),int(sys.argv[2]); c=0
    for n in range(NM+1):
        for s in range(SM+1):
            if s>=1: chk(C0,n,s); chk(C2,n,s); c+=2
            chk(D0,n,s); chk(D2,n,s); c+=2
    print("instances",c,"all OK (C0, C2: a = 2sb + 1, s >= 1; D0, D2: a = 2(s + 1)b - 1; b = 4n + 4, 4n + 6)")
