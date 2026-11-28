"""Prop 9.6 (b = 2) path in plain x coordinates, from the two-phase walk of gen/fam3-fable-proof.md; check."""
import sys
O,I=False,True
def path3(r):  # a = 4r+3
    a=4*r+3; m=a*a+4; h=(a-1)//2; k=a*h+2; B=a*(h-1)+2; K=B+2*a; N=K+B
    P=[]
    for i in range((B-2)//2):
        P+=[(1+2*i,O),(1+2*i,I),(K+1+2*i,I),(K+1+2*i,O),(K+2+2*i,O),(K+2+2*i,I),(2+2*i,I),(2+2*i,O)]
    P+=[(B-1,O),(B-1,I),(N-1,I),(N-1,O)]+[(N+i,O) for i in range(a)]+[(0,O),(0,I),(K,I),(K,O)]
    for i in range((a-1)//2):
        c=2*i+1
        P+=[(K-c,O),(K-c,I),(m-c,I),(K-c-a,I),(K-c-a,O),(K-c-a-1,O),(K-c-a-1,I),(m-c-1,I),(K-c-1,I),(K-c-1,O)]
    P+=[(K-a,O),(K-a,I),(m-a,I),(K-2*a,I),(K-2*a,O)]
    return a,m,k,P
def path1(r):  # a = 4r+5
    a=4*r+5; m=a*a+4; h=(a-1)//2; k=a*h+2; B=a*(h-1)+2; K=B+2*a; N=K+B
    P=[(B-2,O),(B-2,I),(N-2,I),(N-2,O)]
    for i in range((B-3)//2):
        P+=[(N-3-2*i,O),(N-3-2*i,I),(B-3-2*i,I),(B-3-2*i,O),(B-4-2*i,O),(B-4-2*i,I),(N-4-2*i,I),(N-4-2*i,O)]
    P+=[(K,O),(K,I),(0,I),(0,O)]+[(m-1-i,O) for i in range(a)]+[(N-1,O),(N-1,I),(B-1,I),(B-1,O)]
    P+=[(B,O),(B,I),(m-a,I),(K-a,I),(K-a,O),(K-a-1,O),(K-a-1,I),(m-1,I),(K-1,I),(K-1,O)]
    for i in range((a-3)//2):
        P+=[(K-2-2*i,O),(K-2-2*i,I),(m-2-2*i,I),(K-a-2-2*i,I),(K-a-2-2*i,O),(K-a-3-2*i,O),(K-a-3-2*i,I),(m-3-2*i,I),(K-3-2*i,I),(K-3-2*i,O)]
    P+=[(K-a+1,O),(K-a+1,I),(m-a+1,I),(K-2*a+1,I),(K-2*a+1,O)]
    return a,m,k,P
def check(a,m,k,P):
    assert len(P)==2*m and len(set(P))==2*m and all(0<=x<m for x,_ in P),(a,len(P),2*m,len(set(P)))
    sp=0
    for (x,s),(y,t) in zip(P,P[1:]):
        if s!=t: assert x==y,(a,x,y); sp+=1
        else:
            st=k if s else 1
            assert (y-x)%m in (st,m-st),(a,x,s,y)
    assert sp==m-a
for r in range(0,int(sys.argv[1])):
    check(*path3(r)); check(*path1(r))
print("ok")
