"""protoE.py: Python prototype of the vertex lists of FTGPUnifE.lean (family (E), Theorem 9.13), checked as Hamiltonian paths with m - a spokes for n <= 5, s <= 4, and compared with the rule's sigma/tau path (dec.py, gen2/ftpath.py) for b <= 40; exit 1 on any failure. usage: python3 protoE.py"""
# prototype of the (n,s) list Y for family (E): E2 b=6n+8, E4 b=6n+10; a=(2s+1)b+3; k as in the Lean module
import sys
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gen2'))
O,I=False,True
def zig(D,y0,n):
    out=[]
    for t in range(n):
        y=y0+2*t
        out+=[(y,O),(y,I),(y+D,I),(y+D,O),(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O)]
    y=y0+2*n; out+=[(y,O),(y,I),(y+D,I),(y+D,O)]; return out
def zevA(D,y0,n):
    out=[]
    for t in range(n):
        y=y0+2*t
        out+=[(y,O),(y,I),(y+D,I),(y+D,O),(y+1+D,O),(y+1+D,I),(y+1,I),(y+1,O)]
    return out
def zup(D,y0,n):
    out=[]
    for t in range(n):
        y=y0+2*t
        out+=[(y+D,O),(y+D,I),(y,I),(y,O),(y+1,O),(y+1,I),(y+1+D,I),(y+1+D,O)]
    return out
def zigU(D,y0,n):
    y=y0+2*n; return zup(D,y0,n)+[(y+D,O),(y+D,I),(y,I),(y,O)]
def colE(P,M,u,x0,t):
    x=x0+2*t
    return [(P+x+1,O),(P+x+1,I),(M+x+1,I),(u+x+1,I),(u+x+1,O),(u+x,O),(u+x,I),(M+x,I),(P+x,I),(P+x,O)]
def Y(case,n,s):
    b=6*n+8 if case==2 else 6*n+10
    a=(2*s+1)*b+3; L=b+(2*s+1)*a; m=a*a+b*b; assert m==b*L+3*a
    h=(L-1)//2; hA=(a-1)//2
    if case==2: k=(2*n+3)*L+a; MK=(4*n+5)*L+2*a
    else: k=(4*n+7)*L+2*a; MK=(2*n+3)*L+a
    assert MK+k==m
    P=k-a; M=m-a; u=m-a-k
    sp=(2*n+1)*L+2*h if case==2 else MK+(2*n+2)*L+2*h
    out=[]
    for t in reversed(range(hA)): out+=colE(P,M,u,1,t)
    out+=[(P,O),(P,I),(M,I),(u,I),(u,O)]
    out+=[(u-1,O),(u-1,I),(sp,I),(sp,O)]
    if case==2: out+=zig(MK,(2*n+2)*L,h)
    else: out+=zig(MK,MK+(2*n+3)*L,h)
    out+=[(M+t,O) for t in range(a)]
    def SB(t):
        if case==2: return zig(MK,2*t*L,h)+zigU(k,k+2*t*L,h)+zigU(k,(2*t+1)*L,h)
        return zig(MK,2*t*L,h)+zig(MK,MK+(2*t+1)*L,h)+zigU(k,(2*t+1)*L,h)
    if case==2:
        for t in range(n): out+=SB(t)
        out+=zig(MK,2*n*L,h)+zigU(k,k+2*n*L,h)+zup(k,(2*n+1)*L,h)
    else:
        for t in range(n+1): out+=SB(t)
        out+=zevA(MK,2*(n+1)*L,h)
    return b,a,m,k,out
def chk(case,n,s):
    b,a,m,k,Yl=Y(case,n,s)
    assert (b*k+a)%m==0 and (k*k+1)%m==0
    assert len(Yl)==2*m, (len(Yl),2*m)
    assert all(0<=y<m for y,_ in Yl)
    assert sorted(Yl)==sorted((y,sd) for y in range(m) for sd in (False,True)), "cover"
    for (x,p),(y,q) in zip(Yl,Yl[1:]):
        if p!=q: assert x==y
        elif not p: assert (y-x)%m in (1,m-1),(x,y)
        else: assert (y-x)%m in (k%m,(-k)%m),(x,y)
    sp=sum(1 for u,v in zip(Yl,Yl[1:]) if u[1]!=v[1])
    assert sp==m-a and 2*m<=3*sp+1
    # independent comparison: the sigma/tau path of the row-only rule with ends (-2,b-1), (-1,1), built by gen2/ftpath.py
    if b<=40:
        from dec import rule
        mm,kk,G=rule(b,a,(-2,b-1),(-1,1))
        assert mm==m and kk%m==k%m
        return G==Yl or G[::-1]==Yl
    return None
if __name__=="__main__":
    cnt=0; cmp=0; bad=0
    for case in (2,4):
        for n in range(0,6):
            for s in range(0,5):
                try: ok=chk(case,n,s)
                except AssertionError as e: print("E",case,n,s,"chk fail",str(e)[:80]); bad+=1; continue
                cnt+=1
                if ok is not None: cmp+=1
                if ok is False: print("E differs from rule",case,n,s); bad+=1
    print("OK" if bad==0 else "FAIL",cnt,"compared with the rule:",cmp,"bad",bad)
    sys.exit(1 if bad else 0)
