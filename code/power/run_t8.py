import sys, exp_t8 as E
from collections import Counter
C = Counter(); orig = E.lemmaA
def wrap(q, k):
    kq = k % q
    C['triv' if (q == 1 or kq == 1 % q or kq == q - 1) else 'nontriv'] += 1
    return orig(q, k)
E.lemmaA = wrap
sys.argv = ['x', sys.argv[1], sys.argv[2]]
E.main(); print(dict(C))
