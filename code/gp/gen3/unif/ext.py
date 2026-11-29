"""ext.py: helper for protoF.py, the sigma/tau path of a row-only rule (D = {}) with ends p, q, built by gen2/ftpath.py."""
import sys
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gen2'))
from ftpath import build
def rule(b,a,p=(-2,2),q=(-1,1)):
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; X=lambda c:(c[0]+c[1]*k)%m
    R=list(range(m-a,m)); G,sp=build(m,k,R,X(p),X(q))
    if G[0]!=('O',X(p)): G=G[::-1]
    return m,k,G
def coords(b,a):
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; d={}
    for j in range(0,a):
        for i in range(-a,0): d[(i+j*k)%m]=(i,j)
    for j in range(a,a+b):
        for i in range(-b,0): d[(i+j*k)%m]=(i,j)
    assert len(d)==m
    return d
if __name__=="__main__":
    b,s=int(sys.argv[1]),int(sys.argv[2]); a=(2*s+1)*b-3
    m,k,G=rule(b,a); d=coords(b,a)
    # turn-cell order
    order=[]; seen=set()
    for t in range(len(G)-1):
        if G[t][1]==G[t+1][1] and G[t][0]!=G[t+1][0] and G[t][1] not in seen: order.append(G[t][1]); seen.add(G[t][1])
    print("b",b,"a",a,"m",m,"k",k)
    C=[d[x] for x in order]
    # print in pairs (sigma pairs: consecutive turn cells joined on inner) 
    line=[]
    for idx in range(0,len(C),2):
        line.append("%s-%s"%(C[idx],C[idx+1]))
    print("\n".join(line))
