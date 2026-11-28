"""Theorem 8 check: explicit Family 1 / Family 2 Hamiltonian paths for Gamma = A<tau>, theta = k (power map),
tau^2 = z; random R, F (F closed under b -> b* = -kb - z), random orderings (pairs adjacent).
Verifies: Hamiltonian path of Cay(Gamma,S) (via group multiplication), class counts = greedy vector of
v(T) = n - n/|<T>| for the class ordering (R-classes then F-classes, resp. F then R).
usage: exp_t8.py trials seed"""
import sys, random, itertools
from math import gcd
from grp import Gam, Ab, classes

def directed_snake_steps(span, ds):
    """Lemma 1 (directed snake) in an abelian group given by span(list)->frozenset: returns step index list."""
    idx = []; B = span([])
    for i, d in enumerate(ds):
        Bn = span(list(ds[:i + 1]))
        q = len(Bn) // len(B)
        if q > 1:
            new = []
            for t in range(q):
                new += idx
                if t < q - 1: new.append(i)
            idx = new
        B = Bn
    return idx

def lemmaA(q, k):
    """integer coefficient sequence c_0..c_{q-1} (c_0 = 0) with exact integer steps alternately +-k, +-1 (k the true
    integer, so the group step is (+-k) r), starting with a k-step; the c_t are distinct mod q"""
    kq = k % q
    if q == 1: return [0]
    c = [0]
    if kq == 1 % q or kq == q - 1:
        e = 1 if kq == 1 % q else -1
        for t in range(q - 1):
            c.append(c[-1] + (e * k if t % 2 == 0 else 1))
    else:
        assert q % 2 == 0 and k % 2 == 1, (q, k)
        g1 = gcd(k + 1, q); mm = q // g1; x = 0
        for sb in range(g1 // 2):
            for j in range(mm):
                if j > 0:
                    x += 1; c.append(x)
                x += k; c.append(x)
            if sb < g1 // 2 - 1:
                x -= 1; c.append(x)
    assert len(c) == q and len({v % q for v in c}) == q, (q, k, c)
    return c

def steps_of(c, k, q):
    """recover signs: even t: c_{t+1}-c_t = +-k ; odd t: +-1  (as integers, exact)"""
    for t in range(len(c) - 1):
        d = c[t + 1] - c[t]
        if t % 2 == 0: assert d in (k, -k), (t, d)
        else: assert d in (1, -1)

def run(G, k, R_reps, Fel, fam):
    A = G.A; m = G.m
    add = A.add; neg = A.neg; mul = lambda c, a: A.mul(c % (10**9), a) if c >= 0 else A.neg(A.mul(-c, a))
    spanA = lambda gens: frozenset(x for x in G.span(list(gens)) if x < m)
    V = lambda a, i: a + m * i
    b1 = Fel[0]
    if fam == 1:
        # snake Q0 on K0 (directed Lemma 1 with steps r_1..r_a)
        idx = directed_snake_steps(spanA, R_reps)
        Q0 = [0]
        for i in idx: Q0.append(add(Q0[-1], R_reps[i]))
        u = Q0[-1]
        P1 = [V(q, 0) for q in Q0] + [V(add(add(u, b1), mul(k, add(u, neg(q)))), 1) for q in reversed(Q0)]
        end1 = add(add(b1, u), mul(k, u))
        K0 = spanA(R_reps)
        # directed snake in A/K0 over d_j = b1 - b_{j+1}
        ds = [add(b1, neg(b)) for b in Fel[1:]]
        idx2 = directed_snake_steps(lambda gens: spanA(list(K0) + list(gens)), ds)
        path = list(P1); a = 0
        for i in idx2:
            b = Fel[i + 1]
            a = add(add(a, add(u, mul(k, u))), add(b1, neg(b)))
            path += [(x % m and 0) or 0 for x in []]
            path += [V(add(x % m, a), x // m) for x in P1]
        return path
    else:
        ds = [add(b1, neg(b)) for b in Fel[1:]]
        idx = directed_snake_steps(spanA, ds)
        P = [V(0, 0), V(b1, 1)]; a = 0
        for i in idx:
            a = add(a, add(b1, neg(Fel[i + 1])))
            P += [V(a, 0), V(add(a, b1), 1)]
        L = spanA(ds)
        for j, r in enumerate(R_reps):
            Ln = spanA(list(L) + [r])
            q = len(Ln) // len(L)
            if q == 1: continue
            e = P[-1]; v, sig = e % m, e // m
            shift = lambda x, g: V(add(x % m, g), x // m)
            newP = []
            if sig == 0:
                g = 0
                for t in range(q):
                    newP += [shift(x, g) for x in P]
                    g = add(add(g, v), r)
            else:
                c = lemmaA(q, k); steps_of(c, k, q)
                for t in range(q):
                    g = mul(c[t], r)
                    blk = P if t % 2 == 0 else list(reversed(P))
                    newP += [shift(x, g) for x in blk]
            P = newP; L = Ln
        return P

def check(G, S, path, class_order):
    n = G.n; Sset = set(S)
    assert len(path) == n and len(set(path)) == n, "not Hamiltonian"
    cl = classes(G, S); cid = {}
    for i, c in enumerate(cl):
        for s in c: cid[s] = i
    cnt = [0] * len(cl)
    for x, y in zip(path, path[1:]):
        s = G.T[G.inv[x]][y]
        assert s in Sset, "non-edge"
        cnt[cid[s]] += 1
    # greedy for class order (list of class indices)
    gens = []; prev = 0; g = [0] * len(cl)
    for i in class_order:
        gens += list(cl[i]); v = n - n // len(G.span(gens)); g[i] = v - prev; prev = v
    assert cnt == g, (cnt, g)

def main():
    trials = int(sys.argv[1]); random.seed(int(sys.argv[2]))
    groups = []
    for ns in [(8,), (12,), (16,), (24,), (8, 2), (12, 2), (4, 2), (6,), (10,), (9,), (18,), (20,), (5, 5), (4, 4), (16, 2), (40,), (36,), (48,)]:
        A = Ab(ns); e = 1
        for x in ns: e = e * x // gcd(e, x)
        o = e
        while o % 2 == 0: o //= 2
        for k in range(1, e):
            if gcd(k, e) != 1 or (k * k) % e != 1: continue
            if not ((k - 1) % o == 0 or (k + 1) % o == 0): continue
            for zz in range(A.m):
                if A.mul(k, zz) == zz: groups.append((ns, k, zz))
    done = 0; perfam = [0, 0]
    while done < trials:
        ns, k, zz = random.choice(groups)
        A = Ab(ns)
        G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz)
        m = G.m; th = G.th; z = G.z
        star = lambda b: A.add(A.neg(th[b]), A.neg(z))
        # random R (symmetric, no 0) and F (closed under star), nonempty F, generating
        rcl = sorted({tuple(sorted({a, A.neg(a)})) for a in range(1, m)})
        fcl = sorted({tuple(sorted({b, star(b)})) for b in range(m)})
        Rc = random.sample(rcl, random.randint(0, min(3, len(rcl))))
        Fc = random.sample(fcl, random.randint(1, min(3, len(fcl))))
        R = sorted({x for c in Rc for x in c}); F = sorted({x for c in Fc for x in c})
        S = R + [b + m for b in F]
        if len(G.span(S)) != G.n: continue
        random.shuffle(Rc); random.shuffle(Fc)
        R_reps = [c[0] for c in Rc]
        Fel = []
        for c in Fc:
            cc = list(c); random.shuffle(cc); Fel += cc
        cl = classes(G, S)
        def ci(elem):
            return next(i for i, c in enumerate(cl) if elem in c)
        rord = [ci(r) for r in R_reps]
        ford = []
        for b in Fel:
            if ci(b + m) not in ford: ford.append(ci(b + m))
        for fam in (1, 2):
            path = run(G, k, R_reps, Fel, fam)
            check(G, S, path, rord + ford if fam == 1 else ford + rord)
            perfam[fam - 1] += 1
        done += 1
    print("OK", done, "instances, paths per family", perfam)

if __name__ == '__main__':
    main()
