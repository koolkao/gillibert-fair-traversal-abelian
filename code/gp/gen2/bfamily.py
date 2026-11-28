"""Generic checker of a 'row + patch' family for fixed even b: m = a^2 + b^2 (a odd, gcd(a,b)=1), k = -a/b mod m,
x(i,j) = i + j*k.  R = [m-a, m) u {x(i,j) : (i,j) in PATCH[a mod 2b]}, ends x(E[a mod 2b]).  usage: bfamily.py b A0 A"""
import sys, math
from ftpath import build
RULES={
 6:{5:([],((-2,4),(1,4))),7:([],((1,0),(-2,-1))),11:([(0,0),(0,1)],((-2,-1),(-2,3))),1:([(-1,7),(0,7),(-1,8),(0,8)],((-2,4),(-1,2)))},
 8:{3:([],((0,5),(1,3))),5:([],((-2,2),(1,1))),7:([],((-2,4),(1,2))),9:([],((-2,-1),(1,0))),11:([],((0,7),(1,1))),
    13:([],((-2,5),(1,2))),15:([(-1,3),(-1,4),(0,4),(0,5)],((0,7),(1,1))),1:([(-1,3),(-1,4),(0,2),(0,3),(2,-2),(2,-1)],((0,-3),(0,-1)))},
 10:{3:([],((-1,3),(0,6))),7:([],((-2,2),(-1,1))),9:([],((-2,6),(1,2))),11:([],((-2,-1),(1,0))),13:([],((0,9),(1,1))),
    17:([(-1,7),(-1,8)],((-1,3),(1,8))),19:([(-1,3),(-1,4),(0,0),(0,1),(0,4),(0,5)],((-2,-1),(0,7))),
    1:([(-1,3),(-1,4),(0,2),(0,3),(2,-2),(2,-1),(-1,-2),(-1,-1)],((-2,8),(-1,6)))},
}
b,A0,A=map(int,sys.argv[1:4]); bad=[]; n=0
for a in range(A0,A+1,2):
    if math.gcd(a,b)!=1: continue
    m=a*a+b*b; k=(-a*pow(b,-1,m))%m; assert (k*k+1)%m==0
    x=lambda ij:(ij[0]+ij[1]*k)%m
    patch,ends=RULES[b][a%(2*b)]
    R=list(range(m-a,m))+[x(c) for c in patch]
    try:
        assert len(set(R))==len(R),"patch overlaps row"
        P,sp=build(m,k,R,x(ends[0]),x(ends[1])); assert sp==m-len(R) and 3*sp>=2*m-1,"spokes"; n+=1
    except AssertionError as e: bad.append((a,str(e)))
print("b=%d: checked %d values of a in [%d,%d]; failures:"%(b,n+len(bad),A0,A),bad)
