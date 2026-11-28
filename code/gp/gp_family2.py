"""The alternating sequence of NOTE.md Proposition 9.5 for m = (k^2+1)/2, k = 2s+1 odd >= 3:
signs R_0 = +^k; for i = 1..s-1, with cur the sign of R_{i-1} and a = -cur: A_{i-1} = (a, cur)^(s-i), R_i = a^(k+1-2i);
then one final step of the sign opposite to R_{s-1}. Step t is +-k (t even) or +-1 (t odd); c_0 = 0.
Checks that c_0, ..., c_{m-1} are distinct mod m (an alternating sequence)."""
import sys
def signs(k):
    s=(k-1)//2
    out=['+']*k; cur='+'
    for i in range(1,s):
        a='-' if cur=='+' else '+'      # pair starts with the opposite sign
        out+= [a, cur]*(s-i)
        cur=a
        out+= [cur]*(k+1-2*i)
    out.append('-' if cur=='+' else '+')
    return out
def check(k):
    m=(k*k+1)//2; sg=signs(k)
    assert len(sg)==m-1,(k,len(sg),m-1)
    c=[0]
    for t,x in enumerate(sg):
        st=k if t%2==0 else 1
        c.append((c[-1]+(st if x=='+' else -st))%m)
    return len(set(c))==m
N=int(sys.argv[1])
bad=[k for k in range(3,N+1,2) if not check(k)]
print("checked odd k in [3,%d]; failures:"%N, bad[:20], len(bad))
