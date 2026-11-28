# Dic(A,z): (a,i)(c,j) ; check Cay(Dic(A,z), R ∪ Fτ) has exactly the edge set of the Dih(A) model with the same R, F.
import itertools, random
from exp6 import Grp, inv_factors
rng = random.Random(5); tested = 0
for m in range(2, 25):
    for mods in inv_factors(m):
        G = Grp(mods)
        invs = [z for z in range(1, m) if G.add(z, z) == 0]
        for z in invs:
            for _ in range(30):
                R = set()
                for e in range(1, m):
                    if rng.random() < 0.3: R |= {e, G.neg(e)}
                F = set()
                for b in range(m):
                    if rng.random() < 0.3: F |= {b, G.add(b, z)}
                if not F: continue
                def mul(x, y):
                    (a, i), (c, j) = x, y
                    if i == 0: return (G.add(a, c), j)
                    if j == 0: return (G.sub(a, c), 1)
                    return (G.add(G.sub(a, c), z), 0)
                S = [(r, 0) for r in R] + [(b, 1) for b in F]
                # symmetric?
                inv = {}
                for x in [(a, i) for a in range(m) for i in (0, 1)]:
                    for y in [(a, i) for a in range(m) for i in (0, 1)]:
                        if mul(x, y) == (0, 0): inv[x] = y
                assert all(inv[s] in S for s in S)
                E1 = set(); E2 = set()
                for a in range(m):
                    for i in (0, 1):
                        for s in S:
                            E1.add(frozenset([(a, i), mul((a, i), s)]))
                for a in range(m):
                    for r in R:
                        E2.add(frozenset([(a, 0), (G.add(a, r), 0)])); E2.add(frozenset([(a, 1), (G.sub(a, r), 1)]))
                    for b in F: E2.add(frozenset([(a, 0), (G.add(a, b), 1)]))
                assert E1 == E2, (mods, z, R, F)
                tested += 1
print("dicyclic = dihedral model, instances:", tested)
