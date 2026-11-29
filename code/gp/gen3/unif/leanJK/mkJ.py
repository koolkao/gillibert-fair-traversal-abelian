import sys
import sympy as sp
from gen import *
import specJ
from specJ import envJ, h as hL_, L as LL_, a as aL_, nL as nL_
n, s = nS, sS
def subJ(tag):
    if tag == 'J16':
        b = 12 * n + 16; K = hL_ + 4 * nL_ + 4 * LL_; rows = ('n+1',)
        regs = []
        for c in range(3):
            regs += [('int', K * c, K * c + hL_), ('per', K * c + hL_, 4 * LL_, Lin({'n': 1}) + 1)]
        regs += [('int', 3 * K, 3 * K + hL_), ('int', 3 * K + hL_, 3 * K + LL_)]
        spec = specJ.J16; kK = 'K'; doc = 'family (J), b = 12n + 16'
    N1 = Lin({'n': 1})
    if tag == 'J10':
        b = 12 * n + 10; K = hL_ + 4 * nL_ + 2 * LL_; regs = []
        for c in range(3):
            regs += [('int', K * c, K * c + hL_), ('rows', K * c + hL_, 2)]
        regs += [('int', 3 * K, 3 * K + hL_), ('int', 3 * K + hL_, 3 * K + LL_)]
        spec = specJ.J10; kK = 'K'; doc = 'family (J), b = 12n + 10'
    if tag == 'J8':
        b = 12 * n + 8; K = hL_ + 4 * nL_ + 2 * LL_; regs = []
        for c in range(2):
            regs += [('int', K * c, K * c + hL_), ('rows', K * c + hL_, 2)]
        B = 2 * K + hL_ + 4 * nL_
        regs += [('int', 2 * K, 2 * K + hL_), ('rows', 2 * K + hL_, 0), ('int', B, B + hL_), ('int', B + hL_, 3 * K - LL_)]
        spec = specJ.J8; kK = 'N'; doc = 'family (J), b = 12n + 8'
    if tag == 'J14':
        b = 12 * n + 14; K = hL_ + 4 * nL_ + 4 * LL_; regs = []
        for c in range(2):
            regs += [('int', K * c, K * c + hL_), ('rows', K * c + hL_, 4)]
        B = 2 * K + hL_ + 4 * nL_
        regs += [('int', 2 * K, 2 * K + hL_), ('rows', 2 * K + hL_, 2),
                 ('int', B + 2 * LL_, B + 2 * LL_ + hL_), ('int', B + 2 * LL_ + hL_, 3 * K - LL_)]
        spec = specJ.J14; kK = 'N'; doc = 'family (J), b = 12n + 14'
    a = (2 * s + 2) * b - 3; L = b + 2 * (s + 1) * a
    bf = sp.lambdify(n, b)
    return Sub(tag, b, sp.expand(a), sp.expand(L), spec, kK, regs, None, envJ, lambda be: int(bf(be)), 'J', doc)
if __name__ == "__main__":
    tag = sys.argv[1]
    G = Gen(subJ(tag))
    txt = G.emit_all()
    open(sys.argv[2], 'w').write(txt)
    print(len(txt.splitlines()), "lines")
