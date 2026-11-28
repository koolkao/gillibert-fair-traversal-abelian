"""Power-map groups Gamma = A<tau>, theta(a) = k a (k^2 = 1 mod exp A, k != +-1), tau^2 = z (kz = z).
For random generating S: are ALL R-first and ALL F-first orderings nested-realizable (Theorem 8 families)?
Is the target in conv(R-first u F-first greedy)?  usage: test2.py NS seed [maxindex]"""
import sys, random, itertools
from math import gcd
from grp import Gam, Ab, classes
from nest import realizable, in_hull, target

NS = int(sys.argv[1]); random.seed(int(sys.argv[2])); MAXIDX = int(sys.argv[3]) if len(sys.argv) > 3 else 16
CASES = []
for ns in [(8, 2), (4, 2), (12, 2), (8, 4), (21,), (24,)]:
    A = Ab(ns); e = 1
    for x in ns: e = e * x // gcd(e, x)
    for k in range(2, e - 1):
        if gcd(k, e) == 1 and (k * k) % e == 1:
            for zz in range(A.m):
                if A.mul(k, zz) != zz: continue
                CASES.append((ns, k, zz))
def cond(ns, k):
    e = 1
    for x in ns: e = e * x // gcd(e, x)
    o = e
    while o % 2 == 0: o //= 2
    return (k - 1) % o == 0 or (k + 1) % o == 0
tot = {}
for ns, k, zz in CASES:
    A = Ab(ns)
    G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz,
            name=f"A={ns} k={k} z={A.tup[zz]}")
    if G.n > 48: continue
    m = G.m
    allcl = classes(G, range(1, G.n))
    st = dict(S=0, Rbad=0, Fbad=0, blend=0, skip=0)
    tries = 0
    while st['S'] < NS and tries < 50 * NS:
        tries += 1
        q = random.randint(2, min(5, len(allcl)))
        comb = random.sample(range(len(allcl)), q)
        S = [s for i in comb for s in allcl[i]]
        if len(G.span(S)) != G.n: continue
        cl = classes(G, S); isR = [c[0] < m for c in cl]
        if all(isR) or not any(isR):
            orders = None
        Ri = [i for i in range(len(cl)) if isR[i]]; Fi = [i for i in range(len(cl)) if not isR[i]]
        Rf = [a + b for a in itertools.permutations(Ri) for b in itertools.permutations(Fi)]
        Ff = [b + a for a in itertools.permutations(Ri) for b in itertools.permutations(Fi)]
        # skip if some step index too large
        try:
            cl2, out = realizable(G, S, orders=Rf + Ff)
        except MemoryError:
            st['skip'] += 1; continue
        st['S'] += 1
        res = {L: (g, ok) for L, g, ok in out}
        rb = not all(res[L][1] for L in Rf); fb = not all(res[L][1] for L in Ff)
        st['Rbad'] += rb; st['Fbad'] += fb
        if not in_hull([res[L][0] for L in set(Rf + Ff)], target(G, S, cl)): st['blend'] += 1
        if rb or fb:
            bad = [L for L in Rf + Ff if not res[L][1]][:2]
            print(f"   BAD {G.name} S={sorted(S)} cl={cl} R?={isR} Rbad={rb} Fbad={fb} e.g. {bad}", flush=True)
    print(G.n, G.name, 'cond' if cond(ns, k) else 'NOCOND', st, flush=True)
