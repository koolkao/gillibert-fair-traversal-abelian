#!/usr/bin/env python3
r"""Check the lemmas of the degree-4 abelian GD proof (type (i), Fable's contact argument) on every lattice
quotient Z^2/L of index n in [N0,N1] (degree 4) and every geodesic from 0 (27 Nov 2026).
For each geodesic P (lifted to a staircase S, normalised to north-east by reflecting coordinates):
 (1) S is monotone (lift of a geodesic);
 (2) every contact (s_i + d = s_j + lam, lam in L \ 0, |d|_inf = 1) has diagonal d and |i - j| <= 2;
 (3) if a contact exists and L >= 3, then every contact lam is in {±(1,-2), ±(1,-3), ±(2,-1), ±(3,-1)}, and
     S = H^p V H^q (lam = ±(1,-2)), H^p VV H^q (±(1,-3)), V^p H V^q (±(2,-1)), V^p HH V^q (±(3,-1));
 (4) with no contact, the collar N(S) = {x : dist_inf(x, S) = 1} is grid-connected and misses S + L.
"""
import sys
from gen4 import lattices, canon, contains  # noqa
N0, N1 = int(sys.argv[1]), int(sys.argv[2])
D8 = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
bad = 0; ngeo = 0; ncontact = 0
def shape_ok(steps, kind):
    # steps: list of 'H'/'V'; kind: ('V',1) means exactly one maximal V-run of length 1 etc.
    s = "".join(steps); letter, k = kind
    other = 'H' if letter == 'V' else 'V'
    runs = [r for r in s.split(other) if r]
    return s.count(letter) == k and len(runs) == 1
for n in range(N0, N1 + 1):
    for Lt in lattices(n):
        if canon(Lt) != Lt: continue
        if any(contains(Lt, x, y) for (x, y) in [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]): continue
        p, q, r = Lt
        def idx(x, y):
            k = y // r; x -= k * q; y -= k * r
            return (x % p) + p * y
        # BFS from 0
        dist = {0: 0}; frontier = [(0, 0)]; pos = {0: (0, 0)}
        while frontier:
            nf = []
            for (x, y) in frontier:
                for (dx, dy) in STEPS:
                    v = idx(x + dx, y + dy)
                    if v not in dist:
                        dist[v] = dist[idx(x, y)] + 1; pos[v] = (x + dx, y + dy); nf.append((x + dx, y + dy))
            frontier = nf
        assert len(dist) == n
        def check(S):
            global bad, ngeo, ncontact
            ngeo += 1
            L = len(S) - 1
            st = [(S[i+1][0]-S[i][0], S[i+1][1]-S[i][1]) for i in range(L)]
            sx = 1 if all(dx >= 0 for dx, dy in st) else (-1 if all(dx <= 0 for dx, dy in st) else 0)
            sy = 1 if all(dy >= 0 for dx, dy in st) else (-1 if all(dy <= 0 for dx, dy in st) else 0)
            if sx == 0 or sy == 0: bad += 1; print("NONMONO", Lt, S); return
            T = [(sx * x, sy * y) for (x, y) in S]
            inL = lambda x, y: contains(Lt, sx * x, sy * y)
            contacts = []
            for i in range(L + 1):
                for d in D8:
                    rx, ry = T[i][0] + d[0], T[i][1] + d[1]
                    for j in range(L + 1):
                        lx, ly = rx - T[j][0], ry - T[j][1]
                        if (lx, ly) != (0, 0) and inL(lx, ly):
                            contacts.append((i, j, d, (lx, ly)))
            for (i, j, d, lam) in contacts:
                if abs(d[0]) + abs(d[1]) == 1 or abs(i - j) > 2:
                    bad += 1; print("CONTACT2", Lt, T, i, j, d, lam); return
            steps = ['H' if dy == 0 else 'V' for dx, dy in [(T[i+1][0]-T[i][0], T[i+1][1]-T[i][1]) for i in range(L)]]
            if contacts:
                ncontact += 1
                if L >= 3:
                    lams = set(c[3] for c in contacts)
                    allowed = {(1, -2): ('V', 1), (-1, 2): ('V', 1), (1, -3): ('V', 2), (-1, 3): ('V', 2),
                               (2, -1): ('H', 1), (-2, 1): ('H', 1), (3, -1): ('H', 2), (-3, 1): ('H', 2)}
                    for lam in lams:
                        if lam not in allowed or not shape_ok(steps, allowed[lam]):
                            bad += 1; print("CONTACT3", Lt, T, steps, sorted(lams)); return
            else:
                Sset = set(T)
                coll = set((x + d[0], y + d[1]) for (x, y) in T for d in D8) - Sset
                for (x, y) in coll:
                    for (sx2, sy2) in T:
                        if inL(x - sx2, y - sy2): bad += 1; print("COLLAR", Lt, T); return
                # grid-connected
                start = next(iter(coll)); seen = {start}; stack = [start]
                while stack:
                    (x, y) = stack.pop()
                    for (dx, dy) in STEPS:
                        w = (x + dx, y + dy)
                        if w in coll and w not in seen: seen.add(w); stack.append(w)
                if len(seen) != len(coll): bad += 1; print("COLLARCONN", Lt, T); return
        def dfs(v, S):
            check(S)
            x, y = S[-1]
            for (dx, dy) in STEPS:
                w = idx(x + dx, y + dy)
                if dist[w] == dist[v] + 1: dfs(w, S + [(x + dx, y + dy)])
        dfs(0, [(0, 0)])
    print(n, "geodesics", ngeo, "with contact", ncontact, "bad", bad, flush=True)
sys.exit(1 if bad else 0)
