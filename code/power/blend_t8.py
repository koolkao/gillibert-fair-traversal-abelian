"""Exact (Fraction) check of the blend for Theorem 8 with v computed from the group itself:
v(T) = n - n/|<T>|; X = rotation classes, Y = reflection classes;
lambda from w*(X) = lambda v(X) + (1-lambda)(v(S) - v(Y)); check 0<=lambda<=1 and
(R) w*(U) <= lambda v(U) + (1-lambda)(v(U u Y) - v(Y))  for all unions U of X-classes,
(F) w*(W) <= lambda (v(X u W) - v(X)) + (1-lambda) v(W) for all unions W of Y-classes.
Also checks |<T>| = dihedral formula (2|<T_R, T_F - T_F>| or |<T_R>|).  usage: blend_t8.py trials seed"""
import sys, random, itertools
from fractions import Fraction as Fr
from math import gcd
from grp import Gam, Ab, classes
import exp_t8 as E

def main():
    trials = int(sys.argv[1]); random.seed(int(sys.argv[2]))
    groups = []
    for ns in [(8,), (12,), (16,), (24,), (8, 2), (12, 2), (6,), (9,), (18,), (20,), (4, 4), (16, 2), (40,), (15,), (21,)]:
        A = Ab(ns); e = 1
        for x in ns: e = e * x // gcd(e, x)
        for k in range(1, e):
            if gcd(k, e) != 1 or (k * k) % e != 1: continue
            for zz in range(A.m):
                if A.mul(k, zz) == zz: groups.append((ns, k, zz))
    done = 0; nchk = 0; minslack = None
    while done < trials:
        ns, k, zz = random.choice(groups); A = Ab(ns)
        G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz)
        m = G.m; n = G.n; th = G.th; z = G.z
        star = lambda b: A.add(A.neg(th[b]), A.neg(z))
        rcl = sorted({tuple(sorted({a, A.neg(a)})) for a in range(1, m)})
        fcl = sorted({tuple(sorted({b, star(b)})) for b in range(m)})
        Rc = random.sample(rcl, random.randint(0, min(4, len(rcl))))
        Fc = random.sample(fcl, random.randint(1, min(4, len(fcl))))
        S = sorted({x for c in Rc for x in c}) + sorted({b + m for c in Fc for b in c})
        if len(G.span(S)) != n: continue
        cl = classes(G, S); X = [c for c in cl if c[0] < m]; Y = [c for c in cl if c[0] >= m]
        s = len(S)
        def v(cs):
            T = [x for c in cs for x in c]
            H = G.span(T)
            # dihedral formula check
            TR = [x for x in T if x < m]; TF = [x - m for x in T if x >= m]
            if TF:
                W = G.span(TR + [A.add(a, A.neg(b)) for a in TF for b in TF])
                assert len(H) == 2 * len(W)
            return n - Fr(n, len(H))
        w = lambda cs: Fr(sum(len(c) for c in cs) * (n - 1), s)
        vX, vY, vS = v(X), v(Y), v(cl)
        V1, V2 = vX, vS - vY
        if V1 == V2:
            lam = Fr(1)
        else:
            lam = (w(X) - V2) / (V1 - V2)
        assert 0 <= lam <= 1, lam
        for r in range(len(X) + 1):
            for U in itertools.combinations(X, r):
                sl = lam * v(U) + (1 - lam) * (v(list(U) + Y) - vY) - w(U)
                assert sl >= 0, ('R', sl); nchk += 1
        for r in range(len(Y) + 1):
            for W in itertools.combinations(Y, r):
                sl = lam * (v(X + list(W)) - vX) + (1 - lam) * v(W) - w(W)
                assert sl >= 0, ('F', sl); nchk += 1
        done += 1
    print("OK", done, "instances,", nchk, "inequalities")

main()
