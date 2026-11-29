import sys
from dsl import *
from rule import rule
from specJ import b2l, check, firstdiff
G_,A_a,n_,nL,u_,uL,wL=A_('G'),A_('A'),A_('n'),A_('nL'),A_('u'),A_('uL'),A_('wL')
a=2*A_a+1; h=2*G_+3; L=2*G_+2*A_a+4
Z=ONE*0
def envK(b,s,beta):
    a_=2*s*b+3; L_=b+2*s*a_; h_=L_-a_
    return {'1':1,'G':(h_-3)//2,'A':(a_-1)//2,'n':beta,'nL':beta*L_,'wL':beta*L_,'L':L_}
def K16():
    K=4*nL+5*L+a; Nk=2*K+L; m=3*K+L
    def lab(c,t,r,uu=uL): return c*K+4*uu+t*L+r
    def Au(u):
        return [zevA(Nk,lab(0,1,1,u),G_+A_a+1), lit((lab(0,1,L-1,u),O),(lab(0,2,0,u),O)), zevA(K,lab(0,2,1,u),G_+A_a+1),
                lit((lab(0,2,L-1,u),O))]+[b2l(lab(0,3,r,u),lab(2,4,r,u),lab(1,4,r,u),lab(0,4,r,u)) for r in (Z,L-1)]+[lit((lab(0,5,0,u),O))]
    def Bu(u):
        return [b2l(lab(2,1,r,u),lab(1,1,r,u),lab(0,1,r,u),lab(2,2,r,u)) for r in (Z,L-1)]+[lit((lab(2,3,0,u),O)),
                zup(K,lab(1,3,1,u),G_+A_a+1), lit((lab(2,3,L-1,u),O),(lab(2,4,0,u),O)), zup(Nk,lab(0,3,1,u),G_+A_a+1),
                lit((lab(2,4,L-1,u),O))]
    def Cu(u):
        return [zevA(K,lab(1,1,1,u),G_+A_a+1), lit((lab(1,1,L-1,u),O))]+[b2l(lab(1,2,r,u),lab(0,2,r,u),lab(2,3,r,u),lab(1,3,r,u)) for r in (Z,L-1)]+[
                lit((lab(1,4,0,u),O)), zup(K,lab(0,4,1,u),G_+A_a+1), lit((lab(1,4,L-1,u),O),(lab(1,5,0,u),O))]
    P_=K-a+1; M_=m-a+1; U_=2*K+h+1; x=2*A_a-2
    Y=[lit((K-1,O),(K-1,I),(m-1,I),(2*K+L-1,I),(K+L-1,I),(L-1,I),(L-1,O)), lit((L,O)),
       rep(Au(uL),Z,n_+1),
       colC(P_,M_,U_,Z,A_a-1), lit((P_+x,O),(P_+x,I),(M_+x,I),(U_+x,I),(U_+x,O)),
       lit((lab(2,0,L-1,Z),O)),
       rep(Bu(uL),Z,n_+1),
       lit((3*K-a,O),(3*K-a,I),(2*K-a,I),(K-a,I),(m-a,I),(2*K+h,I),(2*K+h,O)),
       col(2*K+h-1,K,'L'), run(m-a,a),
       zevA(K,Z,G_+A_a+1), col(L-2,K,'L'), lit((lab(1,0,L-1,Z),O),(lab(1,1,0,Z),O)),
       rep(Cu(uL),Z,n_+1), zevA(K,2*K-a+1,G_+A_a+1)]
    return Y,m,K
def test(spec,bfun,fam,maxb=60,smin=1,maxs=4,cmp=True):
    cnt=0
    for beta in range(0,10):
        b=bfun(beta)
        if b>maxb: break
        for s in range(smin,maxs+1):
            env=envK(b,s,beta)
            Yp,m,K=spec()
            Y=ylist(Yp,env); M=m.ev(env)
            a_,m_,k_,G,R=rule(fam,b,s)
            assert M==m_,(M,m_)
            try: check(Y,m_,k_)
            except AssertionError as e: sys.exit("FAIL b=%d s=%d %s"%(b,s,str(e)[:200]))
            GG=[(x,sd=='I') for sd,x in G]
            if GG!=Y and GG[::-1]!=Y: sys.exit("differs from rule b=%d s=%d"%(b,s))
            cnt+=1
    print(spec.__name__,"checked",cnt)
def K10():
    K=4*nL+3*L+a; Nk=2*K+L; m=3*K+L
    def lab(c,t,r,uu=uL): return c*K+4*uu+t*L+r
    def Au(u):
        return [zevA(Nk,lab(0,1,1,u),G_+A_a+1), lit((lab(0,1,L-1,u),O),(lab(0,2,0,u),O)), zevA(K,lab(0,2,1,u),G_+A_a+1),
                lit((lab(0,2,L-1,u),O))]+[b2l(lab(0,3,r,u),lab(2,4,r,u),lab(1,4,r,u),lab(0,4,r,u)) for r in (Z,L-1)]+[lit((lab(0,5,0,u),O))]
    def Dv(v):
        return [lit((lab(1,5,L-1,v),O)), zerD(K,lab(1,5,1,v),G_+A_a+1), lit((lab(1,5,0,v),O),(lab(1,4,L-1,v),O)),
                zevD(K,lab(0,4,1,v),G_+A_a+1), lit((lab(1,4,0,v),O))]+[b2l(lab(1,3,r,v),lab(2,3,r,v),lab(0,2,r,v),lab(1,2,r,v)) for r in (L-1,Z)]
    def Bu(u):
        return [b2l(lab(2,1,r,u),lab(1,1,r,u),lab(0,1,r,u),lab(2,2,r,u)) for r in (Z,L-1)]+[lit((lab(2,3,0,u),O)),
                zup(K,lab(1,3,1,u),G_+A_a+1), lit((lab(2,3,L-1,u),O),(lab(2,4,0,u),O)), zup(Nk,lab(0,3,1,u),G_+A_a+1),
                lit((lab(2,4,L-1,u),O))]
    Y=[lit((K-1,O),(K-1,I),(m-1,I),(2*K+L-1,I),(K+L-1,I),(L-1,I),(L-1,O)), lit((L,O)),
       rep(Au(uL),Z,n_),
       zevA(Nk,lab(0,1,1,wL),G_+A_a+1), lit((lab(0,1,L-1,wL),O),(lab(0,2,0,wL),O)), zevA(K,lab(0,2,1,wL),G_+A_a+1),
       col(lab(0,2,L-1,wL),K,'L'),
       b2l(2*K-a,3*K-a,K-L-a,2*K-L-a),
       repD(Dv(uL),Z,n_),
       lit((lab(1,1,L-1,Z),O)), zerD(K,lab(1,1,1,Z),G_+A_a+1), lit((lab(1,1,0,Z),O),(lab(1,0,L-1,Z),O)),
       zevD(K,ONE,G_+A_a+1), col(Z,K,'U'), runD(m-a,a), col(2*K+h-1,K,'U'),
       colC(2*K+h,3*K+h,K-a,Z,A_a), lit((lab(2,0,L-1,Z),O)),
       rep(Bu(uL),Z,n_)]+[b2l(lab(2,1,r,wL),lab(1,1,r,wL),lab(0,1,r,wL),lab(2,2,r,wL)) for r in (Z,L-1)]+[
       lit((lab(2,3,0,wL),O)), zup(K,2*K-a+1,G_+A_a+1)]
    return Y,m,K

def K14():
    K=4*nL+5*L+a; Nk=2*K-L; m=3*K-L
    def lab(c,t,r,uu=uL): return c*K+4*uu+t*L+r
    def Au(u):
        return [zevA(K,lab(0,1,1,u),G_+A_a+1), lit((lab(0,1,L-1,u),O),(lab(0,2,0,u),O)), zevA(Nk,lab(0,2,1,u),G_+A_a+1),
                lit((lab(0,2,L-1,u),O))]+[b2l(lab(0,3,r,u),lab(1,3,r,u),lab(2,3,r,u),lab(0,4,r,u)) for r in (Z,L-1)]+[lit((lab(0,5,0,u),O))]
    def Ev(v):
        return [zerD(K,lab(1,6,1,v),G_+A_a+1), lit((lab(1,6,0,v),O))]+[b2l(lab(1,5,r,v),lab(0,5,r,v),lab(2,4,r,v),lab(1,4,r,v)) for r in (L-1,Z)]+[
                lit((lab(1,3,L-1,v),O)), zevD(K,lab(0,3,1,v),G_+A_a+1), lit((lab(1,3,0,v),O),(lab(1,2,L-1,v),O))]
    def Fu(u):
        return [b2l(lab(2,1,r,u),lab(0,2,r,u),lab(1,2,r,u),lab(2,2,r,u)) for r in (Z,L-1)]+[lit((lab(2,3,0,u),O)),
                zup(Nk,lab(0,4,1,u),G_+A_a+1), lit((lab(2,3,L-1,u),O),(lab(2,4,0,u),O)), zup(K,lab(1,4,1,u),G_+A_a+1),
                lit((lab(2,4,L-1,u),O))]
    w=wL
    Y=[lit((2*K-L-1,O),(2*K-L-1,I),(m-1,I),(K-1,I),(2*K-1,I),(L-1,I),(L-1,O)), lit((L,O)),
       rep(Au(uL),Z,n_),
       zevA(K,lab(0,1,1,w),G_+A_a+1), lit((lab(0,1,L-1,w),O),(lab(0,2,0,w),O)), zevA(Nk,lab(0,2,1,w),G_+A_a+1),
       lit((lab(0,2,L-1,w),O)), b2l(lab(0,3,Z,w),lab(1,3,Z,w),lab(2,3,Z,w),lab(0,4,Z,w)),
       col(lab(0,3,L-1,w),K,'L'), zevD(K,lab(0,3,1,w),G_+A_a+1), lit((lab(1,3,0,w),O),(lab(1,2,L-1,w),O)),
       repD(Ev(uL),Z,n_),
       zerD(K,lab(1,2,1,Z),G_+A_a+1), lit((lab(1,2,0,Z),O))]+[b2l(lab(1,1,r,Z),lab(0,1,r,Z),lab(2,0,r,Z),lab(1,0,r,Z)) for r in (L-1,Z)]+[
       lit((K-1,O)), colE(K-a,m-a,2*K-L-a,Z,A_a), col(K-a-1,Nk,'L'), run(m-a,a),
       zevA(Nk,Z,G_+A_a+1), col(L-2,Nk,'L'), lit((2*K-1,O),(2*K,O)), zup(K,lab(1,0,1,Z),G_+A_a+1), lit((lab(2,0,L-1,Z),O)),
       rep(Fu(uL),Z,n_)]+[b2l(lab(2,1,r,w),lab(0,2,r,w),lab(1,2,r,w),lab(2,2,r,w)) for r in (Z,L-1)]+[
       lit((lab(2,3,0,w),O)), zup(Nk,lab(0,4,1,w),G_+A_a+1)]
    return Y,m,K
def K8():
    K=4*nL+3*L+a; Nk=2*K-L; m=3*K-L
    def lab(c,t,r,uu=uL): return c*K+4*uu+t*L+r
    w=wL
    def Gv(v):
        return [zevD(K,lab(1,4,1,v),G_+A_a+1), lit((lab(2,4,0,v),O),(lab(2,3,L-1,v),O)), zevD(Nk,lab(0,4,1,v),G_+A_a+1),
                lit((lab(2,3,0,v),O))]+[b2l(lab(2,2,r,v),lab(1,2,r,v),lab(0,2,r,v),lab(2,1,r,v)) for r in (L-1,Z)]+[lit((lab(2,0,L-1,v),O))]
    def Hv(v):
        return [zerD(K,lab(0,5,1,v),G_+A_a+1), lit((lab(0,5,0,v),O))]+[b2l(lab(0,4,r,v),lab(2,3,r,v),lab(1,3,r,v),lab(0,3,r,v)) for r in (L-1,Z)]+[
                lit((lab(0,2,L-1,v),O)), zerD(Nk,lab(0,2,1,v),G_+A_a+1), lit((lab(0,2,0,v),O),(lab(0,1,L-1,v),O))]
    def Ju(u):
        return [b2l(lab(1,0,r,u),lab(2,0,r,u),lab(0,1,r,u),lab(1,1,r,u)) for r in (Z,L-1)]+[lit((lab(1,2,0,u),O)),
                zevA(K,lab(1,2,1,u),G_+A_a+1), lit((lab(1,2,L-1,u),O),(lab(1,3,0,u),O)), zup(K,lab(0,3,1,u),G_+A_a+1),
                lit((lab(1,3,L-1,u),O))]
    Y=[lit((K-a,O),(K-a,I),(m-a,I),(2*K-L-a,I),(K-L-a,I),(3*K-2*L-a,I),(3*K-2*L-a,O)), lit((lab(2,0,L-1,w),O)),
       repD(Gv(uL),Z,n_),
       zevD(K,lab(1,0,1,Z),G_+A_a+1), lit((2*K,O),(2*K-1,O)), col(L-2,Nk,'U'), zerD(Nk,Z,G_+A_a+1),
       runD(m-a,a), col(lab(0,2,L-1,w),Nk,'U'), zerD(Nk,lab(0,2,1,w),G_+A_a+1), lit((lab(0,2,0,w),O),(lab(0,1,L-1,w),O)),
       repD(Hv(uL),Z,n_),
       zerD(K,lab(0,1,1,Z),G_+A_a+1), lit((L,O)),
       lit((L-1,O),(L-1,I),(2*K-1,I),(K-1,I),(m-1,I),(2*K-L-1,I),(2*K-L-1,O)),
       lit((2*K-L-2,O),(2*K-L-2,I),(m-2,I),(K-2,I),(K-2,O)), lit((K-1,O)),
       rep(Ju(uL),Z,n_)]+[b2l(lab(1,0,r,w),lab(2,0,r,w),lab(0,1,r,w),lab(1,1,r,w)) for r in (Z,L-1)]+[
       lit((lab(1,2,0,w),O)), colC(2*K-L-a+1,m-a+1,K-a+1,Z,A_a-1)]
    return Y,m,K
if __name__=="__main__":
    import sys
    nm=sys.argv[1]; r=int(sys.argv[2]); smin=int(sys.argv[3]) if len(sys.argv)>3 else 1
    test(globals()[nm],lambda be:12*be+r,'K',smin=smin)
