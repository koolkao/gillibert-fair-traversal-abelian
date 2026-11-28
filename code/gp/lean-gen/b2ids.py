import sympy as sp
r,i=sp.symbols('r i')
O,I='O','I'
def setup(case):
    if case==3: a=4*r+3; h=2*r+1
    else: a=4*r+5; h=2*r+2
    m=sp.expand(a*a+4); k=sp.expand(a*h+2); B=sp.expand(a*(h-1)+2); K=sp.expand(B+2*a); N=sp.expand(K+B)
    return a,m,k,B,K,N
def coef(m,k,ya,sa,yb,sb):
    D=sp.expand(yb-ya)
    cands=[0] if sa!=sb else ([1,-1] if sa==O else [k,-k])
    for c in cands:
        Q,rem=sp.div(sp.expand(D-c),m,r)
        if rem==0: return (c,sp.factor(Q))
    return None
for case in (3,1):
    a,m,k,B,K,N=setup(case)
    print("case",case,"a",a,"m",m,"k",k,"B",B,"K",K,"N",N)
    Q,rem=sp.div(sp.expand(k*k+1),m,r); print(" k^2+1 = m*",Q,"rem",rem)
    if case==3:
        P1=lambda i:[(1+2*i,O),(1+2*i,I),(K+1+2*i,I),(K+1+2*i,O),(K+2+2*i,O),(K+2+2*i,I),(2+2*i,I),(2+2*i,O)]
        Mid=[(B-1,O),(B-1,I),(N-1,I),(N-1,O)]; Run=lambda i:[(N+i,O)]; Mid2=[(0,O),(0,I),(K,I),(K,O)]
        P2=lambda i:[(K-1-2*i,O),(K-1-2*i,I),(m-1-2*i,I),(K-1-2*i-a,I),(K-1-2*i-a,O),(K-2-2*i-a,O),(K-2-2*i-a,I),(m-2-2*i,I),(K-2-2*i,I),(K-2-2*i,O)]
        End=[(K-a,O),(K-a,I),(m-a,I),(K-2*a,I),(K-2*a,O)]
        nP1=(B-2)/2; nP2=(a-1)/2
        seq=[('P1',P1(i)),('P1-P1',[P1(i)[-1],P1(i+1)[0]]),('P1last-Mid',[P1(nP1-1)[-1],Mid[0]]),('Mid',Mid),('Mid-run',[Mid[-1],Run(0)[0]]),
             ('run',[Run(i)[0],Run(i+1)[0]]),('runlast-Mid2',[Run(a-1)[0],Mid2[0]]),('Mid2',Mid2),('Mid2-P2',[Mid2[-1],P2(0)[0]]),('P2',P2(i)),
             ('P2-P2',[P2(i)[-1],P2(i+1)[0]]),('P2last-End',[P2(nP2-1)[-1],End[0]]),('End',End)]
    else:
        St=[(B-2,O),(B-2,I),(N-2,I),(N-2,O)]
        P1=lambda i:[(N-3-2*i,O),(N-3-2*i,I),(B-3-2*i,I),(B-3-2*i,O),(B-4-2*i,O),(B-4-2*i,I),(N-4-2*i,I),(N-4-2*i,O)]
        Mid=[(K,O),(K,I),(0,I),(0,O)]; Run=lambda i:[(m-1-i,O)]; Mid2=[(N-1,O),(N-1,I),(B-1,I),(B-1,O)]
        Ph=[(B,O),(B,I),(m-a,I),(K-a,I),(K-a,O),(K-a-1,O),(K-a-1,I),(m-1,I),(K-1,I),(K-1,O)]
        P2=lambda i:[(K-2-2*i,O),(K-2-2*i,I),(m-2-2*i,I),(K-a-2-2*i,I),(K-a-2-2*i,O),(K-a-3-2*i,O),(K-a-3-2*i,I),(m-3-2*i,I),(K-3-2*i,I),(K-3-2*i,O)]
        End=[(K-a+1,O),(K-a+1,I),(m-a+1,I),(K-2*a+1,I),(K-2*a+1,O)]
        nP1=(B-3)/2; nP2=(a-3)/2
        seq=[('St',St),('St-P1',[St[-1],P1(0)[0]]),('P1',P1(i)),('P1-P1',[P1(i)[-1],P1(i+1)[0]]),('P1last-Mid',[P1(nP1-1)[-1],Mid[0]]),('Mid',Mid),
             ('Mid-run',[Mid[-1],Run(0)[0]]),('run',[Run(i)[0],Run(i+1)[0]]),('runlast-Mid2',[Run(a-1)[0],Mid2[0]]),('Mid2',Mid2),('Mid2-Ph',[Mid2[-1],Ph[0]]),('Ph',Ph),
             ('Ph-P2',[Ph[-1],P2(0)[0]]),('P2',P2(i)),('P2-P2',[P2(i)[-1],P2(i+1)[0]]),('P2last-End',[P2(nP2-1)[-1],End[0]]),('End',End)]
    cs=set()
    for name,l in seq:
        for (ya,sa),(yb,sb) in zip(l,l[1:]):
            c=coef(m,k,ya,sa,yb,sb); cs.add(str(c[1]) if c else 'NONE')
            if c is None or c[1]!=0: print("  ",name,sa,sb,c)
    print(" coefficients:",cs)
