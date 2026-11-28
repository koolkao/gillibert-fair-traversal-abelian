"""Enumerate groups Gamma = A.<tau> with A abelian of index 2, theta involutive automorphism, z in Fix(theta)."""
import itertools
from grp import Ab, Gam

ABS = {2: [(2,)], 3: [(3,)], 4: [(4,), (2, 2)], 5: [(5,)], 6: [(6,)], 7: [(7,)], 8: [(8,), (4, 2), (2, 2, 2)],
       9: [(9,), (3, 3)], 10: [(10,)], 11: [(11,)], 12: [(12,), (6, 2)], 13: [(13,)], 14: [(14,)], 15: [(15,)],
       16: [(16,), (8, 2), (4, 4), (4, 2, 2)], 18: [(18,), (6, 3)], 20: [(20,), (10, 2)], 21: [(21,)],
       24: [(24,), (12, 2), (6, 2, 2)], 25: [(25,), (5, 5)], 27: [(27,), (9, 3)]}

def autos(A):
    """involutive automorphisms of A, as lists of generator images (tuples)"""
    k = len(A.ns); res = []
    gens = [A.idx[tuple(1 if j == i else 0 for j in range(k))] for i in range(k)]
    cands = []
    for i, n in enumerate(A.ns):
        cands.append([b for b in range(A.m) if all((n * x) % nn == 0 for x, nn in zip(A.tup[b], A.ns))])
    for imgs in itertools.product(*cands):
        # map
        f = []
        for a in range(A.m):
            acc = 0
            for j, c in enumerate(A.tup[a]): acc = A.add(acc, A.mul(c, imgs[j]))
            f.append(acc)
        if len(set(f)) != A.m: continue
        if any(f[f[a]] != a for a in range(A.m)): continue
        res.append(([A.tup[b] for b in imgs], f))
    return res

def all_groups(mmax, mmin=2, skip_dih=True):
    out = []
    for m in sorted(ABS):
        if m < mmin or m > mmax: continue
        for ns in ABS[m]:
            A = Ab(ns)
            for imgs, f in autos(A):
                isid = all(f[a] == a for a in range(A.m))
                isneg = all(f[a] == A.neg(a) for a in range(A.m))
                if isid: continue
                if skip_dih and isneg: continue
                fix = [a for a in range(A.m) if f[a] == a]
                # z modulo {a + th(a)}: replacing tau by a.tau changes z -> z + a + th(a)
                N = {A.add(a, f[a]) for a in range(A.m)}
                reps = []; seen = set()
                for zz in fix:
                    if zz in seen: continue
                    cl = {A.add(zz, x) for x in N}; seen |= cl; reps.append(zz)
                for zz in reps:
                    G = Gam(ns, imgs, zz, name=f"A={ns} th={imgs} z={A.tup[zz]}")
                    out.append(G)
    return out

if __name__ == '__main__':
    import sys
    for G in all_groups(int(sys.argv[1])):
        print(G.n, G.name, G.ok(), G.is_abelian())
