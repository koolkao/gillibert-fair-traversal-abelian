"""protoT.py: Python prototype of the vertex lists of FTGPUnifT.lean (families (T1), (T2), Theorem 9.13), checked as Hamiltonian paths and compared with the rule's path (dec.py, gen2/ftpath.py); exit 1 on any failure. usage: python3 protoT.py [BMAX=60] [SMAX=4]"""
# prototype of the symbolic vertex lists for T1 (b=6β'+8) and T2a (b=18j+18), T2b (b=18j+24); a = 2sb + c
import sys
from dec import rule
O,I=False,True
def zz(D,y0,t): y=y0+2*t; return [(y,O),(y,I),(y+D,I),(y+D,O),(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O)]
def zzU(D,y0,t): y=y0+2*t; return [(y+D,O),(y+D,I),(y,I),(y,O),(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O)]
def zzr(D,y0,t): y=y0+2*t; return [(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O),(y+D,O),(y+D,I),(y,I),(y,O)]
def zzu(D,y0,t): y=y0+2*t; return [(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O),(y,O),(y,I),(y+D,I),(y+D,O)]
def blk(f,n): return sum((f(t) for t in range(n)),[])
def blkD(f,n): return sum((f(t) for t in range(n-1,-1,-1)),[])
def zevA(D,y0,n): return blk(lambda t:zz(D,y0,t),n)
def zup(D,y0,n): return blk(lambda t:zzU(D,y0,t),n)
def zerD(D,y0,n): return blkD(lambda t:zzr(D,y0,t),n)
def zevD(D,y0,n): return blkD(lambda t:zzu(D,y0,t),n)
def zig(D,y0,n): y=y0+2*n; return zevA(D,y0,n)+[(y,O),(y,I),(y+D,I),(y+D,O)]
def zigU(D,y0,n): y=y0+2*n; return zup(D,y0,n)+[(y+D,O),(y+D,I),(y,I),(y,O)]
def c1L(y,D): return [(y,O),(y,I),(y+D,I),(y+D,O)]
def c1U(y,D): return [(y+D,O),(y+D,I),(y,I),(y,O)]
def colC(P,M,u,x0,t):
    x=x0+2*t
    return [(P+x,O),(P+x,I),(M+x,I),(u+x,I),(u+x,O),(u+x+1,O),(u+x+1,I),(M+x+1,I),(P+x+1,I),(P+x+1,O)]
def colE(P,M,u,x0,t):
    x=x0+2*t
    return [(P+x+1,O),(P+x+1,I),(M+x+1,I),(u+x+1,I),(u+x+1,O),(u+x,O),(u+x,I),(M+x,I),(P+x,I),(P+x,O)]
def J(P,M,u,x): return [(P+x,O),(P+x,I),(M+x,I),(u+x,I),(u+x,O)]
def T1(bp,s):
    b=6*bp+8; c=2*bp+3; a=2*s*b+c; L0=b+2*s*a; L1=L0+a; m=a*a+b*b
    hP=L0//2; hL=(L1-1)//2; nA=(a-1)//2
    assert L0==2*hP and L1==2*hL+1 and a==2*nA+1
    k=3*L0+a; N=(6*bp+5)*L0+(2*bp+2)*a; M=(6*bp+8)*L0+(2*bp+2)*a
    assert m==M+a and m==N+k
    sp=(6*bp+4)*L0+2*bp*a+2*nA; y5=(6*bp+1)*L0+2*bp*a; P=(6*bp+5)*L0+(2*bp+1)*a; u=3*L0
    Y=zerD(N,0,hP)+[(M+t,O) for t in range(a-1,-1,-1)]+zevD(N,2*L0,hP)+c1U(sp,k)+zup(k,y5,hP)
    Y+=blk(lambda t:colC(P,M,u,0,t),nA)+J(P,M,u,a-1)
    for t in range(bp): Y+=zevA(k,(2*t+1)*k,hP)+zup(k,L0+2*t*k,hP)+zig(k,(2*t+1)*k+2*L0,hL)
    Y+=zig(k,(2*bp+1)*k,hP-1)
    return b,a,m,k,Y
