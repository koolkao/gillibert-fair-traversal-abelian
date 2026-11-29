import sys
from dsl import *
from rule import rule
G_,A_a,n_,nL,u_,uL,wL=A_('G'),A_('A'),A_('n'),A_('nL'),A_('u'),A_('uL'),A_('wL')
a=2*A_a+1; h=2*G_+3; L=2*G_+2*A_a+4
def envJ(b,s,beta):
    a_=(2*s+2)*b-3; L_=b+2*(s+1)*a_; h_=L_-a_
    return {'1':1,'G':(h_-3)//2,'A':(a_-1)//2,'n':beta,'nL':beta*L_,'wL':beta*L_,'L':L_}
def J16():
    K=h+4*nL+4*L; N=2*K+L; m=3*K+L
    def lab(c,i,r,uu=uL): return c*K+h+4*uu+i*L+r
    def b2(c1,c2,c3,i,r,uu,i2=None):  # (c1|i:r) -> (c2|i:r) -> (c3|..) -> (c1|i+1:r) inner; generic literal
        pass
    def U1(uu,last=False):
        P=[lit((lab(2,1,0,uu),O),(lab(2,1,0,uu),I),(lab(1,1,0,uu),I),(lab(0,1,0,uu),I),(lab(2,2,0,uu),I),(lab(2,2,0,uu),O)),
           lit((lab(2,1,L-1,uu),O),(lab(2,1,L-1,uu),I),(lab(1,1,L-1,uu),I),(lab(0,1,L-1,uu),I),(lab(2,2,L-1,uu),I),(lab(2,2,L-1,uu),O)),
           lit((lab(2,3,0,uu),O)),
           zup(K,lab(1,3,1,uu),G_+A_a+1),
           lit((lab(2,3,L-1,uu),O),(lab(2,4,0,uu),O))]
        if not last:
            P+=[zup(N,lab(0,3,1,uu),G_+A_a+1), lit((lab(2,4,L-1,uu),O))]
        else:
            P+=[zup(N,lab(0,3,1,uu),G_+1), run(3*K+h,a)]
        return P
    def U2(vv,last=False):  # rows 4v+6,4v+5,4v+4 -> 4v+3 ; last: v=-1 i.e. rows 2,1,0
        if last: lb=lambda c,i,r: c*K+h+(i-4)*L+r
        else: lb=lambda c,i,r: lab(c,i,r,vv)
        P=[lit((lb(0,6,L-1),O)), zerD(K,lb(0,6,1),G_+A_a+1), lit((lb(0,6,0),O),(lb(0,5,L-1),O)),
           zerD(N,lb(0,5,1),G_+A_a+1), lit((lb(0,5,0),O))]
        if not last:
            for r in (L-1,ONE*0):
                P.append(lit((lb(0,4,r),O),(lb(0,4,r),I),(lb(1,4,r),I),(lb(2,4,r),I),(lb(0,3,r),I),(lb(0,3,r),O)))
        else:
            r=L-1
            P.append(lit((lb(0,4,r),O),(lb(0,4,r),I),(lb(1,4,r),I),(lb(2,4,r),I),(h-1,I),(h-1,O)))
            P+=[zevA(K,h,G_+A_a+1),col(lb(0,4,L-2),K,'L'),lit((lb(1,4,L-1),O),(lb(1,5,0),O))]
        return P
    def U3(uu,last=False):
        P=[zevA(K,lab(1,1,1,uu),G_+A_a+1), lit((lab(1,1,L-1,uu),O))]
        for r in (ONE*0,L-1):
            P.append(lit((lab(1,2,r,uu),O),(lab(1,2,r,uu),I),(lab(0,2,r,uu),I),(lab(2,3,r,uu),I),(lab(1,3,r,uu),I),(lab(1,3,r,uu),O)))
        if not last:
            P+=[lit((lab(1,4,0,uu),O)), zup(K,lab(0,4,1,uu),G_+A_a+1), lit((lab(1,4,L-1,uu),O),(lab(1,5,0,uu),O))]
        else:
            P+=[lit((2*K,O)), zup(K,K+1,G_+1), colC(2*K+h,3*K+h,K-L+h,ONE*0,A_a)]
        return P
    Y=[zevA(N,ONE*1,G_), col(2*G_+1,N,'L'), lit((lab(2,0,L-1,ONE*0),O)),
       rep(U1(uL),ONE*0,n_)]+U1(wL,True)+[
       col(ONE*0,N,'L'), lit((N-1,O),(N-1,I),(m-1,I),(K-1,I),(K-1,O)),
       lit((K,O),(K,I),(2*K,I),(3*K,I),(K-L,I),(K-L,O)),
       repD(U2(uL),ONE*0,n_)]+U2(None,True)+[rep(U3(uL),ONE*0,n_)]+U3(wL,True)
    return Y,m,K
def test(spec,bfun,fam,maxb=60,maxs=4,cmp=True):
    cnt=0
    for beta in range(0,10):
        b=bfun(beta)
        if b>maxb: break
        for s in range(0,maxs+1):
            env=envJ(b,s,beta)
            Yp,m,K=spec()
            Y=ylist(Yp,env); M=m.ev(env)
            a_,m_,k_,G,R=rule(fam,b,s)
            assert M==m_,(M,m_)
            check(Y,m_,k_)
            if cmp:
                GG=[(x,sd=='I') for sd,x in G]
                if GG!=Y and GG[::-1]!=Y:
                    sys.exit("differs from rule b=%d s=%d at %d / %d"%(b,s,firstdiff(Y,GG),firstdiff(Y,GG[::-1])))
            cnt+=1
    print(spec.__name__,"checked",cnt)
def b2l(p,q1,q2,e):  # literal 2-via jump: p (O,I), q1 I, q2 I, e (I,O)
    return lit((p,O),(p,I),(q1,I),(q2,I),(e,I),(e,O))
def J10():
    K=h+4*nL+2*L; N=2*K+L; m=3*K+L
    def lab(c,i,r,uu=uL): return c*K+h+4*uu+i*L+r
    Z=ONE*0
    def W(v):
        P=[zerD(N,lab(0,3,1,v),G_+A_a+1), lit((lab(0,3,0,v),O))]
        for r in (L-1,Z): P.append(b2l(lab(0,2,r,v),lab(1,2,r,v),lab(2,2,r,v),lab(0,1,r,v)))
        P+=[lit((lab(0,0,L-1,v),O)), zerD(K,lab(0,0,1,v),G_+A_a+1), lit((lab(0,0,0,v),O),(lab(0,-1,L-1,v),O))]
        return P
    def X(v):
        P=[b2l(lab(2,4,r,v),lab(0,3,r,v),lab(1,3,r,v),lab(2,3,r,v)) for r in (L-1,Z)]
        P+=[lit((lab(2,2,L-1,v),O)), zevD(N,lab(0,1,1,v),G_+A_a+1), lit((lab(2,2,0,v),O),(lab(2,1,L-1,v),O)),
            zevD(K,lab(1,1,1,v),G_+A_a+1), lit((lab(2,1,0,v),O))]
        return P
    def Yu(u):
        P=[b2l(lab(1,0,r,u),lab(0,0,r,u),lab(2,1,r,u),lab(1,1,r,u)) for r in (Z,L-1)]
        P+=[lit((lab(1,2,0,u),O)), zup(K,lab(0,2,1,u),G_+A_a+1), lit((lab(1,2,L-1,u),O),(lab(1,3,0,u),O)),
            zevA(K,lab(1,3,1,u),G_+A_a+1), lit((lab(1,3,L-1,u),O))]
        return P
    Y=[col(lab(0,0,L-3,wL),K,'U'), zerD(K,lab(0,0,1,wL),G_+A_a), lit((lab(0,0,0,wL),O),(lab(0,-1,L-1,wL),O)),
       repD(W(uL),Z,n_), zerD(N,Z,G_+1), runD(3*K+h,a), zevD(N,lab(0,1,1,wL),G_+1), lit((3*K,O),(3*K-1,O)),
       zevD(K,lab(1,1,1,wL),G_+A_a+1), lit((lab(2,1,0,wL),O)),
       repD(X(uL),Z,n_), b2l(lab(2,0,L-1,Z),h-1,K+h-1,2*K+h-1),
       colC(2*K+h,3*K+h,K-L+h,Z,A_a), lit((2*K+h+2*A_a,O),(2*K+h+2*A_a,I),(3*K+h+2*A_a,I),(K-L+h+2*A_a,I),(K-L+h+2*A_a,O)),
       b2l(K,2*K,3*K,K-L), lit((K-L-1,O)), col(lab(0,0,L-2,wL),K,'L'),
       b2l(lab(1,0,L-1,wL),lab(0,0,L-1,wL),lab(2,1,L-1,wL),lab(1,1,L-1,wL)), lit((2*K,O)),
       zup(K,K+1,G_), col(K+2*G_+1,K,'U'), lit((K+h-1,O)),
       rep(Yu(uL),Z,n_), b2l(lab(1,0,Z,wL),lab(0,0,Z,wL),lab(2,1,Z,wL),lab(1,1,Z,wL))]
    return Y,m,K
def J8():
    K=h+4*nL+2*L; N=2*K-L; m=3*K-L
    def lab(c,i,r,uu=uL): return c*K+h+4*uu+i*L+r
    Z=ONE*0
    def Au(u):
        P=[b2l(lab(1,0,r,u),lab(2,0,r,u),lab(0,1,r,u),lab(1,1,r,u)) for r in (Z,L-1)]
        P+=[lit((lab(1,2,0,u),O)), zevA(K,lab(1,2,1,u),G_+A_a+1), lit((lab(1,2,L-1,u),O),(lab(1,3,0,u),O)),
            zup(K,lab(0,3,1,u),G_+A_a+1), lit((lab(1,3,L-1,u),O))]
        return P
    def Bv(v):
        P=[zevD(N,lab(0,4,1,v),G_+A_a+1), lit((lab(2,3,0,v),O))]
        P+=[b2l(lab(2,2,r,v),lab(1,2,r,v),lab(0,2,r,v),lab(2,1,r,v)) for r in (L-1,Z)]
        P+=[lit((lab(2,0,L-1,v),O)), zevD(K,lab(1,0,1,v),G_+A_a+1), lit((lab(2,0,0,v),O),(lab(2,-1,L-1,v),O))]
        return P
    def Cu(u):
        P=[zevA(K,lab(0,1,1,u),G_+A_a+1), lit((lab(0,1,L-1,u),O),(lab(0,2,0,u),O)), zevA(N,lab(0,2,1,u),G_+A_a+1),
           lit((lab(0,2,L-1,u),O))]
        P+=[b2l(lab(0,3,r,u),lab(1,3,r,u),lab(2,3,r,u),lab(0,4,r,u)) for r in (Z,L-1)]
        P+=[lit((lab(0,5,0,u),O))]
        return P
    Y=[zevA(K,ONE,G_), col(2*G_+1,K,'L'), lit((K+h-1,O)),
       rep(Au(uL),Z,n_), b2l(lab(1,0,Z,wL),lab(2,0,Z,wL),lab(0,1,Z,wL),lab(1,1,Z,wL)),
       lit((lab(1,0,L-1,wL),O),(lab(1,0,L-1,wL),I),(m-1,I),(K-1,I),(K-1,O)),
       col(Z,K,'U'), runD(m-a,a), zevD(K,lab(1,0,1,wL),G_+1), lit((lab(2,0,0,wL),O),(lab(2,-1,L-1,wL),O)),
       repD(Bv(uL),Z,n_), col(h+L-2,N,'U'), zerD(N,h,G_+A_a+1), b2l(h-1,K+h-1,2*K+h-1,h+L-1),
       lit((lab(0,1,0,Z),O)), rep(Cu(uL),Z,n_), zevA(K,lab(0,1,1,wL),G_+1), colC(lab(0,1,h,wL),m-a,N-a,Z,A_a)]
    return Y,m,K
def J14():
    K=h+4*nL+4*L; N=2*K-L; m=3*K-L
    def lab(c,i,r,uu=uL): return c*K+h+4*uu+i*L+r
    Z=ONE*0
    def Qv(v):
        P=[zerD(K,lab(1,4,1,v),G_+A_a+1), lit((lab(1,4,0,v),O))]
        P+=[b2l(lab(1,3,r,v),lab(0,3,r,v),lab(2,2,r,v),lab(1,2,r,v)) for r in (L-1,Z)]
        P+=[lit((lab(1,1,L-1,v),O)), zevD(K,lab(0,1,1,v),G_+A_a+1), lit((lab(1,1,0,v),O),(lab(1,0,L-1,v),O))]
        return P
    def Ru(u):
        P=[zup(N,lab(0,2,1,u),G_+A_a+1), lit((lab(2,1,L-1,u),O),(lab(2,2,0,u),O)), zup(K,lab(1,2,1,u),G_+A_a+1),
           lit((lab(2,2,L-1,u),O))]
        P+=[b2l(lab(2,3,r,u),lab(0,4,r,u),lab(1,4,r,u),lab(2,4,r,u)) for r in (Z,L-1)]
        P+=[lit((lab(2,5,0,u),O))]
        return P
    def Su(u,last=False):
        P=[zevA(N,lab(0,0,1,u),G_+A_a+1), lit((lab(0,0,L-1,u),O)), b2l(lab(0,1,Z,u),lab(1,1,Z,u),lab(2,1,Z,u),lab(0,2,Z,u))]
        if not last:
            P+=[b2l(lab(0,1,L-1,u),lab(1,1,L-1,u),lab(2,1,L-1,u),lab(0,2,L-1,u)), lit((lab(0,3,0,u),O)),
                zevA(K,lab(0,3,1,u),G_+A_a+1), lit((lab(0,3,L-1,u),O),(lab(0,4,0,u),O))]
        return P
    P_=lab(0,3,h,wL); M_=m-a; u_=N-a
    Y=[col(lab(0,1,L-3,wL),K,'L'), zevD(K,lab(0,1,1,wL),G_+A_a), lit((lab(1,1,0,wL),O),(lab(1,0,L-1,wL),O)),
       repD(Qv(uL),Z,n_), zerD(K,lab(1,0,1,Z),G_+A_a+1), lit((lab(1,0,0,Z),O)),
       b2l(K+h-1,h-1,N+h-1,K-L+h-1), colC(P_,M_,u_,Z,A_a),
       lit((P_+2*A_a,O),(P_+2*A_a,I),(M_+2*A_a,I),(u_+2*A_a,I),(u_+2*A_a,O)),
       b2l(N,K-L,3*K-2*L,2*K-2*L), lit((lab(1,1,L-1,wL),O)), col(lab(0,1,L-2,wL),K,'U'),
       b2l(lab(0,1,L-1,wL),lab(1,1,L-1,wL),lab(2,1,L-1,wL),lab(0,2,L-1,wL)), lit((K-L,O)),
       zevA(K,lab(0,3,1,wL),G_), col(lab(0,3,2*G_+1,wL),K,'L'), lit((lab(1,3,h-1,wL),O)),
       b2l(2*K-a,h,K+h,2*K+h), b2l(2*K+h-1,L+h-1,K+L+h-1,2*K+L+h-1), lit((lab(2,1,0,Z),O)),
       rep(Ru(uL),Z,n_), zup(N,lab(0,2,1,wL),G_+A_a+1), lit((lab(2,1,L-1,wL),O),(lab(2,2,0,wL),O)),
       zup(K,lab(1,2,1,wL),G_+1), run(m-a,a), zevA(K,Z,G_+1), lit((h-1,O),(h,O)),
       rep(Su(uL),Z,n_)]+Su(wL,True)
    return Y,m,K
if __name__=="__main__":  # every admissible b <= 60, s <= 4; exits nonzero on a mismatch
    for f,bf in ((J8,lambda be:12*be+8),(J10,lambda be:12*be+10),(J14,lambda be:12*be+14),(J16,lambda be:12*be+16)):
        test(f,bf,'J')
