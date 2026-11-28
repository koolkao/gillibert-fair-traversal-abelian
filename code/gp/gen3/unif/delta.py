"""Fable's defect set Delta for class (b, a): N = (cM-1)/b, M = a+b, c = a^-1 mod b; W(h) = [hc mod b == 0 or (hc mod b)+c > b];
Delta = {rho even in [0,b): W(rho) != N mod 2}.  usage: delta.py b a"""
import sys
def delta(b,a):
    M=a+b; c=pow(a,-1,b); N=(c*M-1)//b; assert (c*M-1)%b==0
    W=lambda h: int((h*c)%b==0 or (h*c)%b+c>b)
    return c,N,[r for r in range(0,b,2) if W(r)!=N%2]
if __name__=="__main__":
    b=int(sys.argv[1])
    for cl in range(1,2*b,2):
        from math import gcd
        if gcd(cl,b)>1: continue
        a=cl+2*b if cl<b else cl
        c,N,D=delta(b,a); print("b=%d class=%d c=%d N%%2=%d Delta=%s"%(b,cl,c,N%2,D))