def T2(case,j,s):
    if case=='a': b=18*j+18; c=6*j+5
    else: b=18*j+24; c=6*j+7
    a=2*s*b+c; L0=b+2*s*a; L1=L0+a; m=a*a+b*b
    hP=L0//2; hL=(L1-1)//2; nA=(a-1)//2
    p=lambda n,l:(n-1)*L0+l*a
    if case=='a': K=(12*j+11)*L0+(4*j+3)*a; N=(6*j+7)*L0+(2*j+2)*a
    else: K=(6*j+7)*L0+(2*j+2)*a; N=(12*j+17)*L0+(4*j+5)*a
    M=m-a; assert m==K+N
    if case=='a':
        Y=zevD(N,p(6*j+5,2*j+1),hP)
    else:
        Y=zerD(K,p(6*j+8,2*j+2),hP)
    Y+=J(K-a,M,N-a,a-1)+blkD(lambda t:colE(N-a,M,K-a,0,t),nA)
    if case=='a':
        Y+=zerD(N,p(6*j+7,2*j+1),hP)+c1L(p(6*j+7,2*j+1)-1,K)+zup(N,p(12*j+11,4*j+2),hP)
    else:
        Y+=zevD(K,p(6*j+10,2*j+2),hP)+c1L(p(12*j+16,4*j+4)+L0-1,K)+zup(N,p(6*j+7,2*j+1),hP)
    Y+=[(M+t,O) for t in range(a)]
    Y+=zevA(N,0,hP)
    def s3(t): return zevA(K,p(2+6*t,2*t),hP)+zevA(N,p(3+6*t,2*t),hP)+zig(K,p(4+6*t,2*t),hL)
    if case=='a':
        def s1(t): return zup(N,p(6*j+9+6*t,2*j+2+2*t),hP)+zup(K,p(6+6*t,1+2*t),hP)+zigU(N,p(6*j+11+6*t,2*j+2+2*t),hL)
        def s2(t): return zup(N,p(5+6*t,1+2*t),hP)+zevA(N,p(6*j+13+6*t,2*j+3+2*t),hP)+zigU(N,p(7+6*t,1+2*t),hL)
        tail=zup(N,p(12*j+9,4*j+2),hP)+zigU(K,p(6*j+6,2*j+1),hP-1)
    else:
        def s1(t): return zevA(K,p(6*j+12+6*t,2*j+3+2*t),hP)+zup(K,p(6+6*t,1+2*t),hP)+zig(K,p(6*j+14+6*t,2*j+3+2*t),hL)
        def s2(t): return zup(N,p(5+6*t,1+2*t),hP)+zup(K,p(6*j+16+6*t,2*j+4+2*t),hP)+zigU(N,p(7+6*t,1+2*t),hL)
        tail=s1(j)+zup(N,p(6*j+5,2*j+1),hP)+zigU(K,p(12*j+16,4*j+4),hP-1)
    Y+=s3(0)
    for t in range(j): Y+=s1(t)+s2(t)+s3(t+1)
    Y+=tail
    return b,a,m,K,Y
def chk(Y,m,k):
    assert len(Y)==2*m,(len(Y),2*m)
    assert sorted(Y)==sorted((y,sd) for y in range(m) for sd in (O,I)),"cover"
    for (x,p),(y,q) in zip(Y,Y[1:]):
        if p!=q: assert x==y,(x,y)
        elif not p: assert (y-x)%m in (1,m-1),(x,y)
        else: assert (y-x)%m in (k%m,(-k)%m),(x,y)
    sp=sum(1 for u,v in zip(Y,Y[1:]) if u[1]!=v[1]); assert 2*m<=3*sp+1 and (k*k+1)%m==0
def same(fam,b,a,Y):
    c=(b+1)//3 if fam=='T1' else (b-3)//3
    if fam=='T1': p=(-2,b-c); q=(-1,c)
    else: p=(-2,b-c-1); q=(-1,c+1)
    m,k,G=rule(b,a,p,q)
    return G==Y or G[::-1]==Y
if __name__=="__main__":
    BMAX=int(sys.argv[1]) if len(sys.argv)>1 else 60; SM=int(sys.argv[2]) if len(sys.argv)>2 else 4
    n=0;bad=0
    for bp in range(0,10):
        for s in range(SM+1):
            b,a,m,k,Y=T1(bp,s)
            if b>BMAX: continue
            try: chk(Y,m,k)
            except AssertionError as e: print("T1",bp,s,"chk fail",str(e)[:80]); bad+=1; continue
            n+=1
            if not same('T1',b,a,Y): print("T1 differs",b,s); bad+=1
    for case in 'ab':
        for j in range(0,4):
            for s in range(SM+1):
                b,a,m,k,Y=T2(case,j,s)
                if b>BMAX: continue
                try: chk(Y,m,k)
                except AssertionError as e: print("T2",case,j,s,"chk fail",str(e)[:80]); bad+=1; continue
                n+=1
                if not same('T2',b,a,Y): print("T2 differs",case,b,s); bad+=1
    print("checked",n,"bad",bad)
    sys.exit(1 if bad else 0)
