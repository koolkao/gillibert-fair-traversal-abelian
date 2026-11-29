import sympy as sp, itertools, sys
from mkJ import subJ
from mkK import subK
def SUB(tag): return subK(tag) if tag.startswith('K') else subJ(tag)
from gen import nS, sS
def find(tag):
    S = SUB(tag); b = S.b; m = S.m; k = sp.expand(S.sym(S.kLin))
    mons = [nS**i * sS**j for i in range(3) for j in range(3) if i + j <= 2]
    al = sp.symbols('al0:%d' % len(mons)); be = sp.symbols('be0:%d' % len(mons))
    qm = [nS**i * sS**j for i in range(4) for j in range(4) if i + j <= 3]
    q = sp.symbols('q0:%d' % len(qm))
    P = sum(c * t for c, t in zip(al, mons)) + k * sum(c * t for c, t in zip(be, mons))
    Q = sum(c * t for c, t in zip(q, qm))
    E = sp.Poly(sp.expand(P * b - 1 - Q * m), nS, sS)
    sol = sp.solve(E.coeffs(), list(al) + list(be) + list(q), dict=True)
    return sol, mons, al, be, k
if __name__ == "__main__":
    sol, mons, al, be, k = find(sys.argv[1])
    print(sol[:1] if sol else "none")
def intsol(tag):
    sol, mons, al, be, k = find(tag)
    s0 = sol[0]; free = sorted(set().union(*[v.free_symbols for v in s0.values()]), key=str)
    import itertools
    cands = sorted(itertools.product(range(-200, 201), repeat=len(free)), key=lambda v: sum(abs(x) for x in v))
    for vals in cands:
        sub = dict(zip(free, vals))
        ok = all(sp.nsimplify(v.subs(sub)).is_integer for v in s0.values())
        if ok:
            A = sum(s0.get(c, c).subs(sub) * t for c, t in zip(al, mons))
            B = sum(s0.get(c, c).subs(sub) * t for c, t in zip(be, mons))
            A = A.subs({c: 0 for c in al}); B = B.subs({c: 0 for c in be})
            return sp.expand(A), sp.expand(B)
    return None
