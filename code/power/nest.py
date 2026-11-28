"""Nested ('greedy') realizability for Cayley graphs Cay(G,S), x ~ xs.
For an ordering (c_1..c_q) of the inverse classes, H_i = <c_1..c_i>; a nested Hamiltonian path traverses every left
coset of every H_i contiguously; its class vector is the greedy vector of v(T) = n - n/|<T>|.
E_i = set of e in H_i such that a nested Ham path of H_i from 1 to e exists."""
from fractions import Fraction
import itertools
from grp import classes

def extend(G, Hold, Eold, cls, Hnew):
    if len(Hnew) == len(Hold):
        return Eold
    T = G.T
    cos = {}
    for g in Hnew:
        if g in cos: continue
        cid = len(set(cos.values()))
        for h in Hold: cos[T[g][h]] = cid
    k = len(set(cos.values()))
    full = (1 << k) - 1
    start = 1 << cos[0]
    layer = {start: set(Eold)}
    for _ in range(k - 1):
        nl = {}
        for mask, ys in layer.items():
            for y in ys:
                for s in cls:
                    x = T[y][s]
                    c = cos[x]
                    if mask >> c & 1: continue
                    nm = mask | (1 << c)
                    st = nl.get(nm)
                    if st is None: st = nl[nm] = set()
                    for e in Eold: st.add(T[x][e])
        layer = nl
        if not layer: return frozenset()
    return frozenset(layer.get(full, ()))

def vfun(G, gens):
    return G.n - Fraction(G.n, len(G.span(gens)))

def realizable(G, S, orders=None, maxk=None):
    """returns list of (ordering tuple of class indices, greedy vector (per class), realizable bool)"""
    cl = classes(G, S); q = len(cl)
    memo = {(): (frozenset({0}), frozenset({0}))}
    def get(pref):
        if pref in memo: return memo[pref]
        Hold, Eold = get(pref[:-1])
        if not Eold:
            memo[pref] = (None, frozenset()); return memo[pref]
        gens = [s for i in pref for s in cl[i]]
        Hnew = G.span(gens)
        E = extend(G, Hold, Eold, cl[pref[-1]], Hnew)
        memo[pref] = (Hnew, E); return memo[pref]
    out = []
    for L in (orders if orders is not None else itertools.permutations(range(q))):
        H, E = get(tuple(L))
        g = [Fraction(0)] * q; prev = Fraction(0); gens = []
        for i in L:
            gens += list(cl[i]); v = vfun(G, gens); g[i] = v - prev; prev = v
        out.append((tuple(L), tuple(g), bool(E)))
    return cl, out

def in_hull(points, target):
    """is target in conv(points)? (LP feasibility)"""
    import numpy as np
    from scipy.optimize import linprog
    if not points: return False
    P = np.array([[float(x) for x in p] for p in points]).T
    t = np.array([float(x) for x in target])
    k = P.shape[1]
    Aeq = np.vstack([P, np.ones((1, k))]); beq = np.concatenate([t, [1.0]])
    r = linprog(np.zeros(k), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * k, method='highs')
    return r.status == 0

def target(G, S, cl):
    return tuple(Fraction(len(c) * (G.n - 1), len(S)) for c in cl)
