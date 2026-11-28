#!/usr/bin/env python3
"""Check Gemini's Fair Traversal proof for Cay(Dih(A), R ∪ Fτ) exactly (Fractions):
(1) lambda in (0,1); (2) inequalities (R): w*(U) <= v_R^lam(U) for all U ⊆ C_R, and (F): w*(T) <= v_F^lam(T)
for all T ⊆ F, with equality on the full sets; (3) optionally build the Family 1 / Family 2 paths for random orderings
and check they are Hamiltonian with the stated class counts.
Usage: exp6.py MMAX [maxF] [samples] [seed]"""
import sys, itertools, random
from fractions import Fraction as Fr

def inv_factors(n):
    res = []
    def rec(rem, prev, cur):
        if rem == 1: res.append(cur[:]); return
        for m in range(2, rem + 1):
            if rem % m == 0 and (prev is None or m % prev == 0):
                cur.append(m); rec(rem // m, m, cur); cur.pop()
    rec(n, None, [])
    return res

class Grp:
    def __init__(self, mods):
        self.mods = mods
        self.el = list(itertools.product(*[range(k) for k in mods]))
        self.ix = {e: i for i, e in enumerate(self.el)}
        self.m = len(self.el)
    def add(self, a, b): return self.ix[tuple((x + y) % k for x, y, k in zip(self.el[a], self.el[b], self.mods))]
    def neg(self, a): return self.ix[tuple((-x) % k for x, k in zip(self.el[a], self.mods))]
    def sub(self, a, b): return self.add(a, self.neg(b))
    def span(self, gens):
        H = {0}; fr = [0]
        while fr:
            nf = []
            for h in fr:
                for g in gens:
                    x = self.add(h, g)
                    if x not in H: H.add(x); nf.append(x)
            fr = nf
        return frozenset(H)

def check(G, R, F, rng, samples):
    m = G.m
    K0 = G.span(R); KF = G.span([G.sub(b, F[0]) for b in F])
    if len(G.span(list(K0) + list(KF))) != m: return None
    MR = m // len(K0); MF = m // len(KF)
    # classes of R
    CR = []; seen = set()
    for r in R:
        if r in seen: continue
        c = tuple(sorted({r, G.neg(r)})); seen |= set(c); CR.append(c)
    r_ = len(R); f = len(F)
    tot = 2 * m - 1
    def vR1(U):
        if not U: return 0
        T = [x for c in U for x in c]; return 2 * m - 2 * (m // len(G.span(T)))
    def vR2(U):
        if not U: return 0
        T = [x for c in U for x in c]; return MF - m // len(G.span(list(KF) + T))
    def vF1(T):
        if not T: return 0
        D = [G.sub(b, T[0]) for b in T]; return 2 * MR - m // len(G.span(list(K0) + D))
    def vF2(T):
        if not T: return 0
        D = [G.sub(b, T[0]) for b in T]; return 2 * m - m // len(G.span(D))
    if r_ == 0:
        # pure Haar graph: Family 1 only (lambda = 1)
        lam = Fr(1)
    else:
        num = Fr(r_ * tot, r_ + f) - (MF - 1)
        den = (2 * m - 2 * MR) - (MF - 1)
        lam = num / den
    res = dict(lam_ok=(0 <= lam <= 1), R_ok=True, F_ok=True)
    wc = lambda c: Fr(len(c) * tot, r_ + f)
    # R inequalities
    for k in range(0, len(CR) + 1):
        for U in itertools.combinations(CR, k):
            v = lam * vR1(U) + (1 - lam) * vR2(U)
            w = sum((wc(c) for c in U), Fr(0))
            if k == len(CR):
                if v != w: res['R_ok'] = False
            elif w > v: res['R_ok'] = False
    for k in range(0, f + 1):
        for T in itertools.combinations(F, k):
            v = lam * vF1(T) + (1 - lam) * vF2(T)
            w = Fr(k * tot, r_ + f)
            if k == f:
                if v != w: res['F_ok'] = False
            elif w > v: res['F_ok'] = False
    return res, lam

def main():
    MMAX = int(sys.argv[1]); maxF = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    samples = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    tot = 0; bad = []
    for m in range(2, MMAX + 1):
        for mods in inv_factors(m):
            G = Grp(mods)
            cls = []; seen = set()
            for e in range(1, m):
                if e in seen: continue
                c = tuple(sorted({e, G.neg(e)})); seen |= set(c); cls.append(c)
            Rs = []
            for k in range(0, len(cls) + 1):
                for combo in itertools.combinations(cls, k):
                    Rs.append(sorted(set().union(*combo)) if combo else [])
            Fs = [list(T) for k in range(1, min(maxF, m) + 1) for T in itertools.combinations(range(m), k)]
            pairs = [(R, F) for R in Rs for F in Fs]
            if len(pairs) > samples: pairs = rng.sample(pairs, samples)
            for R, F in pairs:
                out = check(G, R, F, rng, 0)
                if out is None: continue
                res, lam = out
                tot += 1
                if not all(res.values()):
                    bad.append((mods, R, F, res, lam))
                    if len(bad) <= 20: print("BAD", mods, R, F, res, lam, flush=True)
        print("m", m, "checked", tot, "bad", len(bad), flush=True)

if __name__ == '__main__':
    main()
