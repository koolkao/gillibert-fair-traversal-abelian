import sympy as sp
n,t,i=sp.symbols('n t i')
k=2*n+4; h=2*n**2+9*n+11; q=2*n+5; m=4*n**2+16*n+17; L=2*n**2+5*n+3
I,O='I','O'
R=lambda t:[(2*k-1+t,I),(2*k-1+t,O),(h+k-1+t,O),(h+k-1+t,I)]
T=lambda jj:[(h+jj-1,O),(jj,O),(jj,I),(h+jj,I),(k+1+jj,I),(k+1+jj,O)]
P0=[(k-1,I),(h+k-1,I)]; P1=[(h-1,I),(k,I),(k,O)]; P2=[(h+k-2,O),(k-1,O)]
Tp=[(h+k-3,O),(k-2,O),(k-2,I),(h+k-2,I)]; P3=[(2*k-1,I),(2*k-1,O),(h+k-1,O)]
pairs=[]
def inside(name,l):
    for a,b in zip(l,l[1:]): pairs.append((name,a,b))
inside('P0',P0); inside('R',R(t)); inside('P1',P1); inside('T1',T(2*i+1)); inside('T0',T(2*i)); inside('P2',P2); inside('Tp',Tp); inside('P3',P3)
pairs+= [('P0-R1',P0[-1],R(1)[0]),('R-R',R(t)[-1],R(t+1)[0]),('RL-P1',R(L-1)[-1],P1[0]),('P1-T1',P1[-1],T(1)[0]),
 ('T1-T1',T(2*i+1)[-1],T(2*i+3)[0]),('T1n-P2',T(2*n+1)[-1],P2[0]),('P2-T0',P2[-1],T(0)[0]),('T0-T0',T(2*i)[-1],T(2*i+2)[0]),
 ('T0n-Tp',T(2*n)[-1],Tp[0]),('Tp-P3',Tp[-1],P3[0])]
for name,(ya,sa),(yb,sb) in pairs:
    D=sp.expand(q*(yb-ya))
    if sa!=sb: cands=[0]
    elif sa=='O': cands=[1,-1]
    else: cands=[k,-k]
    ok=None
    for c in cands:
        Q,r=sp.div(sp.expand(D-c),m,n)
        if r==0: ok=(c,sp.factor(Q)); break
    print(name,sa,sb,ok)
