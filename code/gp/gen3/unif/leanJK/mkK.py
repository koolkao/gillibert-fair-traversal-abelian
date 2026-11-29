import sys
import sympy as sp
import gen
from gen import *
import specK
from specK import envK, h as hL_, L as LL_, a as aL_, nL as nL_
n, s = nS, sS
def subK(tag):
    regs = []
    if tag == 'K16': b = 12 * n + 16; K = 4 * nL_ + 5 * LL_ + aL_; r0 = 5; spec = specK.K16; kK = 'N'
    if tag == 'K10': b = 12 * n + 10; K = 4 * nL_ + 3 * LL_ + aL_; r0 = 3; spec = specK.K10; kK = 'N'
    if tag == 'K8': b = 12 * n + 8; K = 4 * nL_ + 3 * LL_ + aL_; r0 = 3; spec = specK.K8; kK = 'K'
    if tag == 'K14': b = 12 * n + 14; K = 4 * nL_ + 5 * LL_ + aL_; r0 = 5; spec = specK.K14; kK = 'K'
    a = 2 * (s + 1) * b + 3
    envf = lambda b_, s_, be: envK(b_, s_ + 1, be)
    doc = 'family (K), b = 12n + %s, a = 2(s + 1)b + 3' % tag[1:]
    nb = 3 if kK == 'N' else 2
    for c in range(nb):
        regs += [('rows', K * c, r0), ('int', K * (c + 1) - aL_, K * (c + 1))]
    if kK == 'N':
        regs += [('int', 3 * K, 3 * K + LL_)]
    else:
        regs += [('rows', 2 * K, r0 - 1), ('int', 3 * K - LL_ - aL_, 3 * K - LL_)]
    L = sp.expand(b + 2 * (s + 1) * a)
    bf = sp.lambdify(n, b)
    return Sub(tag, b, sp.expand(a), L, spec, kK, regs, None, envf, lambda be: int(bf(be)), 'K', doc, ao=5)
if __name__ == "__main__":
    G = Gen(subK(sys.argv[1]))
    txt = G.emit_all()
    open(sys.argv[2], 'w').write(txt)
    print(len(txt.splitlines()), "lines")
