#!/usr/bin/env python3
"""Independent check of gen4.py's coverage: for each n <= N, all abelian groups (invariant factors), all symmetric
generating 4-subsets S; compare the set of isomorphism classes (pynauty certificates) with gen4.py's output."""
import sys, itertools, subprocess, pynauty
N = int(sys.argv[1])
def inv_factors(n):
    # all lists m1 | m2 | ... with product n, m1 >= 2
    res = []
    def rec(rem, prev, cur):
        if rem == 1: res.append(cur[:]); return
        for m in range(2, rem + 1):
            if rem % m == 0 and (prev is None or m % prev == 0):
                # remaining product must be divisible structure: next factors multiples of m
                cur.append(m); rec(rem // m, m, cur); cur.pop()
    rec(n, None, [])
    return [r for r in res if all(r[i+1] % r[i] == 0 for i in range(len(r)-1))]
def cert(n, adj):
    g = pynauty.Graph(n, adjacency_dict={v: list(adj[v]) for v in range(n)})
    return pynauty.certificate(g)
def classes_brute(n):
    out = set()
    for mods in inv_factors(n):
        elems = list(itertools.product(*[range(m) for m in mods])); ix = {e: i for i, e in enumerate(elems)}
        add = lambda x, y: tuple((x[i] + y[i]) % mods[i] for i in range(len(mods)))
        neg = lambda x: tuple((-x[i]) % mods[i] for i in range(len(mods)))
        zero = tuple(0 for _ in mods)
        nz = [e for e in elems if e != zero]
        # symmetric 4-sets: unions of inverse-classes
        cls = []; seen = set()
        for e in nz:
            if e in seen: continue
            c = frozenset([e, neg(e)]); seen |= c; cls.append(c)
        for k in range(1, 5):
            for combo in itertools.combinations(cls, k):
                S = frozenset().union(*combo)
                if len(S) != 4: continue
                adj = [set(ix[add(e, s)] for s in S) for e in elems]
                # connected?
                seenv = {0}; st = [0]
                while st:
                    v = st.pop()
                    for w in adj[v]:
                        if w not in seenv: seenv.add(w); st.append(w)
                if len(seenv) != n: continue
                out.add(cert(n, adj))
    return out
def classes_gen(n):
    txt = subprocess.run([sys.executable, "gen4.py", str(n), str(n)], capture_output=True, text=True).stdout
    out = set()
    for line in txt.split("\n"):
        if not line: continue
        f = line.split(); m, d = int(f[1]), int(f[2]); nb = list(map(int, f[3:]))
        if m != n: continue
        adj = [set(nb[v*d:(v+1)*d]) for v in range(m)]
        out.add(cert(m, adj))
    return out
for n in range(5, N + 1):
    b, g = classes_brute(n), classes_gen(n)
    print(n, len(b), len(g), "OK" if b == g else ("MISSING %d EXTRA %d" % (len(b - g), len(g - b))), flush=True)
