import sys
import os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','gen2'))  # code/gp/gen2/ftpath.py
from ftpath import build
def DE(fam,b,s):
    if fam=='J':
        a=(2*s+2)*b-3
        D=[(0,t) for t in range(2,b-2,4)]+[(-1,t+1) for t in range(2,b-2,4)]
        E=((-3,5),(0,5)) if b%4==2 else ((-2,-1),(1,0))
    else:
        a=2*s*b+3
        D=[(-1,t) for t in range(1,b-2,4)]+[(0,t+1) for t in range(1,b-2,4)]
        if b%4==2: E=((-2,b),(-1,-1))
        elif b%12==4: E=((-2,b+1),(-1,-1))
        else: E=((-3,-1),(0,b+1))
    return a,D,E
def rule(fam,b,s):
    a,D,E=DE(fam,b,s)
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; X=lambda c:(c[0]+c[1]*k)%m
    R=set(range(m-a,m))|{X((i,j+e)) for (i,j) in D for e in (0,1)}
    G,sp=build(m,k,R,X(E[0]),X(E[1]))
    return a,m,k,G,R
