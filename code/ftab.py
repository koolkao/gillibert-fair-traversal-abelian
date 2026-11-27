#!/usr/bin/env python3
"""Fair Traversal for Cayley graphs of finite abelian groups (NOTE.md, Theorem 1): a constructive check of the proof.
Works with generator types (classes {s, -s}). For a group Z_m1 x ... x Z_mk and a generating set S it checks the
anticore inequalities x(T) <= v(T) for every set T of types, decomposes the target vector exactly (Fractions) into
greedy vectors of v(T) = n - n/|<T>| (tight-set / perturbation induction, Lemma 4), builds the snake Hamiltonian path
for each ordering that the decomposition uses and checks that its step counts are the greedy counts (Lemma 2),
then averages over translations with integer multiplicities and counts the paths through every edge directly.
Requires Python 3.9+ (math.lcm); do not run with -O, since the checks are assertions."""
import itertools, random
from fractions import Fraction as Fr
from math import lcm

def elements(mods):
    return list(itertools.product(*[range(m) for m in mods]))
def add(a, b, mods): return tuple((x + y) % m for x, y, m in zip(a, b, mods))
def neg(a, mods): return tuple((-x) % m for x, m in zip(a, mods))
def subgroup(gens, mods):
    z = tuple(0 for _ in mods); H = {z}; fr = [z]
    while fr:
        nf = []
        for h in fr:
            for g in gens:
                y = add(h, g, mods)
                if y not in H: H.add(y); nf.append(y)
        fr = nf
    return H

def snake(order, mods):
    """Hamiltonian path of Cay(A, S) built by the snake along the type order; returns vertex list."""
    z = tuple(0 for _ in mods); path = [z]; H = {z}; used = []
    for s in order:
        used.append(s); K = subgroup(used, mods)
        r = len(K) // len(H)
        blocks = []; Q = path
        for t in range(r):
            ts = z
            for _ in range(t): ts = add(ts, s, mods)
            B = Q if t % 2 == 0 else Q[::-1]   # odd blocks: reverse(Q); every block is translated by t*s
            blocks += [add(q, ts, mods) for q in B]
        path = blocks; H = K
    return path

def typ(d, mods): return min(d, neg(d, mods))

def check_path(path, Sset, mods, n):
    assert len(path) == n and len(set(path)) == n
    for a, b in zip(path, path[1:]):
        assert tuple((y - x) % m for x, y, m in zip(a, b, mods)) in Sset

def decompose(F, R, x, v):
    R = list(R)
    if len(R) == 1:
        return [(Fr(1), R)]
    def slack(U): return v(F | set(U)) - v(F) - sum(x[u] for u in U)
    for k in range(1, len(R)):
        for U in itertools.combinations(R, k):
            if slack(U) == 0:
                rest = [r for r in R if r not in U]
                A = decompose(F, U, x, v); B = decompose(F | set(U), rest, x, v)
                return [(a * b, L1 + L2) for a, L1 in A for b, L2 in B]
    i, j = R[0], R[1]
    ep = min(slack(U) for k in range(1, len(R)) for U in itertools.combinations(R, k) if i in U and j not in U)
    em = min(slack(U) for k in range(1, len(R)) for U in itertools.combinations(R, k) if j in U and i not in U)
    assert ep > 0 and em > 0
    x1 = dict(x); x1[i] += ep; x1[j] -= ep
    x2 = dict(x); x2[i] -= em; x2[j] += em
    out = [(c * em / (ep + em), L) for c, L in decompose(F, R, x1, v)]
    out += [(c * ep / (ep + em), L) for c, L in decompose(F, R, x2, v)]
    return out

def run(mods, S):
    A = elements(mods); n = len(A); z = tuple(0 for _ in mods)
    Sset = set(S) | {neg(s, mods) for s in S}; assert z not in Sset
    assert len(subgroup(list(Sset), mods)) == n
    types = sorted({typ(s, mods) for s in Sset})
    w = {t: (1 if t == neg(t, mods) else 2) for t in types}
    Ssz = len(Sset)
    def v(T): return Fr(n) - Fr(n, len(subgroup(list(T), mods))) if T else Fr(0)
    x = {t: Fr((n - 1) * w[t], Ssz) for t in types}
    # anticore check for all T
    for k in range(1, len(types) + 1):
        for T in itertools.combinations(types, k):
            assert sum(x[t] for t in T) <= v(set(T))
    dec = decompose(set(), types, x, v)
    assert sum(c for c, _ in dec) == 1 and all(c >= 0 for c, _ in dec)
    # greedy vector == snake counts; recombination == x
    acc = {t: Fr(0) for t in types}
    paths = []
    for c, L in dec:
        p = snake(L, mods); check_path(p, Sset, mods, n)
        cnt = {t: 0 for t in types}
        for a, b in zip(p, p[1:]):
            cnt[typ(tuple((y - q) % m for q, y, m in zip(a, b, mods)), mods)] += 1
        pref = set(); 
        for t in L:
            g = v(pref | {t}) - v(pref); pref |= {t}
            assert cnt[t] == g, (L, cnt, t, g)
        for t in types: acc[t] += c * cnt[t]
        paths.append((c, p))
    assert acc == x
    # translation averaging with integer multiplicities, direct edge count
    D = lcm(*[c.denominator for c, _ in paths])
    cover = {}
    for c, p in paths:
        mult = int(c * D)
        for a in A:
            for u, y in zip(p, p[1:]):
                e = frozenset((add(u, a, mods), add(y, a, mods)))
                cover[e] = cover.get(e, 0) + mult
    alle = {frozenset((a, add(a, s, mods))) for a in A for s in Sset}
    assert set(cover) == alle
    ks = set(cover.values())
    assert len(ks) == 1
    return n, len(types), len(dec), D * n, ks.pop()

if __name__ == '__main__':
    random.seed(1)
    tests = 0
    for mods in [(5,), (6,), (8,), (12,), (2, 2), (2, 4), (3, 3), (2, 6), (2, 2, 2), (4, 4), (2, 2, 3), (2, 2, 2, 2), (3, 6), (30,), (2, 3, 4)]:
        A = elements(mods); nz = [a for a in A if any(a)]
        for trial in range(25):
            k = random.randint(1, min(4, len(nz)))
            S = random.sample(nz, k)
            Sset = set(S) | {neg(s, mods) for s in S}
            if len(subgroup(list(Sset), mods)) != len(A): continue
            res = run(mods, S); tests += 1
    print("all ok,", tests, "accepted random trials (group, generating set)")
